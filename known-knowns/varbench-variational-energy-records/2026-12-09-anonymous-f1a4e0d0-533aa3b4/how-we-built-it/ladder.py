"""SU(2) (S = 0) DMRG ladder for VarBench Heisenberg/triangular_144_O with a clean MPS copy after every stage.
usage: ladder.py ORDER SCRATCH LOG THREADS STAGES      STAGES = "M:sweeps,..."
env LOADTAG=<tag>: continue from that clean copy. env MEMGB: block2 stack memory (default 8).
Energy A after each stage = exact <H>/<psi|psi> with the whole-H SU(2) MPO (Pauli convention)."""
import glob, json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "checker"))
from heis import su2_driver, su2_mpo, expect
from order import mps_edges

order, scratch, log, threads = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
stages = [tuple(map(int, s.split(":"))) for s in sys.argv[5].split(",")]
L = 144
edges = mps_edges(order)
assert len(edges) == 385
d = su2_driver(scratch, L, threads, int(os.environ.get("MEMGB", "8")), float(os.environ.get("FPC", "1e-16")))
print("fp_codec_cutoff", os.environ.get("FPC", "1e-16"), flush=True)
mpo = su2_mpo(d, edges)
print("order", order, "MPO bond dim", mpo.bond_dim if hasattr(mpo, "bond_dim") else "?", flush=True)
if os.environ.get("LOADTAG"):
    ket = d.copy_mps(d.load_mps(os.environ["LOADTAG"]), tag="KET")
    print("resumed from", os.environ["LOADTAG"], flush=True)
else:
    ket = d.get_random_mps(tag="KET", bond_dim=stages[0][0], nroots=1)
for M, ns in stages:
    t0 = time.time()
    noises = [1e-4] * (ns // 2) + [1e-5] * (ns // 4)
    noises += [0.0] * (ns - len(noises))
    e_sweep = d.dmrg(mpo, ket, n_sweeps=ns, bond_dims=[M] * ns, noises=noises, thrds=[1e-9] * ns, iprint=1, tol=0)
    eA = expect(d, ket, mpo)
    keep = os.environ.get("LOADTAG", "@@")
    for p in glob.glob(os.path.join(scratch, "*CLEAN_M*")):
        if keep not in os.path.basename(p):
            os.remove(p)
    d.copy_mps(ket, tag="CLEAN_M%d" % M)
    rec = {"order": order, "M": M, "sweeps": ns, "e_sweep": float(e_sweep), "E_A": eA, "clean_tag": "CLEAN_M%d" % M,
           "seconds": round(time.time() - t0, 1), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    print("STAGE", json.dumps(rec), flush=True)
    with open(log, "a") as f:
        f.write(json.dumps(rec) + "\n")
