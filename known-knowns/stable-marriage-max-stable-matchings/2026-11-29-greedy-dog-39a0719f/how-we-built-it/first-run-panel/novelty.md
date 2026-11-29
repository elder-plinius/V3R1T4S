# Panel: NOVELTY skeptic, stable-marriage-max-stable-matchings, cell n = 10

context: I am a subagent started through the Claude Code Agent tool with a fresh context. I was given only a copy of claim/ and the NOVELTY instruction of the kit; I saw nothing of how the claim was produced and did not assume it is right. Everything below comes from commands and tools I ran myself inside my room on 2026-11-28 (UTC).

## Claim under test

object.prefs (sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79, re-hashed by me) is said to be an order-10 instance with 1008 stable matchings, above the best known value 1000 for n = 10, and not a composition.

My own recount, with two programs I wrote from the definition (one in Python, one in JavaScript; no code taken from checkers/): both give 1008 for object.prefs. The JavaScript counter also reproduced, on files I downloaded myself, 81, 365, 1690, 7123 and 27059 for the five instances of the file linked from A357271, and 7698, 9836, 27510 and 30362 for the four merged instances of the record repository.

## Status source (one plain curl request, default User-Agent, no cookies, no retry)

| URL | time (UTC, from date -u just before the request) | HTTP | what I read |
|---|---|---|---|
| https://oeis.org/A357271 | 2026-11-28 05:30:09 | 200 | 16933 bytes, sha256 62776f07b2c52459461f1ac7b37824e0b91199c62315fb8b602322c7e55cb3b2 (the page differs from tables/oeis_A357271.html only in two lines of per-request script tokens). Data line: 1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, 1231, 6472, ... so the value for n = 10 is **1000**. Comment: "a(6), a(8), a(10), a(12), and a(16) are also conjectured to be exact." Response header last-modified: Mon, 26 May 2025 19:56:20 GMT. Status: approved. |

The status source was readable, so this is not a PENDING STATUS CHECK case.

## Other sources I opened

All with one plain curl request each unless marked as a search tool. Times are the output of date -u printed just before the request.

| URL | time (UTC) | HTTP | what I read |
|---|---|---|---|
| https://oeis.org/history?seq=A357271 | 06:07:04 | 200 | newest revision is number 23, Mon May 26 15:56:20 EDT 2025; the string 1008 does not occur on the page |
| https://oeis.org/A357271/a357271_1.txt | 05:39:14 | 200 | sha256 95735e185c5435e7cbe4c6753fe4e4ee120321457279f1f3283523654db5cd47, identical to tables/oeis_a357271_1.txt; instances of order 7, 9, 11, 13, 15 only, none of order 10 |
| https://oeis.org/search?q=%22stable+matchings%22&fmt=text with start=0, 10, 20, 30, 40 | 05:33:50, 05:33:55, 05:33:59, 05:34:12, 05:34:17 | 200 each | 49 entries. Those with an order-10 term about counts of stable matchings: A357271 (1000), A069156 (1000), A069124 (656), A371810 (656). A357269 (exact maxima) stops at n = 5 and A351413 (Latin maxima) at n = 7. No entry gives an order-10 value above 1000 |
| https://oeis.org/search?q=id:A398266&fmt=text | 05:34:21 | 200 | a neighbour in the "sequence in context" line; it counts planar doodle diagrams, unrelated |
| https://oeis.org/search?q=stable+marriage+1008&fmt=text | 05:34:30 | 200 | "No results." |
| https://arxiv.org/abs/2610.05617 and https://arxiv.org/html/2610.05617v1 | 05:32:47, 05:33:17 | 200, 200 | Ishida, prime factorisation of instances and an exact census (4 Oct 2026). Full text searched for 1000 to 1009, "n = 10", "order 10", A357271: no order-10 count; Thurber appears only as a citation |
| https://arxiv.org/abs/2607.10306 and https://arxiv.org/html/2607.10306v1 | 05:32:54, 05:33:20 | 200, 200 | Ishida, regular anti-phase templates (11 Jul 2026). Counting bound stated sharp for groups of order at most 5; no order-10 value in the text |
| https://arxiv.org/abs/2611.06604 and https://arxiv.org/html/2611.06604v1 | 05:32:57, 05:33:24 | 200, 200 | Kawarabayashi, Wada, Yoneda (4 Nov 2026): upper bound 2.999^n; lower bounds are credited to Irving and Leather and to Thurber (2002) only |
| https://arxiv.org/abs/2611.06494 and https://arxiv.org/html/2611.06494v1 | 05:32:59, 05:33:33 | 200, 200 | Ghorbani, Mnich (4 Nov 2026): upper bound 2.81^n; best known lower bound base still given as 2.28 |
| https://export.arxiv.org/api/query?search_query=abs:%22number+of+stable+matchings%22&sortBy=submittedDate&sortOrder=descending&max_results=40 | 05:49:05 | 200 | 14 results. Those from the last 24 months: 2611.06604, 2611.06494, 2607.10306 (above) and 2507.20013, 2507.14362, 2505.06717 (roommates benchmarks, switching costs, unsolvable roommates: by their titles not about this record) |
| https://github.com/edamame-labs/smp-max, its /releases and /tags pages, and raw README.md (main and master), docs/roadmap.md, experiments/README.md, results/README.md, docs/results.md | 05:34:40 to 05:35:17 | 200 each | results for orders 5, 6, 7 only (16, 48, at least 85); "There aren't any releases here" on both the releases and the tags page; no mention of orders 8 to 12 and none of 268, 330, 365, 1000 or 1008 in the fetched documents |
| https://raw.githubusercontent.com/insammael/stable-marriage-f7/main/README.md and https://github.com/insammael/stable-marriage-f7/releases | 05:36:10, 05:36:14 | 200, 200 | Lean companion to the order-7 preprint; no releases; order 7 only |
| https://zenodo.org/records/23329599 | 05:36:18 | 200 | title "A computer-assisted proof that the maximum number of stable matchings of order seven is 85"; order 7 only (I read the landing page, not the PDF) |
| https://doi.org/10.1016/S0012-365X(01)00194-7 | 05:43:01 | 200 | answered by a 2696-byte forwarding page at linkinghub.elsevier.com, not the paper |
| https://www.sciencedirect.com/science/article/pii/S0012365X01001947 | 05:43:19 | 403 | blocked; not retried. **Thurber's paper itself was not read**; its values reach me only through OEIS |

