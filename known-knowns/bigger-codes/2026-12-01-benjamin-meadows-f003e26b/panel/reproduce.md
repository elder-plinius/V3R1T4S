# REPRODUCE verdict: constant-weight-codes, cell A(23,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:49Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`) from the definition before opening verify-it-yourself/. It reads object/A-23-6-11-3647words.txt, allows only one `#` line and only as the first line, requires every other line to be exactly 23 characters from {0,1}, converts each to a Python int, checks weight 11, distinctness, and the popcount of the XOR of every pair (no sampling). Output:

```
sha256 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa
words 3647
distinct 3647
pairs 6648481 expected 6648481
hist 6:247607 8:769099 10:1841444 12:2128139 14:1195797 16:414441 18:49387 20:1803 22:764
min distance 6
OK
```

`shasum -a 256` gives the same hash, f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa. Word count (3647), pair count (6648481), minimum distance (6) and the full distance histogram are identical to the numbers in README.md and RUN_IT_YOURSELF.md. After my own check I read verify-it-yourself/check_cw.py. It checks the same properties plus the bounds, and I found nothing wrong in it.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

- request started (date -u): 2026-12-01T05:09:13Z
- HTTP status: 200
- Date: Tue, 01 Dec 2026 05:09:14 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (body 130741 bytes)
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (the same page as in the-record-we-beat/RECORD.md: same hash, Last-Modified and ETag)

In the section "Bounds on A(n,6,w)", the header columns are w = 4..14. Row 23 has eight cells, w = 4..11, and the last one, w = 11, reads:

```
<td><a href="cwc/d6/a23.6.11.3646H">3646</a><sup>Mi</sup>-7953</td>
```

Lower bound 3646, upper bound 7953. The table lists only w up to n/2, so the mirror cell A(23,6,12) is not printed; by complement symmetry it is the same cell. Since d = 6, an upper bound is printed and the Johnson-bound fallback is not needed. 3646 < 3647 <= 7953 holds, a margin of 1 word.

## 3. Rebuild

I copied the package into my scratch folder and, from that copy, ran `nice -n 15 sh how-we-built-it/rebuild.sh` once. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; architecture arm64 (so no -mpopcnt; flags -O2 -std=c++17). python3 on PATH was the Homebrew one. Output:

```
seed sha256 f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea
start words: 3646
step 1: size 3647, random seed 5025: RESULT FOUND pen 0 steps 5022163 restarts 5 cpu 90.2
search output equals the object (without its first line), byte for byte
PASS
nice -n 15 sh how-we-built-it/rebuild.sh  90.38s user 0.64s system 83% cpu 1:49.63 total
exit 0
```

It ends in PASS. The step count (5022163) and restart count (5) are the same as in how-we-built-it/logs/original-runs.tsv and logs/rebuild-run.log, although the original runs were on Linux x86-64 with -O3 -march=native and mine was on arm64 with -O2. This is evidence that the search does not depend on the platform.

I read the build files:

- **rebuild.sh:** downloads only the start code, checks its sha256 against a fixed value, converts it, compiles cwbst.cpp, runs each row of chain.tsv with its recorded seed and tabu settings, requires each step to end with the recorded step count, then compares the output with `grep -v '^#' object/...` using `cmp -s`. The object has exactly one `#` line, the first, so this is an honest byte-for-byte comparison against the object without its first line. The output being compared is a fresh file in a mktemp folder that the search writes. No copy of the object is read anywhere.
- **seed_to_rows.py:** in this run it is called with only the file and n = 23, so no lengthening or shortening is applied. It decodes the `$BASE=16` hex rows into 23-digit 0/1 strings in file order.
- **chain.tsv:** one step: size 3647, seed 5025, tabu 5 15, restart 1000000, 5022163 steps.
- **cwbst.cpp:** reads only the seed file and its arguments. The randomness comes only from std::mt19937 seeded with the given seed. The padding word comes from a random sample drawn by a second mt19937, seeded from the first: C(23,11)*3646 exceeds 4e9, so the program samples instead of taking every word. CPU time only decides when the run stops; it is checked every 1024 steps against a 3600 s cap. Restarts re-read the same seed file. The output is written only when the recomputed full penalty is 0. Nothing in the replay depends on anything except the published start code, the recorded seed and the recorded settings.

## 4. Start code and overlap

One plain curl request to the start-code URL named in README.md, https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3646H: request started 2026-12-01T05:11:31Z, HTTP 200, Date Tue, 01 Dec 2026 05:11:32 GMT, Last-Modified Thu, 26 Nov 2026 15:21:35 GMT, Content-Length 25531. Its sha256 is f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea, equal to SEED_SHA in how-we-built-it/rebuild.sh. The rebuild script had also downloaded this URL once, inside its own run.

The derivation stated in README.md is the code itself, with no lengthening or shortening. I applied it with my own code (overlap.py in my scratch folder): hex rows to 23-bit binary strings, MSB first. Output:

```
seed words 3646 distinct 3646
seed weights [11]
seed min distance 6
object words 3647 shared with seed 3575 new 72
identical leading words in order 47
```

README.md says the object shares 3575 of its 3647 words with the start code, and my count is the same.

## Problems found

None.

## Reasoning

Every check in my role holds:

- The object is exactly what README.md says: same sha256, 3647 distinct words of length 23 and weight 11, minimum distance 6 over all pairs.
- It beats the live table's lower bound of 3646 for A(23,6,11) and stays under the upper bound of 7953. The mirror cell is the same cell under complement symmetry.
- It rebuilds byte for byte on a different architecture and compiler, from the published start code (sha256 checked), the recorded seed and the recorded settings, with no lengthening or shortening.
- The overlap with the start code matches the claim.

Checking the arXiv sources named in the criterion is outside the REPRODUCE role, so I did not check them.

pass: true
