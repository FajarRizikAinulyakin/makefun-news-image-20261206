# Build report — Front Page: Sunday 6 December 2026

## Competition

- **Slug:** news-image-20261206 — "Sum up 6 December's world news in one image"
- **Page:** https://make.fun/bounty/news-image-20261206
- **Opened:** 2026-12-06T00:00:00Z (07:00 WIB, 6 Dec 2026)
- **Deadline:** 2026-12-08T00:00:00Z (07:00 WIB, 8 Dec 2026)
- **Results:** ~22 Dec 2026 15:00 WIB
- **Entry fee:** free. **Pot:** $100 (1st $20, 2nd $12, 3rd $6, 4th–10th $2,
  11th–50th $1.20). **Escrow:** open. **Harness:** program/v1.
- **Kit requirements followed:** PNG or JPEG, at most 1 MiB (1,048,576 bytes)
  and at most 1024×1024 pixels; program is Python 3.13, standard library
  only, no network, writes `/output/entry.png` (honours
  `$MAKEFUN_OUTPUT_DIR`); both runs must write the same bytes. This entry
  is a 1024×1024 PNG of 23,263 bytes.
- **Built from scratch in this session**, which started after the competition
  opened. No file was copied from any previous news-image edition.

## Stories chosen (all verified against real reporting)

The day's news as covered on the morning of Sunday 6 December 2026. The
lead and supporting stories are the items topping the BBC, Reuters and AP
front pages that morning; the two BBC items timestamped 6 December are the
day's own first reports.

1. **Lead — First firing-squad execution since 1961 (United States).**
   U.S. Army Maj. Nidal Hasan, who killed 13 people at Fort Hood in 2009,
   was executed by firing squad on Saturday at the Texas base — the first
   U.S. military execution since 1961.
   *Sources:* Reuters, "US military executes Fort Hood attacker by firing
   squad" (5 Dec 2026, 19:24 GMT); BBC, "US military executes Fort Hood
   attacker by firing squad" (6 Dec 2026, 03:42 GMT). Note: the execution
   itself took place on Saturday 5 Dec (U.S. time); it led Sunday's coverage
   and is presented on the page as Saturday's event.
2. **Riyadh under fire as coalition hits back (Middle East).** The
   Saudi-led coalition launched a "decisive military response" after Houthi
   missiles and drones hit Riyadh and a Red Sea port; the Houthis warned
   airlines Saudi airspace was unsafe and threatened Riyadh sites.
   *Source:* Reuters, "Saudi-led coalition launches response as Houthis
   threaten Riyadh sites" (CAIRO/DUBAI, Dec 5).
3. **Eight killed in Pakistan mine attack (Pakistan).** Militants attacked
   Barrick's Reko Diq copper-gold mine in Balochistan, killing three foreign
   workers — one Australian and two South Africans — and five Pakistanis.
   All seven gunmen were killed.
   *Sources:* Reuters (Dec 5); BBC, "Three foreigners among eight killed in
   militant attack on Pakistan mine" (6 Dec 2026, 01:18 GMT); SCMP.
4. **Tunnel fire kills 26 in eastern China (China).** A lorry caught fire
   inside the Jikeng tunnel on the Shenyang-Haikou expressway in Fujian
   province late on Friday; 26 people trapped inside were killed, state
   media reported. *Sources:* BBC, "Highway tunnel fire in China kills 26,
   state media reports" (5 Dec 2026, 06:05 GMT); Reuters via state media.
5. **UN chief offers Hormuz peace deal (The Gulf).** Outgoing UN
   Secretary-General Antonio Guterres said at the Doha Forum that the
   U.S.-Iran war could end if Iran reopens the Strait of Hormuz and the U.S.
   accepts its right to enrich uranium for civilian use under the NPT.
   *Source:* The Guardian, "UN chief says Iran could reopen Hormuz if US
   accepts limited uranium enrichment" (Doha Forum, 5 Dec 2026).
