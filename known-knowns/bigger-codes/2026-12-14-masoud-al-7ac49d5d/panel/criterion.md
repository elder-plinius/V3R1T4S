# CRITERION

context: Independent check of packaged witness and published bounds

# CRITERION

I independently read `README.md` and parsed each line of `object/code.txt` as one hexadecimal integer. The file contains 15,131 distinct integers in the range `[0, 2**26)`, each with exactly 12 set bits. I enumerated all 114,466,015 unordered pairs and computed the population count of their XOR. The minimum is exactly 6.

At the 2026-12-14 13:08 UTC check, Brouwer’s distance-6 table listed 15,128 as the lower bound and 50,169 as the upper bound in the length-26, weight-12 cell. The submission satisfies `15128 < 15131 <= 50169`. The table has no separate length-26, weight-14 entry. Complementing all 26 bits is a distance-preserving bijection between weight-12 and weight-14 words, so the same bounds apply. [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html)

Echols reports distance-6 improvements at weights 5, 6 and 8. Lysenstøen’s four improvements concern lengths 23 and 24. My literature search found no equal or larger bound for this cell or its complement among newer arXiv papers, including the construction tables of Dzoba and Adel Iskandar. [Echols](https://arxiv.org/html/2608.13906v1), [Lysenstøen](https://arxiv.org/abs/2607.19550), [Dzoba](https://arxiv.org/html/2610.24025v1), [Adel Iskandar](https://arxiv.org/html/2611.24958v1)

The explicit witness is checked deterministically, so the criterion requires no statistical null model.

confirmed_scope: The explicit code in code.txt establishes A(26,6,12) ≥ 15131, improving the checked Brouwer lower bound of 15128.

pass: true
