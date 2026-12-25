---
role: novelty
target: diagonal-latin-square-spectra-vatutin
package: 2026-12-25-jawfish5-gif-d57c747b
cell: "A307163(18)"
claimed_value: 3
best_known_live_value: 6
date: 2026-12-25
checked_utc: "2026-12-25T15:56:09Z to 2026-12-25T16:02:52Z"
verdict: NEW
pass: true
---

# Panel: NOVELTY, diagonal-latin-square-spectra-vatutin, A307163(18) <= 3

context: fresh, independent Grok Bot skeptic context (subagent), started only for the NOVELTY role; it did not build the package and did not read the other panel files.

Claim audited: object/A307163_n18.txt (sha256 d57c747b27ec8c20a1c1178a15cbb57ef032dd569e716bbb61e15460a4e72a79) is a diagonal Latin square of order 18 with 3 intercalates, so A307163(18) <= 3, against the best live posted bound A307163(18) <= 6.



## 1. Primary sources, fetched live on 2026-12-25 (one plain GET each, User-Agent naming V3R1T4S, no retries)

| fetched (UTC, Date header) | URL | HTTP | last-modified | sha256 |
|---|---|---|---|---|
| 2026-12-25T15:56:10Z | https://oeis.org/A307163 | 200 | Mon, 05 Jan 2026 18:34:42 GMT | ec3c9017606120d4d004b94c7f4f94a26949329fd1890256bff7501b191f2ec3 |
| 2026-12-25T15:56:10Z | https://oeis.org/search?q=id:A307163&fmt=text | 200 | %I A307163 #77 Jan 05 2026 13:34:42 | 2457ffb4bd83912ab90d9d5e0bad16745352b7faf87f8863d5be21c507a0b2ff |
| 2026-12-25T15:56:10Z | https://oeis.org/history?seq=A307163 | 200 | newest revision #77, Jan 05 2026 | c13dc7b7fb6b27d75561b4185afe9a77962c9d9a7bf3b754b06360f18c675069 |
| 2026-12-25T15:56:10Z | https://oeis.org/A307163/a307163_4.txt | 200 | Sun, 05 Oct 2025 07:01:19 GMT | db8760e09ef5e3901db73debf0f1fa859f963f40c5f402384856da68a8c4a9f8 |
| 2026-12-25T15:56:10Z | https://oeis.org/A307163/b307163.txt | 200 | lists n = 1..15 only | 911675c1eb08ea2630bd3ecf667352d3a10ff4289643370cfffa68d95326fa80 |
| 2026-12-25T15:56:12Z | https://evatutin.narod.ru/A307163_proving_list.txt | 200 | Sat, 14 Nov 2026 08:33:22 GMT | cf278765ce9954397c85ce36930196206b4e961bfe29a51f63a5d1354ee7eacf |
| 2026-12-25T15:56:26Z-15:56:54Z | https://boinc.ru/forum/topic/proekt-gerasimhome/?part=215 ... ?part=232 | 200 each | thread has 231 pages; page 232 has no posts | see section 3 |
| 2026-12-25T15:57:44Z | https://oeis.org/A307163/a307163_5.txt and a307163_7.txt | 404 | none | |
| 2026-12-25T15:57:44Z | https://evatutin.narod.ru/A307163_proving_list_2.txt | 404 | none | |

In Mountain Time (UTC-7) these fetches were at 2026-12-25 08:56 MST.

OEIS A307163 comment: "a(16) <= 2, a(17) = 0, a(18) <= 9, a(19) = 0, a(20) = 0, a(21) <= 11, a(22) <= 9, a(23) = 0, a(24) <= 2, a(25) = 0, a(26) <= 29, a(27) <= 35, a(28) <= 33. - Eduard I. Vatutin, added Sep 10 2023, updated Oct 05 2025". The OEIS entry links only a307163_4.txt as its proving list.

