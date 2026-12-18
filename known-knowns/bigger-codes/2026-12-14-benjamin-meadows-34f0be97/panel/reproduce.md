# REPRODUCE verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T01:36:59Z

## 1. Own check of the object and of the rebuild's input

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before I opened verify-it-yourself/. It reads every non-`#` line, requires exactly 27 characters from {0,1}, stores each word as a Python int, checks weight 12 for every word, distinctness, and the popcount of x XOR y for every one of the M(M-1)/2 pairs (no sampling). A planted copy of the object (word 2 replaced by a word at distance 2 from word 1) was rejected by it (`min distance 2`, `INVALID`).

object/A-27-8-12-3425words.txt:

```
sha256 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422 bytes 96092
words 3425 malformed lines 0
weights {12: 3425}
distinct 3425
pairs 5863600 expected 5863600
min distance 8
histogram {8: 616188, 10: 344578, 12: 2362808, 14: 1090408, 16: 1130237, 18: 263128, 20: 53913, 22: 1054, 24: 1286}
VALID
```

This matches README.md, INDEX.csv and RUN_IT_YOURSELF.md exactly (sha256, 3425 words, minimum distance 8, the same distance distribution).

how-we-built-it/start-3424words.txt:

```
sha256 6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf bytes 96123
words 3424, weights {12: 3424}, distinct 3424, pairs 5860176, min distance 8, VALID
shared words between object and start file: 3297
```

3297 shared words matches README.md and RECORD.md. Afterwards I also ran the claimant's `sh verify-it-yourself/run_checks.sh`; it ended `PASS` (three planted bugs rejected).

## 2. Table cell

One curl request at 2026-12-15T01:33:57Z (headers and body saved in my scratch folder):

```
HTTP status 200
date: Tue, 15 Dec 2026 01:33:57 GMT
last-modified: Sun, 13 Dec 2026 21:22:48 GMT
content-length: 133358
sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d (133358 bytes)
```

The page sha256 is identical to the one recorded in the-record-we-beat/RECORD.md, so the claimant read the same page. In section "Bounds on A(n,8,w)" (columns w = 5 to 14), row `<th>27</th>`, the eighth cell (w = 12) reads in the source:

```
<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>
```

Reference entries on the page: `Fra: Thibaud Francony, email 2026-12-07, with 4 new codes.` and `KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012.` The mirror cell A(27,8,15) is not printed anywhere: the columns stop at w = 14, row 27 stops at w = 13, and the string `a27.8.15` occurs 0 times in the source. M = 3425 > 3399 (margin 26) and 3425 <= 10460.

## 3. Rebuild

Replay run on a Linux x86-64 machine (AMD EPYC, x86_64), compiler g++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0, with rebuild.sh unchanged (it adds -mpopcnt on x86-64). The package was copied as a tar file (sha256 981f63669055d42c897c951c733ba8850db9c613c1711ab1efe67dfb1a5cae4b, identical on both ends) and started with `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` before my other steps; one replay process, nothing else started there. replay.out (sha256 e1adecf7806a72ff194fdf55b3515f1dadbfb0f05cd537f5010f9f17cf2e6cc8), without its progress lines:

```
started 2026-12-15T01:33:32Z
start file sha256 6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf
scanned 17383860 codeM 3424 kept 64973 hist 0 4555 5804 17358 40680 17315463
candidate file sha256 7d89e76c8c538fa46f0eb9f6189b205710061bf1751de242e6703da17c37eda4
poolmisfhymt10 base 3424 pool 64973 vertices 68397 hist c0=0 c1=1131 c2=5804 c3=17358 c4=40680
GRAPH V 68397 E 25378201 avgdeg 742.085 maxdeg 2830
adjbits 557.8 MiB
lane 12800 START sol 3424 base 3424
lane 12802 START sol 3424 base 3424
lane 12801 START sol 3424 base 3424
lane 12801 BEST iteration 101618 size 3425 gain +1
0m0.000000s 0m0.000000s
1m24.160000s 0m1.700000s
finished 2026-12-15T01:34:20Z
lane 12801 output equals the object, byte for byte
PASS
```

