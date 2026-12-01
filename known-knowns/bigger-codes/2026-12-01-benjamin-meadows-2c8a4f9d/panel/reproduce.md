# REPRODUCE verdict: constant-weight-codes, cell A(26,8,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:47:20Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`) from the definition before reading verify-it-yourself/. It reads object/A-26-8-11-2049words.txt, skips the `#` header line, requires every other line to be 26 characters of 0/1, converts each to a Python int, checks popcount == 11, distinctness, and the popcount of x XOR y for every pair (no sampling).

Output:

```
sha256 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3
header lines 1
words 2049 bad lines/weights 0
distinct 2049
pairs 2098176 expected 2098176
histogram 8:260517 10:179364 12:847744 14:449580 16:285878 18:70994 20:3837 22:262
min distance 8
OK
```

`shasum -a 256` gives the same hash. Word count, sha256, the minimum distance and the full distance histogram all match README.md and RUN_IT_YOURSELF.md exactly. After my own check I read verify-it-yourself/check_cw.py and ran verify-it-yourself/run_checks.sh. It ended in PASS, and its three planted-bug copies were each rejected.

## 2. Table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T05:10:01Z:

- HTTP status 200
- Date: Tue, 01 Dec 2026 05:10:01 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741
- body sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

This is the same Last-Modified and sha256 as in the-record-we-beat/RECORD.md.

In the section "Bounds on A(n,8,w)", the columns run w = 5..14. Row n = 26 holds, in order, the cells for w = 5..13. The w = 11 cell in the page source reads:

```
<td><a href="cwc/d8/a26.8.11.2044H">2044</a><sup>Ol</sup>-5208<sup>KT</sup></td>
```

So the lower bound is 2044 and the upper bound is 5208. The table only lists w up to 13 for n = 26, so the mirror cell A(26,8,15) is not printed separately; it is the same cell by complement. With d = 8 an upper bound is printed, so no Johnson bound computation was needed. 2044 < 2049 <= 5208 holds, a margin of 5.

## 3. Rebuild

The package was copied unchanged (object sha256 re-checked there: 2c8a4f9d...) to a Linux x86-64 machine. I started the replay with the shared slot wrapper, which runs how-we-built-it/rebuild.sh at nice 10. The compiler was c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, i.e. GCC 13.3, flags `-O2 -mpopcnt -std=c++17` as set by rebuild.sh. The architecture was x86_64, with Python 3.12.3. The full rebuild.out (copied to my scratch folder):

```
waiting for a free slot
slot 1 acquired
seed sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148
start words: 1722
step 1: size 2045, random seed 5019: RESULT FOUND pen 0 steps 32475879 restarts 4 cpu 922.7
step 2: size 2046, random seed 1001: RESULT FOUND pen 0 steps 406149 restarts 0 cpu 15.2
step 3: size 2047, random seed 1001: RESULT FOUND pen 0 steps 274964 restarts 0 cpu 11.8
step 4: size 2048, random seed 1001: RESULT FOUND pen 0 steps 577855 restarts 0 cpu 20.0
step 5: size 2049, random seed 1001: RESULT FOUND pen 0 steps 488607 restarts 0 cpu 17.7
search output equals the object (without its first line), byte for byte
PASS
```

Every step's iteration count matches how-we-built-it/chain.tsv and how-we-built-it/logs/original-runs.tsv. Only the CPU times differ, and those do not affect the result. The replay ends in PASS.

What the replay depends on, from reading the files:

- **how-we-built-it/rebuild.sh** downloads only the published start code and refuses to continue unless its sha256 is 91777ed1.... It then converts it with `seed_to_rows.py ... 25 lengthen 0` and compiles cwbst.cpp from the package. It runs the five steps with the seeds and tabu settings in chain.tsv; each run's output file is the next run's start file. Finally it compares `grep -v '^#' object/...` with the last output using `cmp`. The object has exactly one `#` line, its first, so this is an honest byte-for-byte comparison of the object without its first line.
- **how-we-built-it/seed_to_rows.py** decodes the `$BASE=16` file in file order, with words padded to 25 binary digits, and appends a 0 to every word for `lengthen 0`. It applies no other transformation.
- **how-we-built-it/cwbst.cpp** reads only the start file and its command-line arguments. It contains no embedded code words. All randomness comes from `std::mt19937` seeded with the given seed. The padding words come from a random sample drawn by a second generator seeded from the first, because C(26,11)·basem exceeds the full-enumeration limit. Restarts re-read the start file. The CPU limit (3600 s in the replay) only decides whether a run stops before success; it is checked every 1024 steps and does not alter the search path. Before writing its output, the program re-checks that the penalty is 0.

The replay therefore depends only on the published start code (lengthened by a 0), the recorded seeds and the recorded settings.

## 4. Start code and overlap

I fetched https://aeb.win.tue.nl/codes/cwc/d8/a25.8.11.1722H once with curl at 2026-12-01T05:10:16Z:

- HTTP 200
- Last-Modified: Sun, 02 Aug 2026 11:05:43 GMT
- Content-Length: 13785
- sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148

This sha256 equals SEED_SHA in how-we-built-it/rebuild.sh.

My own script (overlap.py in my scratch folder) parses the `$BASE=16` lines and appends a 0 as the 26th digit, giving 1722 distinct words of weight 11 with minimum distance 8. It then intersects them with the object. The output:

```
start words 1722 distinct 1722
start min distance (lengthened) 8
object words 2049
object words also in lengthened start code 1672
```

1672 shared words matches README.md.

## Problems found

None. One packaging note that does not affect the result: the package's files and folders are read-only, so a plain `tar` copy cannot be extracted on the remote side. I copied a writable duplicate of the package (identical contents) instead.

## Reasoning

The object is exactly what README.md describes: same hash, 2049 distinct words of length 26 and weight 11, minimum distance 8 over all pairs, and the same histogram. It is strictly above the current table lower bound 2044 and below the upper bound 5208 on a page fetched today. It shares 1672 words with the published A(25,8,11) start code lengthened by a 0. An independent replay on a different machine and compiler build, using only the published start code and the recorded seeds and settings, reproduced every step count and the object byte for byte.

pass: true
