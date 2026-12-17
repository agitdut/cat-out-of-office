# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/agitdut/cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/agitdut/cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entered in [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) on make.fun.

A tiny deterministic Python program that writes one line: the
out-of-office auto-reply a cat sets up while its human is on vacation.
The cat has promoted itself to acting manager, and its review process
for incoming email is pure cat — sat on for warmth, stared at for
authority, knocked off the counter — with replies resuming after its
nap. The program validates the single-line shape and the
200-character cap before writing, failing hard if anything is off.

Run it with:

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Standard library
only; two runs produce byte-identical output.
