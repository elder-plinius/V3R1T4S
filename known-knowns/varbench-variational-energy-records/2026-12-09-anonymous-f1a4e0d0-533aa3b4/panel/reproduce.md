# REPRODUCE skeptic: Heisenberg/triangular_144_O, MPS CLEAN_M800

context: subagent (fresh Claude Code general-purpose agent, saw only claim/)

## Definition (quoted from claim/data/)
- `data/varbench_main_Heisenberg_README.md`: "$$H = J \sum_{\langle i, j \rangle} \vec\sigma_i \cdot \vec\sigma_j$$ where we take Pauli matrices", J = 1.
- `data/varbench_main_lattice.md`: "`O` (open in all directions)".
- `data/methods_main_programs_dmrg_itensor_cpp_dmrg_triangular_heisenberg_12x12.cc` (best row): `triangularLattice(Nx,Ny,{"YPeriodic=",yperiodic})` with `Nx = Ny = 12`, `yperiodic = false`, and terms `0.5 S+S-`, `0.5 S-S+`, `Sz Sz` (spin-1/2 units, so the table value is 4 x the ITensor energy).
- `data/heisenberg_2d.jl` (the chi-1024 row): square bonds plus the diagonal `add_edge!(J2, i, j, i + 1, j + 1)`, with `J *= 4` ("Spin to Pauli"). This confirms the (x,y)-(x+1,y+1) orientation of the diagonal.

## What I built, before reading the author's checker (claim/checker/)
1. **Lattice.** I built my own bond list from the ITensor rules, written from memory of the ITensor source because that source is not in data/. With site n0 = (x-1)*12 + (y-1), the bonds are (x,y)-(x+1,y), (x,y)-(x,y+1) and (x,y)-(x+1,y+1). Result: 385 distinct bonds, matching 3N - 2Ny - 2Nx + 1 = 385. Degree histogram: 2 corners of degree 2, 2 corners of degree 3, 40 edge sites of degree 4 and 100 bulk sites of degree 6.
2. **Site mapping.** I mapped lattice sites to MPS positions using `object/perm_diag.json` only, with pos = argsort(perm). Checks: perm is a permutation of 0..143; x - y never decreases along the MPS order (it runs along diagonal lines, as described); the longest bond spans 12 MPS positions.
3. **Exact diagonalisation (my own code, Sz = 0 sector, Pauli convention).** Each bond contributes sigma^z sigma^z = ±1 on the diagonal and a flip of an anti-aligned pair with amplitude 2. Ground energies of open triangular clusters:
   2x2 -7.000000000000, 3x3 -16.225443205567, 3x4 -22.690646935623, 4x4 -30.838573237442, 4x5 -38.9491969561.
4. **Operator convention, measured rather than assumed.** On two spin-1/2 sites in block2 SU(2) I got <(T T)^[0]> = 0.866025403784 in S = 0 and -0.288675134595 in S = 1. Since S.S is -3/4 and 1/4 in those two states, S.S = -sqrt(3)/2 (T T)^[0], so a Pauli bond is -2 sqrt(3) (T T)^[0].
5. **Convention check on small clusters.** I ran block2 SU(2) DMRG on the same clusters, with sites placed in a random MPS order to exercise the mapping code:
   - 3x4: DMRG -22.6906469356 vs ED -22.6906469356 (difference 2e-13). The sum of separate per-bond expectations is -22.6906469356, and the largest per-bond deviation from ED <sigma.sigma> is 7e-8.
   - 4x4: -30.8385732374 for DMRG, ED and the per-bond sum; largest per-bond deviation 1.4e-7.
   - 4x5 at M = 200, where the state is truncated: the per-bond sum -38.9491861943 equals the full-MPO <H> on the same state exactly and lies above ED.
   - My all-pairs S^2 operator gives <S^2> about 1e-14 on all of these states.
6. **The 144-site claim object.**
   - sha256 of `object/CLEAN_M800.tar` is `533aa3b44d6f4e59b1c88b5aa7e75f3013472363884176b0eda93de835a1fc28`, the same as `object/CLEAN_M800.tar.sha256`. I hashed it again after all runs and it was unchanged.
   - The tar holds only `mps/` entries. Loading it in block2 0.5.4 SU(2) gives n_sites 144; target `< N=144 S=0 >`, so the state is exactly SU(2) S = 0 by symmetry; bond_dim 800; every site has basis S = 1/2; at most 800 multiplets on any bond; the original MPS files were not modified.
   - My main evaluation is 385 separate expectations, one per bond, each with its own single-term MPO of coefficient 4 x (-sqrt(3)/2). These are summed and divided by the norm, with bonds and mapping taken from steps 1 and 2.

Pasted output (`big_run.log`, my script):
```
x-y along MPS order monotone non-decreasing: True
max MPS distance of a bond: 12
n_sites 144 target < N=144 S=0 PG=0 > bond_dim 800
norm <psi|psi> = 0.999999999999951
per-bond Pauli sum  E = -298.56125011189033
bond <sigma.sigma> min -2.359336 max 0.753047 mean -0.775484
full-MPO E run1 = -298.56125011189005 run2 = -298.56125011189005
<S^2> = 8.527e-14
E - claimed = -2.842e-13
below table bar -296.6776 : True  margin vs row 1.8839
below RNN bar -298.2313   : True  margin vs RNN 0.4921
```
Every per-bond value lies within the physical range [-3, 1]. Two runs of the full MPO gave identical values, so the result is deterministic. <S^2> = 0 up to roundoff, which independently confirms the overall scale of the S.S operator, since S^2 = 3N/4 + 2 sum_{i<j} S_i.S_j.

## Comparison with the author's checker (done only after the above)
- `checker/order.py` perm("diag") is identical to `object/perm_diag.json`. My 385 MPS-position bonds are identical to `mps_edges("diag")`.
- `python checker/check_energy.py <extracted mps> CLEAN_M800 diag 8` printed:
```
N (norm) 0.9999999999999507
E_A -298.56125011189005
E_C -298.5612501118903 C-A -2.2737367544323206e-13
E_D -298.56125011189005 D-A 0.0
CHECK: AGREE E = -298.56125011189005
```
- My value -298.56125011189033 differs from the claimed -298.56125011189005 by 2.8e-13, far inside the 1e-6 tolerance.
- Bars from CLAIM.md:
  - Table row -296.677327164: margin 1.8839, against a required 2.99e-4. Passes.
  - RNN figure point -298.0692: margin 0.4921, against a required 0.162 (bar -298.2313). Passes.

## Discrepancies and limits
- No numerical discrepancy.
- block2's NPDM route with `npdm_expr="(T+T)0"` crashed with a segfault on small clusters, so I did not use it. The per-bond MPO route above replaced it.
- `finalize()` with the default adjust_order silently drops "(T+T)0" terms in SU(2) mode. I used `adjust_order=False` with i < j sorted by hand, and the author does the same.
- Out of scope for this panel member: whether the VarBench file and the arXiv literature are complete and current, and the RNN value read from the figure and its estimated sigma. I took those values from CLAIM.md as given. Even if the RNN sigma were 0, the margin of 0.49 would still clear the 1e-6 * |E| floor.
- Cleanup: extracted files and block2 scratch were deleted. Peak size of panel_work/reproduce/ was 1.0 GB.

pass: true
