# REPRODUCE verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T14:04:57Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, words as Python ints, every pair, no sampling) before opening verify-it-yourself/. Output on object/A-25-4-6-7891words.txt:

```
sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
bytes 205211 ends_with_newline True
comment lines [(0, '# walk_d4_guided improved n=25 w=6 size=7891')]
bad lines (length/alphabet) 0 []
words 7891
weights {6: 7891}
distinct 7891
pairs 31129995 expected 31129995
histogram 4:502468 6:3347696 8:10259366 10:12237670 12:4782795
min distance 4
PASS
```

`shasum -a 256` gives the same sha256. Word count, minimum distance, pair count and the distance histogram all equal README.md and RUN_IT_YOURSELF.md. After my own check I read and ran verify-it-yourself/run_checks.sh (its temporary files directed to my scratch folder); its output equals verify-it-yourself/RECEIPTS.md and ends in PASS, and all three planted bugs were rejected.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T13:56:19Z:

- HTTP status 200
- Date: Fri, 04 Dec 2026 13:56:20 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004
- sha256 of the body: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 (identical to the hash in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

Section "Bounds on A(n,4,w)" ("For now, lower bounds only"), row n = 25, columns w = 3, 4, 5, 6, ...; the w = 6 cell in the page source:

```
<td><a href="cwc/d4/a25.4.6.7800H">7800</a><sup>Ad</sup></td>
```

Lower bound 7800, label Ad ("Peter Adel, email 2026-11-09 with 13 new codes."). The row stops at w = 12, so the mirror cell A(25,4,19) is not printed separately; it equals A(25,4,6) by complement. No upper bound is printed for d = 4, so I computed the recursive Johnson bound myself (johnson.py in my scratch folder, minimum of both Johnson recursions): J(25,4,6) = 8379, J(25,4,19) = 8379. So 7800 < 7891 <= 8379 holds, margin 91.

## 3. Rebuild

Compiler and architecture: g++ (Debian 14.2.0-19) 14.2.0, libstdc++, x86_64 (a Linux x86-64 machine), `-O2 -std=c++17`.

I copied the package unchanged to the remote folder (sha256 of object, rebuild.sh and walk_d4_guided_replay.cpp checked there equal to the local copies) and started the slot wrapper (I read it first: it only takes a lock directory, runs how-we-built-it/rebuild.sh at nice 10, and releases the lock). Its complete output (rebuild.out in my scratch folder):

```
slot 2 taken 2026-12-04T13:57:35Z
fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 matches)
start words: 7800
improvements logged: 84
last improvement: NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847
output equals the object file byte for byte (sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d)
PASS
```

It ends in PASS. rebuild.sh compares with `cmp -s` against the whole object file (comment line included), so the comparison is byte for byte and honest.

Source differences. My own `diff original/walk_d4_guided.cpp walk_d4_guided_replay.cpp` is byte-identical to how-we-built-it/walk_d4_guided.replay.diff. The changes are exactly those COMMANDS.md lists: `#include <omp.h>` and the three `#pragma omp` lines removed; `tid` fixed at 0; the seed `seedbase+tid*1000003+(unsigned)time(0)` becomes the same expression with `time0` from the command line; the loop `while(omp_get_wtime()-t0<tl)` becomes `while(iter<maxiter)`; the time field dropped from the NEWBEST line. None can change what is computed for a one-thread run: with one OpenMP thread the thread number is 0 and the critical sections are no-ops, the seed is the same integer if the start second is right, and the only other dependence on time was the stopping rule, which only decides how many iterations run. The program's randomness is std::mt19937 with `rng()%k` and `rng()&15` (the declared uniform_int_distribution is never used; no std::shuffle in this program), and the rest is integer arithmetic, so the output does not depend on the standard library's distribution algorithms.

Inputs of the replay: only the published start file (downloaded and hash-checked by rebuild.sh), the seed offset 17, the start second 1796129326 (`date -u -r` gives 2026-12-01T12:48:46Z; seed (17 + 1796129326) mod 2^32 = 1796129343), the iteration count 1696699 and the settings 220 / 12 / 1, matching the original command in COMMANDS.md. The start second was recovered after the fact by search (COMMANDS.md says so); it is one 32-bit seed value, and it reproduces the whole original log (below), so I see no tuning beyond picking that one second.

Original log against the replay. In my own copy I decoded the start file with my own code (identical, in the same order, to the output of how-we-built-it/parse_hfile.py), compiled the replay source and ran it to the original's full iteration count, `./walk 25 6 mystart.txt mywalk 1731397 17 1796129326 220 12 1`. I removed the `time` field from the V, NEWBEST, tid and FINALBEST lines of logs/original-run.log and diffed them against my replay log: 87 lines each, no difference. That covers all 84 improvement lines (size, iteration, sw1, force, refills) and the final line `tid 0 iter 1731397 bestlocal 7891 sw1 227502 force 121829 refills 127291 mismatch 0`, `FINALBEST 7891`. My replay's best file has sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d and `cmp` finds it identical to the object; the final file differs only in its comment line. The original log's time column cannot be checked by a replay; the counters and the object can, and they agree.

## 4. Downloads and start code

rebuild.sh downloads one file. My single curl request to https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H: HTTP 200, Last-Modified Mon, 09 Nov 2026 17:58:39 GMT, Content-Length 62409, sha256 b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e, equal to the hash in rebuild.sh. The start code is a hosted code file (no partition files, no stage 2), so I decoded it myself (overlap.py in my scratch folder): 7800 distinct words, all of weight 6, at most 25 bits, minimum distance 4 over all pairs. Words of the object also in the start code: 6454 (both with bit i of the hex value as character i, which the search program uses, and with most-significant-bit first). README.md states 6454.

## Problems found

none

## Reasoning

The object is a valid binary constant-weight code with n = 25, w = 6, d = 4 and 7891 words, checked over every pair by my own code. The table cell (unchanged since the claimant's fetch, same page hash) gives a lower bound of 7800, and 7891 does not exceed the Johnson bound 8379, which I computed myself. The rebuild runs from the published start code, the recorded seed and start second, and the stated settings. It reproduces the object byte for byte, both through the required wrapper and in my own copy, and it reproduces every counter of the original log. The replay source differs from the original only in ways that cannot change the computation for a one-thread run. Every number in README.md that falls within my role matches.

pass: true
