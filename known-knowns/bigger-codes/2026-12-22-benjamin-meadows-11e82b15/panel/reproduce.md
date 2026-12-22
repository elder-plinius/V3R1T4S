# REPRODUCE verdict: constant-weight-codes, cell A(27,8,13)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-22T13:57:27Z

## 1. Own checker on the object and on the start code

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before opening verify-it-yourself/. It reads every non-`#` line, requires exactly 27 characters from {0,1}, stores each word as a Python int, checks distinctness and the weight of every word, and computes the Hamming distance of every pair (no sampling). A mutation check passed: copies of the object with a duplicated word, a word moved to distance 2 from another, and a word of weight 14 were each rejected (`VALID ... False`).

object/A-27-8-13-4128words.txt:

```
11e82b15214b7f87c88e19f0cca50c69d7c527e2dbde656c3bdb747530f42352  (shasum -a 256)
comment_lines=1 bad_lines=0 []
words=4128 distinct=4128
weight_histogram={13: 4128}
pairs=8518128 expected=8518128
distance_histogram={8: 815215, 10: 471716, 12: 3274712, 14: 1678016, 16: 1752820, 18: 409934, 20: 113474, 22: 291, 24: 1950}
min_distance=8
VALID_A(27,8,13)>=4128: True
```

This matches README.md and INDEX.csv (sha256, 4128 words, length 27, weight 13, minimum distance 8) and the distance distribution printed in RUN_IT_YOURSELF.md, value for value.

how-we-built-it/start-4126words.txt:

```
7230f5b969a61d378b351a6d5585acadd7ee5795f6749f182e4198a1bf5c7532  (shasum -a 256)
words=4126 distinct=4126
weight_histogram={13: 4126}
pairs=8509875 expected=8509875
distance_histogram={8: 792271, 10: 484862, 12: 3228445, 14: 1704974, 16: 1759680, 18: 422872, 20: 114541, 22: 275, 24: 1955}
min_distance=8
VALID_A(27,8,13)>=4126: True
```

The object and the start code share 3951 words (my count), as README.md states. I opened verify-it-yourself/ only after these checks and did not rely on it.

## 2. The table cell

One plain curl request (my scratch folder: andw.html, andw.headers), local clock `Tue Dec 22 13:52:31 UTC 2026`:

```
http_code=200 size=133813
date: Tue, 22 Dec 2026 13:52:32 GMT
last-modified: Mon, 21 Dec 2026 20:43:07 GMT
content-length: 133813
etag: "20ab5-6632ae7bd20d4"
c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf  andw.html
```

The sha256 equals the one in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch. In section "Bounds on A(n,8,w)", row 27, the ninth cell (columns run w = 5 to 13 in that row) reads, from the source:

```
<td><a href="cwc/d8/i27.13">4094</a><sup>Nu</sup>-11897<sup>KKT</sup></td>
```

Lower bound 4094, label Nu. The page's entry for Nu: Kari J. Nurmela, Markku K. Kaikkonen and Patric R. J. Östergård, "New constant weight codes from linear permutation groups", IEEE Trans. Info. Theory 43 (1997) 1623-1630, which lists "A(27,8,13) ≥ 4094". Upper bound 11897, label KKT. The page's entry for KKT: Byung Gyun Kang, Hyun Kwang Kim and Phan Thanh Toan, "Improved linear programming bounds on sizes of constant-weight codes", arXiv:1108.5104v1, Aug 2011.

Mirror cell A(27,8,14): the table prints no cell for it, because the row for n = 27 stops at w = 13. It appears only in an HTML comment in the source: "njas still has A(27,8,14) ≥ 3923, but A(27,8,14) = A(27,8,13) ≥ 4094." A second HTML comment gives an older value of 3923 for A(27,8,13). Both are below 4094.

4128 > 4094 (margin 34) and 4128 ≤ 11897. Both conditions hold.

## 3. Rebuild

### (a) Reading how-we-built-it/

