# REPRODUCE verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T04:35:01Z

Notation: angle brackets are avoided in this file. Group names are written as group(T,L,Q,B) etc., and the path placeholders that the programs write into their header lines are written here as (code), (out) and (start).

## 1. Own checker on the object

I wrote my own checker (my scratch folder, mycheck.py) from the definition before reading verify-it-yourself/: lines starting with `#` are headers, every other line must be 25 characters of 0/1; words are parsed as Python ints; weight exactly 11, all distinct, popcount of x XOR y for every one of the M(M-1)/2 pairs, no sampling.

Output on object/A-25-6-11-8847words.txt:

```
sha256 d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0
header lines ['# rr 25 6 11 (code) (out) --seed 5101 --rounds 1310 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1310 M=8847']
words 8847 min distance 6 pairs 39130281 expected 39130281
histogram {6: 675517, 8: 2747990, 10: 8166972, 12: 12235804, 14: 9813593, 16: 4418146, 18: 963038, 20: 107794, 22: 1427}
OK
```

The file has 8848 lines (one `#` header plus 8847 words) and ends with a newline. The sha256, the word count, the minimum distance 6 and the pair count agree with README.md. The histogram agrees with the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md, which I read only after my own run.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-23T04:25:22Z (headers and body saved in my scratch folder): HTTP 200, Date `Wed, 23 Dec 2026 04:25:23 GMT`, Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`, Content-Length 133813, ETag "20ab5-6632ae7bd20d4", body sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. That is the same page (same Last-Modified, ETag and sha256) as in the-record-we-beat/RECORD.md.

From the page source, section "Bounds on A(n,6,w)" (column headers 4 to 14), row n = 25. Parsed by my own script (cell.py), the ninth cell is column w = 11:

```
<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>
```

Lower bound 8817, label Smi; upper bound 24630. The page's entry for that label reads: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." Row 25 stops at column w = 12 (the table lists w up to n/2), so the mirror cell A(25,6,14) is not printed anywhere. The strings `a25.6.14` and `A(25,6,14)` do not occur in the page, and by complement it is the same cell. 8817 is less than 8847, which is at most 24630: a strict improvement of 30 words, within the upper bound.

## 3. Start code

One curl request to https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H: HTTP 200, Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`, Content-Length 70545, sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df. This equals HOSTED_SHA in how-we-built-it/rebuild.sh and the value in how-we-built-it/COMMANDS.md. The first line is `$BASE=16`, followed by 8817 hexadecimal numbers.

I decoded it with my own script (decode.py, not hex_to_rows.py), writing each number as its 25-digit binary expansion. My rows file has sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, equal to ROWS_SHA in rebuild.sh and the value in COMMANDS.md. My checker on it: 8817 words, weight 11, distinct, minimum distance 6 over all 38865336 pairs. Object words that lie in the start code: 4 as written, 0 with the coordinates reversed. README.md says the same.

Structure counts: I recomputed them with my own program (mystruct.py), written from the definitions in COMMANDS.md and not taken from structure.py. A word counts for a group when every image of it under the group is in the code. A per-block shift keeps a word when its image is in the code, and "quadratic" means s_g = a + b g + c g^2 mod 5. Results: group(T) 8085, group(L) 8030, group(Q) 6740, group(B) 5165, group(T,L) of order 25: 7350, group(T,L,Q) of order 125: 5375, group(T,B,L) of order 125: 3500, group(T,L,Q,B) of order 625: 1875. The 124 non-trivial quadratic shifts keep 7623 to 8461 words, and the other 3000 shifts keep at most 242. All of this agrees with how-we-built-it/logs/structure-of-start-code.txt.

## 4. Rebuild

Bounded independent replay on a Linux x86-64 machine (g++ (Debian 14.2.0-19) 14.2.0, x86_64). The compile flags were those of rebuild.sh: `-O2 -mpopcnt -std=c++17 -pthread` for orb2 and `-O2 -mpopcnt -std=c++17` for rr. The package went over as a tar file. There, the hosted file was downloaded once (HTTP 200, the same sha256 e6e4845c...) and converted with how-we-built-it/hex_to_rows.py (output sha256 21851391..., as pinned). Each process ran at nice 12 with one thread, one at a time. The package temperature was below 78 C when each process started.

(a) Stage 1: `./orb2 25 6 11 T,L,Q,B start-8817.txt g625 --seed 1001 --iters 200000 --chunk 20000 --threads 1 --start both`. Real 1m29.023s, user 1m28.877s. Results:
- g625.t0.txt sha256 cd8c99a8e09f063b5e5c4908fdf7b307bbda2606cd2cb0e803cc5b350d7125f3; header `# orb2 25 6 11 T,L,Q,B (start) (out) --seed 1001 --iters 200000 --chunk 20000 --threads 1 --start both | thread 0 start smith chunk 0 orbits 13 shortwords 0 M=8125`.
- After replacing `--threads 1` by `--threads 3` in the header, the file's sha256 is df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f. That is exactly the stage 1 sha256 pinned in rebuild.sh, stated in COMMANDS.md and printed in logs/rebuild-run.log. So the word lines are identical to the package's stage 1 output (word-line sha256 99079d47643444c1d1b2fa52a521393841902a192cacb0ece5cd71ecd3393a69).
- My checker: 8125 words, minimum distance 6.
- My stage 1 stdout (21 lines) equals, in order, logs/original-orb2-run.log restricted to its common lines and its thread 0 lines.

