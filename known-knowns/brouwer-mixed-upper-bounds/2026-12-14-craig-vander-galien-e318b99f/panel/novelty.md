# N(5,7,3) ≤ 3246

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 3259. The proposal improves it by 13 words. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [2592, 3259] at d = 3, binary row 5, ternary column 7. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=10) has no improvement here.

From N(4,7,3) ≤ 1747 (Vander Galien), a binary split gives 2 × 1747 = 3494. From N(6,6,3) ≤ 2332, retaining two symbols gives ⌊3 × 2332/2⌋ = 3498. Including the other proposed cells would give 3480 from a neighboring cell. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 3246.

The proof uses 16 integer shell inequalities alongside character rows. [Chen, Zhu and Long](https://doi.org/10.5281/zenodo.23599648) give binary bounds. I used Chang’s N(2,8,3) ≤ 1249 and N(2,11,3) = 26244 from Brouwer’s notes. His preprint concerns two binary coordinates. I could not locate its full text. [Loop’s mixed code collection](https://github.com/loopstudioapp/science/tree/main/results/003-mixed-binary-ternary-codes) gives lower bounds only.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
