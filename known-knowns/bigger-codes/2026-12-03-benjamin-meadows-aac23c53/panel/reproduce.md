# REPRODUCE verdict: constant-weight-codes, cell A(29,10,10)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T01:46:42Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, run with the Python standard library in isolated mode) from the definition: each non-comment line must be 29 characters of 0/1, each word is read as a Python int, weight checked by popcount, distinctness checked by a set, and the distance of every pair computed by popcount of the XOR. No sampling. Only after it ran did I read and run verify-it-yourself/check_cw.py.

Output of my checker on object/A-29-10-10-272words.txt:

```
sha256 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d
comment lines 1 first line is comment True
words 272
pairs 36856 expected 36856
min distance 10
histogram 10:8443 12:11141 14:7307 16:8109 18:1787 20:69
RESULT OK
```

All 272 words have length 29, alphabet {0,1}, weight 10, and are distinct; minimum distance 10. The sha256, word count, pair count and distance histogram are identical to README.md and RUN_IT_YOURSELF.md. The claimant's checker, run afterwards, printed the same histogram and PASS.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body kept in my scratch folder):

- HTTP status: 200
- Date: Fri, 04 Dec 2026 00:16:41 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004 (file size 131004 bytes)
- sha256: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 (identical to the page hash in the-record-we-beat/RECORD.md)

Section "Bounds on A(n,10,w)", header columns w = 6..16; row n = 29, fifth data cell (w = 10), read from the page source:

```
<td><a href="cwc/d10/i29.10">266</a><sup>g</sup>-1090</td>
```

Lower bound 266, upper bound 1090. The table lists only w up to n/2 for this row (the last column printed for n = 29 is w = 14), so the mirror cell A(29,10,19) is not printed separately; by complement symmetry it is the same cell. Since d = 10, the table prints an upper bound and no own Johnson computation is needed. Check: 266 < 272 <= 1090 holds, margin 6.

## 3. Rebuild

Reading how-we-built-it/:

- rebuild.sh downloads only the hosted start code, checks its sha256 against b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992, converts it with seed_to_rows.py (`30 shorten 1 0`), compiles cwbst.cpp, and replays the six rows of chain.tsv, each run starting from the previous run's output, with the recorded random seed, tabu settings (5 15 1000000) and a 3600 CPU-second cap; it requires each run to end with `RESULT FOUND pen 0 steps N` for the recorded N, then compares `grep -v '^#' object/...` with the final output using `cmp` (byte for byte, object without its first line). No other input enters the replay.
- cwbst.cpp: all randomness comes from std::mt19937 seeded by the command-line seed (the padding sample uses its own generator seeded from the main stream). CPU time is read only to decide whether to stop (`elapsed() >= timelimit`), so it does not influence the trajectory. Start words are read from the start file in order; the missing words are chosen from the lowest-penalty words of a seeded random sample (C(29,10) times the base size exceeds the program's threshold for exhaustive enumeration). The result is checked by a full recomputation of the penalty before writing. I found no hidden input, no hard-coded words and nothing that reads the object.
- seed_to_rows.py: for a `$BASE=16` file each hex line becomes its binary expansion padded on the left to 30 digits; `shorten 1 0` keeps the words with 0 at position 1 (0-based, left to right) and deletes that position. This matches README.md.
- how-we-built-it/start-order.txt does not exist in the package, so that check does not apply.

Replay on a Linux x86-64 machine, started through the required slot wrapper (I read it first: it takes a lock directory, then runs `nice -n 10 sh how-we-built-it/rebuild.sh`). Compiler: c++ (Debian 14.2.0-19) 14.2.0, architecture x86_64, flags from rebuild.sh: -O2 -mpopcnt -std=c++17. The package copy there had the same sha256 for the object, cwbst.cpp, rebuild.sh, seed_to_rows.py and chain.tsv as the local package. Full rebuild.out (copy in my scratch folder, sha256 004d3de2fdd4aa3d5cdedb7888d640e347f62d273cacec7feb354f057ae3e6b2):

```
slot 2 taken 2026-12-04T00:17:24Z
seed sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992
start words: 252
step 1: size 267, random seed 5007: RESULT FOUND pen 0 steps 61977484 restarts 33 cpu 707.1
step 2: size 268, random seed 5021: RESULT FOUND pen 0 steps 165227159 restarts 164 cpu 1878.4
step 3: size 269, random seed 1007: RESULT FOUND pen 0 steps 9418153 restarts 8 cpu 75.2
step 4: size 270, random seed 5011: RESULT FOUND pen 0 steps 54538126 restarts 54 cpu 429.0
step 5: size 271, random seed 5015: RESULT FOUND pen 0 steps 86033719 restarts 85 cpu 685.3
step 6: size 272, random seed 5013: RESULT FOUND pen 0 steps 33953859 restarts 33 cpu 270.8
search output equals the object (without its first line), byte for byte
PASS
```

Step counts and restart counts equal those in chain.tsv and logs/rebuild-run.log; the run ends in PASS. The replay took about 4046 CPU seconds in total (sum of the six cpu values above), against 2762.6 CPU seconds reported for the original runs; the step-2 run used 1878.4 of its 3600-second cap.

## 4. Start code and its derivation

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H: HTTP 200, Date Fri, 04 Dec 2026 00:16:54 GMT, Last-Modified Tue, 10 Nov 2026 12:58:39 GMT, Content-Length 3366, sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992, equal to the value in rebuild.sh. (The replay script made its own download of the same file on the Linux machine and printed the same hash.)

My own derivation (derive.py in my scratch folder, not using seed_to_rows.py): 373 hex words, 373 distinct, all of weight 10 as 30-bit words, minimum distance 10. Keeping the words with 0 at position 1 and deleting it gives 252 distinct words of length 29 and weight 10. 162 of the object's 272 words are in this shortened code, as README.md states. My 252 rows are byte-identical (same order) to the output of the claimant's seed_to_rows.py on the same file. For context, shortening at any other position shares at most 81 words with the object, which agrees with position 1 being the start.

## Problems found

none. Minor remarks that do not affect the result: the replay's CPU time is above the original (about 1.46 times), so on a much slower machine the 3600-second cap of step 2 could be reached and the replay would report FAIL without the code being wrong; the README sentence "15 words of least distance shortfall" describes words drawn from the lowest-penalty words of a seeded random sample, not an exhaustive minimum.

## Reasoning

The object is exactly what README.md says (sha256, 272 words of length 29 and weight 10, minimum distance 10, histogram as published), it exceeds the lower bound 266 read from the current table and stays below the upper bound 1090, and it was rebuilt byte for byte from the published start code, the stated shortening, the recorded seeds and settings by an independent replay on a separate Linux x86-64 machine with -O2 instead of the original -O3 -march=native, with the comparison done honestly against the object minus its comment line.

pass: true