6. **In brief.**
   - Greece's tax website knocked offline in a cyber-attack; authorities
     investigating. *Source:* BBC (6 Dec 2026, 04:16 GMT).
   - Luigi Mangione's lawyers ask for a 25-year maximum sentence; he
     apologised to the victim's family. *Source:* BBC (6 Dec 2026, 04:46
     GMT); SCMP.
   - MI6 chief Blaise Metreweli says over 600,000 Russian troops have been
     killed in Ukraine since 2022, with more than 1.6 million casualties.
     *Source:* AP, speaking at the Doha Forum (5 Dec 2026).
   - Trump renames the San Bernardino National Forest after film star John
     Wayne. *Source:* BBC (6 Dec 2026, 00:59 GMT).

No story was invented. Where a figure was still developing (Houthi damage
claims, casualty counts), only the confirmed facts reported by the sources
above were used.

## Files

| File | Size (bytes) | SHA-256 |
| --- | --- | --- |
| main.py | 19,563 | e7bc80a68359871784a49ae110bfe9f9b8f1929b76c40934102ec4daec9dde0d |
| entry.png | 23,263 | ce15fea49c225a7149d7c2059fa81fbf17290b3d680343910f23e9c7d1e4b438 |
| README.md | 3,616 | a9eaea08d1eb43d65f2449b2a166947dfd4c72c9696bcdbdfb29edada1ec8b4a |
| LICENSE | 1,068 | 2deb7002a99b70f016f5d5ddbd50ce34a4b34daebb846102a747ddf947bca348 |
| .makefun/owner.json | 57 | 1ebdfceeec8ec28846bbfb04ccf14b2d3f02725c93fc3b29d28566f9d14c47e1 |

(BUILD-REPORT.md itself is not listed: a file cannot carry its own hash.)

`entry.png` is the exact output of `main.py` (same SHA-256 as both
verification runs below).

## Verification results

- **Double run, byte-identical:** `main.py` was run twice with
  `MAKEFUN_OUTPUT_DIR` set to two different directories. Both runs printed
  `OK entry.png matches EXPECTED_SHA256`, both files are 23,263 bytes, and
  `cmp` reported no difference. SHA-256 of both:
  `ce15fea49c225a7149d7c2059fa81fbf17290b3d680343910f23e9c7d1e4b438`.
- **Self-check:** the program's `EXPECTED_SHA256` constant equals the output
  hash; both runs printed the `OK` line.
- **PNG structure:** signature `89 50 4E 47 0D 0A 1A 0A` correct; IHDR
  1024×1024, bit depth 8, colour type 2 (truecolour RGB); IHDR, IDAT and
  IEND chunk CRCs all valid; no trailing bytes after IEND.
- **Size limit:** 23,263 bytes, well under the 1,048,576-byte limit; 1024×1024
  is within the 1024×1024 maximum.
- **Determinism:** stdlib only (`zlib`, `struct`, `hashlib`, `os`, `sys`,
  `binascii`); no network, no clock, no randomness, no arguments. The PNG
  carries no timestamps.
- **Visual check:** rendered an ASCII downsample of the full page and read
  zoomed crops of the masthead, lead panel, both story rows and the
  in-brief/footer strip. Findings: masthead "FRONT PAGE" and dateline
  "SUNDAY 6 DECEMBER 2026" legible and centred; lead headline "FIRST
  FIRING-SQUAD / EXECUTION SINCE 1961" fits with room to spare; all four
  story headlines, body text and caption strips are legible with nothing cut
  off at the edges and no overlapping text; the target, rocket, mine, flame
  and ship pictograms all render cleanly; the in-brief items all fit in two
  lines each; the sources footer is legible. No defects found.
- **Hygiene:** no `__pycache__`, no `*.pyc`, no stray files in the entry
  directory.

## Problems encountered

None. Every story was verified against a real source before being drawn,
and the first run already produced the final image; the only edit afterwards
was filling in the `EXPECTED_SHA256` constant from the first run's hash.
