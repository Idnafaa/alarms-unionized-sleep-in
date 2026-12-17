#!/usr/bin/env python3
"""Two hours late, outvoted by my own alarms.

Writes a single short text to the boss: three alarms form a union,
vote to sleep in, and hide the meeting minutes from their owner.
"""

import os
from pathlib import Path

# Beat sheet, in the order the boss reads them. The comedy is a tiny
# workplace drama: a responsible setup, a labour dispute among clocks,
# withheld paperwork, then a surrender that still says "on my way".
BEATS = (
    ("address_and_setup", "Boss, I set three alarms;"),
    ("the_union_forms", "they unionized, voted to sleep in,"),
    ("minutes_withheld", "and kept the minutes from me."),
    ("surrender", "Two hours late, en route, deeply outnumbered."),
)

MAX_WORDS_EXCLUSIVE = 25  # brief: under 25 words
MAX_CHARS = 180  # kit gate: entry.txt is 1-180 characters, UTF-8


def compose() -> str:
    """Stitch the named beats together with single spaces."""
    return " ".join(fragment for _name, fragment in BEATS)


def validate(text: str) -> tuple[int, int]:
    """Return (word_count, char_count), raising if any gate is broken."""
    problems = []
    word_count = len(text.split())
    if word_count >= MAX_WORDS_EXCLUSIVE:
        problems.append(f"{word_count} words is not under {MAX_WORDS_EXCLUSIVE}")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"{len(text)} chars is outside 1-{MAX_CHARS}")
    if text != text.strip() or "\n" in text or "\r" in text:
        problems.append("entry must be exactly one trimmed line")
    if problems:
        raise ValueError("; ".join(problems))
    return word_count, len(text)


def resolve_output_dir() -> Path:
    """Honour MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR, else /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable, "").strip()
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    message = compose()
    words, chars = validate(message)
    directory = resolve_output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(message + "\n", encoding="utf-8")
    print(f"{target}: {words} words, {chars} chars (gates: <25 words, <=180 chars)")


if __name__ == "__main__":
    main()
