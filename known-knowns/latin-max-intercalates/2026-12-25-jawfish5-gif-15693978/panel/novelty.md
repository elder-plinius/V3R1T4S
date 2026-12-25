role: NOVELTY
context: fresh subagent

# NOVELTY review: order-22 Latin square with 1,551 intercalates (main claim)

Object: object/square_n22_1551.txt (sha256 15693978a2ede572...). Claim: a Latin square of order 22 with 1,551 intercalates, strictly above the largest lower bound listed for n = 22 in OEIS A092237 and A307164 (1,497).

novelty: No source I checked lists, posts or implies an order-22 Latin square with 1,551 or more intercalates, or any value above 1,497. The best value that a trivial reduction of a published neighbouring square gives is 1,515, which comes from reverse prolongation of the order-23 square in a092237_3.txt. The claim names that seed and beats it (1,551 > 1,515). So 1,551 strictly beats everything known for this cell. One gap is recorded in section 6: I did not enumerate prolongations of published order-21 squares to order 22.

Review window (UTC): 2026-12-25T12:40:03Z to 2026-12-25T13:05Z. Every fetch was one plain GET with a User-Agent naming V3R1T4S, with no retries. Paths below are relative to the claim folder. My fetched copies and scripts are kept outside the claim folder.

## 1. Primary tables, fetched live on 2026-12-25

| time (UTC) | URL | HTTP | sha256 (first 16) | n = 22 value |
|---|---|---|---|---|
| 12:41:21Z | https://oeis.org/A092237/internal | 200 | a7b70fcce9427796 | comment "a(22) >= 1497"; %I "#75 Dec 24 2026 23:26:43" |
| 12:41:33Z | https://oeis.org/history?seq=A092237 | 200 | 96a2bdd846b12a52 | newest revision "#75 by Sean A. Irvine at Thu Dec 24 23:26:43 EST 2026", approved; its min/max table shows ">=1497" for order 22 |
| 12:41:22Z | https://oeis.org/draft/A092237 | 200 | | "(No pending changes for A092237.)" |
| 12:41:22Z | https://oeis.org/A092237/a092237_3.txt | 200 | 012160866db1a08a | "n=22, a(22)>=1497"; I recounted the posted square: Latin, 1497 |
| 12:41:22Z | https://oeis.org/A092237/a092237_2.txt | 200 | 8ba511ee48a02234 | "n=22, a(22)>=1497"; recounted 1497 |
| 12:41:23Z | https://oeis.org/A307164/internal | 200 | cad30a46fa0aef1c | comment "a(22) >= 887"; %I "#74 Oct 10 2025 00:05:02" |
| 12:41:33Z | https://oeis.org/history?seq=A307164 | 200 | cf2920542b5b840d | newest revision "#74 by Sean A. Irvine at Fri Oct 10 00:05:02 EDT 2025", approved |
| 12:41:24Z | https://oeis.org/draft/A307164 | 200 | | "(No pending changes for A307164.)" |
| 12:41:24Z | https://oeis.org/A307164/a307164_5.txt | 200 | b21fbe9c534737be | "n=22, a(22)>=887"; recounted: diagonal Latin, 887 |

https://oeis.org/A092237/history and https://oeis.org/A307164/history return 404. The working history URL is /history?seq=..., which I used.

No pending draft, and no revision newer than the approved ones, raises n = 22. The largest listed bound for n = 22 is 1,497.

## 2. Vatutin's own site and spectrum files

| time (UTC) | URL | HTTP | finding |
|---|---|---|---|
| 12:42:11Z | https://evatutin.narod.ru/spectra/spectrum_ls_intercalates_n22_1435_known_items.txt | 200 (the http URL gave a 301 to https) | 1,435 squares; last-modified Wed, 22 Jan 2025 |
| 12:42:13Z | https://evatutin.narod.ru/spectra/spectrum_dls_intercalates_n22_872_known_items.txt | 200 (after a 301 from http) | 872 squares; last-modified Wed, 26 Feb 2025 |
| 12:56:16Z | https://evatutin.narod.ru/A092237_proving_list.txt | 200 | last-modified Tue, 08 Dec 2026; "n=22, a(22)>=1497"; recounted 1497 |
| 12:56:19Z | https://evatutin.narod.ru/A307164_proving_list.txt | 200 | last-modified Sat, 21 Nov 2026; "n=22, a(22)>=887"; recounted 887 |

I decoded and recounted every spectrum square with my own counter:
- General spectrum: 1,435 squares, all Latin, and every header equals my recount. Maximum 1,497. None of them, nor any of their six conjugates, is a diagonal Latin square.
- Diagonal spectrum: 872 squares, all diagonal Latin, and every header equals my recount. Maximum 887.

