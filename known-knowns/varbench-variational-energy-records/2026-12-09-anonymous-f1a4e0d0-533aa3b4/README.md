# VarBench Heisenberg triangular_144_O: a lower variational energy (exact SU(2) MPS contraction)

## What
The normalised SU(2) S = 0 block2 MPS in object/CLEAN_M800.tar (144 sites, 800 multiplets, site order object/perm_diag.json) has an exactly contracted energy <H> = -298.56125011189005 for H = sum over the 385 bonds of the open 12 x 12 triangular lattice of sigma_i . sigma_j (VarBench Pauli convention), which is 1.8839 below the best row (-296.677327164) of the fetched data/Heisenberg_triangular_144_O.md and, on the figures given in CLAIM.md, 0.492 below the arXiv:2505.20406 Fig. 14(a) value against a required margin of 0.162.

## Check it yourself
`sh verify-it-yourself/run_checks.sh`: expected last line `PASS` (seconds; integrity and margin checks only). For the
full check, download the archive named in object/MANIFEST.txt (0.36 GB, not in git) and run
`V3R1T4S_MPS_TAR=PATH_TO_CLEAN_M800.tar V3R1T4S_PYTHON=PYTHON_WITH_BLOCK2_0.5.4 sh verify-it-yourself/run_checks.sh`
(about 2-3 minutes and 5 GB of free RAM); expected last line `PASS`.

## Compared to
| table | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| VarBench Heisenberg | triangular_144_O (best row, ITensor DMRG bond dimension 3000) | -296.677327164 | https://raw.githubusercontent.com/varbench/varbench/main/Heisenberg/triangular_144_O.md | 2026-12-09T07:07:02Z, 07:58:20Z, 08:19:30Z, 08:36:51Z |
| arXiv:2505.20406v3 Fig. 14(a) | RNN (U_tri), open L = 12 | -298.0692 (E/N -0.51748122 spin-1/2; sigma about 0.054, estimated) | https://arxiv.org/html/2505.20406v3/energies_open_ab.svg | 2026-12-09T07:59:59Z and the second NOVELTY check |

New value: -298.56125011189005 (sigma 0, exact contraction). Margins needed: 2.99e-4 against the table row, 0.162
against the RNN point (3 x its estimated sigma). Achieved: 1.8839 below the row, 0.4920 below the RNN point.

## Not claimed
- Not the exact ground-state energy: the M = 800 state is a variational upper bound and the energy was still falling
  with M (M 500 -296.6644, M 700 -298.0675, M 800 -298.5613).
- No claim about any other VarBench file, boundary condition or lattice size, or about the thermodynamic limit.
- No claim about a real material: this is a variational energy of the spin-1/2 Heisenberg model on an open lattice.
- p1 (V-score) was not evaluated (no variance computed).
- The RNN comparison rests on a value decoded from a published vector figure (two independent decodings agree); the
  paper states no error bar for it, and the 0.054 sigma is an estimate from its Fig. 14(b) variance and 10^4 samples.
  The claim's lead over it would fail only if that sigma exceeded 0.164.
- The literature search covered arXiv abstracts (last 24 months) and the closest full texts; not every full text or
  figure in the field was read.
- The 0.36 GB archive is not in this package; it is archived at https://doi.org/10.5281/zenodo.25028932 (see
  object/MANIFEST.txt). Without it only the integrity and margin checks run.

## Credits
- VarBench: D. Wu et al., "Variational benchmarks for quantum many-body problems", Science 386, 296 (2024),
  arXiv:2302.04919, https://github.com/varbench/varbench; the row's ITensor C++ DMRG program in https://github.com/varbench/methods.
- RNN wave functions on the triangular lattice: M. S. Moss et al., arXiv:2505.20406 (comparator, Fig. 14(a));
  M. Hibat-Allah et al., arXiv:2207.14314 (the table's 2D gated RNN row).
- ITensor (M. Fishman, S. R. White, E. M. Stoudenmire), used for the table row: https://itensor.org
- block2: H. Zhai, G. K.-L. Chan et al., J. Chem. Phys. 159, 234801 (2023), https://github.com/block-hczhai/block2-preview
  (spin-adapted DMRG used to make and evaluate the state).
- Spin-adapted (SU(2)) DMRG: I. P. McCulloch and M. Gulacsi, Europhys. Lett. 57, 852 (2002); S. Sharma and
  G. K.-L. Chan, J. Chem. Phys. 136, 124121 (2012).
- DMRG: S. R. White, PRL 69, 2863 (1992).
