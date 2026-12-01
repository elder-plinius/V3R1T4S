# REPRODUCE verdict: constant-weight-codes, cell A(31,10,9)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:12Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads object/A-31-10-9-234words.txt, skips the one `#` line, parses each word as a Python int, and checks length 31, alphabet {0,1}, popcount 9, distinctness, and the distance of every pair (no sampling).

Output:

```
sha256 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca
header lines 1 first line is header True
M 234 pairs 27261 mindist 10
hist [(10, 7244), (12, 7515), (14, 7666), (16, 4251), (18, 585)]
ok
```

This matches README.md: the sha256, 234 words, 27261 pairs, minimum distance 10. Only after this did I read verify-it-yourself/check_cw.py and run verify-it-yourself/run_checks.sh on my copy. It ended in `PASS`, and all three planted bugs were rejected.

## 2. Table cell

I fetched the table with one plain curl request at 2026-12-01T03:35:51Z.

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:35:51 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (130741 bytes on disk)
- sha256: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (identical to the hash in the-record-we-beat/RECORD.md)

Section "Bounds on A(n,10,w)": the column headers run w = 6..16. In row 31 the fourth `td` is w = 9:

```
<th>31</th><td>31</td>
<td><a href="cwc/d10/i31.7">62</a><sup>c</sup>-109</td>
<td><a href="cwc/d10/i31.8">124</a><sup>c<!--SHP--></sup>-322<sup>Po</sup></td>
<td><a href="cwc/d10/i31.9">232</a><sup>c</sup>-822<sup>Po</sup></td>
```

- Lower bound 232, upper bound 822.
- The mirror cell A(31,10,22) is not printed, because the columns stop at w = 16.
- d = 10, so the table prints an upper bound and no Johnson bound computation is needed.
- 232 < 234 <= 822 holds.

## 3. Rebuild

I copied the package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from the copy.

- Machine: arm64 (Apple silicon, macOS).
- Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0, `-O2 -std=c++17` with no `-mpopcnt`.

Output:

```
seed sha256 2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990
start words: 203
step 1: size 233, random seed 5003: RESULT FOUND pen 0 steps 7724486 restarts 5 cpu 18.4
step 2: size 234, random seed 1001: RESULT FOUND pen 0 steps 2711237 restarts 2 cpu 6.3
search output equals the object (without its first line), byte for byte
PASS
```

The run took 25.16 s user and 29.6 s wall time. The step counts are the same as in chain.tsv and logs/original-runs.tsv.

What I read in how-we-built-it/ (cwbst.cpp, seed_to_rows.py, chain.tsv, rebuild.sh):

- **Inputs.** The only external input is the downloaded start file. rebuild.sh checks its sha256, then `seed_to_rows.py ... 30 lengthen 0` decodes the `$BASE=16` hex words to 30-bit strings and appends a 0 to each. There is no shortening.
- **Run chain.** Each run receives n, w, d, the size and the recorded seed, plus tabu settings 5/15/1000000 from chain.tsv. Run 2's start file is run 1's output.
- **Determinism.**
  - The search uses `std::mt19937`, whose output sequence the C++ standard fixes, and `rng() %` on its 32-bit outputs, so results do not depend on the platform.
  - Padding words come from a separate mt19937 seeded from the main stream.
  - Restarts re-read the same start file.
  - The CPU cap (3600 s) is checked only every 1024 steps and is far above the run time, so timing cannot change the result.
  - `unordered_set` is used only for membership tests, so its iteration order never matters.
  - The FOUND line, the step count and the output are therefore fixed by the start code, the seeds and the settings. My arm64 build matching the claimant's run byte for byte is consistent with this.
- **Comparison.** The final check is `grep -v '^#' object/A-31-10-9-234words.txt | cmp -s - "$prev"`. That is an honest byte-for-byte comparison of the freshly generated file against the object minus its one comment line. The script also refuses a run that does not end as recorded.

## 4. Start code and overlap

I fetched https://aeb.win.tue.nl/codes/cwc/d10/a30.10.9.203H once at 2026-12-01T03:36:58Z.

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:36:59 GMT
- Last-Modified: Mon, 19 Apr 2010 12:06:26 GMT
- Content-Length: 1836
- sha256: 2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990 (equals SEED_SHA in how-we-built-it/rebuild.sh)

My own script (overlap.py in my scratch folder) decoded the hex words to 30 bits and confirmed 203 distinct words, all of weight 9, minimum distance 10. It then appended a 0 to each word, as README.md states, and compared:

```
object words 234 in lengthened start code 199 new 35
object words ending in 1: 34
```

The 199 shared words match README.md ("shares 199 of its 234 words with the start code").

## Problems found

None that affect the claim. One wording point in README.md: the first run's 30 padding words are described as "words of least distance shortfall against them". In cwbst.cpp, C(31,9)·203 = 4092495225 is above the 4e9 limit for full enumeration, so the padding words are the least-penalty words among a seeded random sample of 2,000,000 weight-9 words, not over all words. This is deterministic and does not change reproducibility or validity.

## Reasoning

- The object is exactly what README.md says: the hash, size, weight, length and minimum distance all match, checked independently over all pairs.
- It beats the live table's lower bound 232 and does not exceed the upper bound 822.
- It rebuilds byte for byte on a different architecture (arm64 here, with no x86 popcount flag) from the published start code, whose hash I confirmed.
- The replay depends only on that start code, the lengthening by a 0 column, the recorded seeds and the recorded settings.

pass: true
