# CRITERION verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:40:02Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-18T17:35:31Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- A script in my scratch folder found exactly one entry with id `constant-weight-codes`. It compared that entry's `success_criterion` and `verification_method` with the two texts quoted in my brief, as whole strings. Output: `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check

I wrote and ran this check before reading verify-it-yourself/. It stores each word as a Python int and checks the length (28), the alphabet, popcount == 12 and that all words are distinct. It then computes popcount(x ^ y) for every pair.

- object/A-28-8-12-4965words.txt: sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220. It has one `#` header line, then the words.
- Output: `M 4965 pairs 12323130 min distance 8 pairs below d 0`.
- Distance distribution from my own count: `8:625887 10:664727 12:4379780 14:2007558 16:3815347 18:467764 20:359084 22:143 24:2840`. This is identical to the distribution printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.
- d = 8 is even. Complementing every word gives a code of 4965 words of weight 16 with the same distances, so A(28,8,16) >= 4965 also holds.
- After running my own check I read verify-it-yourself/check_cw.py. It does the same exact all-pairs check, compares the size with the table bounds, and rejects odd d.

## 3. The table cell, the papers, and the repository's own claims

Brouwer's table:
- Fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-18T17:35:33Z: HTTP 200, `last-modified: Fri, 18 Dec 2026 15:22:49 GMT`, sha256 e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2. That sha256 is the same as the one RECORD.md gives for its fetch at 17:33:23Z.
- The cell is in section "Bounds on A(n,8,w)", which has column headers w = 5 to 14. In row 28, the w = 12 cell reads `<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>`.
- So the lower bound is 4962, with label Pl (Pliny the Liberator (elder-plinius), "emails, 2026-10-13,16, with 30 new codes."). The upper bound is 17008, with label KT (Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467).
- Result: 4962 < 4965 <= 17008. The strict improvement holds, by a margin of 3.

Mirror cell A(28,8,16):
- The table lists only w <= 14 = n/2 for n = 28, so A(28,8,16) is the same cell, A(28,8,12).
- The page has no separate entry for it (grep for `a28.8.16` and `28,8,16` found nothing).

Echols, arXiv:2608.13906:
- Abstract page and HTML v1 both returned HTTP 200.
- I parsed Table 1 by program: 124 rows. The n = 28 rows are (28,8,6), (28,8,7), (28,8,9), (28,8,10), (28,10,8) and (28,10,14). There is no (28,8,12) row and no (28,8,16) row.

Lysenstoeen, arXiv:2607.19550:
- Abstract page and HTML v1 both returned HTTP 200.
- The paper is about d = 6 cells. The only cells it names are A(n,6,w), and it contains neither 4962 nor 4965.
- The package's statement that Echols and Lysenstoeen list no value for this cell is true.

Newer arXiv papers:
- I ran one arXiv API query for constant-weight papers (HTTP 200, 40 entries, newest first).
- Two newer papers list improved cells: arXiv:2611.24958 and arXiv:2610.24025. Each HTML returned HTTP 200.
- arXiv:2611.24958 Table 1 has no d = 8 rows. arXiv:2610.24025 names only A(28,8,6) and A(29,8,8) at d = 8.
- Neither paper gives a value for A(28,8,12) or A(28,8,16).

Repository pull requests:
- I sent one GitHub search request for the cell and one for its mirror (pull requests of elder-plinius/V3R1T4S containing "A(28,8,12)" and "A(28,8,16)"). Both returned HTTP 200 with `total 0`.

TROPHY_CASE.md:
- Fetched once: HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113.
- Its only row for the cell is row 19, `A(28,8,12) ≥ 4962`, built from `Brouwer archive code a28.8.12.4927H (unlabelled, 2010)`. The object's 4965 is above 4962.

## 4. Ancestry and shared-word counts

Files fetched:
- The table code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H: HTTP 200, sha256 d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f. It holds 4962 hexadecimal rows after a `$BASE=16` line.
- The repository file known-knowns/bigger-codes/codes/A28_8_12_4962.txt: HTTP 200, sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341, 4962 lines.

Comparisons:
- I wrote each hexadecimal row as 28 binary digits, keeping the order. The result is byte for byte the repository file: same sha256 02553ea4..., which is also the sha256 that how-we-built-it/logs/lineage.tsv gives for the start file `../inputs/starts/table-cw-28-8-12-4962.txt`.
- known-knowns/bigger-codes/how-we-built-it/README.md (HTTP 200) says that code was built from `d8/a28.8.12.4927H`. The package's Credits say the same.
- In lineage.tsv, the only row with no program header is that table start file. Every other row's header names a program of the search (plowscan, poolmisfhymt10, mosaicflexown, or the round driver's c1verts pool). This is consistent with the claim that the table code is the only outside input.

My own shared-word counts, all equal to the package's figures:

| comparison | my count |
|---|---|
| object vs the hosted 4962H code | 4131 |
| object vs 4962H with coordinates reversed | 224 |
| object vs how-we-built-it/start-4964words.txt | 4339 |
| start code vs 4962H | 4159 |
| start code vs 4962H reversed | 227 |

how-we-built-it/start-4964words.txt:
- sha256 116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf.
- My checker reports `M 4964 ... min distance 8 pairs below d 0`.

