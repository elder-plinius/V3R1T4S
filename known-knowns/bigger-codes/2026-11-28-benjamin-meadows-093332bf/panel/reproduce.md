# REPRODUCE verdict: constant-weight-codes, cell A(30,10,13)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:22:23Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`) from the definition before reading anything in verify-it-yourself/. It reads every non-`#` line as a Python int, checks length 30, alphabet {0,1}, weight 13, distinctness, and computes the distance of every one of the M(M-1)/2 pairs (no sampling).

Output on object/A-30-10-13-945words.txt:

```
sha256 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f
header lines 1 first line is header True
words 945 distinct 945
pairs 446040 expected 446040
histogram 10:47649 12:89287 14:108026 16:106372 18:77579 20:14616 22:1758 24:387 26:366
min distance 10
PASS
```

`shasum -a 256` gives the same hash. Word count 945, minimum distance 10 and the full distance histogram are identical to README.md, RUN_IT_YOURSELF.md and INDEX.csv. After my own check I read verify-it-yourself/check_cw.py and run_checks.sh; they check the same properties and add the bounds comparison.

## 2. The table cell

One plain `curl` request to https://aeb.win.tue.nl/codes/Andw.html, headers and body saved in my scratch folder:

- fetched (`date -u`): 2026-11-28T18:21:02Z
- HTTP status: 200
- Date: Sat, 28 Nov 2026 18:21:03 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (body 130606 bytes)
- sha256 of body: c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 (same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

In section "Bounds on A(n,10,w)" (column headers w = 6..16), row n = 30, column w = 13, the source reads:

```
<td><a href="cwc/d10/a30.10.13.941H">941</a><sup>Bo</sup>-6724<sup>Po</sup></td>
```

Lower bound 941 (Bo: Jordan Boisclair, "email 2026-08-22, 2026-08-30, 2026-11-20"), upper bound 6724 (Po: Sven Polak, arXiv:1703.05171). The mirror cell A(30,10,17) is not printed (the table runs to w = n/2). d = 10, so the table gives an upper bound and no Johnson bound computation was needed. 941 < 945 <= 6724 holds; margin 4.

## 3. Rebuild

I copied the package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from the copy. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; `uname -m` arm64 (so the script compiled with `-O2 -std=c++17`, no `-mpopcnt`). Started 2026-11-28T18:21:36Z, ended 2026-11-28T18:21:51Z, exit 0. Output:

```
seed sha256 965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5
start words: 941
step 1: size 942, random seed 1009: RESULT FOUND pen 0 steps 2259816 restarts 2 cpu 10.8
step 2: size 943, random seed 1007: RESULT FOUND pen 0 steps 81103 restarts 0 cpu 0.9
step 3: size 944, random seed 1008: RESULT FOUND pen 0 steps 3958 restarts 0 cpu 0.5
step 4: size 945, random seed 1014: RESULT FOUND pen 0 steps 132761 restarts 0 cpu 1.1
search output equals the object (without its first line), byte for byte
PASS
nice -n 15 sh how-we-built-it/rebuild.sh  13.68s user 0.19s system 91% cpu 15.122 total
```

It ends in PASS. Step counts and restart counts match how-we-built-it/chain.tsv, logs/original-runs.tsv and logs/rebuild-run.log exactly; only the CPU seconds differ, as expected across machines and compilers (the original runs used -O3 -march=native on other hosts), so an arm64 clang -O2 build reproducing the same bytes supports the claim that the result does not depend on platform or flags.

What I read in how-we-built-it/:

- rebuild.sh: the only inputs to the search are the downloaded start file (its sha256 is checked against 965b15ff..., and the script stops on a mismatch), the converted start rows, and the four rows of chain.tsv (size, random seed, tabu min/max, restart threshold). Each step's start file is the previous step's output. The object file is read only once, at the end, by `grep -v '^#' object/... | cmp -s - "$prev"`; that is a byte-for-byte comparison of the final search output with the object without its `#` line (the object has exactly one such line, its first). Each step must also end with the recorded step count, otherwise the script fails.
- seed_to_rows.py is called as `seed_to_rows.py FILE 30`, with no `lengthen` or `shorten` operation; it only decodes the `$BASE=16` hex lines to 30-digit 0/1 rows in file order. That matches README.md ("started from the 941-word code ... for A(30,10,13)").
- cwbst.cpp: standard library only; all randomness comes from `std::mt19937` (a fully specified generator) seeded from the command-line seed, with `rng() % k` (no distribution objects whose output differs between standard libraries). C(30,13) is above the enumeration limit, so the padding word comes from a 2e6-word random sample drawn from a second mt19937 seeded from the first; still deterministic. Restarts are triggered by an iteration count and reload the same start file. The CPU limit (3600 s in the replay) is only checked as a stop condition and cannot change a run that finishes. The program re-checks the penalty from scratch before writing an output.

The replay therefore depends only on the published start code, the recorded seeds and settings, and the program; the comparison with the object is honest.

## 4. Start code and overlap

One plain `curl` request to https://aeb.win.tue.nl/codes/cwc/d10/a30.10.13.941H (fetched 2026-11-28T18:21:59Z): HTTP 200, Date Sat, 28 Nov 2026 18:22:00 GMT, Last-Modified Fri, 20 Nov 2026 23:30:56 GMT, Content-Length 8478, sha256 965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5, equal to the value in rebuild.sh and RECORD.md. (rebuild.sh made its own download of this URL as part of step 3, as the brief prescribes.)

My own decoder (overlap.py in my scratch folder) reads the `$BASE=16` lines, pads each to 30 binary digits, and applies the derivation README.md states (the code itself, no lengthening or shortening):

```
start words 941 distinct 941
start weights all 13 True
start min distance 10
object words 945
object words also in start code 814
object words not in start code 131
```

814 shared words matches README.md ("shares 814 of its 945 words with the start code"). The start code is itself a valid 941-word A(30,10,13) code, consistent with the table's lower bound.

## Problems found

none

## Reasoning

The object is exactly what the claim says: 945 distinct weight-13 words of length 30, all 446040 pairwise distances at least 10, sha256 as stated. The live table (unchanged since the claimant's fetch, same sha256) gives 941-6724 for the cell, so 941 < 945 <= 6724. The rebuild from the published start code, recorded seeds and settings reproduces the object byte for byte on a different architecture and compiler from the originals, and the replay does not read the object except for the final comparison. The overlap with the start code matches the README. The arXiv comparisons (Echols, Lysenstoen, newer papers) in the success criterion are outside the REPRODUCE role and were not checked by me.

pass: true
