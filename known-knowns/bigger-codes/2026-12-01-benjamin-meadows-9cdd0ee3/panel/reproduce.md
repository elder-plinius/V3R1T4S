# REPRODUCE verdict: constant-weight-codes, cell A(24,10,10)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:18Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads every non-`#` line, requires exactly 24 characters from {0,1}, converts each word to a Python int, checks popcount == 10, distinctness, and the popcount of x ^ y for every one of the M(M-1)/2 pairs (no sampling).

Output on object/A-24-10-10-76words.txt:

```
sha256 9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9
header lines 1 first line is header True
words 76 distinct 76
pairs 2850 expected 2850
histogram 10:1419 12:699 14:398 16:301 18:32 20:1
min distance 10
OK
```

`shasum -a 256` gives the same hash as in README.md and the brief. Word count 76, minimum distance 10 and the distance histogram all agree with README.md and RUN_IT_YOURSELF.md. Afterwards I read and ran the claimant's verify-it-yourself/run_checks.sh in my copy of the package. It printed the same histogram, rejected all three planted bugs and ended in `PASS`.

## 2. Table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html (started 2026-12-01T03:35:57Z):

- HTTP status 200
- Date: Tue, 01 Dec 2026 03:35:57 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (body is 130741 bytes)
- ETag "1feb5-6618154ef9d4e"
- body sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

The body sha256 is the same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

In section "Bounds on A(n,10,w)" the columns are w = 6..16. Row 24 has cells for w = 6..12 (9, 24, 39-60, 56-116, 72-170, 95-222, 123-246). The w = 10 cell in the source is:

```
<td><a href="cwc/d10/i24.10">72</a><sup>c</sup>-170<sup>KKT</sup></td>
```

Lower bound 72, upper bound 170. The table only goes up to w <= n/2, so the mirror cell A(24,10,14) is not printed and has the same value. 72 < 76 <= 170 holds. d = 10, so the upper bound is printed and the Johnson bound is not needed.

## 3. Rebuild

I copied the package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from the copy. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0 (architecture arm64, so the script added no -mpopcnt). The run took 32.00 s wall time and 27.96 s user time, and exited 0. Output:

```
seed sha256 6f4670cc8dd6acc636ca05335d709f71aa67b3ee7ff563ccaa7dadc285ec7f99
start words: 56
step 1: size 73, random seed 5003: RESULT FOUND pen 0 steps 2774178 restarts 2 cpu 3.2
step 2: size 74, random seed 1001: RESULT FOUND pen 0 steps 1145775 restarts 1 cpu 1.4
step 3: size 75, random seed 1013: RESULT FOUND pen 0 steps 2222288 restarts 2 cpu 2.8
step 4: size 76, random seed 1005: RESULT FOUND pen 0 steps 16096748 restarts 15 cpu 20.2
search output equals the object (without its first line), byte for byte
PASS
```

The step counts match chain.tsv, logs/original-runs.tsv and logs/rebuild-run.log exactly. Only the CPU seconds differ. The original runs were x86-64 with -O3 -march=native; this replay was arm64 with -O2.

What I read in how-we-built-it/:

- **rebuild.sh** downloads only the start code and checks its sha256. It derives the start code with `seed_to_rows.py ... 23 lengthen 0` and compiles cwbst.cpp. It then runs the steps in chain.tsv, feeding each step's output file in as the next step's start file. It requires the exact recorded step count and finishes with `grep -v '^#' object/... | cmp -s - final_output`. The object has exactly one `#` line, its first, so this is a byte-for-byte comparison against the object without its first line. Nothing from the object is fed into the search.
- **seed_to_rows.py** reads the `$BASE=16` file, writes each hex value as binary padded on the left to 23 digits, and appends a `0` to every word for `lengthen 0`. The script does nothing else.
- **chain.tsv** holds only step, size, random seed, tabu min/max, restart threshold and the expected step count.
- **cwbst.cpp** contains no embedded words. It reads the first s distinct weight-10 words of the start file. It pads to s words with words of least penalty against them, drawn from an exhaustive Gosper enumeration of C(24,10) = 1961256 words. All random choices come from std::mt19937 seeded from the command line. The CPU limit (3600 s) is checked only to stop a run, and the restarts reload the same start file.

The replay therefore depends only on the published start code, the derivation in seed_to_rows.py, and the recorded seeds and settings. It reproduced the object across a different architecture and compiler.

## 4. Start code and overlap

One curl request to https://aeb.win.tue.nl/codes/cwc/d10/a23.10.10.56H:

- HTTP 200
- Date: Tue, 01 Dec 2026 03:36:56 GMT
- Last-Modified: Thu, 26 Nov 2026 20:15:24 GMT
- Content-Length 401
- sha256 6f4670cc8dd6acc636ca05335d709f71aa67b3ee7ff563ccaa7dadc285ec7f99, the same as SEED_SHA in how-we-built-it/rebuild.sh

rebuild.sh itself also downloaded this file once during step 3.

My own derivation (overlap.py in my scratch folder) reads the hex lines, writes each as 23 binary digits padded on the left, checks weight 10, and appends 0. Output:

```
start words 56 distinct 56
start code min distance 10
object words 76 shared with lengthened start code 40
shared if hex were read bit-reversed 0
object words ending in 1 25
```

40 of the 76 object words are in the lengthened start code, as README.md states.

## Problems found

None. One minor note: README.md rounds the original CPU time to 82 s, and how-we-built-it/COMMANDS.md gives the exact sum, 81.6 s. The two agree.

## Reasoning

The object is exactly the file named in the claim (sha256 matches). It is a valid constant-weight code: n = 24, w = 10, 76 distinct words, minimum distance 10 over all 2850 pairs. Its size is strictly above the live table's lower bound 72 and not above the upper bound 170. The published rebuild needs only the public start code (hash-pinned) and the recorded seeds. It reproduced the object byte for byte on a different architecture and compiler, with the same step counts as the original runs. Every check in the REPRODUCE role holds. Checking arXiv:2608.13906, arXiv:2607.19550 and newer papers is outside this role, so I did not check them.

pass: true
