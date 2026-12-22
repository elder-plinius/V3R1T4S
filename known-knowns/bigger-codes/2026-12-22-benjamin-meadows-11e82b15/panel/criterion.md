# CRITERION verdict: constant-weight-codes, cell A(27,8,13)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-22T16:01:06Z

## 1. Bank entry

Fetched once with curl at 2026-12-22T15:51:41Z: bank/targets.json on the main branch of the bank repository (raw.githubusercontent.com), HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its `success_criterion` and `verification_method` fields with the text quoted in the brief: both are equal, character for character (`success_criterion equal: True`, `verification_method equal: True`).

## 2. My own all-pairs check (written before I read verify-it-yourself/)

My script (Python ints, `int.bit_count`, no sampling) checks the length and the 0/1 alphabet of every word, popcount == 13 for each word, that all words are distinct, and every pair:

- object/A-27-8-13-4128words.txt sha256 `11e82b15214b7f87c88e19f0cca50c69d7c527e2dbde656c3bdb747530f42352`
- output: `pairs 8518128 M 4128 mindist 8 ok True`
- distance distribution from my own count: `8:815215 10:471716 12:3274712 14:1678016 16:1752820 18:409934 20:113474 22:291 24:1950`. This matches RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

So M = 4128, n = 27, w = 13, and the minimum distance is 8 (d = 8 is even). After that I ran the claimant's `sh verify-it-yourself/run_checks.sh`. Its last line was PASS, and it took real 1.38 s, user 1.33 s, sys 0.03 s, close to the 1.27 s stated. Its planted-bug copies were rejected, and it left no files in the package.

## 3. The table cell, the mirror cell, papers, repository

