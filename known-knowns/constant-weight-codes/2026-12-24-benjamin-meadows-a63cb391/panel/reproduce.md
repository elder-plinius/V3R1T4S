# REPRODUCE verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-24T08:10:27Z

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python 3 standard library) from the definition before I opened verify-it-yourself/. It reads every non-`#` line, requires exactly 25 characters from {0,1}, turns each into a Python int, asserts weight 11 for every word and that all words are distinct, and computes popcount(x ^ y) for every pair, with no sampling.

Output on object/A-25-6-11-8867words.txt:

```
sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79
headers ['# rr 25 6 11 <code> <out> --seed 7101 --rounds 12654 --iters 50000 --fmin 0.005 --fmax 0.03 | round 12654 M=8867']
words 8867
pairs 39307411 expected 39307411
min distance 6
histogram {6: 677729, 8: 2761755, 10: 8202834, 12: 12291176, 14: 9860051, 16: 4437352, 18: 966712, 20: 108358, 22: 1444}
OK
```

This matches README.md, INDEX.csv and verify-it-yourself/RECEIPTS.md exactly: the sha256, 8867 words, 39307411 pairs, minimum distance 6 and the same distance distribution. After that I ran the claimant's verify-it-yourself/check_cw.py once. It ended with `margin over the lower bound 50` and `PASS`.

## 2. The table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-24T07:55:03Z. Results: HTTP 200, `date: Thu, 24 Dec 2026 07:55:04 GMT`, `last-modified: Mon, 21 Dec 2026 20:43:07 GMT`, `content-length: 133813`, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. The sha256 and Last-Modified are the same as in the-record-we-beat/RECORD.md.

In the page source, the section `<h1><a name="d6">Bounds on A(n,6,w)</a></h1>` has column headers w = 4 to 14. The row `<th>25</th>` has nine cells, w = 4 to 12, and its eighth cell (w = 11) is:

```
<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>
```

The reference entry for the label reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." The mirror cell A(25,6,14) is not printed: row 25 stops at w = 12, and the strings `a25.6.14` and `25,6,14` do not occur in the page (grep count 0). So the lower bound is 8817 and the upper bound is 24630 (no label). 8867 > 8817 (a margin of 50) and 8867 <= 24630.

## 3. The start code

I downloaded https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H once with curl at 2026-12-24T07:55:05Z. Results: HTTP 200, `last-modified: Mon, 21 Dec 2026 20:43:07 GMT`, `content-length: 70545`, sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df. This is the HOSTED_SHA pinned in how-we-built-it/rebuild.sh and the value stated in how-we-built-it/COMMANDS.md.

My own decoding: the first line is `$BASE=16`, and I wrote each following number as its 25-digit binary expansion, padded on the left. My checker gives: 8817 words, 38865336 pairs, minimum distance 6, all of weight 11. It is a valid (25,6,11) code of 8817 words. My rows file has sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, which equals ROWS_SHA in rebuild.sh.

Words of the object that are in the start code: 2 as written, and 1 with the coordinates reversed. Both match README.md and RECORD.md.

Structure counts. I wrote my own program (mystruct.py). Point (g, j) is coordinate 5g + j, and character i is coordinate i. It builds the groups by closure of the permutations T, L, Q and B, counts the words whose whole orbit lies in the code, and scans all 3125 per-block shifts. Output:

```
<T> order 5 words in full orbits 8085
<L> order 5 words in full orbits 8030
<Q> order 5 words in full orbits 6740
<B> order 5 words in full orbits 5165
<T,L> order 25 words in full orbits 7350
<T,L,Q> order 125 words in full orbits 5375
<T,B,L> order 125 words in full orbits 3500
<T,L,Q,B> order 625 words in full orbits 1875
non-trivial quadratic shifts 124 keeping 7623 to 8461
other shifts (non-identity, non-quadratic) 3000 keeping at most 242
```

Every number agrees with how-we-built-it/logs/structure-of-start-code.txt.

## 4. Rebuild

### Bounded independent replay

