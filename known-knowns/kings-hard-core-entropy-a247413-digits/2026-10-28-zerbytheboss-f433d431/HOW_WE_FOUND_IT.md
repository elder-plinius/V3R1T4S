# How We Found It

contributor text, unverified

## Narrative
The King's hard-core gas on the square lattice models non-attacking kings on an $n \times n$ chessboard at unit activity (nearest-neighbour and diagonal exclusion). Equivalently, it counts tilings of $(n+1) \times (n+1)$ squares with $1 \times 1$ and $2 \times 2$ tiles (OEIS A063443).
In 2025, Kai Liang computed 18 digits (`1.34264395112460129`) via corner transfer matrix renormalization group (CTMRG) in *Independent Set Enumeration in King Graphs by Tensor Network Contractions* (arXiv:2505.12776). On October 18, 2026, Anzal Abidi updated OEIS A247413 to 26 digits.

To establish 36 fractional digits cleanly while separating numerical convergence from finite-width rigorous bounds, we implemented two independent arbitrary-precision tensor-network solvers in 192-bit MPFR (`how-we-built-it/ctmrg_king_mpfr.cpp` and `how-we-built-it/vumps_king_mpfr.cpp`) alongside exact periodic cylinder transfer-matrix bounds.

### Method 1: Baxter's Block-Sparse IRF CTMRG (192-bit MPFR)
We represented the plaquette exclusion constraint $\omega(a, b, c, d) = \mathbf{1}[a + b + c + d \le 1]$ directly in the two spin sectors ($s \in \{0, 1\}$), maintaining diagonalized corner matrices $A_0, A_1$ and half-row transfer matrices $F_{00}, F_{01}$. At each RG step, we formed the extended symmetric corners, sorted eigenvalues by magnitude $|\lambda_i|$, and iterated to fixed-point convergence ($\Delta \kappa < 10^{-48}$). Across $\chi = 52 \to 56 \to 60 \to 64$, all 37 fractional digits of `1.3426439511246012978517301618757403957` remain stable, converging to `1.342643951124601297851730161875740395719437...`.

### Method 2: Reflection-Symmetric Row-to-Row MPO VUMPS (192-bit MPFR)
Independently, we formulated the exact king row-to-row transfer matrix as a 2-bond-dimension MPO ($D_W = 2$) with exact algebraic reflection symmetry $F_R[0] = F_L[0] + F_L[1]$, $F_R[1] = F_L[0]$. We solved the variational uniform MPS fixed-point equations via Krylov-Arnoldi environment contraction, Lanczos center-tensor updates, and QR + Higham scaled Newton polar decompositions to gradient norm $< 10^{-23}$ across bond dimensions $D = 16, 28, 40, 48, 52, 56, 60, 64, 68$. Across the final four truncations $D = 56 \to 60 \to 64 \to 68$, all 36 claimed fractional digits match Method 1 identically, and $D = 60, 64, 68$ confirm the 37th digit `7` (`1.342643951124601297851730161875740395719168...` at $D = 68$).

### Finite-Width Collatz-Wielandt Enclosure (Not `p1`)
Separately, we computed complete ordered positive Perron eigenvectors in the cyclic-orbit basis for periodic cylinders $W = 16$ (143 orbits), $W = 20$ (766 orbits), and $W = 24$ (4,341 orbits), shipped in `verify-it-yourself/full_vec_W{16,20,24}.json`. Applying the exact transfer matrix $T_W$ directly in integer arithmetic with outward rounding certifies $\kappa \in [1.3426438426051860068438247, 1.3426439524786839214392354]$ (span $1.10 \times 10^{-7}$, 6 shared decimal places). Because 6 shared decimal places falls short of the 12-decimal `p1` threshold, we do not claim `p1`.
