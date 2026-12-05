# The World — 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jefriidan15/news-image-20261204-westi/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jefriidan15/news-image-20261204-westi/reward.svg)](https://make.fun/bounty/news-image-20261204)

make.fun `news-image-20261204` entry: a newspaper front page summing up
Friday, 4 December 2026.

## What the image sums up

- **Lead:** Russia strikes a shopping centre in Kyiv, four killed — the
  city's third straight day of deadly attacks; Germany to send more
  IRIS-T air-defence missiles after its Kyiv embassy was damaged.
- **Tiles:** Iran vows to break the US naval blockade on its oil (US to
  send 500 troops to Gaza); Kim Jong Un returns from a state visit to
  China; Nvidia chips smuggled into China, Huang tells the Senate;
  Italy hit by a general strike; Bitcoin tumbles ~14%; Estonia closes
  its border with Russia.
- **Also today:** US jobs report due; Rubio says Russia is "not serious"
  on Ukraine peace; Duterte trial at The Hague; Carney drops the 2030
  target; Norway ousts the Nobel Committee chair.

## How to run

```sh
python3 gen_image.py            # regenerate entry.png (1024x1024, PIL)
MAKEFUN_OUTPUT_DIR=/output python3 main.py   # copy entry.png to output
```

`main.py` is Python 3.13 stdlib only, no network, and deterministic:
running it twice writes byte-identical `entry.png`.
