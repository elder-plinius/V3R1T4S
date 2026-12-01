# REPRODUCE verdict: constant-weight-codes, cell A(31,14,14)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:13:10Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before opening verify-it-yourself/. It reads each non-`#` line, requires 31 characters from {0,1}, stores the word as a Python int, checks weight 14 by popcount, checks distinctness, and computes the distance of every pair (no sampling). Output on object/A-31-14-14-75words.txt:

```
sha256 b2febc74f97e8de2741e56c428e7cff314a6418e41c623fe9c9c0ef4d274d302
header lines 1 body lines 75
words 75 distinct 75
pairs 2775 expected 2775
histogram 14:1971 16:222 18:135 20:420 26:1 28:26
min distance 14
RESULT OK
```

`shasum -a 256` gives the same hash. Word count 75, minimum distance 14 and the distance histogram all equal README.md and RUN_IT_YOURSELF.md. After my own check I read verify-it-yourself/check_cw.py and run_checks.sh; they test the same properties and the bounds 66 < M <= 167.

## 2. The table cell

One curl request, 2026-12-01T05:09:10Z (from `date -u`):

- HTTP status 200 (`curl -w '%{http_code}'`)
- Date: Tue, 01 Dec 2026 05:09:10 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- ETag: "1feb5-6618154ef9d4e"
- Content-Length: 130741
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

This is the same page (same sha256, Last-Modified and ETag) as the one recorded in the-record-we-beat/RECORD.md.

Section "Bounds on A(n,14,w)": the header columns are w = 8..16; row n = 31 has eight cells for w = 8..15. The w = 14 cell, read from the source:

```
<td><a href="cwc/d14/i31.14">66</a><sup>c</sup>-167<sup>L</sup></td>
```

Lower bound 66, upper bound 167. The mirror cell A(31,14,17) is not printed (the row stops at w = 15). Check: 66 < 75 <= 167 holds. d = 14, so the table prints an upper bound and no Johnson-bound computation was needed.

## 3. Rebuild

I copied the package into my scratch folder and ran, from the copy, `nice -n 15 sh how-we-built-it/rebuild.sh` once. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; architecture arm64 (so the script compiled with `-O2 -std=c++17` and no `-mpopcnt`). Output:

```
seed sha256 892ec73137a83c55a5265dc7e029a9a5bc4becbc004905b2e401afe3edcc6722
start words: 46
step 1: size 67, random seed 5003: RESULT FOUND pen 0 steps 70243170 restarts 67 cpu 141.4
step 2: size 68, random seed 1001: RESULT FOUND pen 0 steps 354 restarts 0 cpu 0.2
step 3: size 69, random seed 1001: RESULT FOUND pen 0 steps 3 restarts 0 cpu 0.2
step 4: size 70, random seed 1001: RESULT FOUND pen 0 steps 16 restarts 0 cpu 0.2
step 5: size 71, random seed 1001: RESULT FOUND pen 0 steps 562 restarts 0 cpu 0.2
step 6: size 72, random seed 1001: RESULT FOUND pen 0 steps 140 restarts 0 cpu 0.2
step 7: size 73, random seed 1001: RESULT FOUND pen 0 steps 411 restarts 0 cpu 0.2
step 8: size 74, random seed 1001: RESULT FOUND pen 0 steps 377 restarts 0 cpu 0.2
step 9: size 75, random seed 1001: RESULT FOUND pen 0 steps 512 restarts 0 cpu 0.2
search output equals the object (without its first line), byte for byte
PASS
nice -n 15 sh how-we-built-it/rebuild.sh  143.13s user 1.14s system 85% cpu 2:48.87 total
```

It ends in PASS, exit code 0. The step counts match how-we-built-it/chain.tsv and logs/original-runs.tsv for every step. The original runs were on Linux x86-64 with -O3 -march=native, so this replay on arm64 with -O2 also shows the result does not depend on platform or optimisation level.

What the replay depends on (from reading how-we-built-it/cwbst.cpp, seed_to_rows.py, chain.tsv, rebuild.sh):

- cwbst.cpp has no embedded code words. Its only data input is the start file given on the command line (argument 8), re-read on each restart. Everything else comes from the arguments (n, w, d, size, seed, CPU limit, tabu settings). Randomness is std::mt19937 seeded from the argument; the padding-word sample uses its own mt19937 seeded from the main stream. Because C(31,14) is above the program's 5e7 limit for exhaustive padding, it takes the sampling branch, which is also seeded. The CPU-time limit only decides when to stop, not which moves are made.
- seed_to_rows.py with `30 lengthen 1` only parses the 0/1 rows of the downloaded file and appends "1" to each word. No other data is added.
- rebuild.sh downloads the start code, refuses it unless its sha256 matches, chains the 9 runs from chain.tsv (each run's output is the next run's start file) and requires each run to end with the recorded step count.
- The final comparison is honest: `grep -v '^#' object/A-31-14-14-75words.txt | cmp -s - "$prev"`, which compares the search output byte for byte with the object minus its single `#` description line (my checker confirms the object has exactly one header line). Any difference makes it print FAIL.

## 4. Start code and derivation

One curl request to https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46 at 2026-12-01T05:09:35Z: HTTP 200, Date Tue, 01 Dec 2026 05:09:36 GMT, Last-Modified Sun, 02 Aug 2026 11:05:45 GMT, Content-Length 1426, sha256 892ec73137a83c55a5265dc7e029a9a5bc4becbc004905b2e401afe3edcc6722. That equals SEED_SHA in how-we-built-it/rebuild.sh.

My own script (overlap.py in my scratch folder) parsed the file, appended "1" to every word as README.md states, and matched the result against the object:

```
start words 46 lengths [30] weights [13]
start code min distance 14
object words 75 shared with lengthened start 8 object indices [3, 22, 37, 45, 46, 51, 59, 65]
shared with start+'0' 0
```

8 of the 75 object words are lengthened start words, as README.md says ("shares 8 of its 75 words with the start code"). The start code itself is a valid 46-word (30,14,13) code.

## Problems found

none. Two small notes: the CPU times differ from the recorded ones (141.4 s here against 206.0 s in logs/rebuild-run.log and 324.1 s in the original), which is expected on different hardware and does not affect the result. The comparison with arXiv:2608.13906 and arXiv:2607.19550 that the success criterion requires is not part of this role and I did not check it.

## Reasoning

The object is exactly what README.md says: 75 distinct weight-14 words of length 31, minimum distance 14, with the stated sha256 and distance histogram. It lies strictly above the table's lower bound 66 and within its upper bound 167 on the page fetched today, which is identical to the claimant's snapshot. The rebuild uses only the published start code (hash-checked), a documented lengthening, recorded seeds and settings, and a program with no hidden data. It reproduces the object byte for byte on a different architecture and compiler. The start-code overlap (8 words) matches the claim.

pass: true
