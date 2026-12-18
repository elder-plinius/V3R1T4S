# CRITERION skeptic verdict: varbench-variational-energy-records, Heisenberg/triangular_144_O

What I looked at: claim/ only (CLAIM.md, REPRODUCE.md, checker/, data/, object/). I ran REPRODUCE.md and two scripts of my own (../mine/calib.py, ../mine/big.py). Extracted files and scratch were deleted afterwards.

## Reproduction
- `object/CLEAN_M800.tar` sha256 = 533aa3b4...a1fc28, which matches `object/CLEAN_M800.tar.sha256`. `data/Heisenberg_triangular_144_O.md` sha256 = 231ddfa2...109b126, which matches CLAIM.md.
- `checker/check_energy.py work/mps CLEAN_M800 diag 8` printed N = 0.99999999999995, E_A = E_D = -298.56125011189005, E_C - E_A = -2.3e-13, `CHECK: AGREE`. It took about 2 minutes.

## Clause-by-clause check

1. **Same Hamiltonian (Pauli convention, J = 1).** The checker uses -2*sqrt(3) "(T+T)0" per bond in the block2 SU(2) form. I tested this convention against my own dense Pauli-matrix ED (sum of sigma^a_i sigma^a_j built with Kronecker products; no code from checker/) on 3x4, mirrored 4x3 and 4x4 open triangular clusters. In all three, block2 SU(2) DMRG equals ED within 5e-13 (for example 4x4: -30.838573237442). So the scale and sign are VarBench's sigma.sigma. The table's DMRG row code (data/...12x12.cc) uses spin-1/2 operators, so its energy is 4x the ITensor value. Taking that into account, the conventions agree.
2. **Same lattice and open boundaries.** I built the bond list myself: every pair of sites in an open 12x12 grid separated by (1,0), (0,1) or (1,1). That gives 385 bonds. The degree histogram is {2:2, 3:2, 4:40, 6:100}, which is correct for an open triangular rhombus. This is the ITensor `triangularLattice(12,12,YPeriodic=false)` graph and the `heisenberg_2d.jl --J2 1` graph. The (1,-1)-diagonal variant is isomorphic to it under y -> 13-y; my mirrored-cluster calibration shows the same equivalence numerically. I mapped my bonds to MPS positions with `object/perm_diag.json` directly, not with checker/order.py. The result is E = -298.56125011189005, identical to the checker.
3. **Filling / sector.** The MPS target is `<N=144 S=0>`, with spin-1/2 site bases. A spin Hamiltonian has no filling. S = 0 is a symmetry sector of H, so any normalised state in it gives an upper bound. No restriction is violated.
4. **Genuine variational state, exact <H>.** <H> is a full MPS-MPO-MPS contraction divided by <psi|psi> (norm 1 - 5e-14). It is not a sweep energy or an extrapolation. Three different MPO constructions agree within 1e-12, and my independent bond list gives the same value. Sanity checks:
   - Bond-type partial sums are (1,0): -112.04 over 132 bonds, (0,1): -117.80 over 132, (1,1): -68.72 over 121. Every average lies within the per-bond range [-3, 1].
   - The trivial triangle lower bound is -429, so the energy is physically allowed.
   - E/N = -0.5183 in spin-1/2 units. This is above the bulk value of about -0.5445, which is plausible for open edges.
   - sigma_new = 0.
5. **Margin against every row of the file.** The best row is -296.677327164 (DMRG chi=3000, no sigma, so 0). The required margin is max(0, 1e-6*|E|) = 2.99e-4. The actual margin is 1.88392, so the bar is passed. The only row with a sigma is the 2D gated RNN (-294.896, sigma 0.060). Its required margin is 0.18 and E is 3.67 below it. There is no ED row (N = 144), so the ED exclusion does not apply.
6. **Published comparator (arXiv:2505.20406 Fig. 14(a)), using only the numbers CLAIM.md gives.**
   - -0.51748122 x 4 x 144 = -298.06918 (Pauli).
   - sigma estimate: 4*sqrt(0.0126*144/1e4) = 0.0539. This assumes Var/N is in spin-1/2 units and the samples are independent.
   - Required margin: max(3*sqrt(0 + 0.054^2), 2.99e-4) = 0.162, so the bar is -298.2312.
   - Actual margin: 0.49207. The arithmetic in CLAIM.md is correct.
   - The pass is not knife-edge. It fails only if the true sigma is above 0.164, about 3x the estimate (for example from strong autocorrelation or a different variance unit). A Pauli-unit reading of Var/N would make sigma 4x smaller.
   - Not checked by me: whether the figure value was read correctly, whether the paper's "open L = 12" cluster is this exact rhombus, whether the varbench file was re-fetched live just before the claim, and whether any other published value exists. These belong to the NOVELTY skeptic.
7. **Null tests.** I evaluated the same state on the same bond graph with wrong site-to-MPS assignments:
   - Unpermuted (column) labels: -72.66.
   - Random relabelling: -7.06.
   - Mirrored-diagonal graph mapped onto the state: -169.82.

   So the -298.56 is specific to the claimed graph embedding and is not an artefact of a lenient bond list. In the real ordering the energy is a property of H on that graph and the state, and it is an upper bound regardless of how the state was produced.

## Hidden quantifiers and definitions
- "Evaluated by the skeptic": satisfied. I recomputed the energy with an independently built bond list and an ED-calibrated operator convention.
- "sigma = 0 for exact MPS contractions": applies here, because the contraction is exact.
- "Every published variational energy … found by an arXiv search" and "file re-fetched live immediately before claiming": I can only confirm that the margin against the one comparator listed is computed correctly. These two quantifiers are for the NOVELTY skeptic to discharge. My pass is conditional on that skeptic finding no lower published value and no newer row in the live file.
- Nothing is stretched. This is the full success criterion, not a partial win, and it is not subsumed by any table row.

confirmed_scope: The normalised SU(2) S = 0 block2 MPS in object/CLEAN_M800.tar (144 sites, 800 multiplets, site order object/perm_diag.json) has an exactly contracted energy <H> = -298.56125011189005 for H = sum over the 385 bonds of the open 12 x 12 triangular lattice of sigma_i . sigma_j (VarBench Pauli convention), which is 1.8839 below the best row (-296.677327164) of the fetched data/Heisenberg_triangular_144_O.md and, on the figures given in CLAIM.md, 0.492 below the arXiv:2505.20406 Fig. 14(a) value against a required margin of 0.162.

context: subagent (fresh Claude Code general-purpose agent, saw only claim/)

pass: true
