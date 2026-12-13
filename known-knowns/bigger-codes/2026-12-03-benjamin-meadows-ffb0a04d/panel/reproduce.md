# REPRODUCE verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T06:33:20Z

## 1. Own check of the object

I ran my own checker (mycheck.py in my scratch folder, Python standard library, run with `python3 -I`) on object/A-27-8-12-3400words.txt. It reads every non-`#` line, requires 27 characters from {0,1}, stores the word as a Python int, checks weight 12, checks distinctness and computes the Hamming distance of every pair (no sampling). Output:

```
sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
header lines 1 first line is header True
words 3400 distinct 3400
pairs 5778300 expected 5778300
histogram 8:641639 10:307487 12:2418491 14:996521 16:1121597 18:240092 20:50313 22:872 24:1288
min distance 8
OK
```

The sha256, word count (3400), pair count (5778300), minimum distance (8) and distance histogram all match README.md and RUN_IT_YOURSELF.md exactly.

I then ran the package's own checks from a clean copy of the package (`sh verify-it-yourself/run_checks.sh`). The output is identical to the expected output printed in RUN_IT_YOURSELF.md: the exact check reports all 5778300 pairs, minimum distance 8, table lower bound 3393, upper bound 10460, margin 7, PASS; each of the three planted bugs (pair moved too close, changed weight, duplicated word) is rejected; the last line is PASS and the exit status is 0.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T03:21:49Z (headers and body in my scratch folder):

