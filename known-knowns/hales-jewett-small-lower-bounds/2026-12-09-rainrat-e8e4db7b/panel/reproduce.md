# Reproduce — skeptic review of the 97-point colouring claim

context: fresh-context AI reviewer within this run

## What I did

Wrote my own checker from the Definition quoted in `CLAIM.md` before reading
`check_1d.py` / `check_1d.c`, in scratch space outside the run directory. Strict
parser: exactly five whitespace-separated fields per line, field 0 = position,
fields 1–3 must be the literal `0`, field 4 = colour in 0..2. Then enumerated
every `{c, c+k, c+7k}` with `k >= 1` and `c + 7k <= N-1`, no sampling.

Three independent enumerations of the same definition, written three ways
(base/step over `(k, c)`; over ordered pairs `(b, d)` with `d-b` divisible by 6;
over ordered pairs `(a, d)` with `d-a` divisible by 7). All three produce the
identical triple set and identical verdicts.

## Numbers (`colouring_97.txt`, N = 97)

- lines: 97; every line exactly five fields; middle fields all literal `0`
- positions: exactly `0..96` once each, in order; colours in `{0,1,2}`, counts 33/31/33
- triples enumerated: **624** (= sum over k=1..13 of 97−7k)
- monochromatic triples: **0**
- third-framing cross-check: 624 triples, 0 mono; sets identical across framings
- determinism: my checker byte-identical over repeated runs; both author checkers
  byte-identical over repeated runs
- implied value: colouring of 97 points with no mono homothet ⇒ `G_3({0,1,7}) > 97`
  ⇒ `>= 98`; against the paper's `>= 87` that is an improvement of 11 (98−87)

Controls (scratch copies, so the pass is not vacuous): planted monochromatic
triples at `(0,1,7)`, `(89,90,96)` and `(0,6,42)` are all caught; duplicated
position, dropped line, colour `3`, and a four-field line are all rejected.

## Format claim: confirmed by discriminating tests

- position really is field 0: reversing the position field gives 44 monochromatic
  triples and FAIL, so the field-0 value steers the check.
- colour really is the last field: with the first middle field set to a constant 0
  and real colours in the last field, both checkers PASS — a middle-field colour
  reading would have produced 624 monochromatic triples and FAIL.
- middle fields inert: overwriting fields 1–3 with junk (`-9`..`999`) leaves both
  checkers' counts at 624 / 0 / PASS.
- code inspection agrees: Python uses `p[0]` and `p[-1]`; C uses `v[0]` and
  `v[k-1]`; both reject missing/extra positions via coverage over `0..N-1`.

## Calibration object (`appendix_d_017.txt`, N = 86)

- 86 lines, five fields, positions `0..85` once each, colours in `{0,1,2}`
- triples: **486** (= sum over k=1..12 of 86−7k); monochromatic: **0**
- byte-identical (as a colour string) to the `G3({0,1,7}) >=87` string in Appendix D
  of `paper_extracts.txt` (41+41+4 = 86 cells)
- so the checkers are calibrated on the paper's own witness: they reproduce the
  paper's stated fact and then accept the larger object

Both author checkers on both files agree with my checker: 624/0/PASS and
486/0/PASS. No source was re-fetched; only the saved extract and the recorded
hashes were used, and neither data file changed during review.

## Residual notes (not defects)

- `paper_extracts.txt` does not itself quote Definition 18; the definition used is
  the one quoted in `CLAIM.md`, and the checkers implement exactly that.
- The Python checker silently overwrites a duplicate position, but its
  `set(col) != set(range(N))` test turns that into a hard error, and I verified
  the permutation property independently anyway.
- Theorem-level status ("`open`, `>= 87`") is outside this lens; the saved extract
  is consistent with it.

pass: true
