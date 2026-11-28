# REPRODUCE verdict: constant-weight-codes, cell A(29,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:22:19Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, Python 3.15.2 standard library, run with `-I`) from the definition before reading verify-it-yourself/. It parses each non-`#` line as a Python int and asserts length 29, alphabet {0,1}, weight 5 and distinctness, then computes the distance of every pair (no sampling).

`shasum -a 256 object/A-29-4-5-4539words.txt`:
```
361549aae402910f2436949c8df2bbd647b677cffe25382c673efa40aef5dfb6
```
The checker's output:
```
header lines: 1 word lines: 4539
M = 4539
pairs = 10298991 expected 10298991
min distance = 4
histogram: {4: 260813, 6: 1738353, 8: 4619842, 10: 3679983}
all distances >= D: True
PASS
```
This matches README.md: the sha256, 4539 words, minimum distance 4 and 10298991 pairs. After my own check I read and ran verify-it-yourself/run_checks.sh. It ended in `PASS` (margin 48), and all three planted bugs were rejected.

## 2. Table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html with one plain curl request:
- HTTP status 200
- Date: Sat, 28 Nov 2026 18:20:39 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (the body is 130606 bytes)
- ETag "1fe2e-6614965db526b"
- body sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

This is the same Last-Modified, length and sha256 as the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

From the source, section "Bounds on A(n,4,w)" ("For now, lower bounds only. Optimum values are indicated by a dot."), row `<th>29</th>`, column w=5:
```
<td><a href="cwc/d4/a29.4.5.4491H">4491</a><sup>Ad</sup></td>
```
The sub-table "Bounds on A(n,4,5)" also prints `4491<sup>Ad</sup>` for n=29. The cell has no dot, and the label Ad is "Peter Adel, email 2026-11-09 with 13 new codes." The table's columns run only to w=15 (w <= n/2), so the mirror cell A(29,4,24) is not printed separately.

The table gives no upper bound for d=4, so I computed the Johnson bound myself: A(29,4,5) <= floor(29/5 floor(28/4 floor(27/3 floor(26/2)))). The chain is 13, 117, 819, 4750, so the bound is 4750. The check holds: 4491 < 4539 <= 4750.

## 3. Rebuild

I copied the package into my scratch folder and ran `nice -n 15 sh how-we-built-it/rebuild.sh` once from that copy. It ran from 2026-11-28T18:21:24Z to 18:21:35Z, with real 11.63 s and user 9.91 s. The toolchain was Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0, on an arm64 machine, so no `-mpopcnt`. Abridged output:
```
seed sha256 dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735
start words: 3822
step 1: size 4492, random seed 1003: RESULT FOUND pen 0 steps 2042 restarts 0 cpu 0.1
step 2..33: steps 0 each
step 34..44: steps 92 35 6 12 981 1181 250 321 1177 623 1
step 45: size 4536 ... steps 38724
step 46: size 4537 ... steps 25077
step 47: size 4538 ... steps 31318
step 48: size 4539, random seed 1001: RESULT FOUND pen 0 steps 177792 restarts 0 cpu 2.6
search output equals the object (without its first line), byte for byte
PASS
```
All 48 step counts equal chain.tsv. The sizes, seeds and steps in chain.tsv also equal logs/original-runs.tsv. The original CPU column sums to 26.6 s, which matches README's "27 CPU seconds". The original runs used a 120 s CPU cap and the rebuild uses 3600 s. This does not affect the result, because the limit is checked only every 1024 steps and every run finished far below either cap.

I read cwbst.cpp, seed_to_rows.py, chain.tsv and rebuild.sh. The replay depends only on the inputs it is supposed to:
- **Inputs.** It uses the downloaded start file, which is checked against a pinned sha256, plus the seed, size, tabu min/max and restart value from each chain.tsv row. Every later run reads only the previous run's output.
- **Determinism.** All randomness comes from `std::mt19937` seeded from argv. Its output sequence is fixed by the C++ standard, and `rng() %` is applied to it directly. For the padding pool, C(29,5) x base = 118755 x about 4491, which is under the program's 4e9 limit, so it is built by full Gosper enumeration in increasing order, not by sampling. The `unordered_set` is used only for membership tests. Time enters only through the CPU-limit check.
- **Derivation.** seed_to_rows.py reads `$BASE=16` hex lines, writes each as 28 binary digits (most significant first) and appends one 0 digit (`lengthen 0`), keeping the file's order. It does not shorten anything or apply any other transformation.
- **Comparison.** The final run's output is compared with `cmp -s` against `grep -v '^#' object/...`, so the object minus its one header line must match byte for byte. The object file is never read as an input to the search. If any step's RESULT line differs from the recorded one, `ok=0` and the script prints FAIL.

## 4. Start code and overlap

I fetched https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H once with plain curl:
- HTTP status 200
- Date: Sat, 28 Nov 2026 18:21:44 GMT
- Last-Modified: Wed, 04 Nov 2026 21:18:23 GMT
- Content-Length: 30585
- sha256 dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735, equal to SEED_SHA in rebuild.sh

rebuild.sh also downloads this file once itself, as the brief's step 3 requires.

My own derivation (overlap.py in my scratch folder) parses the hex words, writes each as 28 binary digits and appends a 0. Its output:
```
seed words: 3822 seed min distance: 4
object words: 4539
shared with derived start code (MSB-first, append 0): 3651
shared under reversed bit order (sanity): 128
object words ending in 1 (use the new column): 717
object last-column counts: {'0': 3822, '1': 717}
seed_to_rows output equals my derivation (order kept): True
```
3651 shared words matches README.md ("shares 3651 of its 4539 words with the start code"). The start code is a valid A(28,4,5) code of 3822 words with minimum distance 4, as README says.

## Problems found

None.

The arXiv comparisons in the criterion (arXiv:2608.13906, arXiv:2607.19550, newer papers) are not part of the REPRODUCE role's numbered checks, and I did not perform them. My pass covers only the checks this role was given.

## Reasoning

- The object is what README.md says: the sha256, size, weight and minimum distance all match.
- Its size is strictly above the table's current lower bound 4491, which is unchanged since the claimant's fetch, and not above the Johnson bound 4750.
- It is rebuilt byte for byte from the published start code. That code is pinned by sha256 and only lengthened by a 0 column. The rebuild used the recorded seeds and settings and was run with Apple clang on arm64.

pass: true