- HTTP status 200
- Date: Fri, 04 Dec 2026 03:21:49 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004
- sha256 of the body: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 (identical to the hash in the-record-we-beat/RECORD.md, so the page is unchanged since the claimant's fetch)

Section "Bounds on A(n,8,w)", row n = 27, column w = 12, from the page source:

```
<td><a href="cwc/d8/a27.8.12.3393H">3393</a><sup>Mea</sup>-10460<sup>KT</sup></td>
```

Lower bound 3393, upper bound 10460. Row 27 prints the columns w = 5..13; the mirror cell A(27,8,15) is not printed and equals this cell by complementation. Check: 3393 < 3400 <= 10460 holds (margin 7). d = 8, so the Johnson-bound computation for d = 4 does not apply.

## 3. Rebuild

The package was copied unchanged to a Linux x86-64 machine; the sha256 of every file there equals the sha256 of the same file in the published package (object ffb0a04d..., rebuild.sh aa4e2d62..., chain.tsv ca2f6fae..., cwbst.cpp b3dd92ea..., seed_to_rows.py 94096fed...). The replay was started through the required slot wrapper, which I read: it takes a mkdir lock slot, runs how-we-built-it/rebuild.sh at nice 10 and releases the slot when it ends. Compiler: c++ (Debian 14.2.0-19) 14.2.0, i.e. GCC 14.2, x86_64, flags from rebuild.sh (`-O2 -mpopcnt -std=c++17`). Full rebuild.out (sha256 a344d128019e08558213d8864a264e58f5fd6d7110d29695cd68a74b72e9ff47):

```
slot 2 taken 2026-12-04T03:12:47Z
seed sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe
start words: 3387
step 1: size 3388, random seed 5001: RESULT FOUND pen 0 steps 16231030 restarts 16 cpu 1202.0
step 2: size 3389, random seed 1011: RESULT FOUND pen 0 steps 1229560 restarts 1 cpu 98.9
step 3: size 3390, random seed 5001: RESULT FOUND pen 0 steps 21031063 restarts 21 cpu 1576.9
step 4: size 3391, random seed 1004: RESULT FOUND pen 0 steps 2202685 restarts 0 cpu 168.5
step 5: size 3392, random seed 5001: RESULT FOUND pen 0 steps 18185807 restarts 18 cpu 1358.1
step 6: size 3393, random seed 1017: RESULT FOUND pen 0 steps 2240188 restarts 2 cpu 174.5
step 7: size 3394, random seed 5035: RESULT FOUND pen 0 steps 21564836 restarts 21 cpu 1621.8
step 8: size 3395, random seed 5003: RESULT FOUND pen 0 steps 13697 restarts 0 cpu 8.5
step 9: size 3396, random seed 5019: RESULT FOUND pen 0 steps 7010489 restarts 7 cpu 536.6
step 10: size 3397, random seed 5001: RESULT FOUND pen 0 steps 4075161 restarts 4 cpu 314.5
step 11: size 3398, random seed 1005: RESULT FOUND pen 0 steps 2004901 restarts 2 cpu 156.7
step 12: size 3399, random seed 5039: RESULT FOUND pen 0 steps 26104279 restarts 26 cpu 1955.4
step 13: size 3400, random seed 5037: RESULT FOUND pen 0 steps 29022137 restarts 29 cpu 2224.6
search output equals the object (without its first line), byte for byte
PASS
```

All 13 step counts equal those in how-we-built-it/chain.tsv and in how-we-built-it/logs/original-runs.tsv, and the run ends in PASS.

Reading of how-we-built-it/:

- rebuild.sh downloads only the start code, checks its sha256 against 8e2143cf..., converts it with seed_to_rows.py with no lengthening or shortening (`seed_to_rows.py FILE 27`), compiles cwbst.cpp and replays the 13 rows of chain.tsv with exactly the seeds and tabu settings listed there (n w d = 27 12 8, cap 3600 CPU s per step). Each step's input is the previous step's output; no other file, network resource or time-dependent value enters the result.
- cwbst.cpp reads only its arguments and the start file. Its only randomness is `std::mt19937` seeded from the command line, used through `rng() % k`; no implementation-defined distributions are used. The padding word comes from a random sample of min(2,000,000, 4x10^9 / number of start words) words, i.e. 1,176,816 to 1,180,986 words in these runs, drawn from a second mt19937 seeded from the first (C(27,12) * 3387 exceeds the program's full-enumeration limit of 4e9). unordered_set is used for membership tests only. CPU time (CLOCK_PROCESS_CPUTIME_ID) decides only when a run stops. The result therefore depends only on the start code, the seed and the tabu settings, which agrees with identical step counts on a different machine and compiler.
- The final comparison is `grep -v '^#' object/A-27-8-12-3400words.txt | cmp -s - "$prev"`: byte for byte against the object without its one `#` line. The object is only read, never copied into the search, so the comparison is honest.
- how-we-built-it/start-order.txt does not exist, so that check does not apply.

## 4. Start code

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H at 2026-12-04T03:21:50Z: HTTP 200, Date Fri, 04 Dec 2026 03:21:51 GMT, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, Content-Length 27105, sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe (matches SEED_SHA in rebuild.sh). The file is `$BASE=16` followed by 3387 hex words. My own expansion (seedcmp.py in my scratch folder: each hex value padded on the left to 27 binary digits, the derivation README.md and seed_to_rows.py state):

```
start words 3387 distinct 3387 max bits 27
weights Counter({12: 3387})
start min distance 8
object words also in start code 3048
seed_to_rows output equals my expansion in order True
```

3048 of the object's 3400 words are in the start code, as README.md says. The start code is an earlier hosted code for this cell (3387 words); the table's current entry is 3393, and the object exceeds that.

## Problems found

None that affect the claim. Two notes:

- README.md says the rebuild needs "roughly the original CPU time" (3776 CPU s). This replay took 11397 CPU s in total, about 3 times the original; RUN_IT_YOURSELF.md's own sample replay (13143.7 CPU s) shows the same. The largest single step used 2224.6 of the 3600 CPU s that rebuild.sh allows per step, so a much slower machine could stop at that limit and print FAIL although the object is correct.
- README.md says the first run adds "1 word of least distance shortfall against them"; the program picks it from the least-penalty words of a random sample of min(2,000,000, 4x10^9 / number of start words) words (1,176,816 to 1,180,986 in these runs), not from all weight-12 words. The replay is unaffected.

## Reasoning

The object is exactly what README.md describes (sha256, size, weight, minimum distance and histogram all reproduced by my own code, and the package's own checks print the expected output), it beats the current table lower bound 3393 and stays under the upper bound 10460, and the replay from the published start code with the recorded seeds and settings rebuilt it byte for byte on a different machine and compiler.

2026-12-06: The two notes above on README.md (rebuild time, choice of the added word) refer to its first version; both were fixed in the 2026-12-05 update of README.md.

pass: true
