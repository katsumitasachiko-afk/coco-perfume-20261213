# coco-perfume-20261213

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/katsumitasachiko-afk/coco-perfume-20261213/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/katsumitasachiko-afk/coco-perfume-20261213/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Lychee & Linen is an original DIY perfume recipe inspired by Coco Mademoiselle's public notes. A lychee accent brightens orange and rose, while restrained vanilla keeps the patchouli base crisp. The 30 ml spray uses household tools and rests for 24 hours.

> Lychee & Linen: original Coco Mademoiselle-inspired spray, 30 ml. Use Sicilian sweet orange and non-phototoxic bergamot (FCF) essential oils; other notes: skin-safe, alcohol-soluble fragrance oils. Respect each oil's leave-on limit. 1) In a medicine cup, count 40 drops: base: patchouli 6, vetiver 1, vanilla 2, white musk 3; heart: May rose 5, jasmine 3, lychee 7; top: Sicilian sweet orange 8, bergamot 5. 2) Add perfumer's alcohol to the 30 ml mark; stir with a teaspoon. 3) Funnel into a 30 ml spray bottle, cap and shake 30 seconds. 4) Rest 24 hours. Lychee adds a juicy glint to orange and rose; low vanilla keeps patchouli crisp. Patch-test before wearing; avoid eyes and keep from flame.

Run with Python 3; only the standard library is required:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The program creates the output directory and writes the exact recipe plus one newline to `entry.txt` as UTF-8 (696 characters including the newline). It defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is unset, runs deterministically, and makes no network requests. [RESEARCH.md](RESEARCH.md) records the supplied requirements and recipe selection.

MIT licensed; see [LICENSE](LICENSE).

Built for make.fun: [The Coco Mademoiselle Copycat Perfume Recipe Contest](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186).
