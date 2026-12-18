"""Cat's Out-of-Office: an auto-reply written by the cat left in charge.

The human is on vacation, so the cat has promoted itself to
management. It is not filing anybody's email. It is conducting
performance reviews, and it judges every sender by the only metrics
that have ever mattered: treats provided, cans opened, and doors
left scandalously closed. Nobody is passing this review.

Running this program writes that one-line auto-reply to
/output/entry.txt as UTF-8 text.
"""

from pathlib import Path

# The auto-reply itself. One line, deadpan, no apologies offered.
# Human-resources language ("performance review", "final warning",
# "appeals") runs straight into feline priorities: the offences are
# no treats, no opened cans, and one closed door, and the appeals
# process accepts payment in tuna only.
ENTRY_LINE = (
    "The human is on vacation, so I am conducting your performance "
    "review: no treats, no opened cans, one closed door. "
    "Final warning. Appeals must be submitted in tuna."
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
    loudly here than to issue a warning the cat would not approve.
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
