# REPRODUCE verdict: constant-weight-codes, cell A(28,4,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:51:09Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder) from the definition before I opened verify-it-yourself/. It reads object/A-28-4-6-15985words.txt, skips the one `#` line, requires every other line to be exactly 28 characters from {0,1}, stores each word as a Python int, asserts weight 6 by popcount, checks distinctness, and computes popcount(x ^ y) for every pair (no sampling). Run with `/opt/homebrew/bin/python3 -I`. Output:

```
sha256 f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9
header lines 1 data lines 15985
words 15985 distinct 15985
pairs 127752120 expected 127752120
histogram 4:1286613 6:10295006 8:37324171 10:53535541 12:25310789
min distance 4
OK
```

The sha256, word count (15985), pair count, minimum distance (4) and the full distance histogram all match README.md and RUN_IT_YOURSELF.md exactly. I read verify-it-yourself/check_cw.py only after this. It does the same all-pairs check.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, with headers and body saved in my scratch folder:

- HTTP status 200, fetched 2026-11-28T18:19:03Z
- Date: Sat, 28 Nov 2026 18:19:02 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (file size 130606 bytes)
- ETag "1fe2e-6614965db526b"
- sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

This is byte-identical to the page recorded in the-record-we-beat/RECORD.md (same sha256 and Last-Modified). I read the page source myself. Section "Bounds on A(n,4,w)" says "For now, lower bounds only. Optimum values are indicated by a dot." Its columns run w = 3..15. In row 28 the fourth data cell (w = 6) is:

```
<td><a href="cwc/d4/i28.6">15288</a><sup>g</sup></td>
```

The lower bound is 15288, with no dot. The mirror cell A(28,4,22) is not printed, because the table lists w up to n/2 only. Because d = 4 prints no upper bound, I computed the Johnson bound myself (johnson.py in my scratch folder, minimum over both Johnson recursions, with A(n,4,2) = floor(n/2)). Result: A(28,4,6) <= 16380. So 15288 < 15985 <= 16380 holds, a margin of 697. Comparison with the arXiv papers named in the criterion belongs to another role and was not part of my checks.

## 3. Rebuild

I copied the package to a Linux x86-64 machine and ran `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` from the package folder, starting 2026-11-28T17:56:15Z. The compiler was g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, invoked as `c++ -O2 -mpopcnt -std=c++17`, with Python 3.12.3. The machine was shared and heavily loaded. A copy of rebuild.out (701 lines, sha256 ddc915f74197985ae51be9d6fea620e48f150736dbff8c758d3231c1c5aee336) is in my scratch folder. Its first and last lines:

```
seed sha256 d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a
start words: 12580
step 1: size 15289, random seed 1003: RESULT FOUND pen 0 steps 2165 restarts 0 cpu 5.1
...
step 696: size 15984, random seed 1006: RESULT FOUND pen 0 steps 70804 restarts 0 cpu 19.3
step 697: size 15985, random seed 1009: RESULT FOUND pen 0 steps 6141 restarts 0 cpu 6.0
search output equals the object (without its first line), byte for byte
PASS
```

All 697 steps ended in RESULT FOUND with the step count recorded in chain.tsv (rebuild.sh stops on any mismatch). The CPU times printed per step sum to 3161.9 s, against 4833 s in the original. The output ends in PASS.

What I read in how-we-built-it/:

- **Inputs.** rebuild.sh downloads only the start code and checks its sha256. seed_to_rows.py converts the `$BASE=16` hex words to 27-bit rows in file order and appends a 0 (`lengthen 0`), with no other change. Every step's start file is the previous step's output.
- **Determinism.** cwbst.cpp draws all randomness from std::mt19937 seeded by the command-line seed; it does not seed from time. The padding words come from a sub-generator seeded from the main stream. With C(28,6)·basem > 4e9 the program takes its random-sample branch, which is also deterministic. CPU time is consulted only to stop a run, so the replay's 3600 s limit (the original used 120 s) does not change the path of a run that succeeds.
- **Settings.** chain.tsv (697 rows) matches logs/original-runs.tsv row for row in size, seed and step count, with 0 mismatches. The sizes are consecutive. The tabu settings follow the seed-parity rule stated in COMMANDS.md, with 0 violations.
- **Comparison.** The final comparison is `grep -v '^#' object/... | cmp -s - final_output`. The object has exactly one `#` line, so this is an honest byte-for-byte comparison against the object without its first line.

## 4. Start code and overlap

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d4/a27.4.6.12580H:

- HTTP status 200, Date Sat, 28 Nov 2026 18:19:41 GMT
- Last-Modified Wed, 25 Nov 2026 21:35:20 GMT
- Content-Length 100649
- sha256 d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a

This sha256 equals SEED_SHA in how-we-built-it/rebuild.sh. My own derivation (overlap.py in my scratch folder) parses the hex words, pads each to 27 bits, asserts weight 6 and appends a 0. Output:

```
start words 12580 distinct 12580
object words 15985 in start code 12485 not in start 3500
```

The overlap of 12485 matches README.md.

## Problems found

Two minor documentation inaccuracies. Neither affects the object or the replay:

- **Missing replay log.** how-we-built-it/COMMANDS.md says `logs/rebuild-run.log` holds the output of one replay, but the file is absent. RUN_IT_YOURSELF.md shows "(not yet run)" for the replay output.
- **"Least shortfall" wording.** README.md says the first run adds "2709 words of least distance shortfall". For this size, cwbst.cpp chooses those words from a seeded random sample of weight-6 words, not from all of them, so "least" means least among the sample.

## Reasoning

- **Object.** My own all-pairs check confirms that the object is a valid code: 15985 distinct weight-6 words of length 28 with minimum distance 4.
- **Bounds.** The size is strictly above the table's lower bound (15288) in today's fetch of the page, and not above the Johnson bound (16380).
- **Rebuild.** The rebuild depends only on the published start code (sha256 verified, derived by lengthening with a 0) and the recorded seeds and settings. It reproduced the object byte for byte on a different machine with a different compiler setup, ending in PASS.

pass: true
