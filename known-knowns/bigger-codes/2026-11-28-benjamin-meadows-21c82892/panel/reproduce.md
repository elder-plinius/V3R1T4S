# REPRODUCE verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:43:42Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python 3 standard library) from the definition before reading verify-it-yourself/. It reads every non-comment line, requires exactly 24 characters from {0,1}, stores each word as a Python int, and checks the weight, distinctness and the Hamming distance of every pair, with no sampling.

Output on object/A-24-4-5-1926words.txt:

```
sha256 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854
words 1926
wrong-weight words 0
distinct 1926
pairs 1853775 expected 1853775
histogram 4:82761 6:415257 8:849126 10:506631
min distance 4
OK
```

The sha256, word count, pair count, histogram and minimum distance all equal the figures in README.md and RUN_IT_YOURSELF.md. The file has one `#` description line followed by 1926 word lines.

## 2. The table cell

One curl request for https://aeb.win.tue.nl/codes/Andw.html at 2026-11-28T17:56:32Z (headers and body saved in my scratch folder):

- HTTP status 200
- Date: Sat, 28 Nov 2026 17:56:33 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606
- body sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189, identical to the hash in the-record-we-beat/RECORD.md.

In section "Bounds on A(n,4,w)" ("For now, lower bounds only. Optimum values are indicated by a dot."), row n = 24, column w = 5 reads:

```
<td><a href="cwc/d4/a24.4.5.1923H">1923</a><sup>Di</sup></td>
```

The lower bound is 1923 and there is no optimality dot. The table's columns run from w = 3 to w = 15, so the mirror cell A(24,4,19) is not printed separately; by complement symmetry its value is the same cell. The separate subtable "Bounds on A(n,4,5)" starts at n = 29, so it has no entry for n = 24.

For d = 4 the table prints no upper bounds, so I computed the Johnson bound with my own script (johnson.py). It takes the minimum of floor(n/w · A(n-1,d,w-1)) and floor(n/(n-w) · A(n-1,d,w)), with A = 1 when 2w < d. Result: A(24,4,5) <= 2011 and A(24,4,19) <= 2011. By hand: 21·1/2 → 10, 22·10/3 → 73, 23·73/4 → 419, 24·419/5 → 2011.

Result: 1923 < 1926 <= 2011 holds.

## 3. Rebuild

I copied the package to a Linux x86-64 machine (compiler: c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0; architecture x86_64). From the package folder I ran `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` and polled until it ended. The script compiles with -O2 -std=c++17 -mpopcnt. Before the run, the sha256 of the copied object, cwbst.cpp, rebuild.sh, chain.tsv and seed_to_rows.py on that machine matched the package. The machine was heavily loaded by other work, which explains the higher CPU times; the CPU-second limit decides only whether a run stops early, never the result.

Full rebuild.out (copy in my scratch folder, sha256 2606e74ec3ce3e704e59ea6d59bba978b9a056cfe22bcd0098c773f5d83336a7):

```
seed sha256 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462
start words: 1923
step 1: size 1924, random seed 5004: RESULT FOUND pen 0 steps 61389265 restarts 0 cpu 1370.7
step 2: size 1925, random seed 5009: RESULT FOUND pen 0 steps 56800153 restarts 2150 cpu 1330.3
step 3: size 1926, random seed 1001: RESULT FOUND pen 0 steps 471760 restarts 9 cpu 10.9
search output equals the object (without its first line), byte for byte
PASS
```

All three step counts equal the ones recorded in how-we-built-it/chain.tsv and logs/original-runs.tsv. The replay ends in PASS.

### What the replay depends on (from reading how-we-built-it/)

- rebuild.sh downloads only the hosted start code, refuses to continue unless its sha256 is 2364a84b…6462, converts it with seed_to_rows.py with no lengthen or shorten argument (the plain `CODE_FILE 24` form, i.e. a hex-to-binary expansion padded to 24 digits), compiles cwbst.cpp, and runs the three rows of chain.tsv. Each step's start file is the previous step's output.
- cwbst.cpp has a single source of randomness, std::mt19937 seeded from the command line, whose output sequence is fixed by the C++ standard. The words to add come from an exhaustive Gosper enumeration of all C(24,5) words in increasing order. Floating point appears only in the CPU-time check and in a size estimate for the enumeration, so the result depends only on the start file, the seed and the tabu settings. The program checks the penalty from scratch before writing its output.
- No other inputs (no network data other than the hashed start code, no hidden files) enter the search.
- The final comparison is `grep -v '^#' object/A-24-4-5-1926words.txt | cmp -s - "$prev"`, which is byte for byte against the object without its description line. A run that does not end in "RESULT FOUND pen 0 steps" with the recorded count stops the script with FAIL. The comparison is honest.

## 4. Start code and derivation

One curl request for https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1923H at 2026-11-28T18:19:01Z:

- HTTP 200
- Date Sat, 28 Nov 2026 18:19:03 GMT
- Last-Modified Thu, 26 Nov 2026 20:15:24 GMT
- Content-Length 13470
- sha256 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462, equal to SEED_SHA in how-we-built-it/rebuild.sh.

README.md states no lengthening or shortening: the start code has the same length, 24, as the object. I read it with my own script (overlap.py): `$BASE=16`, one hex word per line, 24-bit binary expansion.

```
start words 1923 distinct 1923 all weight 5 True
start min distance 4
object words 1926 also in start code 1783 new 143 start words dropped 140
```

The 1783 shared words equal the figure in README.md.

## Claimant's checker (read after my own checks)

verify-it-yourself/check_cw.py does the same exact checks: length, alphabet, weight, distinctness, all pairs, and lb < M <= ub. Its expected output in RUN_IT_YOURSELF.md agrees with my numbers. I did not need it for any result above.

## Problems found

None that affect the claim. Two documentation gaps:
- how-we-built-it/COMMANDS.md says `logs/rebuild-run.log` holds the output of one replay, but the package contains no such file.
- RUN_IT_YOURSELF.md shows the replay output as "(not yet run)".

My rebuild.out above fills that gap.

## Reasoning

- The object is what README.md says it is: a valid A(24,4,5) code with 1926 words, strictly above the table's lower bound of 1923 and within my own Johnson bound of 2011.
- It rebuilds deterministically from the hash-checked, publicly hosted 1923-word code, the recorded seeds and the recorded settings. On a different compiler and machine from the original pool, the rebuild reproduced every recorded step count and the object byte for byte.
- The overlap with the start code matches the claim.

Comparison with arXiv papers is outside this role.

pass: true
