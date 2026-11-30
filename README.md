# news-image-20261129-v1

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kavivenn-blip/news-image-20261129-v1/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kavivenn-blip/news-image-20261129-v1/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

SUNDAY SHIFTS RIGHT — one image summing up the world's news of Sunday 29 November 2026: Spain's right wins 187 combined seats on ~79.5% turnout, Zelensky offers a front-line ceasefire, and the IRGC claims two tankers hit mines in the Strait of Hormuz — plus 44 more stories from that single Sunday, pinned on a world map.

47 stories, 11 regions, 11 fields, 43 numbered pins in 12 dots, a UTC timeline of the day's turning points, and a DATE CHECK strip for the near-misses (the Nissan hybrid story first reported 26 November, Leeds 3–0 Coventry played Saturday 28 November, and Russia's 1,246-drone claim — Saturday's claim; Sunday's is 1,017). Every story was verified against a source dated 29 November 2026; the full source list is in RESEARCH.md. Press time 23:45 UTC.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). No network, no randomness: two runs write byte-identical files.

The image was rendered by a pure-Python + Pillow builder (1024×1024, RGB, deterministic — two builds produce the same SHA-256). The fonts it uses live in `fonts/` under the SIL Open Font License (Liberation Serif Bold and Liberation Sans).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
