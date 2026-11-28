# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:19:59Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads object/A-26-6-11-12335words.txt, skips the one `#` line, requires each row to be 26 characters of 0/1 with exactly 11 ones, stores each word as a Python int, checks distinctness, and computes popcount(x ^ y) for every pair (no sampling).

Output:

```
sha256 c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf
header lines 1
rows 12335 bad rows (length/alphabet/weight) 0
distinct 12335
pairs 76069945 expected 76069945
histogram 6:941937 8:4347942 10:13892453 12:22989905 14:20586139 16:10378002 18:2602182 20:318855 22:12530
min distance 6
OK
```

The sha256, the word count (12335), the minimum distance (6), the pair count and the full distance histogram match README.md and RUN_IT_YOURSELF.md exactly. After my own check I read verify-it-yourself/check_cw.py. It checks the same things from the same definition, and I found nothing wrong with it.

## 2. The table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html with one plain curl request (headers and body are in my scratch folder):

- HTTP status 200
- Date: Sat, 28 Nov 2026 18:19:13 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (130606 bytes downloaded)
- ETag "1fe2e-6614965db526b"
- sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

This matches the Last-Modified header, length, ETag and sha256 recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

In the section "Bounds on A(n,6,w)" the columns are w = 4..14. Row n = 26 reads 52, 260, 910, 2600-2971, 3603, 5997, 9025, and then for w = 11:

```
<td><a href="cwc/d6/a26.6.11.12225H">12225</a><sup>Cha</sup>-42017<sup>Mo</sup></td>
```

So the lower bound is 12225 and the upper bound is 42017. The table prints only w <= n/2 (row 26 stops at w = 13), so the mirror cell A(26,6,15) is not printed separately. It is the same cell under complement symmetry. The check 12225 < 12335 <= 42017 holds, a margin of 110 words. Because d = 6, the table prints an upper bound, so I did not need to compute a Johnson bound.

My role did not include comparing against the arXiv papers that the criterion names (Echols, Lysenstoen, newer ones). I did not check them, and I give no verdict on them.

## 3. Rebuild

I copied the package to a Linux x86-64 machine and ran `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the package folder there.

- Compiler: c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, flags from rebuild.sh: `-O2 -mpopcnt -std=c++17`.
- Architecture: x86_64.
- Python: 3.12.3.

Before reading the files I compared hashes: the sha256 of the object, cwbst.cpp, seed_to_rows.py, chain.tsv and rebuild.sh on the remote copy were identical to the package. My first copy attempt was aborted by a tar permission problem. I removed that partial copy (only inside my remote folder) and copied again before starting the run.

The run started at about 17:56:34 UTC, and rebuild.out was last written at 18:10:39 UTC. The replay summed to 823.4 CPU seconds as printed by the program; the original runs took 1285.8 s. A copy of rebuild.out is in my scratch folder. Excerpt:

```
seed sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37
start words: 8733
step 1: size 12226, random seed 5003: RESULT FOUND pen 0 steps 1561233 restarts 0 cpu 278.6
step 2: size 12227, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.7
step 3: size 12228, random seed 1001: RESULT FOUND pen 0 steps 752 restarts 0 cpu 4.8
...
step 110: size 12335, random seed 1001: RESULT FOUND pen 0 steps 398 restarts 0 cpu 4.7
search output equals the object (without its first line), byte for byte
PASS
```

All 110 steps ended in `RESULT FOUND`, each with the step count recorded in chain.tsv, and the last line is PASS.

### Does the replay depend only on what is published?

I read the scripts in how-we-built-it/ to answer this.

- **rebuild.sh:**
  - Its only external input is the start code URL. It checks that file against a fixed sha256.
  - It derives the start file with `seed_to_rows.py ... 25 lengthen 0`.
  - It runs cwbst with the parameters from chain.tsv: random seed, tabu min/max, restart limit, and a CPU cap of 3600 s.
  - It chains each step's output file into the next step.
  - It never reads the object until the final comparison.
- **seed_to_rows.py:**
  - Parses the `$BASE=16` hex file.
  - Pads each word on the left to 25 binary digits.
  - Appends the digit 0 (the lengthening step). It applies no other transformation.
- **cwbst.cpp:**
  - Its randomness comes only from std::mt19937 seeded by the argument. The padding sample for step 1 uses its own mt19937 drawn from that generator. C(26,11) times 8733 exceeds its 4e9 enumeration limit, so step 1 uses the random-sample path.
  - unordered_set is used only to test membership, so its iteration order cannot change the result.
  - The CPU limit only decides whether a run stops before it finds a solution. Every recorded run finished well under 3600 s.
  - There is no hidden input.
- **chain.tsv vs logs/original-runs.tsv:** the sizes, seeds and step counts agree on all 110 rows (0 mismatches).

The final comparison is honest. rebuild.sh pipes `grep -v '^#'` of the object (the file without its single header line) into `cmp -s` against the last step's output file. That is a byte-for-byte comparison, and the replay passed it. The replay was built with a different compiler and different flags (-O2 instead of the original -O3 -march=native) and still produced identical output. Together with the identical step counts, this shows the result does not depend on the build.

## 4. Start code and overlap

I fetched https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H once with curl:

- HTTP 200
- Date: Sat, 28 Nov 2026 18:19:15 GMT
- Last-Modified: Tue, 10 Nov 2026 12:58:39 GMT
- Content-Length: 69873
- sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37

This equals SEED_SHA in how-we-built-it/rebuild.sh.

My own derivation (overlap.py in my scratch folder) pads each hex word to 25 bits, checks weight 11, and appends a 0. Output:

```
start words 8733 distinct 8733
start code min distance 6
object words 12335 also in start code 8655
object words ending in 1 3639
```

8655 shared words matches README.md ("shares 8655 of its 12335 words with the start code").

## Problems found

None that affect the claim. Two documentation lapses:

- how-we-built-it/COMMANDS.md says `logs/rebuild-run.log` holds the output of a replay, but the package has no such file. logs/ holds only original-runs.tsv.
- RUN_IT_YOURSELF.md shows the replay output as "(not yet run)".

## Reasoning

- The object is exactly what README.md says: same hash, 12335 distinct weight-11 words of length 26, minimum distance 6 over all pairs, and the same distance histogram.
- It sits strictly above the table's lower bound 12225 and not above the upper bound 42017, on a table page identical to the claimant's snapshot.
- A full replay from the published start code, on a different compiler and machine, reproduced it byte for byte, with every step's step count matching the record.
- The start code hash and the 8655-word overlap both match.

pass: true
