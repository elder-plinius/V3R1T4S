# NOVELTY verdict, cell n = 11 (stable-marriage-max-stable-matchings)

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's NOVELTY instruction. It did not read how the claim was made beyond the files in claim/.

Object: claim/object.prefs, sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1, order 11, claimed 1883 stable matchings.

## Status page (one plain curl, default User-Agent, no retry)

- URL: https://oeis.org/A357271
- UTC: request issued 2026-12-14T22:52:29Z (finished 22:52:30Z); HTTP 200, 16967 bytes, sha256 of the body e213bb77fa4d08630f9b72d39dcf52b3fcc181844c753060241b84673174ce8d (differs from the claim's copy only as expected for a dynamic page; data line identical).
- Data line read: 1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, **1231**, 6472, ... : a(11) = 1231. The comments say improved lower bounds for n = 7, 9, 11, 13, 15 are in the linked Ong et al. (2025) file (order 11: 1690). No instruction addressed to agents on the page.

## THE BAR IS NOT 1790: a published order-11 instance with 1854 exists and the claim does not name it

- Zenodo record 24671970 (concept 24670370), T. Atashbar, "Instances of the stable marriage problem with 420 stable matchings at n = 9 and 1854 at n = 11", version v1.1, created 2026-11-30T05:28:59Z (API field `created`), DOI 10.5281/zenodo.24671970. Found with the Zenodo search API (query `"stable matchings"`, sorted newest, 2026-12-14T22:54:16Z, HTTP 200) and again by query `A357271` (22:56:41Z, HTTP 200, 1 hit: this record). Record fetched 22:54:30Z, HTTP 200; package `stable-marriage-many-stable-matchings-v1.1.zip` fetched 22:54:37Z, HTTP 200, 303347 bytes, md5 3803cf113f2b9d20635a293f38f4b077 (equals the md5 listed in the record), sha256 21754dbf0e949690ee4fbe0f3e1b2d6482e6b4d1af12e4d32782a451b8ad38ec.
- The same instance is on GitHub, tatashbar/stable-marriage-many-stable-matchings (releases v1.0 and v1.1 of 2026-11-30, assets only the PDF note; latest commit c593cad420 of 2026-12-13, "Paper: author's statement added"). instances/cert_n11_1854.txt on main (raw, 22:57:36Z, HTTP 200) has the same sha256 as the Zenodo copy: 71ed357d0159b496929332477a75be04616079b8670642c100b606a4db810807.
- My own counter (below) gives **1854** for that instance. It is a preprint-type publication with explicit lists, so under the bank's success criterion ("any paper or preprint") it is part of the bar. **The bar for n = 11 is 1854, not 1790.**
- claim/CLAIM.md and claim/TABLE_RECORD.md say 1790 is "the largest order-11 value in every table, poster and merged package that was read"; nowhere in claim/ is the Zenodo record named (grep for 1854, Atashbar, 24671970, 24670370 over claim/*.md, *.txt, *.py finds only the count 1854 of one restart of the claim's own search replay, in records/r11.txt, records/compare_words.txt and REPRODUCE.md section 9). That sentence is incomplete and must be corrected before anything is published: the comparison has to cite 1854 (Atashbar, Zenodo 2026-11-30) as the largest published order-11 value, and the margin is +29 (1883 vs 1854, +1.6 %), not +93.
- 1883 > 1854 strictly, so the gap is narrower but the object still beats it.

## What was searched and what it gave (order 11 and neighbours)

| source | request (UTC, HTTP) | order-11 value or relevant finding |
|---|---|---|
| OEIS A357271 (status page) | 22:52:29Z, 200 | a(11) = 1231; linked file 1690 |
| OEIS a357271_1.txt (claim's copy, sha256 95735e18...cd47, the same hash the claim records for 2026-12-14) | not refetched | order 11: 1690 (my own parse of the order-11 ranking table and my own count: 1690) |
| Poster of Haselman, Rockwell, Eilers, Marks (claim/sources/, read by a person) | not fetched (blocked source) | 1790; instance rebuilt with claim/thurber/poster_instances.py (reused, see below), my own counter: 1790 |
| V3R1T4S TROPHY_CASE.md (raw, main) | 22:52:38Z, 200 | no line about stable marriage |
| V3R1T4S record table known-unknowns/record-tables/stable-marriage-max-stable-matchings.md | 22:52:41Z, 200 | names 1690 for n = 11 (from the Ong et al. file); merged: n = 13 (7698, 9836), n = 15 (27510, 30362) |
| V3R1T4S known-knowns/stable-marriage-max-stable-matchings/ (contents API) | 22:52:42Z, 200 | four packages: 2026-10-14-r-nikhil-3a7359d3, -ec9b2daf, 2026-10-15-r-nikhil-30437fed, -ed514711; none of order 11. The live object.prefs of 30437fed (22:58:19Z, 200) has the same sha256 (30437fed...9c56) as the claim's calibration copy and as claim/thurber/parts/merged_n13_9836.prefs |
| V3R1T4S pull requests, list API state=all (100 newest) | 22:52:51Z, 200 | none on this target among the 100 newest |
| V3R1T4S search API `is:pr stable marriage` | 22:52:59Z, 200 | 17 hits: open 1288 (n = 10, 1008), 936 (n = 9, 412), 848 (17), 857 (19), 191 (19), 194 (21), 195 (23); closed 1256 (10), 190 and 150 (13, merged), 144 and 151 (15, merged), 156 (14), 174 (28), 157 (22), 147 (18), 153 (bank). **None for n = 11.** |
| V3R1T4S search API `A357271` | 22:53:05Z, 200 | the same 17 items; order 11 appears only as a part (1690) in the bodies of 848 and 157 |
| arXiv API, all:"stable matchings", newest 60 | 22:53:57Z, 200 (an http:// request at 22:53:51Z gave 301, then https) | newest relevant: 2611.06604 and 2611.06494 (upper bounds), 2610.05617 (prime factorisation), 2612.06382 (three-sided, size 7); no order-11 lower bound |
| arXiv API, abs:"number of stable matchings", newest 30 | 22:54:05Z, 200 | 2611.06604, 2611.06494, 2607.10306 and older; no order-11 instance |
| Zenodo API, "stable matchings" newest 25 | 22:54:16Z, 200 | **24671970: 1854 at n = 11** (above); also f(6) = 48, f(7) = 85 proofs, order-8 papers (24759637, 24672145: 268), 24801684 (Irving-Leather local maxima), 25091515 (random markets); none other with an order-11 value |
| Zenodo API, "stable marriage" newest 25 | 22:54:20Z, 200 | same records plus 23130297 / 23226065 (smprime); no other order-11 value |
| Zenodo API, `A357271`; `"maximum number of stable matchings"` | 22:56:41Z and 22:56:50Z, 200 | 1 hit (24671970); 4 hits (f(6), f(7), order-8 papers, 24801684) |
| Zenodo records 24759637, 25091515, 24801684, 24672145 (metadata) | 22:56:58Z to 22:57:03Z, 200 | orders 8 and random markets only; no 11, 1854, 1883, 1790 in their descriptions |
| GitHub repository search (pushed after 2024-12-01): "stable marriage stable matchings maximum"; "A357271"; "stable matchings lower bound instance"; user:tatashbar | 22:57:10Z to 22:57:14Z, 200 | only tatashbar/stable-marriage-many-stable-matchings (1854); 0; 0; nothing else on stable marriage among that user's repositories listed |
| edamame-labs/smp-max (repo, releases, tree, README, docs/results.md) | 22:53:31Z to 22:53:44Z, 200 | 0 releases; results for f(4) to f(7) only; nothing for n = 11 |
| Web search (3 queries: n = 11 lower bound; Haselman/Rockwell/Eilers/Marks; "1790" or "1883") | tool default | nothing beyond the above; no page with 1883 or more at n = 11 |

Nothing with 1883 or more at order 11 was found, and nothing between 1854 and 1883.

## Own computations (code in work/, written by this skeptic; standard library only)

My counter (work/nov.py, `count`): man-optimal and woman-optimal matchings by Gale-Shapley, each man's candidates restricted to his list between those two partners, backtracking with an incremental blocking-pair test. Every produced matching is re-tested against all 121 pairs.

1. Counts (work/run1.out): object 1883 (all 1883 distinct and stable; the set equals claim/matchings.txt line for line); Zenodo 1854 instance 1854; poster 1790; Ong et al. 1690. Invariants (number of stable pairs; per-man and per-woman number of stable partners): object 117 pairs, men [10,10,10,10,11*7], women [9,10,10,11*8]; 1854: 115 pairs; 1790: 111; 1690: 111.
2. Relabelling (exact test: fixing the image of man 0 fixes all labels; both sides and the men/women swap): the object is **not** a relabelling or side swap of the 1854, 1790 or 1690 instance (also implied by the different counts). Closest relabelling found by a heuristic (n^2 seeds, alternating optimal assignments), list entries agreeing out of 242: object vs 1854: 87 (84 swapped); vs 1790: 96 (83); vs 1690: 79 (102). For scale, two unrelated published instances: 1854 vs 1790: 75 (81), 1854 vs 1690: 77 (82). The object is not a near-copy of any of them (more than 140 entries differ under the best labelling found).
3. Single transpositions of the 1854 instance (work/run2.out): all 2 x 11 x 55 = 1210 swaps of two entries inside one list: maximum **1854** (14 swaps keep 1854, none exceeds it, none reaches 1883); a best-improvement climb by single transpositions stops at once ([1854]). The 1854 instance is a strict-or-flat local maximum under this move.
4. Two moves through the plateau (work/run4.out): every one of the 14 neutral single transpositions of the 1854 instance (count stays 1854), followed by all 1210 single transpositions of each: maximum **1854** (14 x 1210 = 16940 two-move edits; nothing above 1854).
5. Restriction (work/run3.out): all 6084 restrictions of the merged order-13 instance with 9836 (repository package 2026-10-15-r-nikhil-30437fed) to order 11 (delete two men and two women, keep induced orders): maximum **1232** (deleting men 10, 12 and women 0, 6, 0-based; 111 s), the same value the claim reports in claim/records/edits_restrict13.txt.
6. Construction check (work/run5.py, own builder of exchange words with the rule printed both in the Zenodo package and in claim/how-built/ops2inst.py): claim/how-built/word.txt (53 operations) rebuilds exactly object.prefs. The four restart words of the claim's replay (claim/records/r11.txt) rebuild to 1838, 1838, 1854, 1883 by my counter. The 1854 restart is not a list-for-list relabelling of the Zenodo 1854 instance, but has identical invariants (115 stable pairs, the same partner-count sequences), so the two are probably the same structure up to the order of non-stable tail entries.

Reused from the claim (said here as required): claim/thurber/poster_instances.py, run unchanged to rebuild the poster's order-11 instance (it printed "order 11: 1790 (formula 1790); enumeration recount 1790"). Everything else above is my own code.

## Points a reader should weigh

- Same method as the 1854 publication. The object comes from a word of exchanges (men take each other's women; men rank in holding order, women in reverse), which is exactly the construction of the Zenodo 1854 package (its tools/rebuild_from_word.py). The claim's own search, replayed, produces an 1854 restart with the same invariants as the published 1854 instance. The published package does not include its search programs. A search method published alongside a result is not an object, so this does not make 1883 a trivial edit of 1854, but the claim must name this prior instance and method as the closest prior work.
- The search source (claim/how-built/sa2.cpp) has an optional seed-file argument (argv[10]); the documented replay command (claim/REPRODUCE.md section 9) passes no seed file and reproduces the stored word from random starts. I did not rebuild or rerun the C++ search.
- Compositions with the new order-9 part (420, same Zenodo record): not computed exactly. The claim's records give X(9) x G(2) / Theorem 2 counts 746 for 365 and 814 for 388, near 2(f(9)+1); with 420 that pattern gives about 850 to 900, far below 1854.

## What I could not check

- When and from what the object was found (outside my room by instruction); in particular whether the earlier free-form search ever read the 1854 instance (published 2026-11-30). The documented replay shows it can be reached from random words without it.
- Restrictions of order-14 or larger published instances; edits of two or more moves beyond the plateau step above; propagation rules other than transpositions; Google Scholar, ResearchGate and conference proceedings beyond what the web search returned; GitHub code search (needs authentication); the full text of the Zenodo note PDF (README and record description read).
- JSTOR and ScienceDirect were not requested (known blocks).

## Verdict

The object (1883) strictly beats every order-11 value I could find, including the newly found published 1854 (Atashbar, Zenodo 10.5281/zenodo.24671970, 2026-11-30), which the claim misses. It is not a relabelling, side swap or single transposition of any published order-11 instance, and the restrictions and compositions checked stay far below. Condition attached to this pass: the claim text (CLAIM.md, TABLE_RECORD.md and any pull request body) must be corrected to give 1854 (Atashbar 2026) as the bar and +29 as the margin, and to name that instance and its exchange-word method as the closest prior work; the claim as currently worded misstates the bar.

pass: true
