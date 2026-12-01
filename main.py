"""Write the single pet complaint judged by this make.fun bounty."""

from pathlib import Path


ENTRY = (
    "You bought me a squeaky duck, then acted betrayed when I performed "
    "its entire personality at 3 a.m."
)
MAX_CHARACTERS = 140
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return a valid one-line entry or raise ValueError with the reason."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")

    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must fit on one line")
    if len(cleaned) > MAX_CHARACTERS:
        raise ValueError(
            f"entry has {len(cleaned)} characters; the limit is {MAX_CHARACTERS}"
        )

    # The line is deliberately plain ASCII so its byte and character counts
    # stay identical in every UTF-8 reader; enforce that instead of
    # assuming it, since encoding a str to UTF-8 never fails on its own.
    if not cleaned.isascii():
        raise ValueError("entry must be plain ASCII")
    return cleaned


def render_entry() -> str:
    """Return the exact text that will be judged."""
    return validate_entry(ENTRY)


def write_entry(destination: Path = DEFAULT_OUTPUT) -> Path:
    """Write the judged text, creating the output directory when needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_entry(), encoding="utf-8")
    return destination


def main() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
