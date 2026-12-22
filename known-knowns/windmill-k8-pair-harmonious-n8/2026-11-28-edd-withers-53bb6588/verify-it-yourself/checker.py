#!/usr/bin/env python3
"""
Standalone stdlib-only reproduction checker for the finite harmonious-labelling
negative result on two copies of K_n sharing exactly one vertex (case n=8).

Authored independently by the fresh REPRODUCE reviewer from first principles;
no code copied from complement.cpp.

Definition (derived, not taken on authority):
  - Graph: two K_n sharing one hub vertex => 2n-1 vertices, q = n(n-1) edges.
  - A harmonious labelling assigns each vertex a distinct residue mod q such that
    all q edge sums (endpoint sum mod q) are distinct.
  - Reduction: translate all labels by -hub so the hub = 0. Translation shifts
    every edge sum by a constant (2h), a bijection on Z_q, so distinctness is
    preserved (invertibility of 2 is NOT required). Non-hub vertices then carry
    distinct nonzero labels in {1..q-1}.
  - A "blade" is one K_n side: k = n-1 nonzero labels such that its
    n(n-1)/2 edge sums = {labels} U {unordered pair sums} are all distinct.
  - A full labelling exists iff two blades have complementary sum-sets
    (their 2 * n(n-1)/2 = q sums partition Z_q) and disjoint label-sets.

Gates (ALL required for OVERALL PASS):
  * per-n blade counts and has_witness flags against expected values (4,5,6,8);
  * n=8 additionally must have complement_pairs_directed == 0 (explicit), not
    merely "no disjoint-label witness";
  * small-case pruned DFS == no-pruning brute force over the ENTIRE sorted
    (sum-mask, label-mask) tables (n=4,5,6), not just counts;
  * the reconstructed n=4 witness verifies from first principles;
  * the corruption self-test is rejected (a deliberately corrupted n=8 result
    must be detected).
OVERALL FAIL exits nonzero (sys.exit(1)).

CLI:
  (default)                 gate against built-in DEFAULT_EXPECTED; exit 0/1.
  --expected-file FILE      gate against a JSON expected-object FILE; exit 0/1.
  --self-test-failure       deliberately force a false control to prove the
                            failure path propagates a nonzero exit code.
"""
import sys, time, itertools, json, copy

sys.setrecursionlimit(10000)


def bitmask(labels):
    m = 0
    for x in labels:
        m |= 1 << x
    return m


def sums_mask(n, labels):
    """Edge-sum occupancy mask for a blade label set, or None on collision."""
    q = n * (n - 1)
    occ = 0
    for x in labels:
        if occ & (1 << x):
            return None
        occ |= 1 << x
    for x, y in itertools.combinations(labels, 2):
        b = 1 << ((x + y) % q)
        if occ & b:
            return None
        occ |= b
    return occ


def enumerate_pruned(n):
    """DFS over increasing label tuples; pruning is provably completeness-
    preserving: an already-present edge sum can never be removed, and the bound
    x <= q-need leaves exactly enough larger labels for the remaining slots."""
    q = n * (n - 1)
    k = n - 1
    out = []
    chosen = []

    def go(start, occ, lab):
        if len(chosen) == k:
            out.append((occ, lab))
            return
        need = k - len(chosen)
        stop = q - need + 1
        ch = chosen
        for x in range(start, stop):
            b = 1 << x
            if occ & b:
                continue
            add = b
            ok = True
            for a in ch:
                pb = 1 << ((a + x) % q)
                if (occ | add) & pb:
                    ok = False
                    break
                add |= pb
            if not ok:
                continue
            ch.append(x)
            go(x + 1, occ | add, lab | b)
            ch.pop()

    go(1, 0, 0)
    return out


def enumerate_bruteforce(n):
    """No-pruning cross-check: try all C(q-1, k) increasing tuples."""
    q = n * (n - 1)
    k = n - 1
    out = []
    for labels in itertools.combinations(range(1, q), k):
        occ = sums_mask(n, labels)
        if occ is not None:
            out.append((occ, bitmask(labels)))
    return out


def complement_analysis(n, blades):
    """Return (directed complementary-sum-set pair count, first witness)."""
    q = n * (n - 1)
    full = (1 << q) - 1
    by_sums = {}
    for occ, lab in blades:
        by_sums.setdefault(occ, []).append(lab)
    directed = 0
    witness = None
    for occ, lab in blades:
        for lab2 in by_sums.get(full ^ occ, ()):
            directed += 1
            if witness is None and not (lab & lab2):
                witness = (lab, lab2)
    return directed, witness


def mask_to_list(mask, upto=64):
    return [i for i in range(upto) if mask & (1 << i)]


