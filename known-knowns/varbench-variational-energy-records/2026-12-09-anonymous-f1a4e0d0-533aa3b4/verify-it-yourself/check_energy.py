"""Evaluate <H> of a saved block2 SU(2) S = 0 MPS for VarBench Heisenberg/triangular_144_O (Pauli convention).
usage: check_energy.py MPS_DIR TAG ORDER THREADS
MPS_DIR holds the block2 files of TAG (TAG-mps_info.bin, F.MPS.TAG.*, F.MPS.INFO.TAG.*). They are hard-linked into
MPS_DIR/../work_check (fresh driver, default lossless operator storage 1e-16); the source files are not changed.
A: whole-H SU(2) MPO.  C: sum over bond groups of 7, each its own MPO.  D: whole-H MPO with the bond list reversed
and coefficients split in two halves (different MPO construction).  N: norm.
Bonds: checker/lattice.py tri_edges(12, 12) (ITensor triangularLattice rules, 385 asserted), mapped to MPS positions by
checker/order.py ORDER."""
import os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heis import su2_driver, su2_mpo, expect, bond_sum
from order import mps_edges, perm
from lattice import tri_edges

src, tag, order, th = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
assert len(tri_edges(12, 12)) == 385
edges = mps_edges(order)
assert len(edges) == 385 and len(set(edges)) == 385
work = os.path.join(os.path.dirname(os.path.abspath(src)), "work_check")
shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
for f in os.listdir(src):
    if tag in f:
        os.link(os.path.join(src, f), os.path.join(work, f))
d = su2_driver(work, 144, th, 8)
ket = d.load_mps(tag)
print("MPS", tag, "n_sites", ket.n_sites, "bond dim", ket.info.bond_dim, "order", order, flush=True)
nrm = float(d.expectation(ket, d.get_identity_mpo(), ket))
print("N (norm)", repr(nrm), flush=True)
eA = expect(d, ket, su2_mpo(d, edges)); print("E_A", repr(eA), flush=True)
eC = bond_sum(d, ket, edges); print("E_C", repr(eC), "C-A", eC - eA, flush=True)
b = d.expr_builder()
for i, j in reversed(edges):
    b.add_term("(T+T)0", [i, j], -np.sqrt(3.0))
for i, j in edges:
    b.add_term("(T+T)0", [i, j], -np.sqrt(3.0))
eD = expect(d, ket, d.get_mpo(b.finalize(adjust_order=False), iprint=0)); print("E_D", repr(eD), "D-A", eD - eA, flush=True)
ok = abs(eC - eA) < 1e-8 and abs(eD - eA) < 1e-8
print("CHECK:", "AGREE" if ok else "DISAGREE", "E =", repr(eA))
shutil.rmtree(work, ignore_errors=True)
