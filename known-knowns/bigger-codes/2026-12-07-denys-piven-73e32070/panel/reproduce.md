# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:37:37Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker (python3 -I, all pairs, no sampling; char i = bit i; skips '#' lines; checks length 26, alphabet, weight 11, distinctness):
```
words 12544 mindist 6
```
sha256 of object/A-26-6-11-12544words.txt: 73e320703328c24c5874fcf83349fc2b36fd7dad8ac17f5c64dafbf2f9315cb7 (matches README prefix 73e32070).

## 2. Package checker and corrupted copy
Clean copy, `sh verify-it-yourself/run_checks.sh`, last lines:
```
route 1 minimum distance: 6
route 2: 689920 subsets of size 9, 0 clashes
OK: A(26,6,11) >= 12544
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
Corrupted copy (word 6 overwritten with word 7, i.e. a duplicate): package checker printed `sha256 differs from 7...` and `FAIL`. My own checker also rejected it (distinctness assertion). Note: the package checker fails here already on the sha256 comparison; the planted-bug tests cover the distance/weight/duplicate logic separately and were rejected.

## 3. Lineage and maximality
Downloaded a26.6.11.12504H with one curl (header `$BASE=16`, then hex words):
- 12504 words, 12504 distinct, all weight 11, all < 2^26, minimum distance 6 (valid A(26,6,11) code, all 78M pairs checked).
- 001F003F: weight 11, not in the start code, minimum distance to the 12504 words = 6 (>= 6 as claimed).
- Words shared between object and start code: 11817 (matches README). The object contains 001F003F.
- Maximality: C code marking, for every object word, itself plus all weight-11 words at distance 2 or 4 (5940 neighbours each) in a 2^26 bitmap; total weight-11 words counted = 7726160 = C(26,11); words addable to the object = 0. The object is maximal.
- Also cwc on start+001F003F (12505 words) lists 0 addable words (consistent with step 1 of COMMANDS.md, which says the 12504 code has exactly one addable word).

## 4. Method smoke test and logs
Built cwc and mis2 (cc -O3 -march=native), no errors. Start file: 12504 hex words + 001F003F. `rr.py 26 6 11 start.txt best.txt 2 20 work 0.1 10`: 20 trials, 3m41s wall. Regions 628-975 words, 683-1589 free candidates. Size stayed >= 12505 every round; one IMPROVED line, `IMPROVED 12505 -> 12506` (trial 11). Output best.txt re-checked independently: 12506 words, distinct, weight 11, min distance 6. So the tooling runs, keeps codes valid, and grows the code (modestly in this short run; the claimed 12544 was not reproduced and is not expected to be).

Logs vs COMMANDS.md:
- hour1-chain2-seed2.log: 92 rounds (COMMANDS: 92), first size 12505, last 12514, 8 IMPROVED lines, all strictly increasing, round sizes never decrease, no skips.
- hour2-chain3-seed13.log: 226 rounds (COMMANDS: 226), first size 12514, last 12544, 28 IMPROVED lines, strictly increasing, round sizes never decrease.
- Region sizes across the two logs: 569-1429, matching the README range "569-1429 words in the logged chains". Region fractions consistent with 0.1 and 0.15 of ~12.5k.
- (The IMPROVED lines print "start -> best", so consecutive lines do not chain a->b, b->c; that is a log format fact, not an inconsistency.)

## 5. Problems found
none material. Minor, non-affecting the claim:
- Header comment of how-we-built-it/mis2.c still says "weight-15 words ... distance < 12" (stale; the code takes t as a parameter and is used with t=8 here).
- Chains other than chain 2 (hour 1) and chain 3 (hour 2) have no logs in the package; their sizes in COMMANDS.md are unverifiable (not needed for the claim).
- I did not verify the table page's bounds (12504/42017) or the "not yet in the table" statement; the 12504 file itself exists with that name.

pass: true
