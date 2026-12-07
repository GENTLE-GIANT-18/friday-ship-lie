# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/GENTLE-GIANT-18/friday-ship-lie/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/GENTLE-GIANT-18/friday-ship-lie/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

An entry for make.fun's "The Friday Ship Lie-Off". The brief asks for one
line, the lie a team tells itself before shipping on a Friday, and a
comedy judge compares the lies two at a time, picking the funnier one —
the best ones are lies every engineer has heard, told with total
confidence.

This entry is that lie in its purest form: it is Friday, the tests pass,
and nothing bad has ever happened on a Friday deploy. Ship it. Every
clause is a reassurance, and every reassurance is false in exactly the
way Friday deploys are false — the tests passing is the whole argument,
and it is not an argument at all.

## The gate

The sealed scorer only accepts an entry of 1 to 140 characters. The line
in `entry.txt` is 91 characters, so it passes the gate with room to
spare, and it is a single line, as the brief requires.

## Running it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

That copies the lie from `entry.txt` to `/output/entry.txt`, which is
the path the scorer reads. The program never edits the lie itself, and
it refuses to deliver a blank or over-long line.
