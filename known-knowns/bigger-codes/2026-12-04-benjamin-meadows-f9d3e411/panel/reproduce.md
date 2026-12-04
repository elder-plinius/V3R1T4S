# REPRODUCE verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T14:06:38Z

## 1. The object, checked with my own code

I wrote my own checker from the definition (mycheck.py in my scratch folder) and ran it before I opened verify-it-yourself/. It reads every non-comment line, requires exactly 22 characters from {0,1}, converts each word to a Python int, checks popcount == 7, distinctness, and computes popcount(x ^ y) for every pair (no sampling).

Output on object/A-22-4-7-8348words.txt:

```
sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
comment lines 1 first line comment: True
word lines 8348 bad lines 0
distinct 8348
pairs 34840378 expected 34840378
min distance 4
histogram {4: 513974, 6: 3166851, 8: 9837367, 10: 12834306, 12: 7171698, 14: 1316182}
CHECK OK M = 8348
```

`shasum -a 256` gives the same hash. This agrees with README.md and INDEX.csv: 8348 distinct words of length 22 and weight 7, minimum distance 4, 34840378 pairs, sha256 f9d3e411... The single comment line is `# fixedsize_d4b n=22 w=7 size=8348 iter=9402`, as README.md says. After my own run I read verify-it-yourself/check_cw.py; it performs the same exact all-pairs check.

## 2. The table cell

One curl request, saved headers and body in my scratch folder (fetch started 2026-12-04T13:56:17Z):

```
http_code=200 size=131004
date: Fri, 04 Dec 2026 13:56:18 GMT
content-length: 131004
last-modified: Thu, 03 Dec 2026 01:01:20 GMT
etag: "1ffbc-661b04c34d3ef"
sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7
```

The sha256, Last-Modified, ETag and Content-Length are identical to those in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch. In section "Bounds on A(n,4,w)" ("For now, lower bounds only"), row 22 reads, in column order w = 3..11:

```
<th>22</th> <td>73.</td>
<td>385.<sup>s</sup></td>
<td>1386.<sup>s</sup></td>
<td>3927<sup>s</sup></td>
<td>8338<sup>p</sup></td>
...
```

So the w = 7 cell is `8338<sup>p</sup>`. The table lists only w up to 15 in the header and, for n = 22, only up to w = 11 (w <= n/2), so the mirror cell A(22,4,15) is not printed separately; it equals A(22,4,7) by complementation. No upper bound is printed for d = 4, so I computed the Johnson bound myself (johnson.py: the nested bound floor(22/7 floor(21/6 floor(20/5 floor(19/4 floor(18/3 floor(17/2)))))) and the minimum over both Johnson recursions):

```
nested Johnson A(22,4,7) <= 10032
min over both recursions A(22,4,7) <= 10032
```

8338 < 8348 <= 10032 holds.

## 3. Rebuild

Compiler and architecture: g++ (Debian 14.2.0-19) 14.2.0 with libstdc++, x86_64, on a Linux x86-64 machine. I copied the package there and started how-we-built-it/rebuild.sh through the required slot wrapper (I read the wrapper first: it takes a lock directory for one of two slots, runs rebuild.sh at nice 10, and removes the lock on exit). Full output (rebuild.out, sha256 3dbec222291b95508d08c562a0c579e21efa2b0333d90f6f2466cfb04190f845 in my scratch folder):

```
slot 1 taken 2026-12-04T13:57:11Z
fetched https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk (sha256 matches)
stage 1 output sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0
stage 2 last improvement: newbest 8347 thread 0 iter 5773
stage 2 output sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0
stage 3: SUCCESS tid 0 iter 9402 size 8348
output equals the object file byte for byte (sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024)
PASS
```

It ends in PASS.

### My own copy of the run (intermediates kept)

