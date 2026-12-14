# N(8,6,4) ≤ 3026

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 3027. The proposal improves it by one word. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [2304, 3027] at d = 4, binary row 8, ternary column 6. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=10) gives 3027.

From N(7,6,4) ≤ 1536, a binary split gives 2 × 1536 = 3072. From N(8,5,4) ≤ 1024, a ternary split gives 3 × 1024 = 3072. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 3026.

The certificate applies recursive shortening in 11320 triple inequalities. [Hashimoto’s paper](https://doi.org/10.5281/zenodo.24912280) and [certificates](https://doi.org/10.5281/zenodo.24912240) treat homogeneous alphabets. [Loop’s mixed code collection](https://github.com/loopstudioapp/science/tree/main/results/003-mixed-binary-ternary-codes) gives lower bounds only.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