Web search tool (no HTTP status is exposed; run between the timed requests above, from 05:30 to 05:48). Queries: (1) stable marriage instance order 10 more than 1000 stable matchings lower bound A357271 2026; (2) "stable matchings" maximum number n=10 "1000" Thurber improved lower bound new instance 2025 2026; (3) "stable matchings" "1008" order 10 instance stable marriage; (4) github stable marriage maximum number of stable matchings lower bounds n=8 n=10 n=12 hill climbing simulated annealing instances 2026; (5) Eilers "stable matchings" a(10) 1000 conjectured exact OR improved OR "f(10)" stable marriage maximum; (6) Ong Eilers "Improved Hill Climbing for the Stable Marriage Problem" stable matchings lower bounds even orders n=8 n=10 n=12; (7) new lower bound number of stable matchings construction beats Irving Leather 2.28^n 2026 arXiv instance many stable matchings; (8) "stable marriage" "stable matchings" record instance order 10 OR "n = 10" "1000" dihedral Latin Thurber "pseudo-Latin"; (9) the record repository's name and owner, then: stable-marriage-max-stable-matchings order-10 1008 stable matchings, followed by the contributor name that appears in the head-branch name quoted in CLAIM.md. No result reported an order-10 instance with more than 1000 stable matchings; the hits were the sources in the table, the record repository's pull requests, and older papers.

## The record repository (https://github.com/elder-plinius/V3R1T4S)

| URL | time (UTC) | HTTP | what I read |
|---|---|---|---|
| raw TROPHY_CASE.md (main) | 05:31:41 | 200 | 100 lines; the only line containing "stable" is a RobustBench line; no entry for this target |
| raw known-unknowns/record-tables/stable-marriage-max-stable-matchings.md (main) | 05:31:46 | 200 | the criterion quoted in CLAIM.md is verbatim there; merged values named: n = 13 with 7,698 and n = 15 with 30,362 (and 27,510) |
| tree page of known-knowns/stable-marriage-max-stable-matchings (main) | 05:36:25 | 200 | four package folders (two dated 2026-10-14, two dated 2026-10-15), at commit 0275a5cad67695986f880918b9dd80022d4402c2, the commit TABLE_RECORD.md names. I downloaded their four object files (05:39:18 to 05:39:29, 200 each): hashes equal to the copies in calibration/merged/, orders 13, 13, 15, 15. No merged package for n = 10 |
| /releases page | 05:37:55 | 200 | "There aren't any releases here" |
| https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+stable-marriage&per_page=100 (one API call) | 05:31:56 | 200 | 17 hits, not truncated: pull requests 144, 150, 151, 190 (merged; n = 15, 13, 15, 13), 147, 153, 156, 157, 174 (closed, not merged; n = 18, a bank entry, 14, 22, 28), 191, 194, 195, 848, 857, 936, 1256 (open; n = 19, 21, 23, 17, 19 with composites 14, 18, 22, n = 9 with 412, n = 10 with 1,008), and issue 606 (an audit). The same list as in TABLE_RECORD.md |
| /pulls?q=is%3Apr+sort%3Acreated-desc (newest pull requests page) | 05:48:29 | 200 | among the newest pull requests listed, the only one for this target is the order-10 one with 1,008 |
| /pull/1256.diff | 05:37:50 | 200 | its object/object.prefs, extracted from the diff, has sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79: byte-identical to the claimed object. Open, draft, created 2026-11-27T10:06:16Z; the author login equals the name inside the head-branch name quoted in CLAIM.md |
| /pull/936.diff | 05:37:42 | 200 | an order-9 instance with 412 (sha256 f8f0734081c8c613267257d617d9393d5ad591782b802beaa72c8b1639f35de1 after extraction, the hash its text states; my counter gives 412). Open, not merged, another contributor. Its notes mention "a D5 Latin instance with 1000 stable matchings", which pointed me to the dihedral group for rebuilding the order-10 table value |