(b) Stage 2: `./rr 25 6 11 g625.t0.txt rr-out.txt --seed 5101 --rounds 300 --iters 50000 --fmin 0.005 --fmax 0.03`. Real 3m31.194s, user 3m31.010s. Every `start M`, `fill`, `IMPROVE` and `round` line up to round 300 (24 lines, from `start M 8125 ball 5160 blocker hash` and `fill: 28400 free words, added 681, M 8806` to `round 300 M 8828 R 151 K 170 best 8828 pattern`) is equal, line for line, to the same lines of stage 2 in logs/rebuild-run.log and in logs/original-rr-seed5101-run.log. My output file (sha256 2a0eae9976bc27ba010406476dd2f41328b6e96b4c2374a33f1da89560383806, header ending `| round 262 M=8828`) is a valid 8828-word code by my checker. I did not repeat the full 1310-round replay.

Log-to-log comparison by program (cmplogs.py):
- The 45 stage 1 lines of logs/rebuild-run.log equal logs/original-orb2-run.log as multisets: no line in either difference.
- The 53 `start M`, `fill`, `IMPROVE` and `round` lines of stage 2 in logs/rebuild-run.log equal those of logs/original-rr-seed5101-run.log up to round 1310. The only other stage 2 line is the RESULT line.
- The sha256 lines in the rebuild log (hosted e6e4845c..., start file 21851391..., stage 1 df44f531..., stage 2 d30b5724...) equal the values pinned in rebuild.sh and stated in COMMANDS.md.
- Replacing `--rounds 1310` by `--rounds 1500` in the object gives sha256 8d888fbce0b7f7723f9cfb94af19fc60b041309a5878cd15c0d4b30439c90740, the value COMMANDS.md gives for the original run's output file.

Source reading:
- The rebuild depends only on the package (orb2.cpp with cwlib64.hpp, rr.cpp with cwlib.hpp, hex_to_rows.py, rebuild.sh) plus the pinned hosted file.
- orb2.cpp: each thread has its own `mt19937_64(seed * 1000003 + t)` and its own ILS state. The shared graph and orbit tables are read-only during the search. The mutex guards only printing, and the `static thread_local` buffer in trySwap is per thread. The graph build is split across threads, but each vertex's list is computed independently and sorted, so the graph does not depend on the thread count. No clock is read. A thread's output therefore cannot depend on timing or on other threads, and my 1-thread run confirms it for thread 0.
- rr.cpp: one `mt19937_64` seeded with `--seed`; no threads and no clock. Hash containers are used only for lookups, never for iteration order. `--rounds` appears only as the loop bound and in the header/RESULT text, so a 1310-round run matches the 1500-round run up to round 1310, as the logs show.
- `read_code` in cwlib.hpp truncates each line at `#`, so headers are ignored.
- The header that rr writes for the rebuild command is `# rr 25 6 11 (code) (out) --seed 5101 --rounds 1310 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1310 M=8847`, which is the object's first line.
- `diff cwlib.hpp cwlib64.hpp` shows only the change from int to long long in the Graph offsets and the loop indices over them, as COMMANDS.md states. The sha256 of orb2.cpp, rr.cpp, cwlib.hpp and cwlib64.hpp equal the values in COMMANDS.md.
- rebuild.sh's checks compare against fixed pinned hashes and finish with `cmp` against the object. Each failure path prints FAIL and exits. A missing output makes the sha comparison fail. I found nothing dishonest in it.

Times:
- logs/rebuild-run.log runs from 2026-12-23T03:49:12Z to 04:20:22Z (31 min 10 s). Its last `times` line is 23m4.770000s user plus 0m1.020000s system, 1385.8 CPU seconds.
- README.md, RUN_IT_YOURSELF.md (including 5m15.45s for stage 1), verify-it-yourself/RECEIPTS.md and COMMANDS.md state the same times.
- The "11 minutes 0 seconds paused by a temperature hold" in COMMANDS.md is not recorded in the log. It is arithmetically possible: stage 2 used about 1070 CPU s in 1498 s of wall time and stage 1 about 316 CPU s in 372 s on 3 threads. The hold could only fit if it was split across both stages, with little slack, so it is not confirmed by the log. It does not bear on the result.

What the package says is replayed: README.md and COMMANDS.md state that both stages are replayed from the pinned hosted file. HOW_WE_FOUND_IT.md says that the five other group searches and the other seeds' runs are not part of the claim and that their logs are not included. README.md's sentence "Nothing in the search is left unreplayed" applies to the two stages that produce the object, and is true for those.

## 5. Lineage

- Object and my stage 1 output (8125 words): 7919 shared words.
- Object and start code: 4 shared words.
- Stage 1 and start code: 0 shared words.
- With the start code's coordinates reversed: 0 shared with the object and 0 with stage 1.

This agrees with README.md: stage 1 contains no start-code word, and the object shares 4.

## Problems found

None that affect the claim. Minor: the 11-minute temperature hold stated in COMMANDS.md cannot be checked from the log; it fits the recorded times only narrowly.

## Reasoning

The object is a valid (25,6,11) constant-weight code of 8847 words by my own exhaustive check. It strictly beats the lower bound 8817 (Smi) in the live table cell and stays below the upper bound 24630. The start code is the pinned hosted file, and the structure counts reproduce. My bounded replay reproduced stage 1's words exactly: the pinned sha256 follows after a header-only substitution. It also reproduced stage 2 line for line with both logs up to round 300. The claimant's full rebuild log agrees with the original logs through round 1310 and ends with the pinned object hash. The source supports the determinism, `--rounds` and header statements. I did not repeat the full 1310-round replay; the pass for the rounds beyond 300 rests on the agreement between the logs and on the source reading.

pass: true
