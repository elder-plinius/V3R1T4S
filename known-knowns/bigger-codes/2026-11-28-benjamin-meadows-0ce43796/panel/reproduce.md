# REPRODUCE verdict: constant-weight-codes, cell A(28,10,14)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:19:47Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads every line, takes `#` lines as comments, requires each other line to be exactly 28 characters of 0/1, stores each word as a Python int, checks weight 14, checks distinctness, and computes the popcount of the XOR of every pair (no sampling).

Output on object/A-28-10-14-828words.txt:

```
sha256 0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46
header lines 1 word lines 828
M 828 pairs 342378 expected 342378
hist 10:46038 12:107338 14:35358 16:107085 18:46021 20:152 24:10 28:376
min distance 10
OK
```

The sha256, word count 828, pair count 342378, minimum distance 10 and the distance histogram agree with README.md and RUN_IT_YOURSELF.md. After my own check, I read verify-it-yourself/check_cw.py and ran it on a copy of the package in my scratch folder. It also printed PASS, with the same histogram.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html returned HTTP 200 with these headers: Date `Sat, 28 Nov 2026 18:19:02 GMT`, Last-Modified `Fri, 27 Nov 2026 22:15:29 GMT`, Content-Length `130606`. The body is 130606 bytes and its sha256 is `c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189`, the same as the page hash in the-record-we-beat/RECORD.md. In the section "Bounds on A(n,10,w)" the columns are w = 6..14. Row 28, ninth data cell (w = 14), from the page source:

```
<td><a href="cwc/d10/a28.10.14.817H">817</a><sup>Ol</sup>-2628<sup>KKT</sup></td>
```

The lower bound is 817 and the upper bound is 2628. For n = 28 and w = 14, n - w = 14, so the mirror cell A(28,10,14) is this same cell. The check 817 < 828 <= 2628 holds, with a margin of 11. d = 10, so the table prints an upper bound and no Johnson-bound computation is needed. Comparison with the arXiv papers that the criterion names is outside the REPRODUCE steps and was not done here.

## 3. Rebuild

I copied the package unchanged (byte-identical to the original, checked with `diff -r` and remote sha256) to a Linux x86-64 machine. There I ran `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` from the package folder. Compiler: `c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0` (GCC), architecture `x86_64`, flags taken from rebuild.sh (`-O2 -mpopcnt -std=c++17`). The full rebuild.out, copied to my scratch folder (sha256 ce6b2bd0f031b81f972bf68f95cc3bf0fcf6e4a6d08c04c49b6ac306a19274a0):

```
seed sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7
start words: 817
step 1: size 818, random seed 1009: RESULT FOUND pen 0 steps 2529676 restarts 2 cpu 36.1
step 2: size 819, random seed 1001: RESULT FOUND pen 0 steps 122731 restarts 0 cpu 3.8
step 3: size 820, random seed 1011: RESULT FOUND pen 0 steps 1750006 restarts 1 cpu 24.8
step 4: size 821, random seed 1005: RESULT FOUND pen 0 steps 295278 restarts 0 cpu 6.0
step 5: size 822, random seed 1019: RESULT FOUND pen 0 steps 848278 restarts 0 cpu 12.9
step 6: size 823, random seed 1005: RESULT FOUND pen 0 steps 178688 restarts 0 cpu 4.4
step 7: size 824, random seed 5001: RESULT FOUND pen 0 steps 9691055 restarts 9 cpu 130.3
step 8: size 825, random seed 1007: RESULT FOUND pen 0 steps 1533872 restarts 1 cpu 22.8
step 9: size 826, random seed 1001: RESULT FOUND pen 0 steps 169077 restarts 0 cpu 4.5
step 10: size 827, random seed 1011: RESULT FOUND pen 0 steps 544742 restarts 0 cpu 9.6
step 11: size 828, random seed 5005: RESULT FOUND pen 0 steps 25968645 restarts 25 cpu 350.3
search output equals the object (without its first line), byte for byte
PASS
```

The replay ends in PASS. Every step's iteration count equals the count in how-we-built-it/chain.tsv and how-we-built-it/logs/original-runs.tsv. The replay used 605.5 CPU seconds in total (summed from the lines above), against 907 in the original.

Review of how-we-built-it/:
- rebuild.sh downloads only the hosted start code and stops unless its sha256 equals the pinned 7d6670ee.... It converts the code with seed_to_rows.py using only the two arguments `FILE 28`, so no lengthening or shortening is applied. It compiles cwbst.cpp and chains the 11 runs, each taking the previous run's output as its seed file. The settings come from chain.tsv: random seed, tabu 5..15, restart after 1000000.
- cwbst.cpp gets all its randomness from `mt19937` seeded by the seed argument. The pad-word sample uses a second mt19937 seeded from the first. The `unordered_set` serves only for membership tests, so its iteration order cannot change the result. CPU time serves only as a stop condition (checked every 1024 steps), so the larger cap in rebuild.sh (3600 s, against the original 120/1200 s) cannot change the path of a run that finishes first. The program reads no other input.
- The final comparison is `grep -v '^#' object/... | cmp -s - "$prev"`, a byte-for-byte comparison of the object without its comment line against the replayed output. It is honest. The replay is not handed the object at any point.

## 4. Start code and derivation

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H returned HTTP 200 with headers Date `Sat, 28 Nov 2026 18:19:04 GMT`, Last-Modified `Mon, 19 Oct 2026 08:22:42 GMT`, Content-Length `6545`. Its sha256 is `7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7`, which matches rebuild.sh. README.md states no derivation (the code is used as is), so my own decoder (overlap.py in my scratch folder) reads the `$BASE=16` lines as 28-bit integers. Output:

```
start words 817 distinct 817
weights Counter({14: 817})
start code min distance 10
object words 828 shared with start code 719
shared with complemented start code 718
```

The count of 719 shared words matches README.md ("shares 719 of its 828 words with the start code"). Shared words are compared as integers with the same bit order on both sides. The hex word's binary expansion read left to right becomes the 0/1 row, exactly as in seed_to_rows.py and as in the object file's rows.

## Problems found

None. The first copy to the remote machine failed only because the package files are read-only and carry macOS metadata. I re-sent a byte-identical writable copy, and no file content was changed.

## Reasoning

The object has the claimed sha256, holds 828 distinct weight-14 words of length 28, and has minimum distance 10 over all 342378 pairs. The current table cell is 817-2628, the same as in the claim, so 828 strictly beats the lower bound and stays under the upper bound. The search replays deterministically from the pinned public start code with the recorded seeds and reproduces the object byte for byte on a different machine and compiler. The derivation and overlap figures agree with README.md.

pass: true
