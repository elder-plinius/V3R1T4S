# N(7,7,5) ≤ 1046

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 1047. The proposal improves it by one word. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [648, 1047] at d = 5, binary row 7, ternary column 7. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=11) gives 1047.

From N(6,7,5) ≤ 563, a binary split gives 2 × 563 = 1126. From N(8,6,5) ≤ 755, retaining two symbols gives ⌊3 × 755/2⌋ = 1132. Including the other proposed cells would give 1124 from a neighboring cell. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 1046.

The certificate applies recursive shortening in 10199 triple inequalities. [Hashimoto’s paper](https://doi.org/10.5281/zenodo.24912280) and [certificates](https://doi.org/10.5281/zenodo.24912240) treat homogeneous alphabets. [Loop’s mixed code collection](https://github.com/loopstudioapp/science/tree/main/results/003-mixed-binary-ternary-codes) gives lower bounds only.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
