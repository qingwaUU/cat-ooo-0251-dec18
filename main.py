#!/usr/bin/env python3
"""The Plant Fell by Itself -- a cat's out-of-office reply.

The mechanism is escalation by denial:

1. Sole witness. The human is on vacation, so the only account of
   anything in the apartment will come from the cat -- the narrator
   controls the record, and is also the obvious suspect.

2. Suspiciously precise timestamp. "Your email arrived at 2:14 p.m."
   is detail no innocent bystander needs to volunteer. It reads
   like an evidence log, as if the cat has been building an alibi.

3. Flat denial. "I saw nothing." arrives before any accusation.
   A denial with no charge attached tells you there is a thing
   to deny, and that the cat has already settled its position.

4. Unprompted plant confession. Nobody mentioned a plant, yet we
   learn one fell -- "by itself", per the cat's own verdict. The
   cat introduces the crime scene hoping to close the matter;
   instead the reader pictures the paw, mid-push.

Each sentence meant to clear the cat adds a layer of guilt.
"""

import os

# The entry text. One line, no internal newline, under the 200
# character cap for the field. Kept verbatim on a single line so
# the length check below is checking exactly what gets written.
TEXT = "Auto-reply: my human is on vacation, so I am the sole witness to whatever happens to this apartment. Your email arrived at 2:14 p.m. I saw nothing. The plant fell by itself."


def resolve_output_dir():
    """Prefer MAKEFUN_OUTPUT_DIR (default /output), probed first;
    fall back to ./output so a local run still produces the file."""
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return preferred
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    # Guard the field rules before writing anything: the entry
    # must be a single line of between 1 and 200 characters.
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} out of range"
    assert "\n" not in TEXT, "entry must be a single line"

    output_dir = resolve_output_dir()
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")

    print(f"Wrote {len(TEXT)} characters to {entry_path}")


if __name__ == "__main__":
    main()
