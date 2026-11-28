# REPRODUCE verdict: constant-weight-codes, cell A(27,10,13)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:18:54Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`) from the definition before reading verify-it-yourself/. It reads object/A-27-10-13-427words.txt, skips the one `#` header line, requires every other line to be 27 characters of 0/1, converts each to a Python int, checks weight 13, distinctness, and the popcount of the XOR of every pair (no sampling).

Output:

```
sha256 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0
header lines 1 first line is header True
words 427 distinct 427
pairs 90951
hist 10:15998 12:31854 14:10315 16:23914 18:8835 20:35
mindist 10
OK
```

The sha256, word count (427), pair count (90951), minimum distance (10) and distance histogram all match README.md and RUN_IT_YOURSELF.md exactly. Afterwards I read verify-it-yourself/check_cw.py: it checks the same properties over all pairs and adds the bound comparison; nothing in it is weaker than my check.

## 2. Table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html, headers and body saved in my scratch folder:

- HTTP status 200
- Date: Sat, 28 Nov 2026 17:55:52 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606
- sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

The Last-Modified date and sha256 are the same as the ones in the-record-we-beat/RECORD.md, so the page has not changed since the claimant fetched it.

In section "Bounds on A(n,10,w)" (columns w = 6..16), row 27 has eight cells for w = 6..13. The w = 13 cell is:

```
<td><a href="cwc/d10/a27.10.13.425H">425</a><sup>E</sup>-1406<sup>KT</sup></td>
```

Lower bound 425, upper bound 1406. Row 27 stops at w = 13 (= floor(27/2)), so the mirror cell A(27,10,14) is not printed separately. It equals this cell by complement symmetry. Since d = 10, the table prints the upper bound and I did not need to compute the Johnson bound. Result: 425 < 427 <= 1406 holds.

## 3. Rebuild

I copied the whole package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from the copy. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0 (machine arm64, so no -mpopcnt). Full output:

```
seed sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7
start words: 412
step 1: size 426, random seed 5007: RESULT FOUND pen 0 steps 36702386 restarts 18 cpu 114.3
step 2: size 427, random seed 1001: RESULT FOUND pen 0 steps 10975 restarts 0 cpu 0.3
search output equals the object (without its first line), byte for byte
PASS
nice -n 15 sh how-we-built-it/rebuild.sh  114.94s user 0.48s system 97% cpu 1:57.84 total
```

The rebuild ends in PASS. Both steps hit exactly the step counts recorded in how-we-built-it/chain.tsv and logs/original-runs.tsv (36702386 and 10975). The CPU time was 114.3 s, against 277.0 s in the original run on other hardware. Afterwards `diff -r` showed the copy still identical to the package.

What I read in how-we-built-it/:

- rebuild.sh downloads only the fixed start-code URL and stops unless the sha256 matches. It derives the start code with `seed_to_rows.py ... 28 shorten 6 1`, compiles cwbst.cpp, and feeds each step the previous step's output, using only the seed and tabu settings from chain.tsv. The CPU limit (3600 s) only decides whether a run gets cut off. The object file is read only in the final comparison (`grep -v '^#' object/... | cmp -s - "$prev"`). That is a byte-for-byte comparison of the search output against the object without its header line, so it is honest. The search program never receives the object's path.
- seed_to_rows.py decodes the `$BASE=16` hex format into 28-bit rows and keeps the words with a 1 at position 6 (0-based, left to right), deleting that position. This is exactly the derivation stated in README.md.
- cwbst.cpp uses only the standard library and does no network access. It reads only the start file and writes only the output file. All randomness comes from std::mt19937 seeded by the command-line seed, which the C++ standard fully specifies, so it is portable. The 2,000,000-word padding sample uses a second mt19937 seeded from the main stream. The unordered_set is used only for membership tests. Its output does not depend on the platform: the arm64 replay matched the recorded x86-64/arm64 original runs exactly.

## 4. Start code and derivation (my own code)

One curl request to https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H: HTTP 200, Date Sat, 28 Nov 2026 17:56:31 GMT, Last-Modified Mon, 19 Oct 2026 08:22:42 GMT, Content-Length 6545, sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7. This matches SEED_SHA in how-we-built-it/rebuild.sh.

My script (derive.py in my scratch folder) decodes the hex words and then shortens at position 6, keeping the words with a 1 there. Output:

```
first line '$BASE=16'
seed words 817 weights [14]
seed mindist 10
derived (shorten pos 6, keep 1s) 412 weights [13] distinct 412
object words 427 in derived start code 357
```

The 412 start words and the 357 shared words both match README.md.

## Problems found

None that affect the claim. Two small documentation inconsistencies:

- how-we-built-it/COMMANDS.md says `logs/rebuild-run.log` holds the output of a replay, but logs/ contains only original-runs.tsv.
- RUN_IT_YOURSELF.md shows the replay output as "(not yet run)".

Neither affects the object, the check or the rebuild.

## Reasoning

The object is exactly what README.md says it is: sha256, size, weight, length and minimum distance 10, with every pair checked by my own code. It beats the live table's lower bound 425 and stays under its upper bound 1406. It rebuilds byte for byte, on a different architecture and compiler, from the published start code (sha256 verified), the stated shortening, and the recorded seeds and settings. My own derivation confirms the start-code word counts. Comparing against arXiv:2608.13906, arXiv:2607.19550 or newer papers is outside the REPRODUCE role and was not checked here.

pass: true
