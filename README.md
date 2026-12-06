# Front Page: Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/FajarRizikAinulyakin/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/FajarRizikAinulyakin/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page that sums up the world news of Sunday 6 December 2026
in one image. The program draws the whole page itself — masthead, headlines,
story panels, pictograms and footer — with a hand-rolled bitmap font and a
hand-rolled PNG encoder. No photographs, no network, no libraries beyond the
Python standard library.

## The day's news

- **Lead — First firing-squad execution since 1961.** U.S. Army Maj. Nidal
  Hasan, who killed 13 people at Fort Hood in 2009, was executed by firing
  squad on Saturday at the Texas base — the first U.S. military execution
  since 1961. (Reuters; BBC)
- **Riyadh under fire as coalition hits back.** The Saudi-led coalition
  launched a "decisive military response" after Houthi missiles and drones
  hit Riyadh and a Red Sea port; the Houthis warned airlines that Saudi
  airspace was unsafe. (Reuters)
- **Eight killed in Pakistan mine attack.** Militants attacked Barrick's
  Reko Diq copper-gold mine in Balochistan, killing three foreign workers —
  one Australian and two South Africans — and five Pakistanis. All seven
  gunmen were killed. (Reuters; BBC; SCMP)
- **Tunnel fire kills 26 in eastern China.** A lorry caught fire inside a
  highway tunnel in Fujian province late on Friday, state media said.
  Twenty-six people trapped inside were killed. (BBC; state media via
  Reuters)
- **UN chief offers Hormuz peace deal.** Antonio Guterres said the U.S.-Iran
  war could end if Iran reopens the Strait of Hormuz and the U.S. accepts
  its right to enrich uranium for civilian use. (The Guardian, reporting
  from the Doha Forum)
- **In brief.** Greece's tax website knocked offline in a cyber-attack (BBC);
  Luigi Mangione's lawyers ask for a 25-year maximum sentence (BBC); MI6
  chief says over 600,000 Russian troops have been killed in Ukraine (AP);
  Trump renames a California national forest after John Wayne (BBC).

## The program

`main.py` is a single Python 3.13 program using only the standard library
(`zlib`, `struct`, `hashlib`, `os`, `sys`, `binascii`). It builds a
1024×1024 RGB canvas, draws the front page with a hand-rolled 5×7 bitmap
font and small geometric pictograms (a target, a rocket, a mine, a flame, a
ship), encodes the PNG by hand, and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). It is fully
deterministic: two runs write byte-identical files, and the program
self-checks its output against the `EXPECTED_SHA256` constant and prints an
`OK` line.

## How to run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (23,263 bytes, 1024x1024 PNG)
```

## Files

- `main.py` — the program (stdlib only, deterministic)
- `entry.png` — the exact output of `main.py`
- `README.md` — this file
- `BUILD-REPORT.md` — stories, sources and verification results
- `LICENSE` — MIT license
- `.makefun/owner.json` — wallet claim file
