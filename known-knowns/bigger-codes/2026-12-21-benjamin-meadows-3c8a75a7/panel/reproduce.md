# REPRODUCE verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-21T22:36:20Z

## 1. Own check of the object and of the start code

I wrote my own checker from the definition before opening anything in verify-it-yourself/, and I did not read the claimant's checker at any point (I needed nothing from it). My checker (mycheck.py, in my scratch folder) reads every non-`#` line as a word, requires exactly 28 characters from {0,1}, stores each word as a Python int, checks the weight of every word and distinctness, and computes the distance (popcount of the XOR) of every pair, with no sampling. Run with the standard-library Python 3 in isolated mode (`-I`).

object/A-28-8-12-4968words.txt:

```
sha256 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448
bytes 144295 ends_with_newline True
comment_lines 1 bad_lines 0
words 4968
weights {12: 4968}
distinct 4968
pairs 12338028 expected 12338028
min_distance 8
histogram {8: 626596, 10: 666335, 12: 4383512, 14: 2011495, 16: 3818855, 18: 468920, 20: 359337, 22: 125, 24: 2853}
VALID n=28 d=8 w=12 M=4968
```

This matches README.md (4968 words, length 28, weight 12, minimum distance 8, sha256 3c8a75a7...), INDEX.csv (same sha256) and the distance distribution printed in RUN_IT_YOURSELF.md, value for value.

how-we-built-it/start-4967words.txt (input code of the rebuild):

```
sha256 ef5c7fec5cc6a55c7dfc867dda506380ef42fca1676f76d2e763971b8562bd71
words 4967, all weight 12, distinct 4967, pairs 12333061 of 12333061
min_distance 8
VALID n=28 d=8 w=12 M=4967
```

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html, headers and body saved in my scratch folder:

```
http_code=200 size=133813
date: Mon, 21 Dec 2026 22:33:31 GMT
last-modified: Mon, 21 Dec 2026 20:43:07 GMT
content-length: 133813
sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf
```

From the page source, section "Bounds on A(n,8,w)" (columns w = 5 to 14), row n = 28, column w = 12:

the table cell holds a link to cwc/d8/a28.8.12.4962H with text 4962, the superscript label Pl, then -17008 with the superscript label KT; that is, lower bound 4962 (Pl), upper bound 17008 (KT).

Reference entries on the page: "Pl: Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

Mirror cell A(28,8,16): not printed. The d = 8 table has columns only up to w = 14, and a search of the page for "28,8,16" / "a28.8.16" finds nothing.

So M = 4968 is greater than the lower bound 4962 (by 6) and not above the upper bound 17008. My page hash, Last-Modified and Content-Length are the same as the ones in the-record-we-beat/RECORD.md, so the page had not changed since the claimant read it.

## 3. Rebuild

### (a) Reading the code and the scripts