I ran this on a Linux x86-64 machine (Intel Xeon E5-2697 v2), with g++ (Debian 14.2.0-19) 14.2.0. I compiled as rebuild.sh does: `g++ -O2 -mpopcnt -std=c++17 -pthread` for orb2.cpp and `g++ -O2 -mpopcnt -std=c++17` for rr.cpp. Everything ran at nice 12, one process at a time, single-threaded. I copied the package there as a tar file. I downloaded the hosted file there once; it had the same sha256 (e6e4845c...). I converted it with how-we-built-it/hex_to_rows.py, which gave `start-8817.txt` with sha256 21851391... as pinned.

My first launch did not run the programs: the script called `/usr/bin/time`, which is not installed there. I relaunched with the shell's `time` and the files already downloaded (no second download).

(a) Stage 1: `./orb2 25 6 11 T,L,Q,B start-8817.txt g625 --seed 1001 --iters 200000 --chunk 20000 --threads 1 --start both`. It took real 2m29.057s and user 2m29.038s.
- The program output equals, line for line and in the same order, the lines of logs/original-orb2-run.log with the thread 1 and thread 2 lines removed. That includes `orbits 7176`, `graph V 4830 E 6145610 ...`, `IMPROVE thread 0 chunk 0 orbits 13 words 8125` and the RESULT line.
- My g625.t0.txt has 8125 words (checked with my checker: minimum distance 6). Its sha256 is cd8c99a8e09f063b5e5c4908fdf7b307bbda2606cd2cb0e803cc5b350d7125f3, and the sha256 of its word lines alone is 99079d47643444c1d1b2fa52a521393841902a192cacb0ece5cd71ecd3393a69.
- I replaced `--threads 1` by `--threads 3` in its header line (`sed '1s/--threads 1/--threads 3/'`). The result has sha256 df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f, the stage 1 value pinned in rebuild.sh and COMMANDS.md. So the words are exactly those of the claimant's stage 1 output, and only the header differs.

(b) Stage 2, bounded: `./rr 25 6 11 g625.t0.txt rr-out.txt --seed 5101 --rounds 300 --iters 50000 --fmin 0.005 --fmax 0.03`, run in the background with nohup and nice. It took real 6m13.932s. Its 24 `start M`, `fill`, `IMPROVE` and `round` lines up to round 300 are identical to the corresponding 24 lines of stage 2 in logs/rebuild-run.log and to those of logs/original-rr-seed5101-run.log. They run from `start M 8125 ball 5160 blocker hash` and `fill: 28400 free words, added 681, M 8806` to `IMPROVE round 262 M 8828` and `round 300 M 8828 R 151 K 170 best 8828 pattern`.

I did not repeat the full replay: stage 2 beyond round 300 and stage 3 were not rerun by me.

### Full rebuild log against the original logs (by program, cmplogs.py)

- Stage 1 of logs/rebuild-run.log has 45 lines, the same count as logs/original-orb2-run.log, and the two are equal as multisets. The order differs, which is expected with three threads.
- Stage 2: the 53 `start M`/`fill`/`IMPROVE`/`round` lines up to round 1310 are identical to those of logs/original-rr-seed5101-run.log. The rebuild has no such line past 1310. The original's last IMPROVE is `IMPROVE round 1310 M 8847`.
- Stage 3: the 148 lines up to round 12654 are identical to those of logs/original-rr-seed7101-run.log, and the rebuild has none past 12654. The original's last IMPROVE is `IMPROVE round 12654 M 8867`, and its last line is `RESULT start 8847 best 8867 rounds 20000`. So the original run ended with nothing larger than the object.
- The rebuild log has no other lines beyond these, the pinned sha256 lines, the `times` lines, `equals the object, byte for byte` and `PASS`.
- The sha256 lines of the rebuild log are df44f531... (stage 1), d30b5724... (stage 2) and a63cb391... (stage 3). These equal the values pinned in rebuild.sh and stated in COMMANDS.md, and the last one is the object's sha256.

### Source reading

- **Inputs.** The rebuild depends only on the package (orb2.cpp, rr.cpp, cwlib.hpp, cwlib64.hpp, hex_to_rows.py, rebuild.sh, the object for the final cmp) plus the pinned hosted file, a C++17 compiler, curl and Python 3. The source hashes I computed equal those in COMMANDS.md: orb2.cpp 7d284e7f..., rr.cpp dcfb8fcc..., cwlib.hpp fb12f3d5..., cwlib64.hpp 1ba5a5c4....
- **Randomness, clock and threads in orb2.cpp.**
  - Each thread uses its own `mt19937_64(seed * 1000003 + t)` and its own ILS state. The only shared state is the graph and orbit tables, which the threads read only.
  - The graph is built by threads writing disjoint vertices, and each adjacency list is sorted, so the graph does not depend on the thread count.
  - Each thread writes only its own file and its own `tbest[t]`. The mutex only serializes printing.
  - No clock is read. A thread's file therefore cannot depend on timing or on other threads, and my one-thread run confirms that for thread 0.