OEIS a307163_4.txt headers: "n=16, a(16)<=2" (line 176), "n=18, a(18)<=9" (line 217), "n=21, a(21)<=11" (line 286).

Eduard I. Vatutin's own proving list, linked from his page https://evatutin.narod.ru/oeis_dls.html (HTTP 200) and from forum post #2226 (04.09.2026), headers: "n=16, a(16)<=2" (line 176, announcement Jan 21 2025), "n=18, a(18)<=6" (line 217, announcement https://vk.ru/wall162891802_3436, Sep 03 2026), "n=21, a(21)<=11" (line 286, announcement Apr 13 2024). The same list shows later improvements for other orders (for example n = 24, 26, 27, 28), so it is maintained past the OEIS copy, and it still carries the values above for n = 16, 18 and 21. The squares posted under those three headers are identical to the packaged baseline controls, and my own two counters (row/column pairs, and symbol positions) confirm they are diagonal Latin squares with 2, 6 and 11 intercalates.

Vatutin's spectrum files on the same site (https://evatutin.narod.ru/spectra/): spectrum_dls_intercalates_n16_792_known_items.txt (last-modified 21 Jan 2025) has smallest value 2; spectrum_dls_intercalates_n18_535_known_items.txt (04 Feb 2025) has smallest value 9; spectrum_dls_intercalates_n21_772_known_items.txt (23 Jan 2025) has smallest value 11. Guessed newer n = 18 files (538 and 607 items) return 404.

## 2. BOINC.ru Gerasim@home forum

Thread "Исследование свойств диагональных латинских квадратов в проектах добровольных распределенных вычислений и не только...", https://boinc.ru/forum/topic/proekt-gerasimhome/. Pages 190-231 were fetched (HTTP 200 each; pages 190-214 as a further check), covering posts #1891 (13.03.2024) through #2301 (23.12.2026, 20:06 as displayed). Page 232 has no posts, so #2301 is the latest post as of 2026-12-25 15:56Z. Every post text was extracted and searched for the orders 16, 18 and 21 and for A307163 bounds.

