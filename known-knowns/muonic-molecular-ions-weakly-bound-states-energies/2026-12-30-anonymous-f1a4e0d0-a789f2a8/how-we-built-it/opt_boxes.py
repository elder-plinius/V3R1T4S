#!/usr/bin/env python3
"""Joint box-bound + box-count optimizer using 2-matrix engine2.
Usage: opt_boxes.py spec.json K SIGMA GENS [scale] [workers] [nt_per_worker] [prec] [niter]
"""
import copy, json, math, os, random, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mkbasis
ENG2 = os.environ.get("ENGINE2_BIN", os.path.join(HERE, "engine2"))

def write_basis(spec, path, prec):
    rows = mkbasis.gen(spec)
    with open(path, "w") as f:
        f.write("L %d\nprec %d\nmasses %s\ncharges %s\nsym %d\nN %d\n" % (
            spec["L"], prec, " ".join(spec["masses"]),
            " ".join(map(str, spec.get("charges", [1, 1, -1]))),
            spec.get("sym", 0), len(rows)))
        for t, vals in rows:
            f.write("%d %s\n" % (t, " ".join("%.30f" % v for v in vals)))
    return len(rows)

def valid(spec):
    for bx in spec["boxes"]:
        if bx["n"] < 20:
            return False
        a, b, c = bx["a"], bx["b"], bx["c"]
        if a[0] <= 0 or b[0] <= 0 or c[0] <= 0:
            return False
        if a[0] > a[1] or b[0] > b[1] or c[0] > c[1]:
            return False
    mins = [min(bx[k][0] for bx in spec["boxes"]) for k in "abc"]
    return mins[0] + mins[1] > 0.005 and mins[0] + mins[2] > 0.005 and mins[1] + mins[2] > 0.005

def evaluate(spec, K, sigma, nt=1, prec=384, niter=6, timeout=1800):
    if not valid(spec):
        return None
    fd, path = tempfile.mkstemp(suffix=".txt")
    os.close(fd)
    try:
        write_basis(spec, path, prec)
        env = dict(os.environ, NT=str(nt), PREC=str(prec))
        out = subprocess.run([ENG2, path, "eig", sigma, str(niter)], capture_output=True, text=True, env=env, timeout=timeout).stdout
    except Exception:
        return None
    finally:
        if os.path.exists(path):
            os.unlink(path)
    cnt = None
    E = None
    for line in out.splitlines():
        if "roots_below_sigma" in line:
            cnt = int(line.split()[-1])
        if line.startswith("iter"):
            E = line.split()[-1]
    if cnt != K - 1 or E is None:
        return None
    return E

def perturb(spec, rng, scale):
    s = copy.deepcopy(spec)
    nb = len(s["boxes"])
    for _ in range(rng.choice([1, 1, 2, 3])):
        bx = s["boxes"][rng.randrange(nb)]
        key = rng.choice(["a", "b", "c"])
        end = rng.randrange(2)
        bx[key][end] = bx[key][end] * math.exp(rng.gauss(0, scale))
        if bx[key][0] > bx[key][1]:
            bx[key] = [bx[key][1], bx[key][0]]
    if rng.random() < 0.40 and nb >= 2:
        i, j = rng.sample(range(nb), 2)
        dn = rng.choice([5, 10, 15, 20])
        if s["boxes"][i]["n"] - dn >= 20:
            s["boxes"][i]["n"] -= dn
            s["boxes"][j]["n"] += dn
    return s

if __name__ == "__main__":
    path = sys.argv[1]
    K = int(sys.argv[2])
    sigma = sys.argv[3]
    gens = int(sys.argv[4])
    scale0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.12
    workers = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    nt = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    prec = int(sys.argv[8]) if len(sys.argv) > 8 else 384
    niter = int(sys.argv[9]) if len(sys.argv) > 9 else 6

    best = json.load(open(path + ".best")) if os.path.exists(path + ".best") else json.load(open(path))
    rng = random.Random(20261230)
    Eb = evaluate(best, K, sigma, nt=nt, prec=prec, niter=niter)
    print(f"start {Eb}", flush=True)
    log = open(path + ".log", "a")
    for g in range(gens):
        sc = scale0 * (0.4 + 0.6 * (1.0 - g / max(1, gens - 1)))
        cands = [perturb(best, rng, sc) for _ in range(workers)]
        with ThreadPoolExecutor(workers) as ex:
            res = list(ex.map(lambda s: evaluate(s, K, sigma, nt=nt, prec=prec, niter=niter), cands))
        ok = [(Decimal(E), i) for i, E in enumerate(res) if E is not None]
        improved = False
        if ok:
            Em, i = min(ok)
            if Eb is None or Em < Decimal(Eb):
                best, Eb = cands[i], res[i]
                json.dump(best, open(path + ".best", "w"), indent=2)
                improved = True
        log.write(f"{g} {Eb} imp={improved} sc={sc:.4f}\n")
        log.flush()
        print(f"gen {g} {Eb} imp={improved}", flush=True)
    print(f"final {Eb}", flush=True)
