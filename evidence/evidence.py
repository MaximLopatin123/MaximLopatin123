"""Check citations for a manager's statement in a single authorized call."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from enum import Enum
from typing import Literal


@dataclass(frozen=True)
class Segment:
    start_ms: int
    speaker: Literal["manager", "customer"]
    text: str


@dataclass(frozen=True)
class Citation:
    segment_id: str
    source: Segment


class Error(str, Enum):
    BAD_SHAPE = "bad_shape"
    UNKNOWN_SEGMENT = "unknown_segment"
    WRONG_SPEAKER = "wrong_speaker"
    QUOTE_MISMATCH = "quote_mismatch"


def validate(segments: Mapping[str, Segment], answer: object) -> Citation | Error:
    """Require one complete turn. The model cannot supply its own timestamp."""
    if not isinstance(answer, dict) or set(answer) != {"segment_id", "quote"}:
        return Error.BAD_SHAPE
    key, quote = answer["segment_id"], answer["quote"]
    if not isinstance(key, str) or not key.strip():
        return Error.BAD_SHAPE
    if not isinstance(quote, str) or not quote.strip():
        return Error.BAD_SHAPE

    source = segments.get(key)
    if source is None:
        return Error.UNKNOWN_SEGMENT
    if source.speaker != "manager":
        return Error.WRONG_SPEAKER

    # A substring could omit a negation. Ignore layout differences only.
    if quote.split() != source.text.split():
        return Error.QUOTE_MISMATCH
    return Citation(key, source)


def review(
    segments: Mapping[str, Segment],
    generate: Callable[[Error | None], object],
) -> Citation | Error:
    """Request a correction once, only for a mismatch in a known manager turn."""
    result = validate(segments, generate(None))
    if result is Error.QUOTE_MISMATCH:
        return validate(segments, generate(result))
    return result
