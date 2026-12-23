"""Write the washing machine's one-line excuse for the missing sock."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I kept your grey left sock as rent: after three spin cycles of wet jeans "
    "crammed past my fill line, I finally collected something soft."
)


def encode_entry(text: str) -> bytes:
    """Require one nonblank line with no line terminator."""
    if not text.strip() or text.splitlines() != [text]:
        raise ValueError("The excuse must be a single nonblank line.")
    return text.encode("utf-8")


def write_entry(destination: Path, text: str) -> None:
    """Validate the excuse before replacing any existing entry."""
    payload = encode_entry(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


def main() -> None:
    """Write the sock excuse to the competition's entry file."""
    write_entry(ENTRY_PATH, EXCUSE)


if __name__ == "__main__":
    main()
