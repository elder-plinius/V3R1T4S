# REPRODUCE verdict: constant-weight-codes, cell A(30,10,10)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T01:50:36Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) before reading verify-it-yourself/. It reads every non-`#` line of object/A-30-10-10-377words.txt as a Python int, checks length 30, alphabet {0,1}, weight 10, distinctness, and the Hamming distance of every pair (no sampling). Output:

```
sha256 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726
header lines 1 first line is header True
trailing newline True empty lines inside 0
words 377 distinct 377
pairs 70876
histogram 10:14656 12:20258 14:13406 16:18131 18:4267 20:158
min distance 10
OK
```

The sha256, word count (377), pair count (70876), minimum distance (10) and distance histogram all match README.md and RUN_IT_YOURSELF.md exactly. I read verify-it-yourself/check_cw.py afterwards; it checks the same properties and its stated expected output agrees with mine.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T00:16:48Z (headers and body in my scratch folder):

- HTTP status 200
- Date: Fri, 04 Dec 2026 00:16:48 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004
- sha256 of the body: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 (identical to the hash in the-record-we-beat/RECORD.md, so the page is unchanged since the claimant's fetch)

Section "Bounds on A(n,10,w)", row n = 30, column w = 10, from the page source:

```
<td><a href="cwc/d10/a30.10.10.373H">373</a><sup>Cha</sup>-1569</td>
```

Lower bound 373, upper bound 1569. The table's columns for d = 10 run w = 6..16 (w <= n/2), so the mirror cell A(30,10,20) is not printed separately; it is the same cell. Check: 373 < 377 <= 1569 holds (margin 4). d = 10, so the Johnson-bound computation for d = 4 does not apply.

## 3. Rebuild

Package copied unchanged to a Linux x86-64 machine (the object's sha256 there was the same 657160c2... value) and started through the required slot wrapper, which I read first (it only takes a lock directory, runs how-we-built-it/rebuild.sh at nice 10 and releases the lock). Compiler: GCC 14.2.0 (Debian 14.2.0-19), x86_64, flags as in rebuild.sh (`-O2 -mpopcnt -std=c++17`). Full rebuild.out (copy in my scratch folder, sha256 7ed97c6635655d6c069e4b1b1d845899e262bda8082b3d5aeec9d774d426d74a):

```
slot 1 taken 2026-12-04T00:16:32Z
seed sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992
start words: 373
step 1: size 374, random seed 5032: RESULT FOUND pen 0 steps 203700517 restarts 0 cpu 2751.3
step 2: size 375, random seed 5014: RESULT FOUND pen 0 steps 81275489 restarts 0 cpu 773.3
step 3: size 376, random seed 1001: RESULT FOUND pen 0 steps 3614000 restarts 3 cpu 38.0
step 4: size 377, random seed 1009: RESULT FOUND pen 0 steps 9987921 restarts 9 cpu 100.6
search output equals the object (without its first line), byte for byte
PASS
```

Every step's step count equals the one in how-we-built-it/chain.tsv, and the run ends in PASS.

Reading of how-we-built-it/:

- rebuild.sh downloads only the start code, checks its sha256 against b07c8820..., converts it with seed_to_rows.py with no lengthening or shortening (`seed_to_rows.py FILE 30`), compiles cwbst.cpp, and replays the four rows of chain.tsv with exactly the seeds and tabu settings listed there (n w d = 30 10 10, cap 3600 CPU s). Each step's input is the previous step's output; no other file, network resource or time-dependent value is used.
- cwbst.cpp is deterministic for a given seed and start file: the only randomness is `std::mt19937` seeded from the command line, used through `rng() % k` (std::mt19937 output is fixed by the C++ standard; no implementation-defined distributions are used). The padding word comes from a 2,000,000-word random sample drawn from a second mt19937 seeded from the first (C(30,10) * 373 exceeds the exhaustive-enumeration limit), and the result is checked from scratch (`check_penalty`) before writing. The CPU limit decides only whether a run stops early.
- The final comparison is `grep -v '^#' object/A-30-10-10-377words.txt | cmp -s - "$prev"`: byte for byte against the object without its one `#` line. It is an honest comparison.
- how-we-built-it/start-order.txt does not exist, so that check does not apply.

## 4. Start code

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H at 2026-12-04T00:16:49Z: HTTP 200, Last-Modified Tue, 10 Nov 2026 12:58:39 GMT, Content-Length 3366, sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992 (matches rebuild.sh). The file is `$BASE=16` followed by 373 hex words. My own expansion (seedcmp.py in my scratch folder: each hex value padded on the left to 30 binary digits, the derivation README.md and seed_to_rows.py state):

```
start words 373 distinct 373 max bits 30
weights Counter({10: 373})
start min distance 10
object words also in start code 243
seed_to_rows output equals my expansion in order True
```

243 of the object's 377 words are in the start code, as README.md says.

## Problems found

None that affect the claim. Two notes:

- README.md says the first run adds "1 word of least distance shortfall against them"; the program picks it from the least-penalty words of a 2,000,000-word random sample, not from all weight-10 words. The cwbst.cpp header comment says so; the README wording is loose but the replay is unaffected.
- Step 1 used 2751.3 CPU s here against the hard-coded 3600 CPU-s cap in rebuild.sh (1175.9 s in the original, 2566.6 s in the claimant's logged replay). On a slower machine the replay could hit the cap and report FAIL without the object being wrong.

## Reasoning

The object is exactly what README.md describes (sha256, size, weight, minimum distance and histogram all reproduced by my own code), it beats the current table lower bound 373 and stays under the upper bound 1569, and the replay from the published start code with the recorded seeds and settings rebuilt it byte for byte on a different machine and compiler.

pass: true
