"""Mom just learned to text: the one-liner.

The joke: forty-seven thumb photos land in the family chat
before Mom discovers the unsend button does not exist.
"""

from pathlib import Path

ENTRY = (
    "Hi honey, this is Mom. I can text now. Ignore the 47 thumb photos "
    "in the family chat. HOW DO I UNSEND. Love, Mom."
)
MAX_CHARS = 120


def validate(text: str) -> str:
    """Check the entry obeys the one-line contract."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def emit(text: str) -> None:
    """Write the entry to the output file and stdout."""
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> None:
    emit(validate(ENTRY))


if __name__ == "__main__":
    main()
