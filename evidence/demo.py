"""Run an offline replay with synthetic inputs. No API key or model required."""

from evidence import Error, Segment, review

CALL = {
    "s1": Segment(12_000, "customer", "Когда сможете отправить смету?"),
    "s2": Segment(15_000, "manager", "Сегодня не успею."),
    "s3": Segment(18_000, "manager", "В пятницу до 16:00 пришлю смету."),
}

# Two simulated model outputs. The first wrongly merges two turns.
ANSWERS = (
    {"segment_id": "s3", "quote": "Сегодня не успею. В пятницу до 16:00 пришлю смету."},
    {"segment_id": "s3", "quote": "В пятницу до 16:00 пришлю смету."},
)


def replay(feedback: Error | None) -> dict[str, str]:
    if feedback is not None:
        print(f"Retry after {feedback.value}")
    return ANSWERS[0 if feedback is None else 1]


def main() -> None:
    result = review(CALL, replay)
    if isinstance(result, Error):
        raise SystemExit(f"Rejected: {result.value}")

    segment = result.source
    minutes, seconds = divmod(segment.start_ms // 1_000, 60)
    print(f"{minutes:02}:{seconds:02} [{result.segment_id}] {segment.text}")


if __name__ == "__main__":
    main()
