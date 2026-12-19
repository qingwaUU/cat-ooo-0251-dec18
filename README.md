# The Plant Fell by Itself

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) [![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) [![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qingwaUU/cat-ooo-0251-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

> Auto-reply: my human is on vacation, so I am the sole witness to whatever happens to this apartment. Your email arrived at 2:14 p.m. I saw nothing. The plant fell by itself.

## Why this line

An out-of-office reply is normally the dullest genre in writing: someone is away, someone else will respond later, nothing is happening. This one starts in that register and then quietly turns into a statement to the police.

The first move is establishing the cat as the **sole witness**. The human is on vacation, so there is exactly one account of events in that apartment, and it belongs to the creature most likely to have caused them. The narrator is not just reporting on the scene; the narrator *is* the suspect, holding the only copy of the record.

Then comes the timestamp: "Your email arrived at 2:14 p.m." Nobody needed that precision. Quoting the minute turns the reply into an evidence log, as though the cat has been noting times all afternoon, building a timeline it might need later. Specificity that serves no innocent purpose reads as preparation.

"I saw nothing" lands before any accusation exists. Denials normally answer charges; this one arrives unprovoked, which tells the reader there is something specific being denied. The flatness is the joke — no elaboration, no alternative explanation, just a closed door.

Finally, the plant. Nobody asked about a plant. Nobody mentioned anything falling. The cat volunteers both the incident and its verdict — it fell *by itself* — and convicts itself completely. That last sentence reframes everything before it: witness claim, timestamp, and denial were all scaffolding for this one piece of property damage the cat needs on the record as an act of nature.

The line avoids the stock cat-comedy inventory — no treats, no tuna, no "management" jokes. The humour is structural: each sentence tries to reduce suspicion and instead raises it, until the final clause hands the reader the whole crime scene.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The script uses only the Python standard library (just `os`), is fully deterministic, and needs no network access or third-party packages.

Output goes to `entry.txt` in `MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`. The script probes that directory first (creating it and writing a temporary file); if it is not writable — say, a local run without permission for `/output` — it falls back to `./output/entry.txt` instead of crashing.

Before writing, it asserts the entry is 1–200 characters with no newline, so the file holds exactly one line plus a trailing newline, then prints the character count and path.

## License

MIT
