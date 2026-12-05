"""The excuse you blurt out after deleting the production database.

One line, at most 140 characters: the excuse a developer blurts out in
the first second after the production database is gone. The joke is
denial collapsing mid-sentence: the reassurance ("it's fine, the replica will...") dies mid-sentence the
instant the speaker remembers the replica lived on the same server
they just wiped - the speaker interrupts their own reassurance with a
"wait", which is what a real first-second blurt sounds like, not two
composed sentences. It uses the trade's own texture (replica, server)
instead of a generic gag, and the joke is complete inside the line.

Gate guard: the entry must be UTF-8 text of 1 to 140 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "It's fine, it's fine - the replica will... wait, "
    "the replica was on the same server, wasn't it?"
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Raise SystemExit unless the text passes the scorer's gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing white space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