48 seconds of wall time, 1m24.16s user and 1.70s system CPU on a loaded machine (load average about 17). The rebuild reproduces the object byte for byte, first line included.

Findings on the questions of the brief:

- Depends only on the package: yes. rebuild.sh uses only how-we-built-it/start-3424words.txt (sha256-pinned), the three source files, g++ and python3 (for hashing); no network, no other file.
- Randomness: each lane constructs its own `std::mt19937_64 rng(seed0+li)` inside its thread, and every random choice in poolmisfhymt10.cpp and the `ILS` of cwlib.hpp draws from that generator; no clock or time call exists in either program. All lane state (ILS, batch, marks, counters) is local to the lane lambda; the graph, candidate tables, `adjbits`, `byc`, `cumhot1` are only read; `fillscore` is copied into each lane; `trySwap` uses a `thread_local` buffer; output goes through a mutex and each lane writes its own file. Sorts use total orders, so results do not depend on the library's sort stability. Lane behaviour depends on the lane index (lane 1 has its own anchor rule), which is fixed by the command line, as COMMANDS.md says. Empirically, my replay's 18 search-lane lines appear in a different interleaving from the claimant's logs yet every one is a line of the original log (below), which is what lane independence from thread timing predicts.
- Scan thread count: plowscan.cpp splits the C(27,12) ranks into T fixed contiguous ranges and concatenates the per-range output in range order; rebuild.sh compiles without -fopenmp, so the `#pragma omp` is ignored and the ranges run one after another. Candidate rows therefore do not depend on T; only the first line (which echoes T) does, as COMMANDS.md states. I did not run other thread counts (the brief allowed one process there); this point rests on reading the code.
- Taking the lane's file: sound. write_code writes `path.tmp` and renames, so the first appearance of `data/s7/ch27s3-r1-s12801.txt` is a complete file; rebuild.sh copies it on first sight (1 s polling) and then kills the program. If the lane had rewritten the file at a later new best within the polling interval, the copy would differ and the byte comparison would fail, so the method cannot give a false PASS. rebuild.sh additionally requires the log line `lane 12801 BEST iteration 101618 size 3425`. The comparison is `cmp -s` of the copy against the whole object file, first line (command line, lane seed, iteration) included: honest.
- Candidate-file sha256: meaningful. It pins the search's second input to the scan output of the original round; the same hash 7d89e76c... is the lineage.tsv row `data/s7/ch27s3-r1.low` (64973 lines), and my replay reproduced it.
- logs/rebuild-run.log: consistent with a run ending in the object (START lines, progress lines to 100000, `lane 12801 BEST iteration 101618 size 3425 gain +1`, `times`, byte-equal, PASS). Started 01:21:25Z, finished 01:22:07Z = 42 s; `times` 1m9.44s user + 0m1.83s system = 71.27 s. README.md, RUN_IT_YOURSELF.md, COMMANDS.md and verify-it-yourself/RECEIPTS.md all state 1m9.44s user, 0m1.83s system, 71.3 CPU seconds and 42 seconds of wall time: they agree with the log.
- Lane lines in the original log: logs/rebuild-run.log has 14 search-lane lines (3 START, 10 progress, 1 BEST); a line-by-line exact match (`grep -qxF`) found all 14 in logs/original-run.log. My replay.out has 18 search-lane lines; all 18 are in logs/original-run.log. The only `lane `-prefixed line not found is rebuild.sh's own message `lane 12801 output equals the object, byte for byte`, which is not a search-lane line. The statement in COMMANDS.md is true.
- What is and is not replayed: stated plainly in README.md ("What the rebuild replays", "Not claimed"), RUN_IT_YOURSELF.md, COMMANDS.md (last section begins "This package does not replay them") and HOW_WE_FOUND_IT.md.

