context: fresh Codex subagent (internal review)

confirmed_scope: Every subset of {0,1} × {0,1,2}⁸ with Hamming distance at least three between distinct words has at most 656 elements.

The full proposed upper-bound criterion applies. The Lean theorem covers every subset because the ambient space is finite. It counts the bit mismatch once and each ternary mismatch once, with no linearity, balance or symmetry hypothesis. This matches the [published definition](https://neilsloane.com/doc/Me226.pdf).

I checked the shell overlaps and kernel recurrence independently. The integer loads have sum 18|C| and sum of squares at most 34|C|. Summing (t−1)(t−2) ≥ 0 gives 20|C| ≤ 13,122, whereas 657 words require 13,140. Lean formalizes the entire implication under the [maintainer’s proof rule](https://github.com/elder-plinius/V3R1T4S/pull/1462#issuecomment-7706660628). Distance samples play no role in the inference.

[Brouwer’s table and notes](https://aeb.win.tue.nl/codes/23codes.html) give 486 ≤ 656 < 666 on 14 December 2026. Fixing the bit gives 2 × 333 and fixing one ternary coordinate gives 3 × 222. Both yield 666. This counts once with [draft #1462](https://github.com/elder-plinius/V3R1T4S/pull/1462). The optimum and bank acceptance remain open.

pass: true
