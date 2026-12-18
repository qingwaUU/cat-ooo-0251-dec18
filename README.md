# Final Warning: No Treats

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

## The entry

> The human is on vacation, so I am conducting your performance
> review: no treats, no opened cans, one closed door. Final warning.
> Appeals must be submitted in tuna.

One short line: the automatic reply a cat sets up on its owner's inbox
while the owner is away on vacation.

## The idea

Every out-of-office reply promises the same polite fiction: your message
has been received, someone responsible will get to it, normal service
resumes on a date. A cat left in charge keeps none of those promises.
It does not file your email, forward it, or even read it. It promotes
itself to management and starts evaluating *you*.

The joke is built as a small collision:

- **Human-resources language** frames the line: "performance review,"
  "final warning," "appeals" — the full machinery of office discipline,
  delivered with total deadpan confidence.
- **The metrics are purely feline.** The offences on record are no
  treats, no opened cans, and — the serious one — one closed door.
  Every cat owner knows a closed door is an outrage; here it is a
  disciplinary matter.
- **The sender is the victim.** Most cat-in-charge jokes happen to the
  email (sat on, knocked off, ignored). This one happens to the person
  who sent it, which is exactly how a cat would run an office.
- **The appeals process** is the final beat: there is a procedure, it
  is rigorous, and it accepts payment in tuna only.

There is no apology, no "sorry for the inconvenience," no promise to
reply upon return. A cat would not include those. The reply simply
places you on a final warning and ends.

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
- **Length:** 163 characters, within the required 1–200 (the program
  also checks this limit itself before writing, and refuses to issue a
  warning that breaks it)

## Project layout

- `main.py` — the whole program: the reply text, a small write helper,
  and a `main()` entry point.
- `README.md` — this file.
- `LICENSE` — MIT license.

## Why this angle

The obvious cat-in-charge jokes — the cat as acting CEO, the email sat
on or knocked off the desk, the cat napping through the workday, the
3 a.m. hallway sprint — are well-trodden. This entry instead gives the
cat a specific, self-important job with its own logic: performance
management, judged by cat metrics. It is unmistakably feline rather
than generic office humor, because no human manager would list a
closed door between the missing treats and the final warning — and no
human appeals process has ever been payable in tuna.

The cat is not being naughty. The cat is following procedure. That is
what makes it funny: as far as the new head of the inbox is concerned,
your performance has been reviewed, and it was found wanting.
Nobody is passing this review.