- **Only the package is needed.** rebuild.sh compiles the three C++ files from how-we-built-it/ (cwlib.hpp through `-I`), copies how-we-built-it/start-4126words.txt to the original file name in a fresh `mktemp -d` folder, and does all its work there. Its only other needs are g++, the system headers and `python3`. No program opens the network, and no program reads the included rank or candidate files. Those files are used only for the sha256 checks and the `cmp` checks.
- **Scan (plowscanfast.cpp).** It enumerates all C(27,13) words in a fixed order over fixed rank intervals and concatenates the output in interval order. It reads no randomness and no clock, and it never iterates over a hash container: its `unordered_set` is used only for `count`. The `#pragma omp` line is ignored because rebuild.sh compiles without `-fopenmp`, so the scan runs in one thread. COMMANDS.md says this correctly. The first line of its output is the command line, which is why the original file names are reused.
- **Ranking (hubrank.cpp).** It uses no random numbers and no threads. Its `unordered_map` is used only for `find`. Its cycle search runs over sorted adjacency lists, from `std::set`. The final `std::sort` uses the row index as its last tie-break, and row indices are unique, so the order is total and the result is deterministic.
- **Thinning (filterrankpool2.py).** `rest` is a list in scan order. The sample is `random.Random(754001).sample(rest, ...)` on that list, which depends only on the seed and the list. The output is written in scan order, and `chosen` is a set used only for membership tests. The step is deterministic, and the rebuild reproduced the included file byte for byte under Python 3.13.5.
- **Search (poolmisfhymt14.cpp, cwlib.hpp).**
  - Each lane builds its own `std::mt19937_64` from seed0 + lane index, and each lane's `ILS` keeps a reference to that lane's own generator. All its working arrays (`batch`, `owmark`, `zmark`, the hyper counters) are local to the lambda. The `L` in `trySwap` is `static thread_local`.
  - The lanes share the graph, `adjbits`, `words`, `cconf`, `candown`, `incid`, `incid1`, `byc`, `hubids` and `cumhub`, all only read after they are built. They also share `BIN`, written once before the threads start, and `fillscore`/`pickscore`, which are copied into each lane.
  - The only shared things that are written: the log mutex and stdout, which are printed under that lock; `res[li]`, where each lane writes only its own element once at its end, read only after `join`; and per-lane output files with distinct names (for example `hy-r14-s740043.txt`).
  - The winner is chosen after all threads have joined: largest `best`, then smallest `hitit`, then the lowest lane index (strict comparisons from lane 0). It cannot depend on which thread finishes first.
  - The clock is never read. The hash containers (`unordered_set have`, `leafowners`, and `Blocker::pos` in cwlib.hpp) are used only for lookups and `size()`, never iterated.
  - The first output line is written by `write_code` as `# rebuild: src/poolmisfhymt14` followed by its arguments and `| winner lane seed 740043 M=4128`. install_cell.sh only rewrites line 1 by appending `; cp SRC DST` and copies the remaining lines unchanged with `tail -n +2`. The final `cmp` against the object therefore covers the first line too. The object's first line has exactly this form.
- **Floating point.**
  - In poolmisfhymt14.cpp, doubles appear in `cumhub` (built with `pow`), in the `uniform_real_distribution` draw that selects lane 2's anchor, and in printed statistics (`avgdeg`, `adjbits MiB`, `hy`, `bp`).
  - The `cumhub` draw happens only when `hubids` is non-empty. `hubids` holds only candidates of arity 5 to maxc, and maxc is 4 here, so it is empty: all three runs print `hubids 0 cumweight 0.0`.
  - In cwlib.hpp, doubles decide only whether `Blocker` and `build_graph` group by t-subsets or compare all pairs, and how large to make the hash table. Both methods give the same check result and the same edge set, because `graph_from_edges` sorts the edges and removes duplicates.
  - The printed statistics do not feed back into any decision. No floating-point value can change this round's result, and what COMMANDS.md says about this is accurate.
- **rebuild.sh's checks are honest.**
  - It checks the sha256 of the start file and of both included intermediate files before using them.
  - It checks the rebuilt scan file's sha256. The rebuilt ranking and candidate files are checked by sha256 and then by `cmp -s` against the included copies.
  - It checks the search's exit status, then greps an anchored, exact RESULT line. In that pattern, `+` is literal in basic regular expressions and `.` matches any character, which is harmless because the file's sha256 is checked next.
  - The installed file must be byte for byte the object.
  - Each failure leads to `fail`, which prints `FAIL` and exits 1. An empty hash from a failed `python3` would also mismatch and fail.
  - Gaps, none of which affect the result: rebuild.sh never hashes the object itself, but the final `cmp` makes that unnecessary. The "finished" time and `times` are printed before the last sha256, install and `cmp` steps, which take moments.
  - The script's `trap` removes its own temporary folder on exit. That is the only deletion it makes.

### (b) My rebuild on a Linux x86-64 machine

I made the package tar with `COPYFILE_DISABLE=1 tar --no-xattrs -czf` (sha256 11685ea3b26db58573e1b8329e3b8875197720f30edc6b194625917bc1658945). The copy on the remote side had the same sha256. I unpacked it in the assigned folder and started `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` before my other steps. I ran it exactly once.

Toolchain: `g++ (Debian 14.2.0-19) 14.2.0`, `x86_64`, `Python 3.13.5`. The copied replay.out (sha256 ac8dcd15aa3572b8feab5abe581e870b99b5409cfe491338082580e84caae74f, the same on both sides) ends:

```
RESULT winner lane 0 seed 740043 best 4128 gain +2 wrote data/rh2713b/run/hy-r14.txt
0m0.000000s 0m0.000000s
1m11.220000s 0m0.920000s
finished 2026-12-22T13:53:35Z
search output data/rh2713b/run/hy-r14.txt sha256 0f19f170ebd0d6065399e27a1811fbaeb3599b018ffc36c1914857579d206dd5
installed file cells/cw-27-8-13.txt equals the object, byte for byte
PASS
```

