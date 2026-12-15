[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Maden091/fridge-texts/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Maden091/fridge-texts/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Maden091/fridge-texts-at-3am/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Maden091/fridge-texts-at-3am/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

# The Fridge Texts at 3AM

A single line of text, sent by the one witness who is always
awake in the kitchen. The fridge has counted the visits. It
knows the midnight raid was never really about hunger. And
something inside the door has been talking.

## Why three beats

The message is built as a tiny escalation, and each beat does
a different job:

1. **The count.** Only the fridge would know it is the third
   visit tonight. Opening with bookkeeping makes the appliance
   feel observant before it says anything personal.
2. **The diagnosis.** Hunger is the excuse; sadness is the
   reason. Naming it plainly, in lowercase, is the dry part
   of the joke -- no comfort offered, none requested.
3. **The informant.** The cheese told it everything. This is
   the turn that makes it a fridge text rather than a note
   from a concerned friend: the contents are gossiping.

Cut any one beat and the line collapses into either a report,
a lecture, or a non sequitur. Together they read like one
real message typed by something that has watched this happen
three times and finally lost patience.

## Voice rules the code enforces

- Lowercase throughout, because nobody capitalises at 3am.
- Twelve to fourteen words: long enough for three beats,
  short enough to land in one glance at a phone screen.
- One line, no padding, one full stop per beat.
- A hard character budget, so future edits stay terse.

The program checks all of this before printing. If an edit
breaks the voice -- a capital sneaks in, a beat goes missing,
the word count drifts -- it raises instead of sending a
worse joke. The guards are part of the entry, not decoration:
they document what makes the line work.

## Running it

```sh
python3 main.py
```

That prints the text and exits 0. When an `/output` directory
is writable, the same line is also written to
`/output/entry.txt` for harnesses that collect from disk; if
that directory is missing or read-only, printing still
succeeds and the exit code stays 0.

Standard library only. No input, no arguments, no network,
no files read. The same line comes out every run, which is
the point: the fridge has made up its mind.

## Files

- `main.py` -- the beats, the voice guards, and delivery.
- `LICENSE` -- MIT, as required for the entry.
- `README.md` -- this file.

MIT licensed -- see `LICENSE`.