def verify_full_graph(n, hub, A, B):
    """First-principles check of an explicit harmonious labelling."""
    q = n * (n - 1)
    labels = [hub] + list(A) + list(B)
    edges = []
    for i in range(1, n):
        edges.append((0, i))
    for i in range(n, 2 * n - 1):
        edges.append((0, i))
    for i in range(1, n):
        for j in range(i + 1, n):
            edges.append((i, j))
    for i in range(n, 2 * n - 1):
        for j in range(i + 1, 2 * n - 1):
            edges.append((i, j))
    vused = set()
    for L in labels:
        if L < 0 or L >= q or L in vused:
            return False, "vertex-label violation"
        vused.add(L)
    esum = set()
    for a, b in edges:
        s = (labels[a] + labels[b]) % q
        if s in esum:
            return False, "edge-sum collision"
        esum.add(s)
    return len(esum) == len(edges) == q, "ok"


# Canonical expected object (the single source of truth for default gating).
DEFAULT_EXPECTED = {
    "4": {"blades": 120, "has_witness": True,
          "blades_bruteforce": 120, "pruned_equals_bruteforce": True},
    "5": {"blades": 1460, "has_witness": False,
          "blades_bruteforce": 1460, "pruned_equals_bruteforce": True},
    "6": {"blades": 13608, "has_witness": False,
          "blades_bruteforce": 13608, "pruned_equals_bruteforce": True},
    "8": {"blades": 449472, "has_witness": False,
          "complement_pairs_directed": 0},
    "n4_witness_verified": True,
    "corruption_rejected": True,
}


def compute_actual():
    """Compute the canonical actual results object (identical shape to expected)."""
    actual = {}
    tips = {}

    for n in (4, 5, 6, 8):
        t = time.time()
        pruned = sorted(enumerate_pruned(n))
        directed, witness = complement_analysis(n, pruned)
        res = {
            "blades": len(pruned),
            "has_witness": (witness is not None),
        }
        if n == 8:
            res["complement_pairs_directed"] = directed
        else:
            bf = sorted(enumerate_bruteforce(n))
            res["blades_bruteforce"] = len(bf)
            # issue (3): compare the ENTIRE sorted tables, not just counts.
            res["pruned_equals_bruteforce"] = (pruned == bf)
        actual[str(n)] = res
        tips[str(n)] = round(time.time() - t, 4)

    # n=4 witness verification (issue (1)).
    blades4 = sorted(enumerate_pruned(4))
    _, witness = complement_analysis(4, blades4)
    A, B = mask_to_list(witness[0]), mask_to_list(witness[1])
    ok, _reason = verify_full_graph(4, 0, sorted(A), sorted(B))
    actual["n4_witness_verified"] = ok

    # corruption rejection self-test (issue (1)): a corrupted n=8 blade count
    # must be detected by the compare/gate machinery.
    corrupt = copy.deepcopy(actual)
    corrupt["8"]["blades"] = actual["8"]["blades"] + 1
    actual["corruption_rejected"] = (compare(actual, corrupt) != [])

    return actual, tips


def compare(actual, expected):
    """Return a list of mismatch strings (empty means exact match on every
    expected field)."""
    mismatches = []

    def walk(a, e, path):
        if isinstance(e, dict):
            if not isinstance(a, dict):
                mismatches.append(f"{path}: expected object, got {a!r}")
                return
            for k, v in e.items():
                np_ = f"{path}.{k}"
                if k not in a:
                    mismatches.append(f"{np_}: missing in actual")
                else:
                    walk(a[k], v, np_)
        else:
            if a != e:
                mismatches.append(f"{path}: got {a!r}, expected {e!r}")

    walk(actual, expected, "root")
    return mismatches


def run_gate(expected, label):
    actual, tips = compute_actual()
    mismatches = compare(actual, expected)
    print(json.dumps({"mode": label, "expected": expected}, sort_keys=True))
    print(json.dumps({"actual": actual}, sort_keys=True))
    print(json.dumps({"timing_seconds": tips}, sort_keys=True))
    print(json.dumps({"mismatches": mismatches}, sort_keys=True))
    for m in mismatches:
        print("  MISMATCH:", m)
    ok = (len(mismatches) == 0)
    print("OVERALL", "PASS" if ok else "FAIL")
    if not ok:
        sys.exit(1)  # issue (2): propagate nonzero on failure
    return 0


def main(argv):
    if "--self-test-failure" in argv:
        # Deliberately force a false control: corrupt the expected n=8 result.
        broken = copy.deepcopy(DEFAULT_EXPECTED)
        broken["8"]["complement_pairs_directed"] = 1
        actual, _tips = compute_actual()
        mismatches = compare(actual, broken)
        print("SELF-TEST-FAILURE (deliberate control=false): forced n=8 "
              "complement_pairs_directed from 0 to 1")
        print(json.dumps({"mismatches": mismatches}, sort_keys=True))
        # Prove the failure path propagates: a false control must yield nonzero.
        sys.exit(1 if mismatches else 2)

    if "--expected-file" in argv:
        i = argv.index("--expected-file")
        path = argv[i + 1]
        with open(path) as f:
            expected = json.load(f)
        return run_gate(expected, f"expected-file:{path}")

    return run_gate(DEFAULT_EXPECTED, "default")


if __name__ == "__main__":
    main(sys.argv[1:])