rebuild.sh deletes its temporary folder, so I ran the replay a second time myself (myrun.sh in my scratch folder, which takes a replay slot the same way and runs at nice 10). It compiles the two replay sources with `g++ -O2 -std=c++17`, uses the stage-1 file I built locally (section 4), and runs the arguments from COMMANDS.md:

```
02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0  prod22_7.txt
ils rc 0
bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0  ils.best.txt
fs rc 0
f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024  out.txt
out.txt equals object byte for byte
```

I copied out.txt back and `cmp` against object/A-22-4-7-8348words.txt reports them identical. My checker on the intermediate ils.best.txt: 8347 words, minimum distance 4.

### Replay logs against the original logs

I removed the ` time ...` fields from the original logs (the replay drops them, as COMMANDS.md says) and diffed against my replay's stderr:

- Stage 3 (logs/stage3-original-run.log against my fs.log): no difference. All lines match, including `bestconf 2 ... iter 3 swaps 2`, `bestconf 1 ... iter 64 swaps 63`, `SUCCESS tid 0 iter 9402 size 8348` and the final counters line `swaps 9401 undos 0 perturbs 0 restores 0 bucketbad 0`.
- Stage 2 (logs/stage2-original-run.log against my ils.log): all nine improvement lines match exactly (8339 at iter 761, 8340/782, 8341/1013, 8342/1146, 8343/1851, 8344/2078, 8345/2740, 8346/3036, 8347/5773). The only difference is that my replay prints two closing lines (`thread 0 iters 5773 bestlocal 8347`, `FINALBEST 8347`) that the original log lacks, because the replay stops at iteration 5773. The original log has no closing lines at all, so the original run's last iteration count is not recorded. That does not affect the output: the program writes ils.best.txt at the moment of each improvement, and the log shows no improvement after 5773.

### My diffs of replay sources against original/

I ran `diff -u` on original/ils_d4.cpp against ils_d4_replay.cpp and on original/fixedsize_d4b.cpp against fixedsize_d4b_replay.cpp. Plain `diff` output is byte-identical (`cmp`) to the packaged ils_d4.replay.diff and fixedsize_d4b.replay.diff. The changes are exactly those COMMANDS.md lists:
- `#include <omp.h>`, the `#pragma omp` lines, `omp_get_max_threads`, `omp_set_num_threads` and `omp_get_wtime` timers removed; `tid` fixed to 0.
- `time(0)` in the generator seed replaced by a start-second argument (`mt19937 rng(1234567+tid*100003+time0)` and `mt19937 rng((unsigned)SEEDBASE+0x9e3779b9u*(tid+1)+(unsigned)time0)`), with the same arithmetic as the originals.
- The wall-clock loop condition replaced by an iteration limit (`while(iter<maxiter)`, `while(iter<maxiter&&!found)`).
- ` time ...` fields dropped from log lines; usage strings and argument parsing changed accordingly.

None of these can change what the program computes in a single-thread run, given the same seed and the same number of iterations. The original runs were single-threaded: stage 2 ran with `OMP_NUM_THREADS=1`, and stage 3 with threads argument 1, with `thread 0` / `tid 0` in the logs. The one parallel loop removed in stage 3 (the adjacency build) writes disjoint rows, so its result does not depend on threading.

The Python stage-1 scripts differ from original/ only as COMMANDS.md says. construct_product.py takes a fixed term choice `{(1,6):(None,'e'),(3,4):('a','by'),(5,2):('a',None),(7,0):('a',None)}` with n1 = 10 and odd left weights instead of calling analyze_products. This matches the recorded line in logs/construct_small.log (`prod22_7.txt size 8338 terms [(1, 6, None, 'e', 924, 10), (3, 4, 'a', 'by', 5889, 10), (5, 2, 'a', None, 1512, 9), (7, 0, 'a', None, 13, 1)]`). The other changes are the import path and the partition folder (an environment variable instead of a fixed path).

### Inputs of the replay

