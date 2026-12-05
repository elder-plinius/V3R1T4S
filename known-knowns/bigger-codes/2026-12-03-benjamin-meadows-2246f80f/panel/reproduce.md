# REPRODUCE verdict: constant-weight-codes, cell A(26,8,9)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:50:19Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition, before reading verify-it-yourself/. It reads each word as a Python int and checks the length (26), the alphabet {0,1}, the weight (9), distinctness, and the distance of every pair (no sampling). Output on object/A-26-8-9-891words.txt:

```
sha256 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120
header lines: 1
words 891 distinct 891
pairs 396495
hist 8:83252 10:38040 12:184861 14:58928 16:28859 18:2555
min distance 8
OK
```

`shasum -a 256` gives the same hash. The word count, pair count, distance histogram and minimum distance all equal README.md and RUN_IT_YOURSELF.md. I read verify-it-yourself/check_cw.py only afterwards. It checks the same properties exhaustively.

## 2. Table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html with one plain curl request; the headers and body are in my scratch folder.

- HTTP status 200
- Date: Thu, 03 Dec 2026 23:26:45 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004
- sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7

These values are identical to the-record-we-beat/RECORD.md. In the section "Bounds on A(n,8,w)", row 26 covers columns w = 5..13, and column w = 9 reads:

```
<td><a href="cwc/d8/a26.8.9.890H">890</a><sup>E</sup>-1901<sup>Po</sup></td>
```

That is lower bound 890 and upper bound 1901. The table lists w only up to n/2 = 13, so the mirror cell A(26,8,17) is not printed separately; by complement symmetry it is the same cell. The check 890 < 891 <= 1901 holds. Since d = 8, the table's own upper bound applies and no Johnson-bound computation is needed.

## 3. Rebuild

I copied the package unchanged to a Linux x86-64 machine. There I started the replay with the required slot wrapper. I read the wrapper first: it takes a slot lock, then runs `nice -n 10 sh how-we-built-it/rebuild.sh`. Compiler: GCC 14.2.0 (Debian 14.2.0-19), x86_64, flags from rebuild.sh: `-O2 -mpopcnt -std=c++17`. Full rebuild.out (copy in my scratch folder):

```
slot 1 taken 2026-12-03T23:27:32Z
seed sha256 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b
start words: 890
step 1: size 891, random seed 5037: RESULT FOUND pen 0 steps 50033414 restarts 50 cpu 1317.7
search output equals the object (without its first line), byte for byte
PASS
```

The step count 50033414 equals chain.tsv and logs/original-runs.tsv. Only the CPU time differs from the original 462.4 s, which COMMANDS.md attributes to a different host and `-O3 -march=native`. The search's path does not depend on timing, as explained below.

What I read in how-we-built-it/:

- **Inputs.** rebuild.sh downloads only the hosted start code and checks its sha256. seed_to_rows.py runs with no lengthen or shorten argument, so it only expands the hex lines to 26-digit 0/1 rows in file order. The search binary gets n, w, d, size, seed 5037, the tabu settings 5 15 1000000, and the CPU limit.
- **Determinism of cwbst.cpp.** All random choices use one `std::mt19937` seeded from the command line. The CPU-time limit is consulted only to stop the run, never to steer it. The one padding word is chosen deterministically: C(26,9)·890 ≈ 2.78e9 <= 4e9, so every weight-9 word is enumerated in Gosper order, and the generator picks among those of least shortfall.
- **No hidden inputs.** I found no embedded word lists and no other files read.
- **Comparison.** `grep -v '^#' object/A-26-8-9-891words.txt | cmp -s - "$prev"` compares the search output byte for byte with the object file minus its one comment line. It is honest. The step count is checked as well.

how-we-built-it/start-order.txt does not exist, so that check does not apply.

## 4. Start code

I fetched https://aeb.win.tue.nl/codes/cwc/d8/a26.8.9.890H once with curl:

- HTTP status 200
- Date: Thu, 03 Dec 2026 23:26:46 GMT
- Last-Modified: Sun, 02 Aug 2026 11:05:44 GMT
- Content-Length: 7129
- sha256 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b

This hash equals SEED_SHA in rebuild.sh. The derivation stated in README.md is the hosted code itself, with no lengthening or shortening. I expanded it with my own code (my scratch folder, myseed.py): `$BASE=16` header, each hex line padded to 26 binary digits. Output:

```
seed lines 890 distinct 890 weights {9}
seed min distance 8
object words 891 shared with seed 856 object-only 35 seed-only 34
```

856 shared words matches README.md ("shares 856 of its 891 words with the start code").

## Problems found

None. One remark that is not a defect: the replay needed about 2.8 times the original CPU time, which is still well inside the 3600 s limit in rebuild.sh.

## Reasoning

- The object is what the claim says: 891 distinct weight-9 words of length 26 with minimum distance 8, and my check matches README.md exactly.
- It beats the table's current lower bound 890 and stays within the upper bound 1901 at my own fetch.
- It was rebuilt independently, byte for byte, from the published start code (sha256-checked) with the recorded seed and settings, by a deterministic program with no hidden inputs.

pass: true
