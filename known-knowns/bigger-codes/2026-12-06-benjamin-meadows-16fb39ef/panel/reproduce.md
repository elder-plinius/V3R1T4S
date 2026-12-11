# REPRODUCE verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:37:20Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before opening anything in verify-it-yourself/. It reads object/A-24-4-5-1928words.txt, skips lines starting with `#`, requires every remaining line to be 24 characters of 0/1, converts each to a Python int, checks popcount == 5, distinctness, and computes popcount(x ^ y) for every pair (no sampling).

Output:

```
sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a
comment lines 1 word lines 1928
words 1928 pairs 1857628 expected 1857628
histogram 4:82933 6:416169 8:850875 10:507651
min distance 4
OK
```

`shasum -a 256` gives the same sha256. Word count (1928), pair count (1857628), minimum distance (4) and the distance histogram all equal README.md, RUN_IT_YOURSELF.md and INDEX.csv.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-06T14:17:01Z (headers and body kept in my scratch folder):

- HTTP status 200
- Date: Sun, 06 Dec 2026 14:17:02 GMT
- Last-Modified: Sun, 06 Dec 2026 10:58:03 GMT
- ETag: "20135-661f4fbb96d13"
- Content-Length: 131381 (body 131381 bytes)
- sha256 of body: 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d (identical to the sha256 recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

Section "Bounds on A(n,4,w)" ("For now, lower bounds only."), row `<th>24</th>`, third data column (w = 5):

```
<td><a href="cwc/d4/a24.4.5.1926H">1926</a><sup>Mea</sup></td>
```

Lower bound 1926, label Mea. The d = 4 table has columns w = 3..15 only (w <= n/2), so the mirror cell A(24,4,19) is not printed separately; by complement symmetry it is the same entry. The separate "Bounds on A(n,4,5)" sub-table starts at larger n and has no n = 24 entry.

No upper bound is printed for d = 4, so I computed the Johnson bound myself (both parts, recursively, base cases A(n,4,1) = 1, A(n,4,2) = floor(n/2)): A(22,4,3) <= 73, A(23,4,4) <= 419, A(24,4,5) <= floor(24 * 419 / 5) = 2011. The table's own entries agree with the intermediate values (row 22, w = 3: `73.`; row 23, w = 4: `419.`, both marked optimal), and the second part, floor(24 * A(23,4,5) / 19) with the table's 1771, is larger. So 1926 < 1928 <= 2011 holds.

## 3. Rebuild

Compiler and architecture: g++ (Debian 14.2.0-19) 14.2.0 with libstdc++, x86_64, Python 3.13.5, on a Linux x86-64 machine. I copied the package to my folder there and started `nohup sh .../slots/run.sh > rebuild.out 2>&1 &` from the package folder (I read the wrapper first: it takes a lock directory for one of two slots, runs how-we-built-it/rebuild.sh at nice 10, and removes the lock on exit). rebuild.out (copied to my scratch folder):

```
slot 2 taken 2026-12-06T14:17:42Z
fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 matches)
stage 1 last improvement: NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847
stage 1 output sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
s24.txt 1900 distinct 1900
stage 2 output sha256 6595c04f9aea628b52f0086b2da17ef5cba7986dce52a79470c574f2b2ce15e6
no move at 1905 iter 5 time 1.546008825302124
wrote s24aug.txt 1905
stage 3 output sha256 cb3084ecd0d3777c3dd180db90f691f05ddeb0d7ac60b25601f272d0d1904345
stage 4: tid 0 iter 438390 best 1915 final 1915 tight 44 free 0 swaps 297385 imp 10 perts 4 bad 0
stage 4 output sha256 66efad3f2de838cc271d62a069d98e3ac2401f7bdb60c9b6425b5c720404aa9e
stage 5 last improvement: bestconf 7 tid 0 iter 300088 swaps 300087
stage 5 output sha256 fce9fa3936853a5cff418ed1e0d2a5ad3f4763fcd90815d78fe43979fb407b6c
input 1935 conflict_edges 7 cover 7 [30, 143, 198, 896, 1017, 1618, 1926] validout 1928
output equals the object file byte for byte (sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a)
PASS
```

It ends in PASS. Apart from the slot line, it differs from how-we-built-it/logs/rebuild-run.log only in the wall-clock time printed by stage 3 (1.546... s against 1.701... s).

### Replay sources against the originals

I diffed each `*_replay.cpp` against its file in original/ myself (`diff -u`). In all three programs the only changes are: `#include <omp.h>` removed; the `#pragma omp parallel` / `#pragma omp critical` lines removed and `tid = omp_get_thread_num()` replaced by `tid = 0`; the seconds argument replaced by an iteration count and the loop condition `omp_get_wtime()-t0 < tl` replaced by `iter < maxiter`; `time(0)` in the generator seed replaced by a start-second argument cast the same way (`(unsigned)time0`); `t0`/`omp_get_wtime()` removed and the `time` field dropped from the log lines; usage strings and argument positions adjusted for the new arguments. This matches COMMANDS.md and the package's own `*.replay.diff` files.

Can these change what is computed? The seed expressions are unchanged apart from the source of the second. The only state shared between threads in the originals is the global best (walk, mis_otf) or `bestglobal`/`found` (fixed-size search); these only decide printing and file writes, and `found` is set only on zero conflicts, which never happened in stage 5. So thread 0's trajectory in the original is the same function of its seed as the replay's single thread. Stages 1 and 4 originally ran with one thread. Stopping by iteration count instead of time only truncates the run: stage 1's output file is written at the improvement at iteration 1696699 and the replay stops at exactly that iteration; stage 4's output is the best code (1915 from iteration 366), the same whether the run stops at 438390 iterations by count or by clock; stage 5's `.best` file is written at the improvement at iteration 300088, where the replay stops.

### Dependence on published data

rebuild.sh downloads one file, https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H, and checks its sha256. Everything else is in the package: the three replay sources, the Python scripts, and the seeds, start seconds (1796129326, 1796416484, 1796417993), iteration counts and settings written as literal arguments in rebuild.sh. COMMANDS.md says that the start seconds of stages 4 and 5 were recovered by search over a window of seconds, since the original programs did not print them. That is disclosed, and the agreement of the full improvement logs below (exact iteration and swap counts across hundreds of thousands of iterations) is what ties the recovered seconds to the original runs.

### Replay output against the original logs

I ran the stages again in my own copy on the same machine, through the same slot wrapper, with a copy of rebuild.sh changed only to keep the intermediate files and logs in a work folder and to copy my own downloaded start file instead of fetching it again. That run also ended in PASS with identical stage sha256 values. I then compared the logs (dropping the `time` fields from the original lines):

- Stage 1: all 84 `NEWBEST` lines of logs/stage1-original-run.log are identical to the replay's (first `NEWBEST 7801 tid 0 iter 65022 ...`, last `NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847`). The original continued to iteration 1731397 without improving.
- Stage 3: I ran degree1_augment.py on my own machine on the replayed s24.txt; its five `replace blocker index ...` / `iter k size ...` lines are identical to logs/stage3-original-run.log, and its output equals the replay's s24aug.txt.
- Stage 4: the ten `newbest` lines (1906 at iteration 1 to 1915 at iteration 366) and the final line `tid 0 iter 438390 best 1915 final 1915 tight 44 free 0 swaps 297385 imp 10 perts 4 bad 0` are identical.
- Stage 5: all 31 `bestconf ... tid 0` lines of the original are present in the replay with the same iteration and swap counts; the replay prints one more line, `bestconf 24 tid 0 iter 3786 swaps 3785`, which the original's thread 0 did not print because thread 2 had already printed 24 at its iteration 2683. This is the difference that COMMANDS.md describes. The replay's `clusterfill groups 30 largest 4` line equals the first of the original's three such lines (one per thread).

### Honesty of the final comparison

rebuild.sh compares the stage 6 output with object/A-24-4-5-1928words.txt using `cmp -s` on the whole file (comment line included), and checks each stage's output against a recorded sha256 before going on. I also ran extract_valid_from_conf.py on my own machine on the replayed `f1935.txt.best`; its output equals the object file byte for byte (`cmp`), and the replay's out.txt has sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a.

## 4. Published inputs and word overlaps

One curl request per file (my scratch folder):

| file | HTTP | Last-Modified | sha256 |
|---|---|---|---|
| https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H | 200 | Mon, 09 Nov 2026 17:58:39 GMT | b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e |
| https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1926H | 200 | Sat, 28 Nov 2026 21:54:52 GMT | d98acf1ff7dd760b866f07ac6416b7c5ebac6b096fcf22b20da2383d199b656a |

The 7800H sha256 equals the value in rebuild.sh. I decoded both files with my own decoder (bit i of the hexadecimal value as character i). My decode of the 7800-word file equals, row for row, the start.txt produced by parse_hfile.py in the replay. My own shortening of the replayed stage 1 output (words with a 1 at coordinate 18, that coordinate deleted, sorted) equals s24.txt byte for byte. My checker accepts the decoded hosted 1926-word code as a valid (24,4,5) code (1926 words, minimum distance 4).

Words of the object (1928) also present in each code, counted with my own script:

| code | words | common with object |
|---|---|---|
| hosted 7800-word A(25,4,6) code, shortened by me at coordinate 18 | 1872 | 1512 |
| stage 1 output (7891 words) shortened at coordinate 18, s24.txt | 1900 | 1600 |
| stage 3 output, s24aug.txt | 1905 | 1605 |
| stage 4 output, m1915.txt | 1915 | 1618 |
| stage 5 output, f1935.txt.best | 1935 | 1928 |
| stage 6 output, out.txt | 1928 | 1928 |
| hosted a24.4.5.1926H (bit i = coordinate i) | 1926 | 66 |
| hosted a24.4.5.1926H (reversed bit order, as a cross-check) | 1926 | 57 |

README.md states 1600 shared with the 1900-word shortened code and 66 with the hosted 1926-word code; both agree. The 66 shared words are fewer than a random code of this size would share on average (1928 * 1926 / C(24,5) = 1928 * 1926 / 42504 = 87.36), which is consistent with the README's statement that the object was not built from the hosted 1926-word code. The rebuild path does not read that file at all.

## Problems found

none. Two notes that do not affect the verdict: the start seconds of stages 4 and 5 were recovered after the fact rather than logged at run time (disclosed in COMMANDS.md and confirmed by the exact agreement of the improvement logs), and the replay of stage 5 reproduces only thread 0 of a three-thread run (disclosed; the other threads cannot affect thread 0's trajectory).

## Reasoning

The object is exactly what README.md says: 1928 distinct weight-5 words of length 24 with minimum distance 4, sha256 16fb39ef.... It beats the table's lower bound 1926 for A(24,4,5) (same page version as the claimant's fetch) and stays below the Johnson bound 2011. The required replay, started through the wrapper on a Linux x86-64 machine with GCC 14.2.0 and libstdc++, ends in PASS with the final output equal to the object byte for byte, and my second run with kept intermediates gives the same hashes and logs that agree line for line with the original runs. The replay sources differ from the originals only as stated, and the differences do not change what thread 0 computes. The only downloaded input matches its recorded sha256.

pass: true
