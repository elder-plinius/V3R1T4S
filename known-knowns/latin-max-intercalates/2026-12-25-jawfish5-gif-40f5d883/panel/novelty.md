role: NOVELTY
context: fresh subagent

# NOVELTY review: order-22 diagonal Latin square with 1,069 intercalates (partial win p1)

Object: object/square_n22_diag_1069.txt (sha256 40f5d883243d27ec...). Claim: a diagonal Latin square of order 22 (both main diagonals are transversals) with 1,069 intercalates, strictly above the OEIS A307164 lower bound for n = 22 (887).

novelty: No source I checked lists or posts an order-22 diagonal Latin square with 1,069 or more intercalates, or any diagonal value above 887. No conjugate of a published order-22 square, and no reverse-prolongation reduction of a published order-23 or order-24 square, gives a diagonal Latin square of order 22 with more than 887 intercalates. The search was seeded from the posted 887 square, which the claim names. So 1,069 strictly beats everything known for the p1 cell at n = 22.

Review window (UTC): 2026-12-25T12:40:03Z to 2026-12-25T13:05Z. Every fetch was one plain GET with a User-Agent naming V3R1T4S, with no retries. Paths below are relative to the claim folder. My fetched copies and scripts are kept outside the claim folder.

## 1. Primary table, fetched live on 2026-12-25

| time (UTC) | URL | HTTP | sha256 (first 16) | n = 22 value |
|---|---|---|---|---|
| 12:41:23Z | https://oeis.org/A307164/internal | 200 | cad30a46fa0aef1c | comment "a(22) >= 887" (Vatutin, updated Oct 05 2025); %I "#74 Oct 10 2025 00:05:02" |
| 12:41:33Z | https://oeis.org/history?seq=A307164 | 200 | cf2920542b5b840d | newest revision "#74 by Sean A. Irvine at Fri Oct 10 00:05:02 EDT 2025", approved |
| 12:41:24Z | https://oeis.org/draft/A307164 | 200 | | "(No pending changes for A307164.)" |
| 12:41:24Z | https://oeis.org/A307164/a307164_5.txt | 200 | b21fbe9c534737be | "n=22, a(22)>=887"; recounted: diagonal Latin, 887 |
| 12:56:19Z | https://evatutin.narod.ru/A307164_proving_list.txt | 200 | e941384afa99f0ab | Vatutin's own copy, last-modified Sat, 21 Nov 2026; "n=22, a(22)>=887"; recounted 887 |

https://oeis.org/A307164/history returns 404. The working history URL is /history?seq=A307164.

No pending draft or newer revision changes n = 22. The live A307164 bound for n = 22 is 887.

## 2. Vatutin's spectrum files

| time (UTC) | URL | HTTP | finding |
|---|---|---|---|
| 12:42:13Z | https://evatutin.narod.ru/spectra/spectrum_dls_intercalates_n22_872_known_items.txt | 200 (the http URL gave a 301 to https) | 872 squares; last-modified Wed, 26 Feb 2025 |
| 12:42:11Z | https://evatutin.narod.ru/spectra/spectrum_ls_intercalates_n22_1435_known_items.txt | 200 (after a 301 from http) | 1,435 squares; last-modified Wed, 22 Jan 2025 |

I decoded and recounted every square with my own counter:
- Diagonal spectrum: 872 squares, all diagonal Latin, and every header equals my recount. Maximum 887. Across all six conjugates of each square, the best diagonal conjugate also has 887.
- General spectrum: 1,435 squares, all Latin, maximum 1,497. None of them, nor any of their six conjugates, is a diagonal Latin square. So no published general order-22 square gives a diagonal one by conjugacy.

Vatutin's NSCF 2026 slides (https://evatutin.narod.ru/evatutin_nscf_2026.pdf, created Nov 21 2026) list "a(22)>=872" for A345760. That sequence counts distinct intercalate numbers of diagonal Latin squares; it is not the maximum. The 872 matches the number of squares in the diagonal spectrum file. I found no stated order-22 diagonal maximum above 887.

## 3. Literature

- Richard Bean, https://arxiv.org/pdf/2606.12996 (fetched 12:43:09Z, HTTP 200): about critical sets and intercalate-rich general Latin squares. The numbers 887 and 1069 do not appear, and I found no diagonal-Latin-square intercalate bounds in it.
- arXiv API search "Latin squares" AND intercalate (12:43:11Z, HTTP 200) returned 9 papers: 2610.13487, 2606.27328, 2606.12996, 2509.13125, 2407.20370, 2202.05088, 2106.11932, 1607.04981, 0905.0195. Their abstracts show work on random or structural properties, not records for diagonal Latin squares. I read the abstracts, not the full texts.

## 4. V3R1T4S repository

- GitHub search of elder-plinius/V3R1T4S (12:55:25Z to 12:55:27Z, HTTP 200) for "latin-max-intercalates", "intercalate" and "intercalates" returned only #1253, the order-28 general Latin square claim. It is closed and was not merged.
- I listed all 1,510 pull requests, open and closed (highest number #1572, 12:55:35Z to 12:55:52Z, HTTP 200), and scanned titles and bodies for "intercalat" or "latin-max". Only #1253 matched, and it says it "says nothing about any other order or about diagonal Latin squares".
- The releases list is empty. In origin/main (f74d96a), known-knowns/ has no latin-max-intercalates folder, and TROPHY_CASE.md does not mention intercalates.

No earlier or competing claim covers p1 at n = 22.

## 5. Audit of the claim's record snapshot and README

the-record-we-beat/TABLE_SNAPSHOT.md and README.md cite 887 from the A307164 comment (revision #74) and from a307164_5.txt. This matches my live fetches, and the snapshot's sha256 for a307164_5.txt (b21fbe9c534737be...) is identical to mine. The snapshot gives the history URL as https://oeis.org/A307164/history, which returns 404 today. The quoted history content is right, and the working URL is https://oeis.org/history?seq=A307164. This does not affect the bar.

## 6. Neighbouring cells and trivial edits

- Reverse prolongation, tried on every symbol and all six conjugates, down to order 22: the order-23 square of a092237_3.txt gives 6 order-22 reductions, best 1,515, none of them diagonal. The order-23 and order-24 squares in a092237_2.txt, a307164_5.txt, a092237_4.txt and Vatutin's own proving lists give no order-22 reduction.
- Plain deletion of one row and one column from the order-23 posted squares: no Latin result.
- The claim says the diagonal-mode search started from the order-22 diagonal square with 887 intercalates posted in a307164_5.txt, so the seed is named, and 1,069 > 887.
- Not checked: prolongations of published order-21 diagonal squares to order 22. I did not enumerate them.

## 7. Verdict

1,069 is strictly greater than 887, the live A307164 bound for n = 22, including its proving list, draft and history. It is also above Vatutin's diagonal spectrum maximum (887), his November 2026 diagonal proving list, the literature I checked, and every V3R1T4S pull request and known-knowns entry. No conjugate or reverse-prolongation reduction of a published square gives a diagonal order-22 square above 887. I found nothing that matches or beats 1,069.

pass: true