- https://aeb.win.tue.nl/codes/Andw.html, fetched once at 2026-12-22T15:51:41Z: HTTP 200, sha256 `c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf`. That is the same hash as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch. Row n = 27 of the d = 8 table: `<td><a href="cwc/d8/i27.13">4094</a><sup>Nu</sup>-11897<sup>KKT</sup></td>`. The lower bound is 4094 (label Nu: Kari J. Nurmela, Markku K. Kaikkonen & Patric R. J. Östergård, IEEE Trans. Info. Theory 43 (1997) 1623-1630; the entry for this label lists "A(27,8,13) ≥ 4094"). The upper bound is 11897 (label KKT: Byung Gyun Kang, Hyun Kwang Kim & Phan Thanh Toan, arXiv:1108.5104). This gives 4094 < 4128 ≤ 11897, a margin of 34.
- Mirror cell A(27,8,14): the table lists only w ≤ n/2, so it has no column for w = 14. A comment in the page source reads "A(27,8,14) = A(27,8,13) ≥ 4094". Complementing the object gives the mirror cell 4128 as well, and README.md says so.
- Echols, arXiv:2608.13906 (PDF, HTTP 200, read with pdftotext). Its table rows for n = 27, d = 8 are w = 8, 9, 10 and 12 only. There is no row for w = 13 or 14. Lysenstøen, arXiv:2607.19550 (PDF, HTTP 200): only d = 6 cells, and nothing for A(27,8,13) or A(27,8,14). The package's statement that neither paper lists a value is true.
- Newer arXiv papers (the criterion's "any newer arXiv paper"). I ran one arXiv API query for "constant weight codes" / "constant-weight codes", sorted by date (HTTP 200), and read the lower-bound papers it listed that are newer than 2608.13906: 2610.24025 (prescribed-automorphism search, d = 6 cells only), 2611.24958 (thirteen cyclic orbit codes, d = 4 and 6 only), 2611.03682 (kissing numbers, A(n,8,8)) and 2610.10973 (a theory paper). None gives a value for A(27,8,13) or A(27,8,14). The package does not mention these newer papers, but its claim holds against them.
- Bank repository pull requests. I sent one GitHub search request per cell: `is:pr "27,8,13"` returned total_count 0 and `is:pr "27,8,14"` returned total_count 0 (both HTTP 200, incomplete_results false). TROPHY_CASE.md on main (HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113) has rows for A(27,6,9), A(27,8,10) and A(27,8,11), and none for A(27,8,13) or A(27,8,14). Main is still at commit f74d96a764569e8c1b6c59984784c593bca07cc4, the commit named in the package.

The criterion holds: M = 4128 is strictly greater than every value I found for this cell and its mirror, and it does not exceed the upper bound.

## 4. The package's statements

### Table code and lineage
- I downloaded the table's code https://aeb.win.tue.nl/codes/cwc/d8/i27.13 once (HTTP 200, 450 bytes, sha256 `e7874f59...560e`, the same as RECORD.md). It has three generators of a group of order 6072 (I computed this by closure) and six representatives.
- My first expansion read character j as point j. That gave 36432 words with minimum distance 2, which is not a code. RECORD.md states the convention "character j is point 26 - j". With that reading the orbits have sizes 506, 506, 1012, 1012, 506 and 552, which makes 4094 words, and my all-pairs check gives `M 4094 mindist 8 ok True`. RECORD.md's sha256 of the sorted word list (de35bb5c...706d) matches my file exactly. RECORD.md also records the failure of the other reading (36432 words), which agrees with what I saw.
- Shared-word counts from my own count:
  - object with the table code: 3459
  - object with start-4126words.txt: 3951
  - start code with the table code: 3571

  All three agree with the package. The object has 177 words that are not in the start code, and all 177 are in candidates-4126words.low. It drops 175 start words, which matches "diff 175" in original-run.log.
- Trace of the table code's origin: the table credits label Nu, and the Nu reference entry lists this bound. A source comment on the page ("A(27,8,13) ≥ 4094: tpack d8 k13 v27 < psl23ppp") says the hosted code was produced from PSL(2,23) plus three fixed points. That agrees with Nu's "linear permutation groups" and with the group I computed. The people behind the code (Nurmela, Kaikkonen, Östergård) and the table maintainer (A. E. Brouwer, with the page as source) are credited in README.md "## Credits". The method's source (Andrade, Resende and Werneck 2012) and the upper bound's authors are credited too.
- logs/lineage.tsv has 206 data rows, as stated. I parsed every header: the parent links from the search output reach all 206 rows, and the only row without a parent is the table-code start file.

### Earlier rounds against lineage.tsv headers
Every seed and parameter in COMMANDS.md's table agrees with the headers:
- hy2713: seeds 700001-700003, iters 2000 with 3 lanes, so 3200 per lane; the header reads "iteration 3200"; maxc 2.
- ch2713: 20 rounds, search seed 710001 + 3r, iters 3000, so 4800 per lane; scans at arity ≤ 2. Sizes are 4113, 4114, 4116, 4117, 4118 and 4119 at rounds 0 to 5, then 4119.
- rh2713: search seed 720001 + 3r, sample seed 720001 + 1000r; ranking files of 5000 rows; topk 4000, tailk 2000. 4120, 4122, 4123 and 4124 at rounds 2, 4, 5 and 6; hit4123-r5 and hit4124-r6 come from the lane seeds 720017 and 720020.
- rh2713b: seeds 740001 + 3r and 740001 + 1000r; ranking files of 6000 rows; topk 6000, tailk 4000. 4125 at round 2, 4126 at round 8; round 14 has seeds 740043 and 754001.
- All of this is labelled as the contributor's record.

### Last round, checked against the code and the logs
- Scan histogram: 0 + 5811 + 7141 + 22787 + 51038 + 19971523 = 20058300 = C(27,13), and kept = 1685 + 7141 + 22787 + 51038 = 82651.
- The included rank file has 6000 rows, 3673 of them of arity 3 or 4.
- The candidate file has 16499 distinct rows: arity 1: 1685, 2: 7141, 3: 2193, 4: 5480. 1685 + 7141 + 3673 + 4000 = 16499.
- My own exact recount of every candidate's owners against the start code found 0 rows that differ.
- The 20 program lines of rebuild-run.log are all lines of original-run.log.
- Times: 13:41:40 to 13:42:43 is 63 s of wall time, and 64.26 + 0.93 = 65.2 CPU s. These agree in README.md, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md.

### Source code against the descriptions
I read the sources against COMMANDS.md and README.md:
- iterations: `laneiters = iters*8/5` for 3 lanes, so 8000 per lane
- seeds: `seed0+li` with mt19937_64
- fill weights: 100/50/20/8 for candidates, 8 for code words; best of 6 random free vertices
- pickmode 0: oldest of 4 random non-solution vertices
- perturbation: probability 700000 per million; 2-4 forced insertions with probability 1/16
- undo rule: always at gap ≥ 2, with probability 1/2 otherwise, always when the log holds more than 200000 entries
- anchor rules of the three lanes:
  - lane 0: arity-1 candidate weighted by max(1, number of candidates on its owner), 64 tries, then 64 uniform tries
  - lane 1: oldest of 20 draws, arity 1 with probability 55 per cent
  - lane 2: the hub table is empty because it needs arity ≥ 5, so the 12-pick fallback is used
- target lengths: ml = 20 for lanes 0 and 2 and 12 for lane 1, giving 2, 3, 4, 5, 6, 8, 10, 20 and 2, 3, 4, 5, 6, 8, 8, 12 with probabilities 10/15/15/15/10/10/13/12
- growth: 50 samples, growc 4, score 1 - new owners + compatible arity-1 leaves
- completion: exact MIS when batch plus zero-cost candidates ≤ 64, else greedy by lowest degree
- winner rule: largest, then earliest last-best iteration, then lowest lane; it does not depend on thread finish order
- scan: plowscanfast 10-subset direct table of 2^27 uint16 entries
- ranking: hubrank score and sort keys; no RNG, hash map used for lookups only
- filter: filterrankpool2 keep rule and `random.Random(seed).sample`

The determinism statements hold:
- Hash containers are used only for membership.
- No clock is read.
- The only floating-point draw is in lane 2's hub branch, which this round skips. Doubles are otherwise used only to choose how to build the graph and how large to make a hash table, and for printing.
- No `std::*_distribution` is used on the path that runs, only raw mt19937_64 output.

### Forbidden content
I searched every text file for AI system, model or company names, local absolute paths, host names, e-mail addresses, "solved", "first ever", "breakthrough" and "world record". There were no hits except the word "historically" in a code comment, which is not a claim. No sentence promises a later addition. HOW_WE_FOUND_IT.md is titled "contributor text, unverified", and COMMANDS.md's earlier-rounds section says "what follows is the contributor's record".

## Problems found

None material. Minor points:
1. README.md says the winning lane "reached ... 4128 at its iteration 4101 and ended at iteration 8000 with that code". The code accepts moves of equal size (`sol.size() >= best` clears the undo log), so the final 4128-word code need not be the one found at iteration 4101. "A 4128-word code" would be exact. COMMANDS.md words this correctly.
2. COMMANDS.md says a lane writes its file when it first exceeds the start size. The code also writes it at the end for a lane that only ties the start size (the 4126-word file of seed 740044 that appears in the progress log). This is incomplete, not false.
3. The build environment details (g++ 14.2.0, Python 3.13, nice 10, Linux x86-64; macOS arm64 for the checker) do not appear in the logs, and I cannot check them from the package.
4. HOW_WE_FOUND_IT.md says the table code was checked to be maximal. Checking that would take more than a few CPU-minutes in Python, so I did not check it. The file labels it unverified, and it is not part of the claim.
5. The package does not list the newer arXiv papers it checked. I checked four myself (section 3) and none affects the claim.

## Reasoning

The object is an explicit list of 4128 distinct weight-13 words of length 27 with all pairwise distances ≥ 8. I verified this with my own exhaustive check. 4128 is strictly greater than the live table's lower bound 4094 for A(27,8,13). That equals the mirror cell A(27,8,14), which the table does not list separately. 4128 is above every value in Echols, Lysenstøen, the newer arXiv papers I read, and the bank repository's pull requests and trophy case, and it is below the upper bound 11897. The scope sentence claims only this. The credits cover the table, the start code's authors, the upper bound's authors and the method's source. Every count, seed, parameter, time and hash I could check against the object, the logs, the sources and the live pages agrees. The points above are wording imprecisions that do not change what is established.

pass: true
