# CRITERION

context: subagent

I independently read `README.md` and parsed each line of `object/code.txt` as one hexadecimal integer. The file contains 8,328 distinct integers in the range `[0, 2**27)`, each with exactly 9 set bits. I enumerated all 34,673,628 unordered pairs and computed the population count of their XOR. The minimum is exactly 6.

At the 2026-12-14 13:08 UTC check, Brouwer’s distance-6 table listed 8,326 as the lower bound and 23,673 as the upper bound in the length-27, weight-9 cell. The submission satisfies `8326 < 8328 <= 23673`. The table has no separate length-27, weight-18 entry. Complementing all 27 bits is a distance-preserving bijection between weight-9 and weight-18 words, so the same bounds apply. [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html)

Echols reports distance-6 improvements at weights 5, 6 and 8. Lysenstøen’s four improvements concern lengths 23 and 24. Dzoba gives 8,324 as the then-listed lower bound and 8,112 as the best code obtained in the reported group searches. Adel Iskandar does not report a result for this cell. My literature search found no equal or larger bound for this cell or its complement among newer arXiv papers. [Echols](https://arxiv.org/html/2608.13906v1), [Lysenstøen](https://arxiv.org/abs/2607.19550), [Dzoba](https://arxiv.org/html/2610.24025v1), [Adel Iskandar](https://arxiv.org/html/2611.24958v1)

The explicit witness is checked deterministically, so the criterion requires no statistical null model.

confirmed_scope: The explicit code in code.txt establishes A(27,6,9) ≥ 8328, improving the checked Brouwer lower bound of 8326.

pass: true
