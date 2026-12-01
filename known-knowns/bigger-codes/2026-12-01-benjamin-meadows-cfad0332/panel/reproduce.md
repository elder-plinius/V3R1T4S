# REPRODUCE verdict: constant-weight-codes, cell A(27,8,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:28:30Z

## 1. Independent check of the object

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads object/A-27-8-8-780words.txt, separates `#` lines, parses every other line as a 27-character 0/1 string into a Python int, asserts length, alphabet, weight 8 and distinctness, then computes the popcount of x ^ y for every pair (no sampling).

Output:

```
sha256 cfad0332cf30e421753a4f94db1c322e0174440268568cf1762784619de0d5f5
header lines 1 first line is header True
words 780
distinct 780
pairs 303810 expected 303810
min distance 8
histogram 8:90059 10:20018 12:161765 14:19191 16:12777
OK
```

`shasum -a 256` of the object gives the same hash, cfad0332cf30e421753a4f94db1c322e0174440268568cf1762784619de0d5f5. Word count, minimum distance and the full distance histogram agree exactly with README.md and RUN_IT_YOURSELF.md. After my own check I read verify-it-yourself/check_cw.py. It does the same exhaustive checks and has no weakening that I could find.

## 2. Table cell at check time

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

- HTTP status 200
- Date: Tue, 01 Dec 2026 05:09:39 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT (the same as in README.md)
- Content-Length: 130741
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

In the section "Bounds on A(n,8,w)" (columns w = 5..14), row n = 27, fourth column (w = 8), the page source reads:

```
<td><a href="cwc/d8/a27.8.8.778H">778</a><sup>Mea</sup>-1252</td>
```

So the lower bound is 778 (label Mea) and the upper bound is 1252. The mirror cell A(27,8,19) is not printed, because the table only runs to w = 14 and uses A(n,d,w) = A(n,d,n-w). The subsection "Lower bounds for A(n,8,8) and kissing numbers" starts at n = 29 and has no entry for n = 27. With d = 8 the table prints an upper bound, so the Johnson bound is not needed. Check: 778 < 780 <= 1252 holds, a margin of 2.

## 3. Rebuild

I copied the package to a Linux x86-64 machine. My first copy failed: the package's directories are read-only, so tar could not extract into them. The wrapper started and stopped at once with "cannot open how-we-built-it/rebuild.sh". That was my transfer error, not the package's. I deleted that copy, re-extracted with directory permissions restored at the end of extraction, and confirmed the remote object's sha256 as cfad0332... I then started the required slot wrapper with nohup from the package folder. Compiler: c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, Linux x86_64, flags from rebuild.sh (`-O2 -mpopcnt -std=c++17`). The replay ran at nice 10. The full rebuild.out (copied to my scratch folder):

```
waiting for a free slot
slot 1 acquired
seed sha256 694f8a31fd4212b9d1f5243df089fefaab03b54c0b633790882f1a45e2fc6c37
start words: 778
step 1: size 779, random seed 5021: RESULT FOUND pen 0 steps 69037809 restarts 69 cpu 713.5
step 2: size 780, random seed 5019: RESULT FOUND pen 0 steps 31002202 restarts 31 cpu 322.4
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS. The step counts (69037809, 31002202) and restart counts match how-we-built-it/chain.tsv, logs/original-runs.tsv and logs/rebuild-run.log. The original runs used `-O3 -march=native` on other hosts. Getting the same trajectory with `-O2` on a different machine is what you expect from integer-only code with a fixed std::mt19937 stream.

Reading of how-we-built-it/:

- rebuild.sh downloads only the start code, checks its sha256 against 694f8a31..., converts it with seed_to_rows.py with arguments `CODE_FILE 27` only (no lengthening or shortening), compiles cwbst.cpp and replays each chain.tsv row with its recorded seed, tabu min/max and restart setting. Each step's output is the next step's input. A step that does not end with the recorded step count is a FAIL.
- cwbst.cpp reads only the start file named on its command line (re-read at each restart) and contains no embedded code words. The padding word comes from a full enumeration of the C(27,8) = 2220075 weight-8 words, since 2220075 * 778 is under the program's 4e9 limit. That path is deterministic. All randomness comes from std::mt19937 seeded with the recorded seed. CPU time only decides when to give up, and the 3600 s limit was not reached.
- The final comparison is `grep -v '^#' object/A-27-8-8-780words.txt | cmp -s - "$prev"`. The object has exactly one `#` line (its first line), so this is an honest byte-for-byte comparison of the search output with the object minus its first line.
- The replay therefore depends only on the published start code, the recorded random seeds and the recorded settings.

## 4. Start code and overlap

One curl request to https://aeb.win.tue.nl/codes/cwc/d8/a27.8.8.778H:

- HTTP 200, 6233 bytes, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT
- sha256 694f8a31fd4212b9d1f5243df089fefaab03b54c0b633790882f1a45e2fc6c37, the same as in rebuild.sh

README.md states no derivation: the start code is used as is, at length 27. My own script (overlap.py in my scratch folder) decodes the `$BASE=16` hex lines as 27-bit words and checks them. Result: 778 distinct words, all of weight 8, minimum distance 8. Comparing with the object as integers:

```
object words 780 shared with start 714 object-only 66 start-only 64
```

This matches README.md ("shares 714 of its 780 words with the start code"). I did not confirm whether the bit-order convention (hex value vs. 0/1 string) matches seed_to_rows.py separately. The 714 count and the byte-identical rebuild both show the convention is consistent.

## Problems found

None in the package. The one failure along the way was my own first transfer, described in section 3.

## Reasoning

The object is a valid constant-weight code with the stated parameters and size. The table cell read from the live page at check time gives 778 < 780 <= 1252. The object is rebuilt byte for byte, with the recorded step counts, by a replay that depends only on the published start code (whose hash matches) and the recorded seeds and settings. The overlap with the start code matches the claim. Comparing with arXiv:2608.13906, arXiv:2607.19550 and newer papers is outside the REPRODUCE role and was not checked by me. Every check assigned to this role holds.

pass: true
