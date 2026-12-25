"""Method B: direct random symplectic stabilizer search for [[26,10,d;16]]_2.
Independently of the GF(4) classical-code parameterization, draw a random 32-dimensional binary subspace
S of GF(2)^{52} (32 x 52 rows), keep it when rank(S)=32 and the symplectic Gram matrix has full rank 32
(so c=16, k=26-32+16=10, isotropic part = 0), then compute the exact EA minimum distance by full
enumeration of S^perp (2^20 vectors, Gray code with early abort below target 9).
"""
import json, os, random, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(RUN, 'tools'))
from verify_qubit_ea import rank_gf2, symp, nullspace_gf2

n = 26
s_rows = 32
c_expected = 16
k_expected = n - s_rows + c_expected  # 10
TARGET = 9
rng = random.Random(777001)


def rand_subspace():
    return [rng.getrandbits(2 * n) for _ in range(s_rows)]


def gram_rows(S):
    rows = []
    for u in S:
        row = 0
        for j, v in enumerate(S):
            if symp(u, v, n):
                row |= 1 << j
        rows.append(row)
    return rows


def exact_ea_distance(S, target):
    # S: list of packed rows (x | z)
    mask = (1 << n) - 1
    constraints = []
    for row in S:
        x = row & mask; z = row >> n
        constraints.append(z | (x << n))
    perp = nullspace_gf2(constraints, 2 * n)
    d = len(perp)
    # verify isotropic part is zero (full Gram rank implies span(S) cap perp = 0)
    v = 0
    best = 10 ** 9
    count = 0
    for t in range(1, 1 << d):
        g = t ^ (t >> 1)
        prev = (t - 1) ^ ((t - 1) >> 1)
        j = (g ^ prev).bit_length() - 1
        v ^= perp[j]
        w = ((v & mask) | (v >> n)).bit_count()
        if w < target:
            return w, 1, t, False, perp
        if w < best:
            best = w; count = 1
        elif w == best:
            count += 1
    return best, count, (1 << d) - 1, True, perp


def main():
    t0 = time.time()
    max_tries = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    cap_sec = float(sys.argv[2]) if len(sys.argv) > 2 else 50.0
    tries = 0; valid = 0; full = 0; best = 0
    log = []
    hit = None
    while tries < max_tries and time.time() - t0 < cap_sec:
        tries += 1
        S = rand_subspace()
        if rank_gf2(S) != s_rows:
            continue
        gr = gram_rows(S)
        rg = rank_gf2(gr)
        if rg != 2 * c_expected:
            continue
        valid += 1
        d, cnt, scanned, complete, perp = exact_ea_distance(S, TARGET)
        if complete:
            full += 1
            if d > best:
                best = d
            msg = "FULL tries=%d valid=%d d=%d count=%d scanned=%d elapsed=%.2fs" % (tries, valid, d, cnt, scanned, time.time() - t0)
            print(msg, flush=True); log.append(msg)
            if d >= TARGET and hit is None:
                hit = dict(n=n, k=k_expected, c=c_expected, d=d, count=cnt, S_packed=S,
                           perp_packed=perp, tries=tries, valid=valid, seed=777001,
                           method="direct random symplectic 32x52 stabilizer S, full-rank Gram, exact S^perp enumeration")
                outp = os.path.join(HERE, '..', 'output', 'symplectic_candidate.json')
                json.dump(hit, open(outp, 'w'), indent=1)
                print("SAVED", outp, "n=26 k=10 c=16 d=%d tries=%d valid=%d" % (d, tries, valid), flush=True)
                break
        if valid and valid % 100 == 0:
            msg = "progress tries=%d valid=%d full=%d best_d=%d elapsed=%.2fs" % (tries, valid, full, best, time.time() - t0)
            print(msg, flush=True); log.append(msg)
    msg = "DONE tries=%d valid=%d full=%d best_d=%d hit=%s elapsed=%.2fs" % (tries, valid, full, best, hit is not None, time.time() - t0)
    print(msg, flush=True); log.append(msg)
    with open(os.path.join(HERE, '..', 'output', 'search_log.txt'), 'w') as f:
        f.write("\n".join(log) + "\n")


if __name__ == '__main__':
    main()
