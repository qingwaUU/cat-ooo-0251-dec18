"""Cat's Out-of-Office: an auto-reply written by the cat left in charge.

While the human is away on vacation, the cat has taken over the inbox.
Its entire filing system consists of sitting on things. Anything sat on
becomes warm, unread, and — by the ancient law of cats — legally the
cat's property until further notice.

Running this program writes that one-line auto-reply to
/output/entry.txt as UTF-8 text.
"""

from pathlib import Path

# The auto-reply itself. One line, deadpan, no apologies offered.
# Corporate triage language ("received, filed") runs straight into the
# feline filing method ("sat on"), and the closing claim of legal
# ownership is exactly how a cat understands possession.
ENTRY_LINE = (
    "Your email has been received, filed, and sat on. "
    "It will stay warm, unread, and legally mine until the human "
    "returns from vacation."
)

# Where the finished entry belongs.
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the auto-reply line to ``path``, creating parent folders.

    The file contains exactly the one line, encoded as UTF-8, with a
    trailing newline so it behaves like a well-mannered text file.
    Returns the path that was written.

    Raises ValueError if the line ever drifts outside the 1-200
    character limit or picks up a stray newline — better to fail
    loudly here than to file a reply the cat would not approve of.
    """
    if not 1 <= len(ENTRY_LINE) <= 200 or "\n" in ENTRY_LINE:
        raise ValueError("ENTRY_LINE must be one line of 1-200 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return path


def main() -> None:
    """Entry point: produce the out-of-office reply on disk."""
    written = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} characters to {written}")


if __name__ == "__main__":
    main()
