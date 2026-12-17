import unittest
from unittest.mock import Mock, call

from demo import ANSWERS, CALL
from evidence import Citation, Error, Segment, review, validate


class CitationTests(unittest.TestCase):
    def test_exact_quote_uses_original_source(self):
        result = validate(CALL, ANSWERS[1])
        self.assertEqual(result, Citation("s3", CALL["s3"]))
        self.assertEqual(result.source.start_ms, 18_000)

    def test_preserves_original_spacing(self):
        answer = {"segment_id": "s2", "quote": " Сегодня\nне  успею. "}
        self.assertEqual(validate(CALL, answer).source.text, "Сегодня не успею.")

    def test_invalid_payloads(self):
        for answer in (
            None, [], {}, {"segment_id": "s2"},
            {"segment_id": [], "quote": "текст"},
            {"segment_id": "s2", "quote": 1},
            {"segment_id": "s2", "quote": "  "},
            {**ANSWERS[1], "start_ms": 0},
        ):
            with self.subTest(answer=answer):
                self.assertIs(validate(CALL, answer), Error.BAD_SHAPE)

    def test_unavailable_segment(self):
        self.assertIs(validate({"s2": CALL["s2"]}, ANSWERS[1]), Error.UNKNOWN_SEGMENT)

    def test_wrong_speaker_even_if_words_match(self):
        answer = {"segment_id": "s1", "quote": CALL["s1"].text}
        self.assertIs(validate(CALL, answer), Error.WRONG_SPEAKER)

    def test_right_words_wrong_id(self):
        answer = {**ANSWERS[1], "segment_id": "s2"}
        self.assertIs(validate(CALL, answer), Error.QUOTE_MISMATCH)

    def test_merged_segments(self):
        self.assertIs(validate(CALL, ANSWERS[0]), Error.QUOTE_MISMATCH)

    def test_changed_deadline(self):
        answer = {"segment_id": "s3", "quote": "В пятницу до 18:00 пришлю смету."}
        self.assertIs(validate(CALL, answer), Error.QUOTE_MISMATCH)

    def test_substring_can_reverse_meaning(self):
        source = {"s4": Segment(22_000, "manager", "Я не гарантирую доставку.")}
        answer = {"segment_id": "s4", "quote": "гарантирую доставку."}
        self.assertIn(answer["quote"], source["s4"].text)
        self.assertIs(validate(source, answer), Error.QUOTE_MISMATCH)


class RetryTests(unittest.TestCase):
    def test_corrected_answer_is_checked(self):
        generate = Mock(side_effect=ANSWERS)
        self.assertEqual(review(CALL, generate), Citation("s3", CALL["s3"]))
        self.assertEqual(generate.call_args_list, [call(None), call(Error.QUOTE_MISMATCH)])

    def test_persistent_mismatch_stops_after_two_calls(self):
        generate = Mock(return_value=ANSWERS[0])
        self.assertIs(review(CALL, generate), Error.QUOTE_MISMATCH)
        self.assertEqual(generate.call_count, 2)

    def test_other_results_do_not_retry(self):
        for answer in (ANSWERS[1], None, {**ANSWERS[1], "segment_id": "outside"}):
            with self.subTest(answer=answer):
                generate = Mock(return_value=answer)
                self.assertEqual(review(CALL, generate), validate(CALL, answer))
                generate.assert_called_once_with(None)


if __name__ == "__main__":
    unittest.main()
