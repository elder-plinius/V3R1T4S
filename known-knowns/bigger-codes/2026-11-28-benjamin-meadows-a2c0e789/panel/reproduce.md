# REPRODUCE verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:46:32Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition: each non-`#` line must be 27 characters of 0/1, parsed as a Python int; weight exactly 12; all words distinct; popcount of the XOR of every pair, no sampling. I read verify-it-yourself/check_cw.py only after this.

Output on object/A-27-8-12-3393words.txt:

```
sha256 a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d
header lines 1 '# A(27,8,12) >= 3393: 3393 binary words of length 27 and weight 12, pairwise distance >= 8; found by 6 chained runs of a'
words 3393 distinct 3393
pairs 5754528 expected 5754528
min distance 8
histogram {8: 649397, 10: 297536, 12: 2434306, 14: 970222, 16: 1118441, 18: 233242, 20: 49326, 22: 770, 24: 1288}
OK
```

`shasum -a 256` gives the same sha256 as the brief and README.md. Word count 3393, minimum distance 8, and the histogram equal what README.md and RUN_IT_YOURSELF.md state (5754528 pairs; distribution 8:649397 ... 24:1288). The claimant's checker, read afterwards, checks the same things in the same way.

## 2. The table cell

One plain curl request at 2026-11-28T17:56:35Z (headers and body kept in my scratch folder):

```
http_code 200 size 130606
Date: Sat, 28 Nov 2026 17:56:35 GMT
Content-Length: 130606
Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
ETag: "1fe2e-6614965db526b"
sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189
```

The page sha256 is identical to the one in the-record-we-beat/RECORD.md. In section "Bounds on A(n,8,w)" (header columns w = 5..14), row `<th>27</th>`, the eighth cell (w = 12) reads in the page source:

```
<td><a href="cwc/d8/a27.8.12.3387H">3387</a><sup>Mea</sup>-10460<sup>KT</sup></td>
```

Lower bound 3387 (label Mea: Benjamin Meadows), upper bound 10460 (label KT). The table lists w only up to n/2, so the mirror cell A(27,8,15) is not printed separately; by complement it is the same cell. d = 8, so an upper bound is printed and no Johnson bound computation is needed. Check: 3387 < 3393 <= 10460 holds (margin 6).

## 3. Rebuild

The package was copied to a Linux x86-64 machine (my first copy failed to extract because the package's read-only directory modes blocked file creation; I deleted that partial copy inside the named folder and copied again with writable modes; file sha256 sums on the remote side matched, object sha256 a2c0e789...). There `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` was started at 2026-11-28T17:56:14Z. Compiler: `c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0` (GCC), architecture x86_64, flags from rebuild.sh `-O2 -mpopcnt -std=c++17`; Python 3.12.3. The full rebuild.out (copied to my scratch folder):

```
seed sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe
start words: 3387
step 1: size 3388, random seed 5001: RESULT FOUND pen 0 steps 16231030 restarts 16 cpu 756.3
step 2: size 3389, random seed 1011: RESULT FOUND pen 0 steps 1229560 restarts 1 cpu 62.4
step 3: size 3390, random seed 5001: RESULT FOUND pen 0 steps 21031063 restarts 21 cpu 998.7
step 4: size 3391, random seed 1004: RESULT FOUND pen 0 steps 2202685 restarts 0 cpu 101.1
step 5: size 3392, random seed 5001: RESULT FOUND pen 0 steps 18185807 restarts 18 cpu 847.8
step 6: size 3393, random seed 1017: RESULT FOUND pen 0 steps 2240188 restarts 2 cpu 113.5
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS. Every step reached penalty 0 at exactly the step count in how-we-built-it/chain.tsv and logs/original-runs.tsv. Replay CPU total 2879.8 s against 1543.7 s originally (slower machine, shared load; CPU time only decides when a run would give up, at 3600 s per step here, so it does not change the output).

What the replay depends on (from reading rebuild.sh, seed_to_rows.py, chain.tsv, cwbst.cpp):

- Input: only the start code downloaded from https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H, sha256-checked against a constant in rebuild.sh. seed_to_rows.py is called with `27` and no `lengthen`/`shorten` argument, so it only converts the `$BASE=16` hex lines to 27-digit 0/1 rows in file order; no lengthening or shortening is applied.
- Settings: n, w, d, target size, random seed, tabu min/max and restart threshold all come from chain.tsv; each step's output file is the next step's input.
- Program: cwbst.cpp uses only std::mt19937 seeded from the command line (plus a second mt19937 seeded from the first for the padding sample), integer arithmetic, and an unordered_set used only for membership tests, so the result does not depend on compiler, hash order or timing. Since C(27,12) x 3387 = 58879133820 > 4e9, the added word is chosen from a seeded random sample of 1180986 weight-12 words (least penalty within that sample), not from all words; this is also deterministic. The CPU clock is used only to stop a run.
- Comparison: `grep -v '^#' object/A-27-8-12-3393words.txt | cmp -s - "$prev"`, where `$prev` is the last step's output and is reached only if every step ended with the recorded `RESULT FOUND pen 0 steps N`. The object has one `#` line, so this is an honest byte-for-byte comparison of the rebuilt code with the object minus its header. The bit order is consistent: cwbst reads and writes character i as bit i, so the rows round-trip unchanged.

## 4. Start code and overlap

One plain curl request at 2026-11-28T18:18:56Z: HTTP 200, Date Sat, 28 Nov 2026 18:19:03 GMT, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, Content-Length 27105, sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe, equal to SEED_SHA in how-we-built-it/rebuild.sh. (rebuild.sh itself downloaded the same file once more on the remote machine, as the task's replay step requires.) The README states the derivation is the hosted code itself (no lengthening or shortening). My own decoder (overlap.py in my scratch folder) reads the `$BASE=16` lines as 27-bit ints:

```
start words 3387 distinct 3387
start weights {12: 3387}
start min distance 8
object words also in start code 3143 of 3393
start words not in object 244
```

3143 shared words equals README.md ("shares 3143 of its 3393 words with the start code").

## Problems found

None that affect the claim. Minor documentation points: how-we-built-it/COMMANDS.md refers to `logs/rebuild-run.log`, which is not in the package; README.md's "1 word of least distance shortfall" is least within a seeded random sample of 1180986 words, not over all weight-12 words (no effect on reproducibility). Comparison with the arXiv papers named in the success criterion is outside this role's checks and was not done here.

## Reasoning

The object is exactly the file the claim names (sha256 matches), it is a valid constant-weight code with 3393 words, length 27, weight 12, minimum distance 8 (every pair checked by my own code), its size lies strictly above the live table's lower bound 3387 and below its upper bound 10460, and an independent replay on a different machine and compiler from the published start code, recorded seeds and settings reproduced it byte for byte, with every intermediate step count matching the record. The start code's hash and the 3143-word overlap match the README.

pass: true
