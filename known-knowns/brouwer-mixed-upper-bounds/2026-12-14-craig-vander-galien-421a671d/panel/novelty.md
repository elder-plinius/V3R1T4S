# N(8,5,3) ≤ 3082

context: fresh Codex subagent (NOVELTY)

The strongest prior upper bound I found for unrestricted codes is 3087. The proposal improves it by 5 words. This review covers the numerical value only.

[Brouwer](https://aeb.win.tue.nl/codes/23codes.html) returned HTTP 200 at 2026-12-14T05:17:43Z. The interval is [2560, 3087] at d = 3, binary row 8, ternary column 5. [Litjens, Table 1](https://arxiv.org/pdf/1606.06930#page=10) gives 3087.

From N(9,4,3) ≤ 2129 (Vander Galien), retaining two symbols gives ⌊3 × 2129/2⌋ = 3193. From N(7,5,3) ≤ 1606 (Vander Galien), a binary split gives 2 × 1606 = 3212. I propagated splits, punctures, alphabet changes and padding to a fixed point, including [Vander Galien’s 118 earlier bounds](https://doi.org/10.5281/zenodo.25164848). Permuting coordinates or symbols preserves the alphabet counts and distance. No combination tested reaches 3082.

The proof uses 29 integer shell inequalities alongside character rows. [Chen, Zhu and Long](https://doi.org/10.5281/zenodo.23599648) give binary bounds. I used Chang’s N(2,8,3) ≤ 1249 and N(2,11,3) = 26244 from Brouwer’s notes. His preprint concerns two binary coordinates. I could not locate its full text. [Loop’s mixed code collection](https://github.com/loopstudioapp/science/tree/main/results/003-mixed-binary-ternary-codes) gives lower bounds only.

I searched the exact cell online and checked OpenAlex, Zenodo, GitHub repositories and release assets for mixed Hamming packings and nonbinary codes from 2024-12-14 through 2026-12-14. [Naszvadi’s data](https://gitlab.wigner.hu/naszvadi.peter/codes) stop at length eight. I found no equal or stronger upper bound.

The V3R1T4S [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known results](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) (529 open, 870 closed) and [releases](https://github.com/elder-plinius/V3R1T4S/releases) contained no competing upper bound.

pass: true