- **Randomness, clock and threads in rr.cpp.** It uses one `mt19937_64` seeded from `--seed`, no threads and no clock. cwlib.hpp's comment and code iterate sorted vectors for every decision; the hash containers are only queried.
- **`--rounds` in rr.cpp.** It is used only as the loop bound `for (r = 1; r <= rounds; ...)`, in the header (via argv) and in the RESULT line. So runs with `--rounds 1310` and `--rounds 12654` follow the original `--rounds 1500` and `--rounds 20000` runs round for round up to those rounds. My 300-round run confirms this for stage 2.
- **Header lines on input.** `read_code` in cwlib.hpp truncates every line at `#`. rr sorts the code after reading it. So stage 3's input (header `--rounds 1310`) is read as the same code as the original stage 2 file (header `--rounds 1500`).
- **Stage 3 header.** At each new best, rr writes a header line: the fixed text `rr 25 6 11` and two literal path markers, then the arguments, then ` | round r M=m`. Stage 3's last new best is round 12654 with M 8867, so the header it writes is exactly the object's first line, quoted in section 1.
- **cwlib64.hpp against cwlib.hpp.** `diff` shows only the CSR offsets changed from `int` to `long long`: the `off` member, `deg`, the `fill` vector and the loop indices over `off`. This is as COMMANDS.md states.
- **Honesty of the checks in rebuild.sh.** It pins the hosted file and rows sha256, checks each stage's output sha256 against the pinned values, and compares the final file with the object using `cmp -s`. Every mismatch prints FAIL and exits 1. A missing output file also fails the sha comparison. Nothing is skipped or loosened.
- **Times.** The log runs from `started 2026-12-24T03:37:08Z` to `after stage 3, 2026-12-24T07:44:48Z`, which is 4 h 7 min 40 s. Its last `times` line is `208m32.560000s 0m0.490000s`, which is 12513.05 CPU seconds.
  - README.md (12513.0 CPU seconds), RUN_IT_YOURSELF.md, verify-it-yourself/RECEIPTS.md (same start and end times, same `times` line) and COMMANDS.md (4 hours 7 minutes, 12513.0 CPU seconds) agree with the log.
  - The log excerpts in RUN_IT_YOURSELF.md and RECEIPTS.md only leave out progress lines: diff shows no line in them that is not in the log.
  - The 39 min 3 s temperature pause stated in COMMANDS.md is not recorded in the log. It is consistent with the log on one core: wall 14860 s minus CPU 12513 s is 2347 s, about 39 min.
- **What is and is not replayed.** README.md and COMMANDS.md state plainly that all three stages are replayed, and that the original stage 3 rounds after 12654 are not.

## 5. Lineage (lineage.py)

```
object & start (as written) 2, reversed 1
stage1 8125; stage1 & start 0, reversed 0
stage1 & object 7908
```

The README's statements hold: stage 1's 8125-word code contains no word of the start code, and the object shares 2 words with the start code.

## Problems found

None that affect the claim. Two notes:
- The temperature pause in COMMANDS.md can be checked only by arithmetic, not from a log line.
- My first remote launch failed because of my own script (no `/usr/bin/time` on that machine). I relaunched without a second download.

## Reasoning

The object is a valid (25,6,11) constant-weight code of 8867 words: I checked all pairs with my own checker. That is strictly above the table's lower bound of 8817 (label Smi), which I read from the page fetched today, and below the upper bound of 24630.

The start code is the pinned hosted file, and the structure counts reproduce exactly. My bounded replay agrees line for line with both logs:
- stage 1 with one thread gives the same words as the pinned stage 1 file;
- stage 2 matches through round 300.

The full rebuild log agrees with the three original logs, and its sha256 lines match the pins. The source supports every statement I was asked to check.

The comparison with arXiv papers is outside this role and was not checked by me. I did not repeat the full replay.

pass: true
