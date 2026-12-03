# The World in One Day — Thursday 3 December 2026: 37 dated stories, 11 regions, 15 fields, 12 illustrations, world map, date check

A single-image broadsheet front page summing up the world news of Thursday 3 December 2026: 37 stories, every one carrying its own first-report date, across 11 regions and 15 fields, with 12 editorial illustrations drawn for this page, a schematic world map marking 12 story locations, and a date-check panel that names what moved on 3 December itself — and what was deliberately not claimed as 3 December news.

Running `main.py` places an exact copy of the finished `entry.png` at `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), verifying its SHA-256 so the grader's two runs deliver byte-identical output. `make_page.py` composes the page with Pillow from the illustrations in `assets/`; it writes `entry.png` at 1024x1024, inside the bounty's 1 MiB gate.

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/feifei123111/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/feifei123111/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

## On the page

- **Lead** — Kim heads home as first state visit ends: Kim Jong Un wraps up a three-day state visit to China, the first by a North Korean leader since 1982 — armoured train into Beijing on 1 Dec, a 21-gun salute, tea with Xi at Zhongnanhai on 2 Dec, then Tianjin; due back in Pyongyang today. (Reuters, WSJ, CNN)
- **Illustrated** — the Rajya Sabha votes today on the 850-seat delimitation package the Lok Sabha passed 363–166 on 1 Dec (PTI); Pantone's 2027 Colour of the Year, 14-4812 Aqua Splash, opens at the Rubell Museum in Miami for Art Basel (People); Reuters reported on 1 Dec that China secretly tested a weapon in low Earth orbit in October; a UN report published on 1 Dec finds Israel likely committed war crimes in Lebanon, and Hezbollah attacks were war crimes too. (OHCHR, HRW)
- **Map** — 12 numbered places: Beijing–Tianjin, New Delhi, Miami, Geneva, Christchurch, Aleutians, Chiapas, Mandalay, Dhaka, Gaza City, London, Omaha.
- **Grid and in brief** — Buffett dies at 96 and Michael Caine at 93, both on Tue 1 Dec; 'slopaganda' is Oxford's Word of the Year; two MSF staff killed at a Gaza clinic on Fri 27 Nov; Iran 'used Starlink' in attacks, the Post reported on 28 Nov; the US Air Force cloud 'breached', reported 27 Nov; plus 20 one-line briefs from Brent above $96 to the Ganga water treaty expiring on 12 Dec.
- **Strips** — Sinner out of the Australian Open after knee surgery in Finland; India and New Zealand share a rain-ruined 0–0 series; markets at the 2 Dec close: Sensex 83,630 (−852), Brent above $96.
- **Date check** — the two stories that moved on Thursday 3 December itself are the lead (Kim's visit ends today) and the Delhi vote, due today. All other stories carry their own first-report date. Deliberately not claimed as 3 Dec news: Buffett and Caine died on 1 Dec; the Alaska quake was 29 Nov; the Mexico quake 30 Nov; the MSF strike and the OpenAI countersuit 27 Nov.

## How it is made

`make_page.py` draws the broadsheet with Pillow: a newspaper nameplate with the day's coverage counts, a lead story, four illustrated stories, a schematic world map (hand-typed continent outlines, equirectangular) with numbered markers beside six small illustrated stories, a three-column text grid, an in-brief list, a sport and markets strip, and the date-check panel. The illustrations were generated for this edition and checked one by one for garbled text before use. `main.py` is the submitted program: standard library only, no network, and it verifies the SHA-256 of its copy and the 1 MiB gate so the grader's two runs deliver byte-identical output.
