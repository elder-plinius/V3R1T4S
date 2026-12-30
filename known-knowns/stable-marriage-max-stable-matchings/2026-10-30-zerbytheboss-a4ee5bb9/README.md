# Stable Marriage: Order-17 Instance with 206,728 Stable Matchings

## What
Explicit complete strict preference profile of order n = 17 for 17 men and 17 women admitting exactly 206,728 stable matchings, verified independently by Irving-Leather rotation poset closed-set enumeration and Gusfield stable matching lattice walk, strictly exceeding the OEIS A357271 / Thurber Appendix C bound 200,832 by 5,896 and the best direct sum 195,472 by 11,256.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (run from this folder). Expected last line: `PASS`.
Main commands inside it:
- Method 1 (Python, standard library): `python3 -I verify-it-yourself/count_stable.py --prefs object/instance_n17.txt --expect 206728`
- Method 2 (C): compiled `smcount3` executing both rotation poset ideal enumeration and verified lattice walk.

The object file `object/instance_n17.txt` has SHA-256 `a4ee5bb91e8b1422d460df2330349a9e04140ebb017714b2bbb25398f60bd1c0`.

## Compared to
| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---|---|---|---|
| OEIS A357271 data line (Thurber 2002 Appendix C, $G_{17}$) | n = 17 | 200832 | 206728 | https://oeis.org/A357271 | 2026-10-30T06:23:50Z |
| Best direct sum ($16 \oplus 1$ of $G_{16}$ and $K_1$) | n = 17 | 195472 | 206728 | https://oeis.org/A357271 | 2026-12-08T16:52:56Z |

Note on Thurber Appendix C compositions and direct sums at n = 17: Because 17 is prime, no non-trivial equal-size lexicographic product $A[B]$ ($n_1 \cdot n_2 = 17$, $n_1, n_2 > 1$) exists, but direct sums and Thurber's Appendix C constructions still apply at $n = 17$. Using today's best published and merged blocks ($n=1$: $1$; $n=2$: $2$, $n=3$: $3$, $n=4$: $10$, $n=5$: $16$ via Knuth / Eilers / OEIS A357269; $n=6$: $48$ via Benjamin-Converse-Krieger 1995 and M. Jo 2026 `doi:10.5281/zenodo.22909380`; $n=7$: $85$ via M. Jo 2026 `doi:10.5281/zenodo.23329599`; $n=8$: $268$ via Thurber 2002 / A357271; $n=9$: $365$ via Ong et al. `a357271_1.txt`; $n=10$: $1,000$ via Thurber 2002 / A357271; $n=11$: $1,690$ via Ong et al. `a357271_1.txt`; $n=12$: $6,472$ via Thurber 2002 Appendix C $DS_3[K_2]$ / A357271; $n=13$: $9,836$ via V3R1T4S merged `2026-10-15-r-nikhil-30437fed`; $n=14$: $24,992$ via $Jo_7[K_2]$; $n=15$: $30,362$ via V3R1T4S merged `2026-10-15-r-nikhil-ed514711`; $n=16$: $195,472$ via Thurber 2002 $G_{16}$ / A357271):
- **Best direct sum ($\sum n_i = 17$):** `195,472` ($16 \oplus 1 = 195,472 \times 1$; next largest: $12 \oplus 5 = 103,552$, $13 \oplus 4 = 98,360$, $9 \oplus 8 = 97,820$, $10 \oplus 7 = 85,000$, $11 \oplus 6 = 81,120$, $14 \oplus 3 = 74,976$, $15 \oplus 2 = 60,724$), all strictly below `206,728`.
- **Later December 2026 preprint check (`hexagon:2612.00383v1`, Tohid Atashbar):** Improves $n=9$ to $420$ and $n=11$ to $1,854$; the resulting direct sums at $n=17$ are $9 \oplus 8 = 420 \times 268 = 112,560$ and $11 \oplus 6 = 1,854 \times 48 = 88,992$, leaving $16 \oplus 1 = 195,472$ as the maximum direct sum (strictly below `206,728`).
- **Thurber Appendix C (`A357271` / `A069156` / `A069124`):** `200,832` ($G_{17}$, equivalent to bordering $G_{16}$ by one pair; unequal-block 2-composition $G_8 \circ Ong_9$ gives `98,211` and doubly-bordered `ed514711` gives `30,788`), strictly below `206,728` by `+5,896`.

## Not claimed
- Nothing about the maximum f(17) itself: this is a lower bound (an explicit instance), not a proof of optimality.
- Nothing about any other order n; one cell per package.
- No claim that the instance is unique or minimal.

## Credits
- Donald E. Knuth, Mariages stables (1976) (posed the problem of maximizing stable matchings)
- Dan Gusfield, R. W. Irving, The Stable Marriage Problem: Structure and Algorithms, MIT Press (1989) (rotation poset theory and lattice traversal)
- A. T. Benjamin, C. Converse, H. A. Krieger, "How do I marry thee? Let me count the ways!", Discrete Applied Mathematics 59 (1995) 285-292, https://doi.org/10.1016/0166-218X(95)80006-P ($n=6: 48$)
- Edward G. Thurber, "Concerning the maximum number of stable matchings in the stable marriage problem", Discrete Mathematics 248 (2002) 195-219, https://doi.org/10.1016/S0012-365X(01)00194-7 (Appendix C composition bounds and $G_{16}=195,472$, $G_{17}=200,832$)
- Dan Eilers, OEIS A357269 and A357271 sequences
- Ryan Ong, Bethany Ang, Abigail Ho, Dan Eilers, Justin Marks, Genti Buzi, IFoRE 2024 / OEIS 2025 (`a357271_1.txt`, including $n=9: 365$, $n=11: 1,690$)
- Myunglae Jo, "A computer-assisted proof that the maximum number of stable matchings of order seven is 85", Zenodo (2026-10-13), https://doi.org/10.5281/zenodo.23329599 ($n=7: 85$; preprint, not peer reviewed) and order-6 preprint https://doi.org/10.5281/zenodo.22909380 ($n=6: 48$; not peer reviewed)
- V3R1T4S merged packages `known-knowns/stable-marriage-max-stable-matchings/2026-10-15-r-nikhil-30437fed` ($n=13: 9,836$) and `2026-10-15-r-nikhil-ed514711` ($n=15: 30,362$)
