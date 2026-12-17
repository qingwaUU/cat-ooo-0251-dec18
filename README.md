# Cat's Out-of-Office

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

## The entry

> Your email has been received, filed, and sat on. It will stay warm,
> unread, and legally mine until the human returns from vacation.

One short line: the automatic reply a cat sets up on its owner's inbox
while the owner is away on vacation.

## The idea

Every out-of-office reply promises the same polite fiction: your message
has been received, it has been filed, someone responsible will get to it.
A cat left in charge of the house would keep the first two promises and
then apply its own filing system to the third.

Cats file things by sitting on them. The newspaper you are reading, the
laptop you just opened, the one sheet of paper on an otherwise empty
desk — if it matters to a human, it becomes a seat. And in cat law,
sitting on something is not just occupying it; it is claiming it.

So the joke is built as a small collision:

- **Corporate triage language** opens the line: "received, filed" sounds
  like a competent office running exactly as it should.
- **The feline method** arrives as the third item in the list: "and sat
  on." The rhythm of a professional process carries the absurdity in
  without announcing it.
- **The consequences** are listed with the same deadpan confidence:
  the email will stay "warm" (a cat is on it), "unread" (nobody is
  checking anything), and "legally mine" (possession, as understood by
  the animal currently using your correspondence as furniture).
- **The deadline** is pure cat: normal service resumes not on a date,
  but "until the human returns from vacation" — the cat does not know
  or care about the calendar, only about the human's physical presence.

There is no apology, no "sorry for the inconvenience," no promise to
reply upon return. A cat would not include those. The reply simply
states the new legal reality of your email and ends.

## How to run

Requires Python 3. No third-party packages — standard library only.

```bash
python3 main.py
```

The program creates the output directory if needed and writes the entry
to `/output/entry.txt`, then prints a short confirmation with the
character count.

## Output specification

- **Path:** `/output/entry.txt`
- **Encoding:** UTF-8
- **Content:** a single line of text, followed by a trailing newline
- **Length:** 131 characters, within the required 1–200 (the program
  also checks this limit itself before writing, and refuses to file a
  reply that breaks it)

## Project layout

- `main.py` — the whole program: the reply text, a small write helper,
  and a `main()` entry point.
- `README.md` — this file.
- `LICENSE` — MIT license.

## Why this angle

The obvious cat-in-charge jokes — the cat as acting CEO, the cat
demanding tuna, the cat knocking things off the desk, the cat napping
through the workday — are well-trodden. This entry instead picks a
quieter, more specific piece of cat logic: the belief that sitting on
something transfers ownership. It is visual (you can see the cat,
settled, on top of your message), it is unmistakably feline rather than
generic office humor, and the punchline lands in the final three words
of the consequence list: "legally mine."

The cat is not being naughty. The cat is following procedure. That is
what makes it funny: as far as the new head of the inbox is concerned,
your email has been processed correctly.