The replay depends only on:
- the four hosted partition files (sha256-checked)
- the recorded generator inputs: stage 2 start second 1795845506 = 2026-11-28T05:58:26Z and seed 1234567 + start second; stage 3 seedbase 52712 and start second 1796151698 = 2026-12-01T19:01:38Z
- the iteration counts 5773 and the stage-3 cap 100000000 (stage 3 stops at success, iter 9402)
- the recorded settings (perturb 8; target 8348, threads 1, initlosspct 0, patience 100000, uphillpct 3)

The C++ programs read only their start file (one `ifstream` each) and contain no embedded 22-bit words.

The start seconds were recovered by search, not logged. The recovered values reproduce every improvement line, iteration and move counter of both original logs, which a wrong seed would not do. For stage 3 the seed depends only on seedbase + start second: I computed (52712 + 0x9e3779b9 + 1796151698) mod 2^32 = 155672883, and the same for (52711, 1796151699). The stated rule SEEDBASE = 1000 + (batch start second mod 100000) + 17 gives a batch start second ending in 51695, three seconds before the program's start second (ending in 51698). That fits a seed taken after input reading and the 1.2 s adjacency build, and the batch log's 3.3 s elapsed for this run.

The final comparison in rebuild.sh is `cmp -s` of the whole output file against object/A-22-4-7-8348words.txt, so it is byte for byte, comment line included. My own `cmp` gives the same result.

## 4. Published inputs and start code

One curl request per file (started 2026-12-04T13:58:30Z), all HTTP 200:

```
part10.3/a.pk  size=121  3cd5c57010157ee5a4a09082586f1fa7ea03a2471e9ba8a1a316531a9dd2d166
part10.5/a.pk  size=256  c3a387c619dcebba85ee6b65b8a9625c93268bbd08cde4f278d58ab0d6a0a405
part12.4/by.pk size=502  a370052d089efc2748fd3821e85cf19d7ce224fe2619184b67cdd45814e396e1
part12.6/e.pk  size=936  20b5cdc516cd380f4487e2b40dd54c50a72a11da4700e88951bac86b7c3ef4ae
```

All four match the hashes in how-we-built-it/rebuild.sh.

The start code is built from these hosted partition files, not from a hosted code file. I rebuilt it locally (how-we-built-it/construct_product.py with the partition folder set to my downloaded copies, output in my scratch folder). Result: 8338 words, sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0, equal to the hash recorded in COMMANDS.md and rebuild.sh. My own checker gives 8338 distinct weight-7 words and minimum distance 4.

I also checked it with my own decoder of the .pk format (mypk.py). The decoder verifies that every class of each partition file has internal distance >= 4. It recomputes the aligned product sizes per term (924, 5889, 1512, 13, total 8338, matching the log). It confirms that the start file has exactly those numbers of words per (left weight, right weight) split and that each left class is joined with exactly one right class.

Overlap with the object (overlap.py, my own code):

```
prod22_7.txt size 8338 shared with object 8060
ils.best.txt size 8347 shared with object 8090
```

Both agree with README.md (8060 shared with the 8338-word start code, 8090 with the 8347-word stage-2 code).

## Problems found

None that affect the claim. The original stage-2 log has no closing summary lines, so the length of the original stage-2 run after its last improvement is not recorded. This does not matter for the output.

## Reasoning

- The object is a valid constant-weight code with 8348 words, length 22, weight 7 and minimum distance 4, checked exhaustively with my own code.
- 8348 exceeds the table's lower bound 8338 on the page as served today (identical bytes to the claimant's fetch) and does not exceed the Johnson bound 10032.
- The construction rebuilds byte for byte from Brouwer's published partition files, the recorded seeds and the iteration counts. The replay sources differ from the originals only in ways that cannot change a single-thread computation.
- The replay prints the same improvement lines as the original logs.
- The arXiv comparisons named in the criterion (Echols, Lysenstoen, newer papers) are outside the REPRODUCE role and were not checked here.

pass: true