## 4. Ancestry

My script (lineage_check.py in my scratch folder) parsed the 185 rows of how-we-built-it/logs/lineage.tsv, took every `.txt`/`.low` file name in each row's `#` lines (and column 5 for the two `union3423` rows, 26 and 29 names), excluded the command's own output names, and walked from `data/s7/union27-a3pop.txt` without following `cells/cw-27-8-12.txt` (the name COMMANDS.md calls ambiguous):

```
rows 185
reached rows 180
names not in table {}
reached rows without parents in table:
   ../inputs/starts/own-cw-27-8-12-3401.txt f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35 3401
   ../inputs/starts/table-cw-27-8-12-3399.txt c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9 3399
   ../inputs/starts/own-cw-27-8-12-3400.txt ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53 3400
data/s7/union27-a3pop.txt 6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf
```

Every name reached is a row of the table; the only parentless rows are the three start codes COMMANDS.md names. The 5 unreached rows are copies of scan files (same header as the scan they copy) that are not ancestors. The start file's row sha256 equals the sha256 of how-we-built-it/start-3424words.txt.

Downloads, one request each (2026-12-15T01:35:58Z onward):

```
200 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35  95722 A-27-8-12-3401words.txt (merged #1449, commit 03b515a2...)
200 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53  95460 A-27-8-12-3400words.txt (merged #1347, commit 3885b257...)
200 c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9  95172 a27.8.12.3399H
```

All three match the table's start-code rows. The earlier rounds cannot be checked beyond this record (their intermediate files, the union scripts and the time-limited solver runs are not in the package, and two input lists are reconstructed from file times); the package says so plainly in COMMANDS.md, README.md and HOW_WE_FOUND_IT.md.

## 5. Hosted codes, independently decoded

overlap.py (my scratch folder) decodes the `H` files itself (lines after `$BASE=16` as hexadecimal, written as 27-digit binary padded on the left; the 3399H file is 0/1 rows), checks each exhaustively and counts shared words as written strings:

```
a27.8.12.3387H (200, sha256 8e2143cf...): words 3387, weight 12, distinct 3387, min distance 8 -> VALID; shared with object: 2726
a27.8.12.3374H (200, sha256 91aff7ff...): words 3374, weight 12, distinct 3374, min distance 8 -> VALID; shared with object: 2417
a27.8.12.3399H: words 3399, weight 12, distinct 3399, min distance 8 -> VALID; shared with object: 6
A-27-8-12-3401words.txt: VALID, 3401 words; shared with object: 2810
A-27-8-12-3400words.txt: VALID, 3400 words; shared with object: 2809
```

All match the package's numbers (2726, 2417, 6; and 2810, 2809 in RECORD.md).

## Problems found

- Minor documentation inaccuracy: COMMANDS.md says plowscan writes each candidate's owners "sorted, duplicates removed". plowscan.cpp writes them deduplicated but in the order they are found while enumerating the 3-subsets removed from the candidate (`owv[c]=z`, no sort). This does not affect the result: the file is pinned by sha256 and was reproduced, and poolmisfhymt10 does not rely on the order.
- No other problems found.

Out of scope for this role: the comparison with arXiv:2608.13906, arXiv:2607.19550 and newer papers required by the criterion was not part of the REPRODUCE tasks and was not checked here.

## Reasoning

The object is a valid (27,8,12) constant-weight code of 3425 words by my own exhaustive check, its hash and statistics match the claim, and 3425 is strictly above the 3399 lower bound I read myself from the live table page and below the 10460 upper bound; the mirror cell is not printed. The package's last round rebuilds the object byte for byte from the included 3424-word code on my own run, with the scan's candidate file reproduced by hash, and the seeding, lane independence and file capture work as documented. The ancestry table is internally closed and its three external start codes match the hosted file and the merged objects byte for byte; the overlap numbers with the hosted codes are as stated. The package is explicit that earlier rounds are recorded, not replayed.

pass: true
