# Reproduce — skeptic verification of the claim object

context: independent reviewer (fresh context)

Scope: read only the claim package. I wrote my own checker from the
definition quoted in the claim statement **before** reading `check_gallai.py` / `check_gallai.c`.

## Definition used (verbatim from the claim statement, arXiv:2606.22155 Def. 18)

`G_r(S)` = least `N` such that every `r`-colouring of `N` consecutive integers
contains a monochromatic homothet `b + kS` (`k >= 1`) lying inside them.
For `S = {0,1,3}` and the window `{0,...,N-1}`, a homothet is
`{b, b+k, b+3k}` with `k >= 1` and `b + 3k <= N-1`.

Consequence (re-derived): a clean colouring of `N` points proves `G_4 > N`,
hence `G_4 >= N+1`. With `N = 98` this gives `G_4({0,1,3}) >= 99`.

## My independent implementations (scratch space)

1. `own_check.py` — exhaustive nested loops over all `b`, `k` (no sampling).
2. `own_check2.py` — structurally different per-colour bitmask arithmetic
   (`M & (M>>k) & (M>>(3k))`, masked to valid `b`).
3. Inline `awk` — a third exhaustive enumeration.
4. Differential test: 300 random 1–6 point mutations of the certificate,
   comparing my counter against both author checkers; 0 disagreements.

## Structural properties of the objects

| file | lines | positions exactly 0..N-1 | colours ⊆ 0..3 | colour set |
|---|---|---|---|---|
| colouring_98.txt | 98 | yes | yes | {0,1,2,3} |
| published 93-point witness (external, sha256 `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`) | 93 | yes | yes | {0,1,2,3} |

No duplicate position, no missing position, no index out of range.

## Exhaustive homothet result

For `N = 98`: `sum_{b=0}^{97} floor((97-b)/3) = 1552` triples enumerated.
**0 monochromatic.** Confirmed by all three of my implementations and by both
author checkers (1552 checked, 0 bad). For the published 93-point witness: 1395 triples,
0 monochromatic (matches the baseline statement in RUN_IT_YOURSELF.md).

Sensitivity controls: an all-one-colour 98-point colouring yields 1552/1552
violations under both author checkers; a targeted/random mutation set yields
identical violation counts across all implementations. The checkers are neither
blind nor silently truncating (count matches the closed-form exactly).

Determinism: three repeated runs of each author checker produced byte-identical
output (stable md5). My checkers likewise produce identical output on repeat.

## Derived value

- Clean colouring of 98 points ⇒ `G_4({0,1,3}) > 98` ⇒ `G_4 >= 99`.
- `99 - 94 = 5`, so "beats the published `>= 94` by five" is arithmetically correct.
- The 93-point baseline witness is itself clean ⇒ reproduces `G_4 >= 94`.
- Because every prefix of a clean colouring is clean, this also settles the
  claimed `N = 95, 96, 97, 98` windows (they admit clean colourings).

## Notes / caveats (do not affect the claimed value)

- the reproduction notes says a colouring of `{0,...,97}` "proves `G_4 > 97`,
  i.e. `>= 99`". The "i.e." is an off-by-one slip: `G_4 > 97` means `>= 98`.
  The correct step `G_4 > 98 ⇒ >= 99` appears in the claim statement and is what the
  object actually establishes; the final value `>= 99` is right. the reproduction notes
  line 48 itself uses the correct convention for the 93-point witness.
- The saved arXiv page whose sha256 is quoted in the status record is **not**
  present in the package, so that hash and the literature/novelty claims are not
  verifiable from the saved files. That is a status/novelty question, outside
  what this reproduce role can confirm; the mathematical witness stands on its own.

## Verdict

Every property claimed of `colouring_98.txt` holds, the exhaustive enumeration
over all 1552 homothets is clean under three independent implementations, the
derived bound `G_4({0,1,3}) >= 99` follows from the quoted definition, and the
result is deterministic. No mismatch, no missing object.

pass: true
