# REPRODUCE verdict: constant-weight-codes, cell A(22,10,9)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:19Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `python3 -I`) from the definition before I opened verify-it-yourself/. It reads each non-`#` line, checks length 22, alphabet {0,1}, converts to a Python int, checks popcount == 9, checks distinctness, and computes popcount(x ^ y) for every one of the pairs (no sampling).

Output on object/A-22-10-9-36words.txt:

```
sha256 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc
header lines 1 data lines 36
M 36 pairs 630
hist 10:464 12:76 14:73 16:3 18:14
min distance 10
PASS
```

This matches README.md and RUN_IT_YOURSELF.md exactly (sha256, 36 words, 630 pairs, distance distribution 10:464 12:76 14:73 16:3 18:14, minimum distance 10). Afterwards I read verify-it-yourself/check_cw.py and ran `sh verify-it-yourself/run_checks.sh` from my copy; it printed the same numbers, rejected all three planted bugs and ended in PASS (exit 0).

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder), fetch started 2026-12-01T03:35:53Z:

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:35:54 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (body 130741 bytes)
- ETag: "1feb5-6618154ef9d4e"
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

This is the same page (same Last-Modified, ETag and sha256) as recorded in the-record-we-beat/RECORD.md. In section "Bounds on A(n,10,w)" the column headers are w = 6..16; row n = 22 has cells for w = 6, 7, 8, 9, 10, 11. The fourth cell (w = 9) in the page source is:

```
<td><a href="cwc/d10/i22.9">35</a><sup>c</sup>-51</td>
```

Lower bound 35, upper bound 51. The mirror cell A(22,10,13) is not printed (the table lists w <= n/2 only; row 22 stops at w = 11). d = 10, so an upper bound is printed and no Johnson-bound computation is needed. Check: 35 < 36 <= 51 holds.

## 3. Rebuild

I copied the whole package into my scratch folder and from that copy ran `nice -n 15 sh how-we-built-it/rebuild.sh` once. Machine: arm64 (Apple Silicon, macOS), compiler Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0 (so no -mpopcnt; the original ran on Linux x86-64 with -O3 -march=native). Output:

```
seed sha256 9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381
start words: 27
step 1: size 36, random seed 5003: RESULT FOUND pen 0 steps 27165117 restarts 25 cpu 28.4
search output equals the object (without its first line), byte for byte
PASS
```

Exit status 0; wall time 32.62 s, user 28.85 s. The step count 27165117 equals the one in how-we-built-it/chain.tsv and logs/original-runs.tsv, so the trajectory was the same on a different architecture, compiler and optimisation level.

What I read in how-we-built-it/:

- rebuild.sh downloads only the start code, checks its sha256 against 9244457e..., converts it with `seed_to_rows.py ... 21 lengthen 0`, compiles cwbst.cpp, runs the one chain step with the arguments from chain.tsv (22 9 10 36 5003 3600 out start 5 15 1000000), requires the line `RESULT FOUND pen 0 steps 27165117 ...`, and then compares `grep -v '^#' object/A-22-10-9-36words.txt` with the search output using `cmp -s`. That is an honest byte-for-byte comparison against the object file minus its comment line; nothing from the object is fed into the search.
- seed_to_rows.py with `lengthen 0` only appends a 0 to every word, keeping the file's order; no other transformation.
- cwbst.cpp takes its inputs from the command line and the start file only. Randomness is std::mt19937 seeded from the given seed (its output sequence is fixed by the C++ standard). The padding words come from a full enumeration of the C(22,9) = 497420 weight-9 words (the enumeration branch applies since 497420 <= 5e7 and 497420 x 27 <= 4e9), choosing among those of least penalty against the 27 start words; every restart reloads the start file. The CPU limit only affects whether a run stops early. It does not read the object, the clock (except for the CPU limit) or any other file. So the replay depends only on the published start code, its lengthening by a 0 column, the recorded seed and the recorded tabu settings.

## 4. Start code and overlap

One curl request to https://aeb.win.tue.nl/codes/cwc/d10/a21.10.9.27: HTTP 200, Date Tue, 01 Dec 2026 03:37:01 GMT, Last-Modified Mon, 29 Mar 2010 11:01:56 GMT, Content-Length 595, sha256 9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381, which equals SEED_SHA in how-we-built-it/rebuild.sh and the value in RECORD.md.

My own script (overlap.py in my scratch folder) reads it as 27 words of length 21, all weight 9, distinct, minimum distance 10; appends a 0 to each (the derivation stated in README.md); and intersects with the object:

```
object words 36 shared with lengthened start code 12
object words ending in 1 13
```

12 shared words, as README.md states ("shares 12 of its 36 words with the start code").

## Problems found

None in the checks of this role. Minor: logs/rebuild-run.log shows cpu 23.4 and the original 63.2 CPU seconds; my replay took 28.4 CPU seconds. These are timing differences only and do not affect the result.

Outside this role: I did not check the arXiv papers (Echols arXiv:2608.13906, Lysenstoen arXiv:2607.19550 or newer) that the success criterion also names; that comparison belongs to another reviewer's role.

## Reasoning

The object is exactly what README.md says: 36 distinct weight-9 words of length 22 with minimum distance 10, with the stated sha256 and distance distribution. The live table cell, read from today's page source, is 35-51, so 36 is a strict improvement within the upper bound. The rebuild from the independently downloaded and hash-checked start code, on a different architecture and compiler from the original, reached the recorded step count and produced the object byte for byte. The replay depends only on the published start code, its stated lengthening, the recorded seed and settings.

pass: true
