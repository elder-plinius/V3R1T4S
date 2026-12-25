"""Search random systematic [27,10]_4 codes with Hermitian hull dimension 1 for d >= 10.
C0 [27,10] hull 1 -> S = phi(C0^perp_H) gives EA cell (n,K,c) = (27, 9, 16), where live d_lower=9, d_upper=18.
The EA distance is min weight of C0 \\ Hull(C0), which is >= 10 whenever d(C0) >= 10."""
import json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(RUN, 'tools'))
from verify_qubit_ea import ADD, MUL, CONJ, rank_gf4, phi_rows, rank_gf2, analyze_GF4

n, k, m = 27, 10, 17
TARGET = 10
rng = random.Random(270107)


def hull_rank_from_A(A, k):
    Gram = []
    for i in range(k):
        row = []
        for j in range(k):
            acc = 1 if i == j else 0
            for x, y in zip(A[i], A[j]):
                acc = ADD[acc][MUL[x][CONJ[y]]]
            row.append(acc)
        Gram.append(row)
    return k - rank_gf4(Gram)


def min_weight_early(G, n, target):
    rows = []
    for r in G:
        rows += phi_rows([r, [MUL[2][v] for v in r]], n)
    mask = (1 << n) - 1
    v = 0; best = 99; count = 0
    for t in range(1, 1 << len(rows)):
        g = t ^ (t >> 1); prev = (t - 1) ^ ((t - 1) >> 1)
        j = (g ^ prev).bit_length() - 1
        v ^= rows[j]
        w = ((v & mask) | (v >> n)).bit_count()
        if w < target:
            return w, 1, t, False
        if w < best: best = w; count = 1
        elif w == best: count += 1
    return best, count, t, True


def main():
    t0 = time.time()
    max_tries = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    tries = 0; h1 = 0; evals = 0
    hit = None
    while tries < max_tries and time.time() - t0 < 180:
        tries += 1
        A = [[rng.randrange(4) for _ in range(m)] for _ in range(k)]
        if hull_rank_from_A(A, k) != 1:
            continue
        h1 += 1
        G = [[1 if j == i else 0 for j in range(k)] + A[i] for i in range(k)]
        # rank G = k always (identity block)
        d, cnt, scanned, complete = min_weight_early(G, n, TARGET)
        evals += 1
        if complete:
            print("HIT tries=%d hull1=%d evals=%d d=%d count=%d scanned=%d elapsed=%.2fs" % (tries, h1, evals, d, cnt, scanned, time.time() - t0), flush=True)
            hit = (G, d, cnt, tries, h1)
            break
        if evals % 100 == 0:
            print("progress tries=%d hull1=%d evals=%d elapsed=%.2fs" % (tries, h1, evals, time.time() - t0), flush=True)
    print("DONE tries=%d hull1=%d evals=%d hit=%s elapsed=%.2fs" % (tries, h1, evals, hit is not None, time.time() - t0), flush=True)
    if hit:
        G, d, cnt, tries, h1 = hit
        res, S = analyze_GF4(G, n, verbose=False)
        print("verify:", {kk: res[kk] for kk in ('n','k','c','d_perp','count_perp','agree','dim_iso')}, flush=True)
        # Note: analyze_GF4 labels n,k,c using kappa=len(G)=10; for S=phi(C0^perp), its k_ea = n - 2*kappa + c_ea.
        # Here c_ea = kappa - hull = 9, k_ea = 27-20+9 = 16? Wait analyze_GF4 builds S=phi(C^perp_H) with C=G [27,10] hull1:
        # S rows=2*(27-10)=34, rankGram=2*(17-hull(D))=32 -> c=16, k_ea=27-34+16=9. analyze reports that.
        obj = dict(target_id="codetables-eaqecc-qubit-gaps", q=2, n=27, k=res['k'], c=res['c'], d=res['d_perp'],
                   kappa=10, hull_dim=1, method="random Hermitian-hull-1 [27,10]_4 code; S=phi(C0^perp_H)",
                   G=G, S=[[(v >> i) & 1 for i in range(2 * n)] for v in S],
                   seed=270107, tries=tries, hull1=h1)
        json.dump(obj, open(os.path.join(HERE, '..', 'output', 'object_n27_hull1.json'), 'w'), indent=1)
        print("SAVED n=%d k=%d c=%d d=%d" % (res['n'], res['k'], res['c'], res['d_perp']), flush=True)


if __name__ == '__main__':
    main()