So the only order-10 object anywhere in the repository is pull request 1256, which is this same file from (according to CLAIM.md) the same contributor. Under the bank rule an unmerged pull request is not a bar; it is the claim's own earlier submission, not a competing result. I cannot check from my room that the person behind this claim is that account; if it were someone else, the claim would be a copy and not new.

## Comparison with published objects (my own computations; scripts and outputs are in my work folder)

The published object for the cell. I enumerated every Latin instance of the two groups of order 10 (man i ranks woman j at position s(g_i g_j), she ranks him at the mirrored position; all 362880 orderings s with the identity first): the dihedral group D5 gives at most **1000** (40 orderings), the cyclic group at most 168. This rebuilds the table value 1000 as an explicit object. As a check of the same code on the neighbouring even cell: the D3 Latin instances with 48, doubled with the order-2 instance, give 6472, the A357271 value for n = 12.

Is the claimed object a trivial edit of it?
- Shape, independent of labelling. D5 object: 100 stable pairs, both rank tables are Latin squares (defect 0 and 0), every pair has rank sum 9. Claimed object: 96 stable pairs, stable partners per man 8, 8 and eight times 10, men-table defect 21 and women-table defect 24 (defect = over the ten list positions, the number of people missing at that position). One exchange of two entries in a list changes a defect by at most 2, so the claimed object is at least 11 + 12 = 23 exchanges away from any instance whose two tables are Latin, under any relabelling or sex swap.
- Local polish of the D5 object. All 900 instances at one exchange: largest count 958, none reaches 1000. All 404550 instances at two exchanges: largest count 958, none above 1000. Three hill climbs of 150000 random exchanges each (accepting equal or better) accepted no move. Small edits of the published object give nothing above 1000.
- Relabelling or symmetry cannot change a count, so no relabelling of a 1000 object has 1008.

Deletion and restriction from the neighbouring cells (delete men and women, keep the order of the remaining lists), every sub-instance of order 10 counted:
- Ong et al. order 11 (1690): all 121 sub-instances, largest 512.
- Rebuilt order 12 (6472): all 4356 sub-instances, largest 776.
- Order 13: Ong et al. (7123), merged (7698), merged (9836): all 81796 sub-instances each, largest 472, 469, 640.
- Order 15: Ong et al. (27059), merged (27510), merged (30362): not exhaustive, a beam of 5 deleting one pair at a time; best order-10 values 645, 571, 535. (The same beam on the Ong order-13 instance gave 463 where the exhaustive answer is 472.)
None comes near 1000.

Is the claimed object an extension of a published smaller record? Deleting one man and one woman from it in all 100 ways gives at most 270 stable matchings (below Ong's 365 and the 412 of pull request 936), and deleting two and two in all 2025 ways gives at most 216 (below 268). So it contains neither published order-9 object nor an order-8 instance with 268 as a sub-instance.

Compositions I evaluated myself:
- Doubling H[K2] over order-5 instances H: 60 random restarts of 5000 exchanges each, maximising the doubled count directly, ended at 920 (23 restarts) or lower; the best H has 16 stable matchings and its K2[H] has 512. Same ceiling, 920, as the claim's closure audit.
- Frozen-block extension of Ong's order-9 instance by one pair (old lists keep their internal order): 6 restarts of 4000 moves, best 568.
- Direct sums cannot exceed the product of the parts' best known values; the claim's figure of 536 (parts 8 and 2) is 268 times 2.
All are below 1000, so the bar for the cell is the table value 1000 (the D5 Latin object).

Seeding. CLAIM.md says the object was found by annealing over rotation words, not from a published object. The search source in how-built/ starts from random words unless a seed file is passed, and the replay command in REPRODUCE.md passes none. I had no C++ compiler in my room and did not replay the search; the structural comparison above is my evidence that the object is not a published object lightly edited.

## What I could not settle

- Thurber's 2002 paper was blocked (HTTP 403), so I did not read its constructions. I rely on OEIS for his value 1000 and on my enumeration showing that D5 Latin instances reach exactly 1000. Thurber's other composition rules were not evaluated beyond the doublings above; the claim says the same about itself.
- The order-15 deletion test and the composition searches are heuristic lower bounds, not proofs.
- A literature search can miss things; I found nothing, which is not the same as nothing existing.
- 1008 is above a value that A357271 calls conjectured exact. My two counters give 1008, the number the package reports for its own three counters (I did not run those; that is the other skeptics' job); whether to submit to OEIS is for a human.

## Verdict

novelty: the status source was read (HTTP 200) and gives 1000 for n = 10. The claimed object has 1008 stable matchings by my own two counters, 8 more than 1000. No paper, OEIS entry, repository, release page, merged package or trophy line that I could find holds an order-10 value above 1000; the only other appearance of 1008 is the contributor's own unmerged pull request 1256 with the identical file. The object is not a relabelling, restriction, deletion or small local edit of any published object I could obtain or rebuild, and no composition I evaluated exceeds 1000. It is a strict improvement, not a tie.

pass: true
