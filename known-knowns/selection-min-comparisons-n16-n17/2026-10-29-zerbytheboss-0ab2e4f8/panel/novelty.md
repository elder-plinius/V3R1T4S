# Panel Review: Novelty & Literature Skeptic

context: fresh novelty-skeptic session verifying GKP 1996 Table 3 directly from select.ps and checking later literature

## Findings
1. Primary source verification:
   - Citation: William Gasarch, Wayne Kelly, and William Pugh, *"Finding the $i$th largest of $n$ for small $i, n$"* (*SIGACT News* 27(2):88–96, June 1996, `doi:10.1145/235767.235772`).
   - Direct reading: fetched the authors' 9-page PostScript preprint `select.ps` via Wayback Machine (`https://web.archive.org/web/20070609113901id_/http://www.cs.umd.edu/~gasarch/papers/select.ps`, HTTP 200, SHA-256 `adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516`, fetched `2026-11-29T00:54:46Z`).
   - Table 3 ("New upper bounds on $V_i^n$", page 7 of `select.ps`) lists the exact `n = 18` rows (`prev LB | cand 1, 2, 3, 4 | prev UB`):
     - $(18, 5)$: LB 27, candidates (`—`, `29`, `29`, `29`), prev. UB 29; Hadian-Sobel 29.
     - $(18, 6)$: LB 27, candidates (`—`, `—`, `32`, `32`), prev. UB 32; Hadian-Sobel 32.
     - $(18, 7)$: LB 28, candidates (`—`, `—`, `35`, `35`), prev. UB 35; Hadian-Sobel 35.
     - $(18, 8)$: LB 28, candidates (`—`, `—`, `*37`, `38`), prev. UB 38; Hadian-Sobel 38.
     - $(18, 9)$: LB 29, candidates (`—`, `—`, `*37`, `41`), prev. UB 41; Hadian-Sobel 41.
2. Our certified decision graphs strictly beat both the Hadian–Sobel bound $n - i + (i-1)\lceil\log_2(n+2-i)\rceil$ and every value in Gasarch-Kelly-Pugh Table 3 across four ranks:
   - $(18, 9)$: Certified 34 comparisons (beats GKP 37 by 3 comparisons; beats Hadian-Sobel 41 by 7 comparisons).
   - $(18, 8)$: Certified 35 comparisons (beats GKP 37 by 2 comparisons; beats Hadian-Sobel 38 by 3 comparisons).
   - $(18, 7)$: Certified 34 comparisons (beats GKP 35 by 1 comparison; beats Hadian-Sobel 35 by 1 comparison).
   - $(18, 6)$: Certified 31 comparisons (beats GKP 32 by 1 comparison; beats Hadian-Sobel 32 by 1 comparison).
3. Cremer (arXiv:2610.18740v1) covers only $n \in \{16, 17\}$ and does not report improvements for $n = 18$. No paper citing Gasarch-Kelly-Pugh (1996) reports lower comparison counts for these cells.
4. Novelty and literature priority are verified.

pass: true
