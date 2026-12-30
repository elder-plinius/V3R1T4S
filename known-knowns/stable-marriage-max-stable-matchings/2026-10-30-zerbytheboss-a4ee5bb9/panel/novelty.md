context: independent novelty verifier (OEIS A357271/A069156/A069124, Zenodo, and merged repo records)

Novelty evaluation against live status sources, literature, and merged repository records:

1. Live Status Source:
   - URL: `https://oeis.org/A357271`
   - Fetched: 2026-10-30T06:23:50Z
   - HTTP status: 200 OK
   - SHA-256: `fd27d7c9ede8781f1fac606a633c62938a7bda778fc04f8557f26278a7c95143`
   - Data line for n = 17: lists lower bound `a(17) = 200,832`.

2. Ong et al. (IFoRE 2024 / OEIS 2025) linked file `a357271_1.txt`:
   - Contains improved instances only for odd n up to 15 (n=7: 81, n=9: 365, n=11: 1690, n=13: 7123, n=15: 27059).
   - Contains no entry for n = 17.

3. Repository Merged Records (`known-knowns/stable-marriage-max-stable-matchings/`):
   - `2026-10-14-r-nikhil-ec9b2daf`: n = 13 (7,698)
   - `2026-10-14-r-nikhil-3a7359d3`: n = 15 (27,510)
   - `2026-10-15-r-nikhil-30437fed`: n = 13 (9,836)
   - `2026-10-15-r-nikhil-ed514711`: n = 15 (30,362)
   - No package or merged record exists for n = 17.

4. Thurber Appendix C Compositions and Direct Sums of Best Published and Merged Blocks (n = 17):
   - Best published and merged blocks for n = 1..16 (all sourced):
     - n = 1..5: 1, 2, 3, 10, 16 (Knuth 1976; D. Eilers; OEIS A357269 https://oeis.org/A357269)
     - n = 6: 48 (Benjamin, Converse, and Krieger, Discrete Appl. Math. 59 (1995), doi:10.1016/0166-218X(95)80006-P; OEIS A357271; M. Jo 2026 https://doi.org/10.5281/zenodo.22909380)
     - n = 7: 85 (M. Jo, Zenodo 2026-10-13, https://doi.org/10.5281/zenodo.23329599; supersedes Ong et al. 81 and Thurber 71)
     - n = 8: 268 (Thurber 2002 / OEIS A357271 https://oeis.org/A357271)
     - n = 9: 365 (Ong et al., IFoRE 2024 / OEIS linked file https://oeis.org/A357271/a357271_1.txt, lb(9)=365)
     - n = 10: 1,000 (Thurber 2002 / OEIS A357271)
     - n = 11: 1,690 (Ong et al., https://oeis.org/A357271/a357271_1.txt, lb(11)=1690)
     - n = 12: 6,472 (Thurber 2002 Appendix C, DS3[K2] / OEIS A357271)
     - n = 13: 9,836 (V3R1T4S merged `2026-10-15-r-nikhil-30437fed`)
     - n = 14: 24,992 (lexicographic product $Jo_7[K_2]$ from M. Jo n=7: 85 and Knuth $K_2$, above Ong7[K2] = 23,744 and A357271 = 20,176)
     - n = 15: 30,362 (V3R1T4S merged `2026-10-15-r-nikhil-ed514711`)
     - n = 16: 195,472 (Thurber 2002 $G_{16}$ / OEIS A357271)
   - Multiplicative lexicographic products $A[B]$ ($n_1 \cdot n_2 = 17$, $n_1, n_2 > 1$) do not exist because 17 is prime, whereas direct sums and Thurber's Appendix C constructions do apply at n = 17.
   - Best direct sum ($\sum n_i = 17$) of today's best published and merged blocks: **195,472**, achieved by $16 \oplus 1$ ($195,472 \times 1$). Every other partition yields at most 103,552 ($12 \oplus 5 = 6,472 \times 16 = 103,552$; $13 \oplus 4 = 9,836 \times 10 = 98,360$; $9 \oplus 8 = 365 \times 268 = 97,820$; $10 \oplus 7 = 1,000 \times 85 = 85,000$; $11 \oplus 6 = 1,690 \times 48 = 81,120$; $14 \oplus 3 = 24,992 \times 3 = 74,976$; $15 \oplus 2 = 30,362 \times 2 = 60,724$).
   - Best Thurber (2002) Appendix C value at n = 17: **200,832** (listed in OEIS A357271, A069156, and A069124, realized by $G_{17}$, equivalently bordering $G_{16} = 195,472$ by one pair; unequal-block $G_8 \circ Ong_9$ gives 98,211 and doubly-bordered `ed514711` gives 30,788; note that Thurber's 2002 PDF `doi:10.1016/S0012-365X(01)00194-7` / CORE is behind a Cloudflare gate so additional Appendix C formulas beyond OEIS A357271/A069156/A069124 were not read from the full PDF).
   - Post-review December 2026 preprint check: Tohid Atashbar (`hexagon:2612.00383v1`, https://hexagonmath.org/pdf/2612.00383v1) increases $n=9$ to $420$ and $n=11$ to $1,854$, yielding $9 \oplus 8 = 420 \times 268 = 112,560$ and $11 \oplus 6 = 1,854 \times 48 = 88,992$ (neither doubles to $n=17$ because $17$ is odd), so $16 \oplus 1 = 195,472$ remains the largest direct sum.
   - Both the Thurber Appendix C bound (200,832) and the best direct sum (195,472) remain strictly below 206,728.

5. Comparison:
   - Candidate instance stable matching count: 206,728.
   - Best prior n = 17 bound (OEIS A357271 / Thurber Appendix C $G_{17}$): 200,832 (best direct sum: 195,472).
   - Margin: +5,896 stable matchings (+2.94% over 200,832; +11,256 over 195,472).
   - The result strictly exceeds the OEIS A357271 / Thurber Appendix C bound (200,832) and the best direct sum of published and merged blocks (195,472).

pass: true
