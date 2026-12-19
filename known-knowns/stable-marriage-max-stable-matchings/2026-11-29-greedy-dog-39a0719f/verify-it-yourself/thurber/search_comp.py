"""Annealing over the corner part of a composition X x H(k) (section 7 layout), maximising the count of the
composed instance itself.

  python -I search_comp.py BASE K SEED SECONDS MODE OUTPREFIX
BASE: G8 | cross10 | D2S3 | H9 | H11 | cross6 | H7 | H13 | H14 | prefs:<relative file>  (the fixed upper-left part)
MODE: pl   corner = pseudo-Latin k x k matrix (real-valued entries); H1 = H2 = corner with rows permuted by
           pr and columns by pc (Thurber permutes rows or columns of H(k) to get H1); all three are searched.
      gen  corner = arbitrary order-k instance (not necessarily pseudo-Latin), same H1 rule (generalised
           composition, outside Thurber's pseudo-Latin setting; reported separately).
      self pseudo-Latin k x k matrix maximising its own count (no composition; BASE ignored).
      pf2  pseudo-Latin k x k matrix L maximising the count of L pf 2 (= L[G(2)], section 11; BASE ignored).
      base BASE names the fixed CORNER part instead, K is the order of the searched pseudo-Latin base X;
           H1 = H2 = corner with rows/columns permuted (searched).
Prints progress lines and a final BEST line; writes OUTPREFIX.prefs (best composed instance) and
OUTPREFIX_corner.txt.
"""
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def base_keys(name):
    if name.startswith("prefs:"):
        return T.instance_keys(T.read_prefs(os.path.join(HERE, name[6:])))
    mats = {"G8": T.G(8), "G4": T.G(4), "G2": T.G(2), "G1": T.G(1), "S3": T.S(3), "cross10": T.cross(10), "cross6": T.cross(6), "D2S3": T.DtS(2, 3),
            "H7": T.H7, "H5": T.H5,
            "H9": T.compose_pl(T.H5, T.G(4)), "H11": T.compose_pl(T.cross(6), T.H5, T.H5_H1),
            "H13": T.compose_pl(T.G(8), T.H5, T.H5_H1), "H14": T.compose_pl(T.G(8), T.cross(6)),
            "H7pf2": T.puff_pl(T.H7, 1), "D2S3xG1": T.compose_pl(T.DtS(2, 3), T.G(1))}
    return T.pl_keys(mats[name])