- Order 16: post #1990 (21.01.2025, page 199) announces a DLS of order 16 with 2 intercalates, improving a(16) <= 5 to a(16) <= 2. No later post reports a DLS of order 16 with fewer than 2 intercalates. Post #2224 (03.09.2026) says zero intercalates are "отсутствуют в маленьких спектрах порядков 16 и 18" (absent from the small spectra of orders 16 and 18), i.e. no 0-intercalate DLS of order 16 was known then.
- Order 18: post #1987 (20.01.2025) gives a(18) <= 9. Post #2221 (03.09.2026, 15:44, page 223) announces a DLS of order 18 with 6 intercalates, "усилить установленное ранее верхнее ограничение с a(18)<=9 до a(18)<=6" (from a(18) <= 9 to a(18) <= 6). The same text and square are in the VK post https://vk.ru/wall162891802_3436 (HTTP 200, dated 2026-09-03 12:43 UTC). Later order-18 posts are about maxima: #2259 (03.10.2026, A092237, a(18) >= 765) and #2295 (15.12.2026, A307164, a(18) >= 612). No post reports a DLS of order 18 with fewer than 6 intercalates.
- Order 21: no post on pages 190-231 reports a minimum-intercalate improvement for DLS of order 21. Order-21 posts concern maxima (#1986 and #1991, Jan 2025, A307164; #2139, 09.04.2026, A092237) or computation logistics.
- Posts #2294 (11.12.2026), #2296 and #2297 (17-18.12.2026) describe new constructions of DLS of order N+2 from order N and of order 2k+1 from order 2k, without reporting new minimum values for orders 16, 18 or 21.

## 3. Literature, arXiv, GitHub and V3R1T4S

- arXiv API (HTTP 200): query "diagonal Latin squares" AND intercalates returned 0 entries; query intercalates AND "Latin square" returned 9 papers (latest 2026-10-09, on parities of random Latin squares). None gives minimum intercalate counts for diagonal Latin squares of order 16, 18 or 21.
- Web searches for A307163, diagonal Latin squares with minimum intercalates, and Vatutin/RakeSearch intercalate spectra returned OEIS, the OEIS proving list, and Vatutin's RuSCDays 2025 paper, none with values below those above.
- Vatutin, NSCF 2026 slides, https://rake.boincfast.ru/rakesearch/files/slides/slides_nscf-2026_evatutin.pdf (HTTP 200, November 2026): reports spectrum cardinalities (A345760, e.g. order 18 at least 538 values), not new minima.
- GitHub repository search (HTTP 200): "diagonal latin squares" found 5 repositories, all last pushed 2022 or earlier; "intercalate latin" and "A307163" found 0. olegzaikin/latinsquares (pushed 2026-08-22) concerns Brown diagonal Latin squares and MOLS. GitHub code search requires authentication (HTTP 401) and was not used.
- V3R1T4S, live GitHub API (HTTP 200, 2026-12-25T15:57:45Z-15:58:18Z): repository last push 2026-12-18T13:00:06Z. known-knowns/ has 98 folders, none for latin or diagonal targets. TROPHY_CASE.md has no mention of Latin squares, Vatutin or A307163. No releases. All 1,530 pull requests (open and closed) were listed; the newest was created 2026-12-25T15:37:30Z, and a newest-first listing at 15:58:16Z still began at #1592. Titles, bodies and branch names were searched for the target id, "vatutin", "A307163", "diagonal Latin" and "intercalat". The only intercalate claims are open PR #1573 and PR #1574 (latin-max-intercalates, order 22, maximum intercalates) and closed PR #1253 (latin-max-intercalates, order 28, maximum). No open or merged PR claims any cell of diagonal-latin-square-spectra-vatutin. Issue searches for the target id and for A307163 returned 0 hits. The live target page known-unknowns/record-tables/diagonal-latin-square-spectra-vatutin.md still lists the target as open.

## 4. Published objects, trivial edits and propagation

Intercalate counts are invariant under isotopy, paratopy and the diagonal-preserving symmetries, so relabelling or symmetry of a published square of the same order cannot lower its count. The claimed object agrees with the posted square of its order in only a small fraction of cells under any of the 8 square symmetries (details below), so it is not a symmetry copy.
For this cell: my two counters confirm object/A307163_n18.txt is a diagonal Latin square of order 18 with exactly 3 intercalates. Best agreement with the posted n = 18 square (6 intercalates) over the 8 symmetries is 27 of 324 cells. HOW_WE_FOUND_IT.md names the search chain and records a provenance gap for the seed-1809 start square; that gap does not affect novelty, because no published order-18 diagonal Latin square with 3 or fewer intercalates was found.
Neighbouring published squares: the posted squares of orders 17, 19 and 20 have 0 intercalates, and order 16 has 2. Reversing Vatutin's published DLS constructions (order N+2 from N, forum post #2294; order 2k+1 from 2k, post #2297) by deleting every pair of rows and every pair of columns, or any one row and one column, over all 8 symmetries, gave no order-18 diagonal Latin square from the posted order-20 square, and none from the posted order-19 square. No published neighbour therefore yields, by these restrictions, an order-18 diagonal Latin square with 3 or fewer intercalates. Caveat: only these two published constructions were reversed, and only on the single posted square of each neighbouring order.

## Verdict

The best live value for A307163(18) is <= 6, from Vatutin's proving list (last modified Nov 14 2026) and forum post #2221 (03.09.2026); OEIS and a307163_4.txt still show the older <= 9. No source checked gives 3 or fewer. 3 < 6, so the claim strictly beats everything known for this cell, and it is not a trivial edit of a published object. Novelty passes.

novelty: NEW (3 < 6, the best live bound for A307163(18))

pass: true
