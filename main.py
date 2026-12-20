#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun entry.

Writes exactly one funny line, spoken by a toddler negotiating with a
parent over peas and bedtime stories, to /output/entry.txt.

Rules enforced before anything touches disk:
  * 1 to 120 characters (counted as Unicode code points, not bytes)
  * exactly one line: no newline, carriage return, tab, or other
    control/format characters anywhere in the text
  * valid UTF-8 when encoded, and no leading/trailing whitespace that
    would make the "one line" ambiguous
  * readable as a spoken sentence: single spaces between words, at
    least two words, and a closing punctuation mark (. ! or ?) so
    the negotiation lands as a complete thought, not a fragment
  * no zero-width or bidirectional-control characters, which could
    hide text from a human judge while changing what a gate reads

The output path defaults to /output/entry.txt and can be overridden
with the ENTRY_OUTPUT_PATH environment variable (used for smoke
tests). After writing, the file is read back and compared byte for
byte against the intended payload, so a truncated or mangled write
fails loudly instead of silently shipping a broken entry.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The line itself. Toddler logic, toddler arithmetic: a pea is round
# and green and clearly enormous, a page is flat and thin, so three
# peas for three stories is, by any fair measure, a bargain for Mama.
LINE = (
    "Deal: three peas, three stories \u2014 peas are bigger than pages, "
    "so really you're winning, Mama."
)

MAX_CHARS = 120
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
ENV_OUTPUT_PATH = "ENTRY_OUTPUT_PATH"
SENTENCE_ENDINGS = (".", "!", "?")
# Invisible characters that must never sneak into a judged one-liner:
# zero-width space/joiners, BOM, and bidi embedding/override controls.
FORBIDDEN_INVISIBLE = frozenset(
    "\u200b\u200c\u200d\ufeff\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"
)


class EntryError(ValueError):
    """Raised when the candidate line breaks a competition rule."""


def validate_line(line: str) -> None:
    """Check *line* against every gate rule, raising EntryError."""
    if not isinstance(line, str):
        raise EntryError(f"line must be str, got {type(line).__name__}")

    if line != line.strip():
        raise EntryError("line must not have leading/trailing whitespace")

    char_count = len(line)
    if char_count < 1:
        raise EntryError("line is empty; need 1-120 characters of toddler diplomacy")
    if char_count > MAX_CHARS:
        over = char_count - MAX_CHARS
        raise EntryError(
            f"line is {char_count} characters ({over} over); "
            f"limit is {MAX_CHARS} — shorten the negotiation, not the peas"
        )

    # Spoken-sentence shape: a toddler offer is words, not a fragment.
    words = line.split(" ")
    if len(words) < 2 or any(word == "" for word in words):
        raise EntryError(
            "line must be at least two words joined by single spaces "
            "(no tabs, double spaces, or empty words)"
        )
    if not line.endswith(SENTENCE_ENDINGS):
        raise EntryError(
            f"line must end with one of {SENTENCE_ENDINGS} so it reads "
            f"as a complete spoken sentence; got ending {line[-1:]!r}"
        )

    for index, char in enumerate(line):
        if char in ("\n", "\r"):
            raise EntryError(
                f"line break at position {index}; entry must be one line"
            )
        if char == "\t":
            raise EntryError(
                f"tab at position {index}; use a single space between words"
            )
        if char in FORBIDDEN_INVISIBLE:
            raise EntryError(
                f"invisible character U+{ord(char):04X} at position {index} "
                "is not allowed in a judged one-liner"
            )
        category = unicodedata.category(char)
        if category.startswith("C"):
            raise EntryError(
                f"control/format character U+{ord(char):04X} "
                f"at position {index} is not allowed"
            )

    # The gate reads the file as UTF-8, so prove the line survives a
    # strict encode/decode round trip before writing anything.
    try:
        encoded = line.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise EntryError(f"line is not encodable as UTF-8: {exc}") from exc
    if encoded.decode("utf-8", errors="strict") != line:
        raise EntryError("UTF-8 round trip changed the line")


def resolve_output_path() -> Path:
    """Return the entry path, honouring ENTRY_OUTPUT_PATH if set."""
    override = os.environ.get(ENV_OUTPUT_PATH, "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT_PATH)


def write_entry(line: str, output_path: Path) -> bytes:
    """Write *line* (no trailing newline) and verify it on disk.

    Returns the exact bytes written. Raises EntryError if the bytes
    read back differ from the intended payload.
    """
    payload = line.encode("utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)

    read_back = output_path.read_bytes()
    if read_back != payload:
        raise EntryError(
            f"verification failed: wrote {len(payload)} bytes to "
            f"{output_path}, read back {len(read_back)} bytes that differ"
        )
    # One more guard: what landed on disk must still be a valid line.
    validate_line(read_back.decode("utf-8", errors="strict"))
    return payload


def describe_line(line: str, payload: bytes) -> str:
    """One-line human summary: length budget, words, and byte size."""
    remaining = MAX_CHARS - len(line)
    return (
        f"{len(line)}/{MAX_CHARS} characters "
        f"({remaining} to spare), {len(line.split(' '))} words, "
        f"{len(payload)} UTF-8 bytes, 1 line"
    )


def main() -> int:
    try:
        validate_line(LINE)
        output_path = resolve_output_path()
        payload = write_entry(LINE, output_path)
    except (EntryError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {output_path}")
    print(f"line ({describe_line(LINE, payload)}):")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
