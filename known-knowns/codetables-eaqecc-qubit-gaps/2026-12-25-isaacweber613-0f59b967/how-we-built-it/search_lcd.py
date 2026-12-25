"""Method A: random systematic GF(4) codes [I_k | A], Hermitian-LCD filter, exact full-enumeration distance.
Target EA cell (n,k,c) = (26,10,16): [26,10]_4 Hermitian LCD code with d >= 9 gives [[26,10,d;16]]_2.
"""
import json, os, random, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(RUN, 'tools'))
from verify_qubit_ea import ADD, MUL, CONJ, INV, rank_gf4, herm_dual_basis, phi_rows, rank_gf2, analyze_GF4

n = 26
k = 10
m = n - k  # 16
TARGET = 9
rng = random.Random(20261223)


def hull_dim(G, n):
    # Gram over GF(4): G conj(G)^T ; hull dim = k - rank(Gram)
    k = len(G)
    Gram = []
    for i in range(k):
        row = []
        for j in range(k):
            acc = 0
            for x, y in zip(G[i], G[j]):
                acc = ADD[acc][MUL[x][CONJ[y]]]
            row.append(acc)
        Gram.append(row)
    return k - rank_gf4(Gram)


def min_weight_early(G, n, target):
    """Full Gray-code enumeration of all 4^k codewords via phi-basis of C. Returns (d, count, scanned, complete).
    Aborts as soon as a nonzero word of weight < target is seen."""
    kappa = len(G)
    rows = []
    for r in G:
        rows += phi_rows([r, [MUL[2][v] for v in r]], n)
    assert rank_gf2(rows) == 2 * kappa
    d = len(rows)
    mask = (1 << n) - 1
    v = 0
    best = 10 ** 9
    count = 0
    t = 0
    for t in range(1, 1 << d):
        g = t ^ (t >> 1)
        prev = (t - 1) ^ ((t - 1) >> 1)
        j = (g ^ prev).bit_length() - 1
        v ^= rows[j]
        w = ((v & mask) | (v >> n)).bit_count()
        if w < target:
            return w, 1, t, False
        if w < best:
            best = w; count = 1
        elif w == best:
            count += 1
    return best, count, t, True


def make_S(G, n):
    D = herm_dual_basis(G, n)
    S = []
    for drow in D:
        S += phi_rows([drow, [MUL[2][v] for v in drow]], n)
    # convert packed rows to list of 2n bits (x_0..x_{n-1}, z_0..z_{n-1})
    return [[(v >> i) & 1 for i in range(2 * n)] for v in S]


def main():
    t0 = time.time()
    tries = 0
    lcd = 0
    best_overall = -1
    best_G = None
    found = []
    max_tries = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    log = []
    while tries < max_tries:
        tries += 1
        A = [[rng.randrange(4) for _ in range(m)] for _ in range(k)]
        G = [[1 if j == i else 0 for j in range(k)] + A[i] for i in range(k)]
        # fast hull check: Gram of [I|A] is I + A conj(A)^T
        Gram = []
        for i in range(k):
            row = []
            for j in range(k):
                acc = 1 if i == j else 0
                for x, y in zip(A[i], A[j]):
                    acc = ADD[acc][MUL[x][CONJ[y]]]
                row.append(acc)
            Gram.append(row)
        h = k - rank_gf4(Gram)
        if h != 0:
            continue
        lcd += 1
        d, cnt, scanned, complete = min_weight_early(G, n, TARGET)
        if complete:
            if d > best_overall:
                best_overall = d; best_G = G
            found.append((tries, d, cnt, scanned))
            msg = "HIT tries=%d lcd=%d d=%d count=%d scanned=%d complete=%s elapsed=%.2fs" % (tries, lcd, d, cnt, scanned, complete, time.time() - t0)
            log.append(msg)
            print(msg, flush=True)
            # save first hit with d >= TARGET
            if d >= TARGET and best_G is not None:
                save_object(best_G, d, cnt, tries, lcd)
                break
        if tries % 2000 == 0:
            msg = "progress tries=%d lcd=%d best_d=%d elapsed=%.2fs" % (tries, lcd, best_overall, time.time() - t0)
            log.append(msg); print(msg, flush=True)
    print("DONE tries=%d lcd=%d found=%d elapsed=%.2fs" % (tries, lcd, len(found), time.time() - t0), flush=True)
    with open(os.path.join(HERE, '..', 'output', 'search_log.txt'), 'w') as f:
        f.write("\n".join(log) + "\n")


def save_object(G, d, cnt, tries, lcd):
    n = len(G[0]); k = len(G)
    S = make_S(G, n)
    res, _ = analyze_GF4(G, n, verbose=False)
    obj = dict(target_id="codetables-eaqecc-qubit-gaps", q=2, n=n, k=k, c=res["c"], d=res["d_perp"],
               kappa=k, hull_dim=0, method="Hermitian-LCD classical GF(4) code, S=phi(C^perp_H)",
               G=G, S=S, d_count=res["count_perp"], seed=20261223, tries=tries, lcd_found=lcd)
    assert res["k"] == k and res["c"] == n - k and res["d_perp"] == d and res["agree"]
    outp = os.path.join(HERE, '..', 'output', 'object_candidate.json')
    json.dump(obj, open(outp, 'w'), indent=1)
    print("SAVED", outp, "params n=%d k=%d c=%d d=%d count=%d tries=%d" % (n, k, res["c"], res["d_perp"], res["count_perp"], tries), flush=True)


if __name__ == '__main__':
    main()
