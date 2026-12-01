# REPRODUCE verdict: constant-weight-codes, cell A(22,10,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:13:42Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`) from the definition: each non-`#` line read as a Python int, length 22, alphabet {0,1}, popcount 11, distinctness, and popcount(x ^ y) for every one of the pairs (no sampling). I only read verify-it-yourself/check_cw.py after this.

Output on object/A-22-10-11-48words.txt:

```
sha256 e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4
header lines 1 data lines 48
words 48 distinct 48
pairs 1128
hist 10:736 12:154 14:202 16:13 18:20 20:3
min distance 10
RESULT OK
```

This matches README.md and RUN_IT_YOURSELF.md: the same sha256, 48 words, 1128 pairs, the same distance distribution, minimum distance 10. Afterwards the claimant's `sh verify-it-yourself/run_checks.sh`, run in my copy of the package, also ended in PASS, and its three planted bugs were rejected.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T05:09:11Z (from `date -u`): HTTP 200, `date: Tue, 01 Dec 2026 05:09:12 GMT`, `last-modified: Mon, 30 Nov 2026 16:59:23 GMT`, `content-length: 130741`, etag "1feb5-6618154ef9d4e", body sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. This is the same page version, byte for byte, as the one in the-record-we-beat/RECORD.md.

In the section "Bounds on A(n,10,w)" the columns run w = 6..16. In row n = 22 the sixth data cell (w = 11) reads:

```
<td><a href="cwc/d10/i22.11">46</a><sup>c</sup>-79<sup>Po</sup></td>
```

Lower bound 46 (label c: "circulant, or code with cyclic group."), upper bound 79 (Po: Sven Polak). The mirror cell A(22,10,22-11) is the same cell. Result: 46 < 48 <= 79 holds. d = 10, so the page prints an upper bound and no Johnson bound computation is needed. The start code's cell (row 23, w = 11) reads `66<sup>Di</sup>-135`, and the page's label list has "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds." That matches the credit in README.md.

## 3. Rebuild

Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0. Architecture: arm64, so rebuild.sh adds no -mpopcnt. I copied the package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from the copy (exit 0):

```
seed sha256 5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7
start words: 40
step 1: size 47, random seed 5003: RESULT FOUND pen 0 steps 72099114 restarts 52 cpu 92.2
step 2: size 48, random seed 1001: RESULT FOUND pen 0 steps 143911 restarts 0 cpu 0.2
search output equals the object (without its first line), byte for byte
PASS
real 112.31
user 92.49
sys 0.70
```

The step counts and restart counts equal the ones recorded in how-we-built-it/chain.tsv, logs/original-runs.tsv and logs/rebuild-run.log. Only the CPU times differ, as expected on different hardware. The README's "219 CPU seconds in the original" matches logs/original-runs.tsv (218.1 + 0.6).

What I found when reading how-we-built-it/:
- rebuild.sh downloads only the start code, checks its sha256, derives the start rows with `seed_to_rows.py ... 23 shorten 5 0`, compiles cwbst.cpp, and replays chain.tsv with the recorded seeds and the tabu settings 5 15 1000000. Each step's output is the next step's start file. A step only passes if its RESULT line shows the recorded step count. The final comparison is `grep -v '^#' object/A-22-10-11-48words.txt | cmp -s - "$prev"`: the object minus its one `#` header line, compared byte for byte with the search output. That is honest. The object has exactly one header line.
- seed_to_rows.py decodes the `$BASE=16` file into 23-bit words, left-padded. `shorten 5 0` keeps the words with 0 at position 5 and deletes that position. It applies no other transformation.
- cwbst.cpp has no input besides its arguments and the start file. Its randomness is std::mt19937 seeded from the argument. The padding library enumerates all C(22,11) words in increasing order (Gosper's method), so it is deterministic. unordered_set is used only for membership tests. The CPU limit is checked only to stop a run, so it cannot change a successful trajectory. Restarts reload the same start file. The output writes bit i as character i, the same mapping it uses for reading.

To make sure the comparison inside rebuild.sh was not misleading, I also replayed the search by hand. I compiled cwbst.cpp in my scratch folder (`c++ -O2 -std=c++17`), started it from my own derived start file (see section 4), ran step 1 (size 47, seed 5003) and then step 2 (size 48, seed 1001). Step 1 gave `RESULT FOUND pen 0 steps 72099114 restarts 52 cpu 87.0`, step 2 gave `RESULT FOUND pen 0 steps 143911 restarts 0 cpu 0.2`. The output kept from step 2 compared IDENTICAL with the object minus its header line under `cmp`. Both files have sha256 f27af87f473eee99e1a7e7c0abacdcdcc589ed56295dc773c1841a8216aee105, and my checker passes the output. So the replay depends only on the published start code, its shortening at position 5, the recorded seeds and the recorded settings. It also reproduces on arm64, while the original ran on x86-64.

## 4. Start code and derivation

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d10/a23.10.11.66H: HTTP 200, `date: Tue, 01 Dec 2026 05:11:34 GMT`, `last-modified: Thu, 26 Nov 2026 20:15:24 GMT`, `content-length: 471`, sha256 5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7. This equals SEED_SHA in how-we-built-it/rebuild.sh.

My own script (myderive.py in my scratch folder) parsed the hex lines into 23-bit words, checked them, and applied the derivation stated in README.md: shorten at position 5 counting from 0 left to right, keep the words with 0 there, and delete that position. Output:

```
A23 words 66 distinct 66 weights [11]
A23 min distance 10
shortened words 40
object words 48 also in start code 5
```

This matches README.md (40 start words, 5 of the 48 shared with the start code). My derived start file is byte-identical to the output of how-we-built-it/seed_to_rows.py for the same arguments.

## Problems found

none. The claimed object, its size and minimum distance, the table cell (46 < 48 <= 79), the start code hash, the derivation and the byte-for-byte rebuild all hold. The comparison with arXiv:2608.13906, arXiv:2607.19550 and newer arXiv papers belongs to the other review roles and was not part of this REPRODUCE check.

pass: true
