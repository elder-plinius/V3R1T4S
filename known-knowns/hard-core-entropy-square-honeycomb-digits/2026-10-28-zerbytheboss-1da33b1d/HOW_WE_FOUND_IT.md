# How We Found It

contributor text, unverified

## Narrative
The square-lattice hard-core lattice gas at unit activity (OEIS A085850) counts independent vertex sets on square grid graphs (OEIS A006506). In 1999, Rodney J. Baxter used the Corner Transfer Matrix (CTM) variational method to compute 43 fractional digits:
$$\kappa = 1.5030480824753322643220663294755536893857810$$
noting that the last two or three digits (`810`) were uncertain. Live OEIS A085850 DATA stores 40 fractional digits (41 significant digits).

To establish all 64 fractional digits (65 total significant digits) of `object/a085850_certified_digits.txt` cleanly while separating numerical convergence from finite-width rigorous bounds, we implemented independent high-precision MPFR solvers alongside exact periodic cylinder transfer-matrix bounds.

### Method 1: Baxter's Unrotated Square-Lattice IRF CTMRG (256-to-264-bit MPFR)
In `how-we-built-it/ctmrg_hsq_mpfr.cpp`, we formulated the nearest-neighbor hard-core face weight on the unrotated square lattice $\mathbb{Z}^2$ in two diagonalized spin sectors ($s \in \{0, 1\}$), converging to $\Delta \kappa < 10^{-69}$. Across five consecutive truncations $\chi = 96 \to 100 \to 104 \to 108 \to 112$, all 64 fractional digits (and 65th fractional digit `3`) remain invariant, converging to `1.503048082475332264322066329475553689385781038610305062028101735933849...`.

### Method 2: Reflection-Symmetric 45-Degree Bipartite-Decimated MPO VUMPS (256-bit MPFR)
In `how-we-built-it/vumps_hsq_mpfr.cpp`, we integrated out the black checkerboard sublattice analytically, mapping the model onto an unconstrained 4-spin interaction $W_{\text{rot}}(a,b,c,d) = 1 + (1-a)(1-b)(1-c)(1-d) \in \{1, 2\}$ on the $45^\circ$-rotated white sublattice with $\kappa = \sqrt{\kappa_{\text{rot}}}$. Factoring $M = \begin{pmatrix}1 & 1 \\ 1 & 2\end{pmatrix} = L L^T$ yields a symmetric $D_W = 2$ row-to-row transfer MPO ($F_R = F_L$) solved via Variational Uniform MPS (Krylov-Arnoldi environment, Lanczos center updates, QR + Higham scaled Newton polar factors) to gradient norm $< 10^{-34}$. Across four consecutive bond dimensions $D = 120 \to 124 \to 128 \to 132$, all 64 fractional digits match Method 1 identically, converging to `...28101735933706...` at $D = 132$.

### Method 3 Corroboration: 45-Degree Bipartite-Decimated Sublattice CTMRG (256-bit MPFR)
In `how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp`, we independently ran symmetric IRF CTMRG directly on the $45^\circ$-rotated unconstrained sublattice Hamiltonian. Across $\chi_{\text{rot}} = 92 \to 96 \to 100 \to 104$, all 64 fractional digits match both Method 1 and Method 2 (`...28101735933818...` at $\chi_{\text{rot}} = 104$). All three methods confirm Baxter's flagged digits 41–43 are `810` (`p3`).

### Finite-Width Collatz-Wielandt Enclosures (Not `p1`)
Separately, we computed complete ordered positive Perron eigenvectors in the dihedral $D_W$ orbit basis for $W = 16$ (99 orbits), $W = 18$ (209 orbits), and $W = 20$ (455 orbits), shipped in `verify-it-yourself/full_vec_W{16,18,20}.json`. Applying the exact periodic transfer matrix $T_W$ directly in integer arithmetic with outward rounding gives $\kappa \in [1.5030478350206217571994246, 1.5030480849057569125593737]$ ($W = 20/16$, span $2.50 \times 10^{-7}$) and $\kappa \in [1.5030479948344469221566007, 1.5030480849057569125593737]$ ($W = 20/18$, span $9.01 \times 10^{-8}$). Neither interval reaches the 20-decimal `p1` threshold, so `p1` is not claimed.
