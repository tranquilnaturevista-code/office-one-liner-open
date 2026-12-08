# The Office One-Liner Open

[![The Office One-Liner Open](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/tranquilnaturevista-code/office-one-liner-open/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/tranquilnaturevista-code/office-one-liner-open/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for the [make.fun bounty "The Office One-Liner Open"](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f) ($2 pool, 3 paid places, free to enter). One short joke about office life, judged head to head by an AI judge on relevance to working life, an earned twist, freshness, tightness, and a real coworker's voice.

## The joke

`main.py` writes this line to `/output/entry.txt`, and nothing else:

> Our intern fixed the spreadsheet in ten minutes; finance calls it 'the new system' now, and me 'legacy staff.'

The angle is replacement by relabeling: one concrete office event (an intern fixes the spreadsheet in ten minutes) earns a double twist, as finance promotes the file to "the new system" and demotes the narrator to "legacy staff" in the same breath. The last two words reframe the speaker as the outdated thing being replaced. No stock meeting lines, no throat clearing, and the line is 110 characters of UTF-8 text, one line, no trailing newline, inside the 1–280 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Needs Python 3, nothing to install. Deterministic: the program checks the length, the single line, and the non-whitespace gate itself, writes the file, then reads it back to prove it holds exactly that line.
