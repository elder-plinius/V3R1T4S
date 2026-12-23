# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T16:29:26Z

## 1. Own check of the object

I wrote my own checker (in my scratch folder) from the definition before reading verify-it-yourself/: each non-`#` line must be exactly 26 characters of 0/1, is read as a Python int, must have popcount 11, all words distinct, and the popcount of x ^ y is counted for every pair (no sampling). Output on object/A-26-6-11-13926words.txt:

```
sha256 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4
M 13926 min distance 6 pairs 96959775
histogram {6: 1200717, 8: 5397014, 10: 17457171, 12: 29331096, 14: 26169050, 16: 13612835, 18: 3353607, 20: 422033, 22: 16252}
OK
```

The file has 13927 lines: one `#` header line and 13926 words. sha256, word count, pair count, minimum distance and the whole histogram equal those in README.md, RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. After my own check I read verify-it-yourself/check_cw.py and run_checks.sh: they check what they say they check (length, alphabet, weight, distinctness, all pairs, lb < M <= ub).

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, headers and body saved in my scratch folder:

- HTTP status 200; Date: Wed, 23 Dec 2026 16:20:39 GMT; Last-Modified: Mon, 21 Dec 2026 20:43:07 GMT; Content-Length: 133813 (body 133813 bytes); ETag "20ab5-6632ae7bd20d4"
- sha256 of the body: c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf (the same as the one stated in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

In section "Bounds on A(n,6,w)" (columns w = 4 to 14), row n = 26, the eighth cell (w = 11) reads in the source:

```
<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>
```

Lower bound 13887, label Smi; reference entry: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." Upper bound 42017, label Mo (B. Mounits, T. Etzion & S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195, which "show ... A(26,6,11) <= 42017"). The page also mentions A(26,6,11) >= 11660 (label g) in the d = 6 comments, below 13887. The mirror cell A(26,6,15) is not printed anywhere on the page (the d = 6 table stops at w = 14; a search of the source for "26,6,15" and "a26.6.15" finds nothing), so the cell w = 11 is the one that counts. 13926 > 13887 (margin 39) and 13926 <= 42017: holds.

## 3. Start code and structure counts

One curl request to https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H: status 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 111105, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422, equal to HOSTED_SHA in how-we-built-it/rebuild.sh and to the value in how-we-built-it/COMMANDS.md. First line `$BASE=16`, then 13887 hexadecimal numbers. Decoded by my own code (each number as its 26-digit binary expansion) and checked with my checker: 13887 words, all of weight 11, distinct, 96417441 pairs, minimum distance 6. It is a (26,6,11) code of 13887 words.

My own structure program (my scratch folder; group closure from the four permutations as defined in COMMANDS.md, a word counted when its whole orbit lies in the code; all 3124 non-trivial per-block shifts scanned) gives:

```
T order 5 words in full orbits 13615
L order 5 words in full orbits 13325
Q order 5 words in full orbits 13005
B order 5 words in full orbits 12985
T,L order 25 words in full orbits 12900
T,L,Q order 125 words in full orbits 11250
T,B,L order 125 words in full orbits 10875
T,L,Q,B order 625 words in full orbits 9375
quadratic non-trivial 124 min 13102 max 13750
other 3000 max 258
```

Every number agrees with how-we-built-it/logs/structure-of-start-code.txt and with README.md.

## 4. Rebuild

### Bounded replay (my own run)

On a Linux x86-64 machine, compiler `c++ (Debian 14.2.0-19) 14.2.0`, architecture x86_64, in a fresh folder holding a copy of the package: one curl download of the hosted file (status 200, sha256 a4e03c8a...691422 as pinned), conversion with how-we-built-it/hex_to_rows.py (sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, equal to ROWS_SHA in rebuild.sh), compile exactly as rebuild.sh does (`-O2 -mpopcnt -std=c++17`, `-pthread` for orb), then at nice 12, one process at a time:

- (a) stage 1 with exactly the arguments of rebuild.sh (`--seed 11 --iters 200000 --chunk 200000 --threads 1`): exit 0, 2026-12-23T16:21:31Z to 16:23:12Z. Output sha256 21023fd0370341792ec38b70e4b0245bb7ebc9ade1160eafb7e1af77f6d15938, equal to the value rebuild.sh pins. Its header line ends `--seed 11 --iters 200000 --chunk 200000 --threads 1 | thread 0 chunk 0 orbits 21 shortwords 10 M=13135` and is, as COMMANDS.md states, the original header with only the number after `--iters` changed. My checker on this output: 13135 words, minimum distance 6. Its stdout lines up to the end of chunk 0 equal logs/original-orb-run.log and the stage 1 lines of logs/rebuild-run.log (11 of 11 lines, compared by program).
- (b) stage 2 rr on that output with `--rounds 300` in place of `--rounds 16067`, all other arguments as in rebuild.sh: exit 0, 16:23:12Z to 16:27:10Z; last line `RESULT start 13135 best 13898 rounds 300`; output header `... --rounds 300 ... | round 241 M=13898`. Its 20 `start M`, `fill`, `IMPROVE` and `round` lines up to round 300 equal, line for line, those of stage 2 in logs/rebuild-run.log and those in logs/original-rr-seed202-run.log (compared by program; no difference).

I did not repeat the full replay (16067 rounds); what goes past round 300 rests on the claimant's log and on reading the source.

### The claimant's logs, compared by program

- Stage 1 lines of logs/rebuild-run.log vs logs/original-orb-run.log up to the end of chunk 0: 11 of 11 lines equal. The original then shows `thread 0 chunk 1 size 21 best 21` (it was stopped), the rebuild shows its RESULT line, as COMMANDS.md says.
- All 204 `start M`, `fill`, `IMPROVE` and `round` lines of stage 2 of logs/rebuild-run.log vs logs/original-rr-seed202-run.log up to round 16067: all equal. The original log has its `round` lines at every hundred from 100 to 20000, 42 IMPROVE lines, the last at round 16067 (M 13926), and ends `RESULT start 13135 best 13926 rounds 20000`. The list of IMPROVE rounds and sizes in COMMANDS.md equals the log.
- The sha256 lines in logs/rebuild-run.log (hosted a4e03c8a..., rows e0b7105c..., stage 1 21023fd0..., stage 2 85a0b8e3...) equal the values pinned in rebuild.sh and stated in COMMANDS.md; the stage 2 value is the object's sha256.

### Reading of the source

Hashes of the files agree with COMMANDS.md: orb.cpp 9af4161a..., rr.cpp dcfb8fcc..., cwlib.hpp fb12f3d5....

- Inputs: the rebuild uses only how-we-built-it/ (orb.cpp, rr.cpp, cwlib.hpp, hex_to_rows.py), the object (for the final cmp) and the hosted file, whose sha256 is checked. Nothing else is read.
- Randomness, clock, threads: rr.cpp and cwlib.hpp take all randomness from one std::mt19937_64 seeded with `--seed`. They read no clock and start no threads. The only hash container (CountMap/unordered_map in Blocker) answers membership only and is never iterated for a decision. orb.cpp seeds thread t with `seed * 1000003 + t`. It uses threads for building the graph, but each thread writes fixed positions of the adjacency arrays, so the graph does not depend on the thread count. With `--threads 1` there is one search thread. No clock is read. This matches COMMANDS.md.
- `--iters` in orb.cpp appears only in the chunk loop condition `c * chunk < iters` and in the header (all arguments after the file names are copied into it). So `--iters 200000` runs exactly chunk 0 of the original `--iters 100000000` run, and the output differs only in the header number. `--rounds` in rr.cpp appears only as the round loop bound, in the RESULT line and in the header. So a 16067-round run (or my 300-round run) makes the same rounds as the 20000-round original up to its last round. My replay confirms this for 300 rounds.
- read_code (cwlib.hpp) cuts every line at `#`, skips empty lines, and rr sorts the code after reading. So the different stage 1 header (`--iters 200000` against `100000000`) cannot change stage 2. hex_to_rows.py ignores nothing but blank lines and checks the `$BASE=16` line.
- Output header of the rebuild's stage 2: rr builds it from the fixed text `rr 26 6 11`, two fixed tokens standing for the file names (no paths), the arguments after the file names, and `| round r M=m`. For the rebuild command at round 16067 this gives exactly the object's first line, which ends `--seed 202 --rounds 16067 --iters 50000 --fmin 0.005 --fmax 0.03 | round 16067 M=13926`. My 300-round output's header has the same form, and the pinned stage 2 sha256 in logs/rebuild-run.log covers the header too.
- The descriptions in README.md and COMMANDS.md of fill (all C(26,11) = 7726160 words tested, ILS with 10 x `--iters`), ruin (1 to 8 coordinates, up to 400 draws, the closest draw cut to hi; ball ruin; cap 2e7/5941 = 3366), recreate (exact search up to 64 vertices, else ILS from the removed words) and acceptance (`I.size() >= R.size()`) match the code.
- rebuild.sh checks honestly. It stops on a wrong sha256 of the hosted file, of the rows file and of each stage's output, and it ends with `cmp -s` of rr-out.txt against the object. No check is bypassed or weakened. One small imprecision: the shell's `times` also counts curl and the Python sha256 helpers, not only "the programs and the compiler". Their share is negligible, and it changes no result.
- Times: logs/rebuild-run.log runs from 2026-12-23T09:55:15Z to 15:55:53Z (6 h 0 min 38 s, stated as "6 hours 0 minutes"). Its last `times` line is 282m25.87s user + 0m2.19s system = 16948.06 s, given as 16948.1 CPU seconds. README.md, RUN_IT_YOURSELF.md, verify-it-yourself/RECEIPTS.md and COMMANDS.md all state these same times. Stage 1 ended at 09:58:35Z after 3m18.07s user CPU, which fits my replay's 1 min 41 s of wall time for stage 1. The log is consistent with a run that ends with the object: last lines `equals the object, byte for byte` and `PASS`.
- What is and is not replayed is stated plainly (README.md "What the rebuild replays", COMMANDS.md): chunk 1 of the original stage 1, rounds 16068 to 20000 of the original stage 2, and the side runs of HOW_WE_FOUND_IT.md are not replayed and are not in the ancestry.

## 5. Lineage

Word sets compared as 26-character strings (hosted numbers written as 26-digit binary expansions), my own program. The object of pull request #1544 was downloaded once from its head commit 38b8fe0c98fbd3a06beb76fe957f5b9efaa02724 (status 200, sha256 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee, 13920 words, minimum distance 6 by my checker).

| pair | shared | shared with coordinates reversed |
|---|---|---|
| object / stage 1 output | 13094 | 28 |
| object / start code | 13163 | 28 |
| object / #1544 | 13185 | 28 |
| stage 1 output / start code | 13097 | 28 |
| stage 1 output / #1544 | 13115 | 28 |
| start code / #1544 | 13597 | 28 |

Object words not in the start code: 763. Start-code words not in the object: 724. These agree with README.md (13163 shared, 763 new, 724 dropped, 28 shared reversed, 13185 with #1544) and with COMMANDS.md (13097 of stage 1's words in the start code).

## Problems found

None that affect the claim. Minor: the CPU time from `times` in rebuild.sh also counts curl and the Python sha256 helpers, which the comments do not mention. Outside my role: the criterion's check against arXiv:2608.13906, arXiv:2607.19550 and newer papers was not part of the REPRODUCE steps, and I did not check it.

## Reasoning

The object is a valid (26,6,11) constant-weight code of 13926 words: my own checker covered all pairs. It is strictly above the table's lower bound 13887, which I read from the live page, and below the upper bound 42017, and the mirror cell is not printed. The start code is the hosted file with the pinned hash. My bounded replay reproduced stage 1's output byte for byte (pinned sha256), and the first 300 rounds of stage 2 agreed line for line with both the rebuild log and the original log. The claimant's full rebuild log agrees line for line with the original logs and carries the pinned hashes. Reading the source supports determinism and the claim that `--iters`/`--rounds` change only the loop length and the header, so the full rebuild yields the object. I did not repeat the full 16067-round replay.

pass: true