- **Inputs.** The rebuild uses only what is in the package: how-we-built-it/start-4967words.txt, how-we-built-it/novelty-6913words.txt, the three source files, and the candidate file that the scan regenerates in a temporary folder. The search reads that regenerated file, not the included copy, and the script checks first that the two are identical. Toolchain: g++ and the system headers, plus python3 for the hashes.
- **Randomness.** In the search, randomness comes only from `mt19937_64 rng(seed0+li)`. A grep of the sources for chrono, clock, time(, random_device, getpid and omp_ finds nothing. The hash containers have no say in the result:
  - poolmisfhymt18.cpp uses `unionwords` and `have` for membership tests only.
  - `leafowners` is used only through `.size()`.
  - In cwlib.hpp, the Blocker's `unordered_map` is used only in its scan mode, and only for a pass/fail validity check.
  
  No decision loop iterates a hash container. With lanes = 1 one worker thread runs the lane while the main thread only joins it, so thread timing cannot affect the result. Output lines are flushed after each print.
- **Scan.** plowscanfast.cpp is compiled without OpenMP, so its pragma is ignored and the loop runs serially. The thread count is 1 anyway, and the per-range outputs are joined in rank order. Owner indices refer to the sorted code. The output does not depend on thread timing.
- **First line of the object.** The program writes it itself: write_code writes `# rebuild: src/poolmisfhymt18` plus its arguments and `| winner lane seed ... M=...`. The program name is a fixed string, not argv[0]. The scan's file header also fixes the name as `src/plowscanfast`. So the byte-for-byte comparison covers the first line.
- **rebuild.sh's checks are honest.** It checks the sha256 of the start file, of the included candidate file and of the novelty list against constants. It checks the regenerated candidate file's sha256 and then runs `cmp -s` against how-we-built-it/candidates-4967words.low. It requires exit status 0 (the program returns 0 only when best > M), greps for `^lane 970342 RESULT base 4967 best 4968 gain +1 improved 1 iterations 60000 `, and runs `cmp -s` of the program's output file against object/A-28-8-12-4968words.txt. Every failure path prints FAIL and exits. It does not hash the source files, but that does not matter because the output is compared with the object byte for byte.
- **Floating point.** The only floating-point values that feed decisions are the hub weights, `pow(h+0.2,3.0)` times 100 when the word is not in the novelty list, summed into `cumhub`. The search draws from them with `uniform_real_distribution` (double, range 0 to `cumhub.back()`) and then `lower_bound`. The draw follows libstdc++'s generate_canonical, and `pow` comes from the C library. In principle, then, another standard library or libm could choose a different hub and give a different run. A compiler that fuses `acc += pow(...)*100.0` into one multiply-add could do the same. rebuild.sh compiles with `-ffp-contract=off`, which rules that out, and without -ffast-math. On baseline x86-64, g++ emits no FMA instructions without -march options anyway.
- **What the documents say about it.** rebuild.sh, RUN_IT_YOURSELF.md and COMMANDS.md say that the draws use std::uniform_real_distribution and std::pow, that another standard library (for example libc++) can draw differently, that GNU g++ with libstdc++ is needed, and that -ffp-contract=off prevents fused multiply-adds. That is accurate. README.md says only "GNU g++ with libstdc++", which is consistent. The phrase "as on the original x86-64 build" cannot be checked directly. It is consistent with the fact that the original log's floating-point-derived line (`hubids 2146 cumweight 1394926.5`) and every later line are reproduced exactly.

### (b) The rebuild run

I made a tar file of the package (`COPYFILE_DISABLE=1 tar --no-xattrs -czf`; sha256 5f876dbf2fea5605191a5f02bec9b6f2967105ef016f5fbd0ef96be88d7c3b8c on both ends), copied it to a Linux x86-64 machine and unpacked it in the named folder. I started `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` first, before my other steps, and ran exactly one rebuild. The machine runs g++ (Debian 14.2.0-19) 14.2.0 on x86_64, Linux, Debian GLIBC 2.41. I copied replay.out into my scratch folder (sha256 e1128ec18b2c3223bb5dd34ad71e9b72d457684a585982da53d4a4b81ee6e115). Its last lines:

```
RESULT winner lane 0 seed 970342 best 4968 gain +1 wrote data/br2812/c3/r4-b2.txt
0m0.000000s 0m0.000000s
1m6.720000s 0m0.620000s
finished 2026-12-21T22:33:10Z
output data/br2812/c3/r4-b2.txt equals the object, byte for byte
PASS
```

It started at 2026-12-21T22:32:03Z, so it took 67 s of wall time. Earlier lines include `candidate file sha256 f8992ace...` and `candidate file equals how-we-built-it/candidates-4967words.low, byte for byte`. After the run, the object on that machine still had sha256 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448.

I compared the program lines with a script (cmplines.py, in my scratch folder). There are 11 program lines: the scan's `scanned` line, then the search's `hubids`, `poolmisfhymt18`, `GRAPH`, `adjbits`, `START`, `BEST iteration 3714 size 4968`, two `progress` lines, the lane `RESULT` line and the final `RESULT` line.

- Every one of the 11 lines appears verbatim in how-we-built-it/logs/original-run.log. That log interleaves branches 0 and 1; the branch-2 lines match.
- The 11 lines are the same sequence as in how-we-built-it/logs/rebuild-run.log.
- The only lines of replay.out that differ from rebuild-run.log are the started time, the second `times` line (mine 1m6.72s user and 0m0.62s system; theirs 0m57.92s and 0m0.47s) and the finished time. No program line differs.

### (c) Stated times

how-we-built-it/logs/rebuild-run.log says started 2026-12-21T22:16:25Z, finished 2026-12-21T22:17:23Z (58 s apart), with `times` 0m57.92s user and 0m0.47s system (57.92 + 0.47 = 58.39). README.md (0m57.92s user, 0m0.47s system, 58.4 CPU seconds, 58 seconds of wall time), RUN_IT_YOURSELF.md (same figures, plus the full log with the same start and end times) and COMMANDS.md (started 22:16:25Z, finished 22:17:23Z, 58 seconds of wall time, 0m57.92s and 0m0.47s, 58.4 CPU seconds) all agree with the log.

## 4. Lineage and the table code

The start code's sha256 ef5c7fec... is the one lineage.tsv gives for data/br2812/c3/r3-b2.txt (row 5).

My script lineage_check.py (in my scratch folder) did the following:
- It expanded all 132 lists of how-we-built-it/logs/lineage-lists.tsv, with prefix references to earlier lists, and checked each name count and the sha256 of the names joined by single spaces: 0 mismatches.
- It read the 932 rows of lineage.tsv (no duplicates) and took as parents every token in a header column that is a file path (data/, cells/ or ../ with extension .txt, .low, .words or .list), with `{Lk}` expanded, excluding the row itself. Every parent named is a row (0 missing). The tokens left out were only extensionless output prefixes; no path with another extension or directory occurs.
- Following parents from the object row and the two trace starts reaches all 932 rows.
- 22 rows have no parents. They are ../inputs/starts/table-cw-28-8-12-4962.txt (no header; noted as the table's code) and 21 search-written word lists: data/pd2812/c1verts.txt, data/u2812/inheritedvalid.words and 19 data/br2812/cX/rY-curunion.words. This matches COMMANDS.md. The table code is the only row from outside the search.

I downloaded https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H once (HTTP 200, Date Mon, 21 Dec 2026 22:35:40 GMT, Last-Modified Sat, 17 Oct 2026 05:47:12 GMT, Content-Length 39705, sha256 d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f). The file has a `$BASE=16` line and 4962 hexadecimal numbers. I converted each number to its 28-digit binary expansion, one per line in the same order with a newline after each. The result has sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341, the value lineage.tsv gives for ../inputs/starts/table-cw-28-8-12-4962.txt. It has 4962 distinct words, all of weight 12.

Word counts, from hosted.py in my scratch folder:
- Object words that are in the hosted code (as written): 4083. With the hosted coordinates reversed: 223. Both as README.md and RECORD.md state.
- Every word of the start code is in how-we-built-it/novelty-6913words.txt (4967 of 4967).
- Object words not in the novelty list: 1 (1000000101000101111100101010). This matches "all but one" in COMMANDS.md.
- Also checked: 4957 of the 4962 hosted words are in the novelty list, and the object shares 4205 words with the start code. Both match COMMANDS.md and README.md.

## Problems found

None.

## Reasoning

The object is a valid constant-weight code with n = 28, d = 8, w = 12 and 4968 words, checked over all pairs by my own code. Its distance distribution and sha256 are those the package states. The current table cell, read from the page source, is 4962 (Pl) to 17008 (KT), so 4962 < 4968 <= 17008. The mirror cell is not printed.

One independent run of how-we-built-it/rebuild.sh on a Linux x86-64 machine regenerated the candidate file byte for byte and reproduced the object byte for byte, including its first line. Every program line of that run matches the original log and the claimant's replay log. The sources show no clock, no thread-timing dependence and no hash-order dependence. What the package says about its dependence on the floating-point library is accurate. The stated times agree with the log. The lineage tables are internally consistent, and the hosted table code converts to exactly the listed start file.

The comparison with arXiv:2608.13906, arXiv:2607.19550 and newer papers is part of the success criterion but not part of the REPRODUCE task, so I did not check it here.

pass: true
