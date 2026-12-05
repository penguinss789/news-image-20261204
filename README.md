# The World in One Day — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/penguinss789/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/penguinss789/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A program that writes one image summing up the world's news of
Friday 4 December 2026, for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204).

## What it is

`entry.png` (1024×1024, ~123 KB) is a front page: a masthead naming
the day, the six biggest stories of 4 December 2026 — Sarov, the Strait
of Hormuz, jobs and Nvidia in Washington, TSMC in Phoenix, Caracas —
each with a drawn pictogram, a headline and one line of fact, plus an
"Also today" strip (Paris, Papua, Trump pardons) and a sources footer.

`main.py` (Python 3.13, standard library only) is the entry program:
it copies `entry.png` to `/output/entry.png`, exactly as the kit's
starter does. Copying one file is deterministic, so both grader runs
write the same bytes.

`render.py` is the generator that drew `entry.png` (Pillow, build
machine only) from the stories in `stories.md`. It is kept in the
repository so the picture's making is transparent; it is not run by
the grader.

## The stories

See `stories.md` — every story is dated 4 December 2026 and verified
against Reuters, AP, The Wall Street Journal and USA Today. Claims are
attributed, not stated as confirmed fact where they were not confirmed
(the three tankers are reported as what Iran's Revolutionary Guard Navy
said, and the cause of the F-16 going down is under investigation).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png, byte-identical to entry.png
```

To re-draw the picture from scratch (needs Pillow + DejaVu fonts):

```sh
python3 render.py --out entry.png
```

## Licence

MIT — see `LICENSE`.
