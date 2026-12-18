# N(4,10,4) ≤ 12825

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 12887. The proposal improves it by 62 words. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [7128, 13122] at d = 4, binary row 4, ternary column 10. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=10) has no improvement here.

From N(4,9,3) ≤ 12887, ternary puncturing gives 12887. From N(3,10,4) ≤ 6581, a binary split gives 2 × 6581 = 13162. Even adopting the companion N(4,9,3) ≤ 12847 would leave a further improvement of 22. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 12825.

The proof uses 14 integer shell inequalities alongside character rows. [Chen, Zhu and Long](https://doi.org/10.5281/zenodo.23599648) give binary bounds. [Loop’s mixed code collection](https://github.com/loopstudioapp/science/tree/main/results/003-mixed-binary-ternary-codes) gives lower bounds only.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