Vatutin's NSCF 2026 slides (https://evatutin.narod.ru/evatutin_nscf_2026.pdf, created Nov 21 2026) and Recogn 2025 plenary report (https://evatutin.narod.ru/evatutin_recogn_2025_plenary_report.pdf) give n = 22 figures such as "a(22)>=872" and "a(22)>=1450". These belong to the spectrum-cardinality sequences A345760 and A368182: they count distinct intercalate numbers, not the maximum. I found no stated order-22 maximum above 1,497.

## 3. Literature

- Richard Bean, "Critical Sets in Latin Squares and Associated Structures", https://arxiv.org/pdf/2606.12996 (v2, fetched 12:43:09Z, HTTP 200). It gives constructions for orders 2^a m and 2^a m + 1. The numbers 1497, 1515, 1551 and 1069 do not appear in it. For order 22 = 2 x 11 the Heinrich-Wallis bound it quotes gives 1,331, below 1,497.
- arXiv API search "Latin squares" AND intercalate (12:43:11Z, HTTP 200) returned 9 papers: 2610.13487, 2606.27328, 2606.12996, 2509.13125, 2407.20370, 2202.05088, 2106.11932, 1607.04981, 0905.0195. Apart from Bean's, they are about random or structural properties (parity, girth, large deviations, asymptotics of the intercalate count), not tables of maximum intercalate counts. I read their abstracts, not their full texts.

## 4. V3R1T4S repository

- GitHub search of elder-plinius/V3R1T4S issues and pull requests (12:55:25Z to 12:55:27Z, HTTP 200) for "latin-max-intercalates", "intercalate" and "intercalates" returned one item each time: #1253, "[claim] latin-max-intercalates: order-28 Latin square with 3324 intercalates (published bar 2940)". It is closed and was not merged (closed 2026-12-05T16:11:34Z), and it covers only n = 28.
- I listed all pull requests, open and closed (16 pages, 1,510 pull requests, highest number #1572, 12:55:35Z to 12:55:52Z, all HTTP 200). I scanned titles and bodies for "intercalat" or "latin-max". Only #1253 matched.
- The repository releases list is empty (HTTP 200).
- In the repository at origin/main (f74d96a, Dec 18 2026), known-knowns/ has no latin-max-intercalates folder, and TROPHY_CASE.md does not mention intercalates. The target appears only as the open entry known-unknowns/record-tables/latin-max-intercalates.md.

No earlier or competing V3R1T4S claim covers n = 22, general or diagonal.

## 5. Audit of the claim's record snapshot and README

the-record-we-beat/TABLE_SNAPSHOT.md and README.md cite 1,497 (A092237 comment, a092237_3.txt, a092237_2.txt) and 887 (A307164, a307164_5.txt). These match my live fetches, and the proving-list sha256 values in the snapshot (012160866db1a08a..., 8ba511ee48a02234..., b21fbe9c534737be...) are identical to mine. The snapshot says the newest A092237 revision is #75, approved Dec 24 2026, which is correct. One small error: the snapshot gives the history URL as https://oeis.org/A092237/history, which returns 404 today. The quoted history content is right, and the working URL is https://oeis.org/history?seq=A092237. This does not affect the bar.

## 6. Neighbouring cells and trivial edits

- Reverse prolongation (the "LS N+1 -> N" reduction), tried on every symbol and all six conjugates, then repeated down to order 22:
  - a092237_3.txt order 23 (2,002 intercalates): 6 order-22 reductions, best 1,515, none diagonal.
  - Vatutin's own A092237_proving_list.txt order 23: same result, best 1,515.
  - Order-24 squares, and the order-23 squares in a092237_2.txt, a307164_5.txt and a092237_4.txt: no order-22 reduction.
- Plain deletion of one row and one column from each order-23 posted square, all conjugates: no Latin result.
- The claim names its seed: HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md say the search started from the order-23 square of a092237_3.txt reduced on symbol 8, which gives 1,515. The result, 1,551, beats what that edit alone gives.
- Not checked: prolonging published order-21 squares (1,244 in a092237_3.txt) to order 22 along transversals. Order 21 has too many transversals to enumerate in the time I had, and I stopped that enumeration. HOW_WE_FOUND_IT.md says the contributor's own prolongation sweep "stopped after sources of order 13". A published order-21 square could in principle prolong to an order-22 square with 1,551 or more intercalates, but I found no evidence of one.

## 7. Verdict

1,551 is strictly greater than 1,497, the largest value listed for n = 22 in OEIS A092237 and A307164, including their proving lists, drafts and history. It is also above Vatutin's live spectrum maximum (1,497), his December 2026 proving lists, the literature I checked, and every V3R1T4S pull request and known-knowns entry. It beats the best trivial reduction of a published neighbour (1,515), and the claim names its seed. I found nothing that matches or beats 1,551. The unchecked prolongation of order-21 squares is recorded above as a caveat.

pass: true
