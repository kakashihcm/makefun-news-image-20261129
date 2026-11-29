# World news of 29 November 2026, in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kakashihcm/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kakashihcm/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

My entry for the make.fun bounty "Sum up 29 November's world news in one image": https://make.fun/bounty/news-image-20261129

It is a single 1024×1024 front page, drawn with Pillow and DejaVu fonts. The page carries its day — Sunday, 29 November 2026 — and sums up six of the day's biggest stories from around the world.

## What happened that day

1. **Spain** — voters go to the polls in a snap general election; polls point to a right-wing coalition, likely needing support from Vox.
2. **Ukraine** — Ukrainian naval drones strike the port of Benghazi in Libya, sinking the Russian warship Merkury and a combat helicopter aboard, and hitting a Russian cargo ship said to carry weapons.
3. **Philippines** — the coast guard challenges the Chinese research vessel Tan Suo Er Hao over an "illegal" survey in the country's exclusive economic zone off Ilocos Norte.
4. **New Zealand** — Prime Minister Christopher Luxon holds coalition talks with the Opportunity Party's Qiulae Wong after the 7 November election fell just short of a majority.
5. **United Kingdom** — the Department for Work and Pensions confirms its £340 billion benefits system was targeted in a cyber attack, first detected on Thursday.
6. **Israel** — prime minister-designate Gadi Eisenkot sets a 24-hour deadline for Likud to show commitment to a unity government, ahead of coalition talks with Netanyahu on Sunday.

## How the entry works

`tools/make_image.py` draws `entry.png` (1024×1024, well under the 1 MiB limit). `main.ts` is the entrypoint: it reads `entry.png` and writes the same bytes to the output folder, so two runs always produce identical output.

## Running it

Draw the image again (only needed when rebuilding it):

```sh
python3 tools/make_image.py
```

Run the entrypoint (the grader runs it with `/output` as the output folder):

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What's in here

- `entry.png` — the finished front page (1024×1024 PNG).
- `main.ts` — entrypoint: writes `entry.png` to the output folder.
- `tools/make_image.py` — the script that draws the front page.
- `LICENSE` — MIT license.
