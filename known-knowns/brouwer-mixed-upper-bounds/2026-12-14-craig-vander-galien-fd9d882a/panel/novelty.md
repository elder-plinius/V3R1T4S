# N(5,9,7) ≤ 173

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 174. The proposal improves it by one word. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [73, 174] at d = 7, binary row 5, ternary column 9. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=11) gives 174.

From N(4,9,7) ≤ 96, a binary split gives 2 × 96 = 192. From N(6,8,7) ≤ 130, retaining two symbols gives ⌊3 × 130/2⌋ = 195. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 173.

The certificate applies recursive shortening in 3187 triple inequalities. [Hashimoto’s paper](https://doi.org/10.5281/zenodo.24912280) and [certificates](https://doi.org/10.5281/zenodo.24912240) treat homogeneous alphabets. [PR #1365](https://github.com/elder-plinius/V3R1T4S/pull/1365) gives a lower bound of 78 here.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
