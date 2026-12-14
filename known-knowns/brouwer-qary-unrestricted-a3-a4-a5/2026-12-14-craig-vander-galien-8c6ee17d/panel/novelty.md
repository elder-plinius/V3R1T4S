# A3(13,6) ≤ 1416

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 1449. The proposal improves it by 33 words. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/ternary-1.html) returned HTTP 200 at 2026-12-14T05:17:44Z. The interval is [729, 1449] at rows 13ub and 13lb, column d = 6. [Gijswijt, Schrijver and Tanaka, Table 1](https://diamhomes.ewi.tudelft.nl/~dgijswijt/papers/nonbinarycodes.pdf#page=13) gives 1449 and lists 1562 for Delsarte.

From A3(12,5) ≤ 1545 (Vander Galien), ternary puncturing gives 1545. From N(1,12,6) ≤ 1068 (Vander Galien), retaining two symbols gives ⌊3 × 1068/2⌋ = 1602. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 1416.

The certificate has 55 center inequalities including punctured uncovered centers. [Hashimoto’s paper](https://doi.org/10.5281/zenodo.24912280) and [eight certificates](https://doi.org/10.5281/zenodo.24912240) omit this cell. [Meadows’s A3(15,5) construction](https://github.com/elder-plinius/V3R1T4S/pull/1402) is a lower bound.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
