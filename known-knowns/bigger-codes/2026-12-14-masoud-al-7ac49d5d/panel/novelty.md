# Novelty review for A(26,6,12)

context: Independent literature and record review

# Novelty review for A(26,6,12)

At 2026-12-14T13:08:51Z, the raw Brouwer table gave 15,128 [Sma] ≤ A(26,6,12) ≤ 50,169. The `d=6` table stops at weight 13 in row 26. Complementation identifies A(26,6,14) with the same cell and gives that cell the same lower and upper bounds. The candidate contains 15,131 words, an increase of 3 over the highest lower bound I found. See `RECORD.md` for the fetch receipt. [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html)

I searched the last 24 months for the direct and complementary parameters and checked Echols’s Table 1 and Lysenstøen’s four improved bounds. I also checked Rosin’s Table 1, Dzoba’s prescribed-automorphism paper and Iskandar’s cyclic-orbit paper, and Chang’s single-cell upper-bound paper. These sources provide no higher value for the target. [Echols](https://arxiv.org/html/2608.13906v1) · [Lysenstøen](https://arxiv.org/html/2607.19550v1) · [Dzoba](https://arxiv.org/html/2610.24025v1) · [Iskandar](https://arxiv.org/html/2611.24958v1) · [Chang](https://arxiv.org/abs/2611.00173) · [Rosin](https://arxiv.org/html/2603.00174v1)

I checked V3R1T4S’s trophy case, the `constant-weight-codes` and `bigger-codes` records, and open and closed PR search results. No same-cell or complementary-cell V3R1T4S pull request returned for the exact parameter and count queries. I checked the public CWC and Echols source trees and release listings. The upstream CWC, V3R1T4S and Echols GitHub release endpoints returned no releases. [V3R1T4S PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+constant-weight-codes) · [CWC upstream](https://github.com/DenysPiven/constant-weight-codes) · [Echols’s repository](https://github.com/williamechols/cwc-seeded-tabu-search)

The adjacent published certificates give these one-coordinate shortening maxima. Padding any eligible length-25 code from the table gives a smaller cardinality as well. Coordinate relabelling, complementation and deletion preserve or reduce cardinality.

- 24,921 words for A(27,6,12) give at most 13,845 words across all 27 coordinate slices fixed to 0. [Certificate](https://aeb.win.tue.nl/codes/cwc/d6/a27.6.12.24921H)
- 28,134 words for A(27,6,13) give at most 13,546 words across all 27 coordinate slices fixed to 1. [Certificate](https://aeb.win.tue.nl/codes/cwc/d6/a27.6.13.28134H)

The certificate credited to Basma Smart with Claude is the closest public construction I found. The submitted `code.txt` retains 14,930 of its 15,128 words, removes 198 and inserts 201. In the bipartite graph with an edge for each cross-conflict at Hamming distance below six, the changes form 22 components of size 1 removed / 1 inserted and 1 component of size 176 removed / 179 inserted. I also exhausted every weight-12 word at length 26: zero outside words can be inserted while preserving the public certificate, and none of the 85 outside words with exactly one blocker form a distance-six pair sharing that blocker. Thus a direct insertion or a one-word-for-two swap cannot improve the public certificate. I count this coordinated enlargement as a new lower-bound witness under step 6. The exhaustive check covers direct insertions and one-word-for-two exchanges, while the component counts describe the submitted changes. [Public same-cell certificate](https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15128H)

pass: true
