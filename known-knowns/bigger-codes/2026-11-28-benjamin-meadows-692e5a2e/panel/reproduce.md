# REPRODUCE verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:19:25Z

## 1. Independent check of the object

I wrote my own checker (my scratch folder, mycheck.py) from the definition before reading anything in verify-it-yourself/, and I did not use the claimant's checker. It parses the words as Python ints and checks that the first line starts with `#` and that no other line does. For every word it checks length 31, alphabet {0,1}, weight exactly 14 and distinctness. It then computes the distance of every pair (no sampling). The checker ran on object/A-31-10-14-1771words.txt with /opt/homebrew/bin/python3 -I. Output:

```
sha256 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003
words 1771 pairs 1567335 expected 1567335
min distance 10
histogram 10:132433 12:264204 14:331975 16:455341 18:258381 20:104812 22:16355 24:3104 26:379 28:351
OK
```

The sha256, word count, pair count, minimum distance and the whole histogram match README.md and RUN_IT_YOURSELF.md exactly. By complement, the same code also gives A(31,10,17) >= 1771.

## 2. Table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl, at 2026-11-28T17:56:27Z (headers and body are in my scratch folder):

- HTTP 200, Date: Sat, 28 Nov 2026 17:56:28 GMT, Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT, Content-Length: 130606
- body sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

In the section "Bounds on A(n,10,w)" the columns are w = 6..16. The row for n = 31 reads, at its 9th data cell (w = 14):

```
<td><a href="cwc/d10/a31.10.14.1539H">1539</a><sup>E</sup>-13519<sup>Po</sup></td>
```

So the lower bound is 1539 and the upper bound is 13519. The row stops at w = 15, and the mirror cell A(31,10,17) is not printed as its own cell: the table lists only w <= n/2, so the w = 14 cell already covers it. The check 1539 < 1771 <= 13519 holds, with a margin of 232. This agrees with README.md, including the Last-Modified value. Because d = 10, the table prints an upper bound and I did not need the Johnson bound. Checking the arXiv papers is outside this role, and I did not do it.

## 3. Rebuild

I copied the package to a Linux x86-64 machine. The compiler there is c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, that is GCC 13.3.0, used by rebuild.sh with -O2 -mpopcnt -std=c++17; Python is 3.12.3. I started `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` from the package folder at about 17:56 UTC, and rebuild.out was last written at 18:15:26 UTC. My first copy attempt failed to extract because the package's directories are read-only, so the script never ran then. I re-extracted with delayed directory permissions; no package file was edited. I copied rebuild.out into my scratch folder (236 lines, sha256 056a036fe411eb5e8aad504b3d23768509869b9e0191ac2f8fa99d2f7b77020d). Its first and last lines:

```
seed sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
start words: 1467
step 1: size 1540, random seed 5003: RESULT FOUND pen 0 steps 270 restarts 0 cpu 3.4
...
step 232: size 1771, random seed 1001: RESULT FOUND pen 0 steps 2000346 restarts 2 cpu 60.7
search output equals the object (without its first line), byte for byte
PASS
```

All 232 steps report RESULT FOUND with the recorded step count. The replay's CPU times add up to 1133.4 s, against 1683.1 s recorded for the original runs (logs/original-runs.tsv; the README total).

What I read in how-we-built-it/:

- rebuild.sh downloads only the start code, checks its sha256 and converts it with `seed_to_rows.py ... 30 lengthen 0`, which appends one 0 digit to each 30-bit hex word. It compiles cwbst.cpp and runs the steps of chain.tsv in order, each run's output becoming the next run's start file. Each step must end in `RESULT FOUND pen 0 steps N` with N taken from chain.tsv. At the end it runs `grep -v '^#' object/... | cmp -s - final_output`. The object file has exactly one `#` line, its first (checked by my checker), so this is an honest byte-for-byte comparison of the search output against the object without its first line.
- cwbst.cpp reads only its arguments and the start file, and its outputs come only from those inputs. The extra words for step 1 (73 of them, to reach 1540) come from a random sample drawn with an mt19937 generator seeded from the main seeded stream, because C(31,14) is too large to enumerate. Every random choice comes from std::mt19937, whose output is fixed by the C++ standard, and from modulo arithmetic. The CPU limit is checked only to stop a run, so it cannot change a run's result. Words are written and read with the same bit order (character i is bit i). The program does not read the object or any other file.
- chain.tsv against logs/original-runs.tsv: 232 rows each. Sizes run 1540..1771 in order, and size, seed and step count agree on every row (0 mismatches). The tabu settings follow the stated seed-parity rule on every row (0 violations).

The replay therefore depends only on the published start code (lengthened by a 0 column), the seeds and settings recorded in chain.tsv, and the published program.

## 4. Start code and overlap

I fetched https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H once with curl: HTTP 200, 13212 bytes, sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3, which equals SEED_SHA in how-we-built-it/rebuild.sh. My own script (my scratch folder, overlap.py) parses the `$BASE=16` lines, pads each word to 30 binary digits and appends a 0. Output:

```
start words 1467 distinct 1467
start code min distance 10
object words 1771 shared with start 1177
```

The README states that 1177 of the 1771 words are shared with the start code, and this matches.

## Problems found

None that affect the claim. Two documentation slips: how-we-built-it/COMMANDS.md refers to `logs/rebuild-run.log`, which is not in the package, and the replay-output block in RUN_IT_YOURSELF.md reads "(not yet run)".

## Reasoning

My own exhaustive check confirms the object: 1771 distinct weight-14 words of length 31 with minimum distance 10, with the sha256 and histogram stated in the README. The live table cell is 1539-13519, so 1771 is a strict improvement within the upper bound. The rebuild from the public start code with the recorded seeds reproduced the object byte for byte on GCC 13.3.0 / x86-64, and the overlap count with the start code matches the claim.

pass: true