def main():
    base, k, seed, secs, mode, outp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), \
        sys.argv[5], sys.argv[6]
    start = sys.argv[7] if len(sys.argv) > 7 else None     # optional start: prefs:<file> (gen) or H7 / H5 (pl)
    rng = random.Random(seed)
    X = None if mode in ("self", "pf2") else base_keys(base)
    if mode == "base":
        C = X                     # fixed corner
        kc = len(C[0])
    else:
        kc = k

    def keys_of(state):
        L, pr, pc = state
        if mode == "base":
            CM, CW = C
            H1M = [[CM[pr[r]][pc[c]] for c in range(kc)] for r in range(kc)]
            H1W = [[CW[pr[r]][pc[c]] for c in range(kc)] for r in range(kc)]
            return T.pl_keys(L), (H1M, H1W)
        if mode == "gen":
            inst = L
            KM, KW = T.instance_keys(inst)
        else:
            KM = [row[:] for row in L]
            KW = [[-v for v in row] for row in L]
        H1M = [[KM[pr[r]][pc[c]] for c in range(k)] for r in range(k)]
        H1W = [[KW[pr[r]][pc[c]] for c in range(k)] for r in range(k)]
        return (KM, KW), (H1M, H1W)

    def evaluate(state):
        corner, h1 = keys_of(state)
        return T.count(build(corner, h1))

    def build(corner, h1):
        if mode == "self":
            return T.keys_to_instance(*corner)
        if mode == "pf2":
            return T.lexprod(T.keys_to_instance(*corner), T.pl_instance(T.G(2)))
        if mode == "base":
            return T.keys_to_instance(*T.compose_keys(corner, C, h1))
        return T.keys_to_instance(*T.compose_keys(X, corner, h1))

    def start_state():
        if start.startswith("plprefs:"):
            # a corner file written by this program: pseudo-Latin by construction; perms from its comment
            path = os.path.join(HERE, start[8:])
            head = open(path, encoding="utf-8").readline()
            import re
            pr, pc = [list(map(int, re.findall(r"\d+", g))) for g in re.findall(r"\[([^\]]*)\]", head)]
            ok, P, _ = T.pl_representable(T.read_prefs(path))
            assert ok
            return [[v * (k + 1.0) / (k * k) for v in row] for row in P], pr, pc
        if start.startswith("prefs:"):
            return T.read_prefs(os.path.join(HERE, start[6:])), list(range(kc)), list(range(kc))
        P, H1rows = {"H7": (T.H7, [0, 2, 5, 1, 4, 6, 3]), "H5": (T.H5, None)}[start]
        L = [[float(v) for v in row] for row in P]
        if H1rows:
            return L, H1rows, list(range(kc))
        return L, list(range(kc)), [2, 1, 0, 3, 4]

    def rand_state():
        if start and (restarts == 0 or rng.random() < 0.5):
            return start_state()
        if best_state is not None and rng.random() < 0.5:
            st = best_state
            for _ in range(rng.randrange(2, 8)):
                st = mutate(st)
            return st
        if mode == "gen":
            L = (k, [rng.sample(range(k), k) for _ in range(k)], [rng.sample(range(k), k) for _ in range(k)])
        else:
            L = [[rng.random() * (k + 1) for _ in range(k)] for _ in range(k)]
        return L, list(range(kc)), list(range(kc))

    def mutate(state):
        L, pr, pc = state
        r = rng.random()
        perms = mode not in ("self", "pf2") and kc > 1
        if perms and r < 0.2:
            pr = pr[:]
            a, b = rng.sample(range(kc), 2)
            pr[a], pr[b] = pr[b], pr[a]
        elif perms and r < 0.4:
            pc = pc[:]
            a, b = rng.sample(range(kc), 2)
            pc[a], pc[b] = pc[b], pc[a]
        elif mode == "gen":
            n, men, women = L
            men = [x[:] for x in men]
            women = [x[:] for x in women]
            lst = rng.choice([men, women])[rng.randrange(k)]
            a = rng.randrange(k - 1)
            b = rng.randrange(k) if rng.random() < 0.3 else a + 1
            lst[a], lst[b] = lst[b], lst[a]
            L = (n, men, women)
        else:
            L = [row[:] for row in L]
            for _ in range(1 if rng.random() < 0.7 else 2):
                L[rng.randrange(k)][rng.randrange(k)] = rng.random() * (k + 1)
        return L, pr, pc

    t_end = time.time() + secs
    best, best_state = -1, None
    evals = 0
    restarts = 0
    while time.time() < t_end:
        state = rand_state()
        cur = evaluate(state)
        evals += 1
        temp = max(1.0, 0.02 * cur)
        stall = 0
        while time.time() < t_end and stall < 4000:
            new = mutate(state)
            v = evaluate(new)
            evals += 1
            if v >= cur or rng.random() < math.exp((v - cur) / temp):
                if v > cur:
                    stall = 0
                else:
                    stall += 1
                state, cur = new, v
            else:
                stall += 1
            temp = max(0.5, temp * 0.9995)
            if cur > best:
                best, best_state = cur, state
                print("t=%.0f evals=%d restart=%d best=%d" % (secs - (t_end - time.time()), evals, restarts, best))
                sys.stdout.flush()
        restarts += 1
    corner, h1 = keys_of(best_state)
    inst = build(corner, h1)
    check = T.count_enum(inst)
    T.write_prefs(outp + ".prefs", inst, "search_comp.py %s k=%d seed=%d mode=%s: %d stable matchings"
                  % (base, k, seed, mode, best))
    cinst = T.keys_to_instance(*corner)
    T.write_prefs(outp + "_corner.prefs", cinst, "searched part (%d stable matchings on its own); H1 = corner with "
                  "rows %s and columns %s (0-based new order)" % (T.count(cinst), best_state[1], best_state[2]))
    print("BEST base=%s k=%d seed=%d mode=%s count=%d enum_recount=%d corner_count=%d evals=%d restarts=%d"
          % (base, k, seed, mode, best, check, T.count(cinst), evals, restarts))


if __name__ == "__main__":
    main()