It started at 2026-12-22T13:52:25Z, so it took 70 s of wall time and 72.1 CPU seconds (user plus system). All intermediate hashes matched:

| file | sha256 | byte for byte |
|---|---|---|
| scan file | 2eea7b75... | (not included) |
| ranking file | 23002394... | matches the included copy |
| candidate file | 08c69acf... | matches the included copy |
| search output | 0f19f170... | (checked by sha256) |

Program lines: I took the 20 lines matching `scanned`, `HUBRANK`, `FILTERRANK2`, `hubids`, `poolmisfhymt14`, `GRAPH`, `adjbits` and the lane and final `START`/`BEST`/`progress`/`RESULT` lines from my replay.out, from how-we-built-it/logs/original-run.log and from how-we-built-it/logs/rebuild-run.log. Sorted, each set has 20 lines, and `diff` reports no difference between mine and either log (`SAME`, `SAME`). Only the interleaving order of the lanes' lines differs between the three files, which is expected from thread output order.

### (c) Stated times

how-we-built-it/logs/rebuild-run.log has `started 2026-12-22T13:41:40Z`, `finished 2026-12-22T13:42:43Z` (63 s) and a `times` second line of `1m4.260000s 0m0.930000s` (64.26 + 0.93 = 65.19 s). README.md, RUN_IT_YOURSELF.md and COMMANDS.md all state 1m4.26s user, 0m0.93s system, 65.2 CPU seconds and 63 s wall time, and COMMANDS.md gives the same start and end times. All three agree with the log.

## 4. Lineage and the table's code

My script (lineage_check.py in my scratch folder) parses how-we-built-it/logs/lineage.tsv: 206 rows, 206 distinct names.

- `data/rh2713b/run/mosaic-r13.txt` is listed with sha256 7230f5b9...c7532 and 4126 lines. That is the start code's sha256.
- `data/rh2713b/run/filt-r14.low` is listed with 08c69acf...e5652 and 16499 lines, equal to the sha256 of how-we-built-it/candidates-4126words.low.
- `data/rh2713b/run/rank-r14.txt` is listed with 23002394...b8cc and 6000 lines, equal to the sha256 of how-we-built-it/rank-4126words.txt.
- Every path-like name in the header lines (excluding `src/` programs) that has a file extension is a row of the table. The 43 names that are not rows are all extensionless output prefixes of search commands, such as `data/rh2713b/run/hy-r14`, not input files. 96 rows name themselves, as the output argument of their own command.
- All 206 rows are reachable from `data/rh2713b/run/hy-r14.txt`. Exactly one row has no parent row: `../inputs/starts/table-cw-27-8-13-4094.txt` (sha256 3fa012d2...e202, 4094 lines), described as the table's code.

The table's code: one curl request at `Tue Dec 22 13:56:14 UTC 2026` returned `http_code=200 size=450`, `last-modified: Sun, 21 Mar 2010 11:49:01 GMT`, sha256 e7874f59a1c28f9f74ba68d7301c13a3dace2f3b5cdb8ea75902930265c1560e, the same as RECORD.md. It holds three permutations in cycle notation and six rows of weight 13. I expanded it with my own orbit script (expand_orbits.py):

- Reading character j as point 26-j (the package's reading): 4094 words of weight 13, minimum distance 8 (all pairs). 3459 of the object's 4128 words and 3571 of the start code's 4126 words are in it.
- Reading character j as point j: 36432 words of weight 13, with distance 4 already occurring among the first 2000, so this reading is not such a code. 19 of the object's words and 18 of the start code's are in it.

These match RECORD.md and README.md (4094 words, 3459 shared with the object, 3571 with the start code, the other reading 36432 words and not a code). The row ../inputs/starts/table-cw-27-8-13-4094.txt is not in the package, so I could not check that its word set equals this expansion. Its line count, 4094, is consistent with it. The rounds before the last are not replayed and are not part of what I could reproduce, as the package says.

## Problems found

None that affect the claim. Minor notes:

- The scan's `threads` argument (3) has no effect, because the scan is compiled without OpenMP. COMMANDS.md says so.
- rebuild.sh prints its finish time and `times` before its last few checks.
- The row for the table code in lineage.tsv cannot be checked from the package. Its line count and the package's description are consistent with the hosted code.

Comparison with the arXiv papers named in the criterion belongs to the other roles and was not part of my checks.

## Reasoning

The object is a valid constant-weight code with 4128 words, length 27, weight 13 and minimum distance 8, checked over all pairs. It exceeds the table's lower bound 4094 (label Nu), read from a fresh fetch, and is below the upper bound 11897 (label KKT); the mirror cell is not printed separately. The package's rebuild depends only on its own files. It is deterministic given its seeds, with no thread-timing dependence in the replayed round and no floating-point influence on the result. Run once on a Linux x86-64 machine, it reproduced every intermediate file and the object byte for byte, with program lines identical as sets to both included logs. The stated times agree with the log, and the lineage table and the table's code check out as described.

pass: true
