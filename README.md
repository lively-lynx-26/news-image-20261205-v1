# News-image 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/lively-lynx-26/news-image-20261205-v1/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/lively-lynx-26/news-image-20261205-v1/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026, for
[make.fun — news-image-20261205](https://make.fun/bounty/news-image-20261205).

## The image

`entry.png` is a newspaper front page, "THE WORLD TODAY", 1024x1024, drawn
from scratch for this day's news: 42 dated stories across 8 regions, a
six-number day-in-numbers strip, a UTC timeline, three hero stories, a
ten-story mid-grid, a pinned world map, an "also on" list, and a date-check
footer naming the stale stories that were left out.

Hero stories: the Kyiv strikes and the Kaniv dam attack in Ukraine; the
first US military execution by firing squad since 1961 at Fort Hood; and
the MI6 assessment in Doha that more than 600,000 Russian soldiers have
been killed. Every hero was verified against two or more sources; items
that are reported or claimed rather than confirmed are tagged as such in
the image.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the
shipped `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png`, falling back to an
`output/` directory beside the program when that variable is unset or
unwritable. The copy is byte-for-byte, so repeated runs produce identical
output.

```
python3 main.py
```

## Verification

- Image: 1024x1024 PNG, 174,924 bytes
- SHA-256: `f75fa2399044efd06608d505f5297f6cb070fae4e7d5ccafdbbf28b74cc669cf`
- Two runs of `main.py` produce byte-identical output; the fallback and
  read-only-repo cases were checked as well.
- Fact audit and story sources are in the build notes kept with the entry.