## 5. Statements in the package against the logs and the sources

Run times (a):
- The README, RUN_IT_YOURSELF.md and COMMANDS.md all give 1m26.34s user, 0m0.45s system, 86.8 CPU seconds and 84 s of wall time.
- These agree with how-we-built-it/logs/rebuild-run.log: `1m26.340000s 0m0.450000s`, started 17:20:05Z, finished 17:21:29Z, which is 84 s. 86.34 + 0.45 = 86.79.
- The checker time in the README (real 1.84 s, user 1.78 s, sys 0.05 s) agrees with verify-it-yourself/RECEIPTS.md.

Counts, iterations, seeds and sizes (b):
- Iterations: poolmisfhymt10.cpp sets `if(lanes==3)laneiters=(laneiters*8)/5`, and 30000 x 8/5 = 48000. This matches the RESULT lines.
- The lane with seed 14020 has `BEST iteration 8175 size 4965` in both logs.
- Scan: the scan histogram sums to 30421755 = C(28,12). The 4150 kept candidates equal (5460 - 4964) + 1490 + 172 + 35 + 50 + 94 + 395 + 1418.
- Graph: 4964 + 4150 = 9114 vertices.
- Candidate file: my check of how-we-built-it/candidates-4964words.low found 4150 rows, arity counts {1: 496, 2: 1490, 3: 172, 4: 35, 5: 50, 6: 94, 7: 395, 8: 1418}, no code word among them, and rows in increasing integer order. For every row, the owner list is exactly the set of indices (into the sorted start code) of the code words sharing at least 9 ones with the candidate.
- Log lines: all 10 START/BEST/progress/RESULT lane lines of rebuild-run.log are also lines of original-run.log.
- Fill weights in the source: 100, 50, 20, 8 for arity 1 to 4; 2 for higher arity; 8 for code words. These match COMMANDS.md.
- Batch anchors: lanes 0 and 2 use an arity-1 anchor weighted by owner incidence. Lane 1 uses the oldest of 20 draws with arity 1 at 55/100. Lane 1's maximum length is max(8, 20*3/5) = 12. The rule for undoing a walk is 1/2, always at a gap of 2 or more, or when the log holds more than 200000 entries. The final write is labelled with iteration 48000. All of this matches COMMANDS.md.
- Lanes and thread timing: each lane has its own `mt19937_64(seed0+li)`. Everything shared is read-only (the graph, the adjacency bits, the candidate tables). The only static mutable state in the library is a `thread_local` buffer. No source reads the clock. So the statement that lanes do not depend on thread timing is supported by the code.
- Scan determinism: the scan uses fixed contiguous rank ranges, concatenated in order. rebuild.sh compiles it without `-fopenmp`, so it runs on one thread. Both points match COMMANDS.md.

Wording checks (c) and (d):
- No file uses "solved", "first ever", "breakthrough" or "world record".
- No file contains a sentence that promises a later addition.
- No file names an AI system, model or company.
- No file contains a host name or a user path. The headers name only relative paths such as `src/...` and `data/pd2812/...`.

Scope and credits:
- The README scope sentence claims a 4965-word code that exceeds 4962 and stays under 17008, plus the complement cell. That is established.
- "Not claimed" excludes optimality, maximality and the replay of earlier rounds.
- Credits name Brouwer's table with its URL, Pliny the Liberator's code (label Pl) and the 4927H code it was built from, Andrade, Resende and Werneck for the search method, and Kim and Toan for the upper bound.

## Problems found

None material. Minor notes:
- The README's paragraph on the construction recounts rounds 1 to 6 and mentions "the search folder". It does not label these, in the README itself, as the contributor's record. COMMANDS.md does label them that way, and the headers in lineage.tsv agree with them.
- COMMANDS.md mentions the original absolute input prefix `/inputs/starts/...`. It reveals no user name or host name.
- A comment in poolmisfhymt10.cpp ("lane2 keeps the original age-based sample") contradicts the code. COMMANDS.md describes the code correctly. The usage comment also omits `growc`.
- The README says batches are completed "exactly". The source is exact only when the region has at most 64 words and greedy above that. COMMANDS.md states the 64-word limit.
- In plowscan, "(sorted, duplicates removed)" describes the code as read. The owner lists in the candidate file are not themselves sorted (2897 rows), but every index is correct.

Not checked by me, and not needed for the criterion:
- The figure of 140 pull requests and the commit hash.
- The searches of other repositories and Zenodo.
- The compiler version and nice level.
- The original file time and the history of bestcell.txt.
- I did not rerun rebuild.sh or the exhaustive scan.

## Reasoning

The object is an explicit list of 4965 distinct words of length 28 and weight 12, with every pairwise distance at least 8 (d even), verified by my own exact check. 4965 is strictly greater than the lower bound 4962 shown at check time in the A(28,8,12) cell, which is also the mirror cell A(28,8,16). It is not above the upper bound 17008. It is greater than every value for this cell in Echols, in Lysenstoeen, in the two newer arXiv papers I found, in TROPHY_CASE.md row 19, and in the repository's pull requests, which return none. The package's factual statements that I could check against the object, the logs, the sources and the live pages are true. The notes above are labelling and comment issues, not overstatements of the result.

pass: true
