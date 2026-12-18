"""block2 SU(2) and Sz Heisenberg tools, VarBench Pauli convention H = sum_<ij> sigma_i . sigma_j = 4 sum S_i . S_j.

SU(2):  S_i . S_j = -sqrt(3)/2 (T_i T_j)^[0]   ->  term "(T+T)0" with coefficient -2 sqrt(3) per bond.
Sz (block2 SGB mode, Z = S^z): 4 S_i . S_j = 2 (S+S- + S-S+) + 4 SzSz  ->  "PM" 2, "MP" 2, "ZZ" 4 per bond.
Both conventions are checked against numpy ED (ed.py) in calib mode.
"""
import os, sys, time, json
import numpy as np
from pyblock2.driver.core import DMRGDriver, SymmetryTypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lattice import tri_edges, sq_edges


def su2_driver(scratch, L, threads, mem_gb=4, fpc=1e-16):
    d = DMRGDriver(scratch=scratch, symm_type=SymmetryTypes.SU2, n_threads=threads, stack_mem=mem_gb << 30,
                   fp_codec_cutoff=fpc)
    d.initialize_system(n_sites=L, spin=0, heis_twos=1, heis_twosz=0)
    return d


def su2_mpo(d, edges):
    assert all(i < j for i, j in edges)
    b = d.expr_builder()
    for i, j in edges:
        b.add_term("(T+T)0", [i, j], -2.0 * np.sqrt(3.0))
    return d.get_mpo(b.finalize(adjust_order=False), iprint=0)


def sz_driver(scratch, L, threads, mem_gb=4):
    d = DMRGDriver(scratch=scratch, symm_type=SymmetryTypes.SGB, n_threads=threads, stack_mem=mem_gb << 30)
    d.initialize_system(n_sites=L, heis_twos=1, heis_twosz=0)
    return d


def sz_mpo(d, edges):
    assert all(i < j for i, j in edges)
    b = d.expr_builder()
    for i, j in edges:
        b.add_term("PM", [i, j], 2.0)
        b.add_term("MP", [i, j], 2.0)
        b.add_term("ZZ", [i, j], 4.0)
    return d.get_mpo(b.finalize(adjust_order=False), iprint=0)


def expect(d, ket, mpo):
    return float(d.expectation(ket, mpo, ket)) / float(d.expectation(ket, d.get_identity_mpo(), ket))


def bond_sum(d, ket, edges, chunk=7):
    """E_C: the same energy as a sum of bond groups, each with its own MPO (different MPO structure)."""
    tot = 0.0
    for k in range(0, len(edges), chunk):
        tot += expect(d, ket, su2_mpo(d, edges[k:k + chunk]))
    return tot


def calib(kind, a, b, M, scratch, ref=None):
    L = a * b
    edges = tri_edges(a, b) if kind == "tri" else sq_edges(a, b)
    if ref is None:
        from ed import ed
        ref = ed(L, edges, k=2)[0]
    ns = 16
    sch = dict(n_sweeps=ns, bond_dims=[M] * ns, noises=[1e-4] * 6 + [1e-6] * 4 + [0] * 6, thrds=[1e-10] * ns,
               iprint=0, tol=0)
    d = su2_driver(scratch, L, 4)
    mpo = su2_mpo(d, edges)
    ket = d.get_random_mps(tag="CK", bond_dim=M, nroots=1)
    d.dmrg(mpo, ket, **sch)
    eA = expect(d, ket, mpo)
    eC = bond_sum(d, ket, edges)
    dz = sz_driver(scratch, L, 4)
    mz = sz_mpo(dz, edges)
    zk = dz.get_random_mps(tag="CKZ", bond_dim=M, nroots=1)
    dz.dmrg(mz, zk, **sch)
    eB = expect(dz, zk, mz)
    print(kind, a, b, "M", M, "ref", repr(ref), "E_SU2", repr(eA), "E_bonds", repr(eC), "E_Sz_dmrg", repr(eB),
          "A-ref", eA - ref, "C-A", eC - eA, "B-ref", eB - ref, flush=True)
    return eA, eB, eC, ref


if __name__ == "__main__":
    if sys.argv[1] == "calib":
        sc = sys.argv[2]
        r = [calib("tri", 4, 4, 200, sc), calib("tri", 4, 5, 300, sc), calib("sq", 4, 5, 200, sc),
             calib("sq", 6, 6, 800, sc, ref=-86.9071441699763)]
        ok = all(abs(a - ref) < 1e-8 and abs(b - ref) < 1e-6 and abs(c - a) < 1e-9 for a, b, c, ref in r)
        print("CALIB:", "PASS" if ok else "FAIL")
