import json

def rev(t): return t[::-1]

def check(seq, k, n, declared_period, best_known, upper_bound, label, mutate=False):
    """Independent OS_k(n) checker. Returns (ok, report dict)."""
    rep = {"label": label, "declared_period": declared_period,
           "best_known": best_known, "upper_bound": upper_bound}
    L = len(seq)
    rep["seq_len"] = L

    # alphabet check
    bad = sorted(set(c for c in seq if not ('0' <= c <= chr(ord('0')+k-1))))
    rep["alphabet_ok"] = (len(bad) == 0)
    rep["bad_chars"] = bad

    # Build all L cyclic windows of length n via explicit modular indexing
    # (wrap-around handled here, adversarially: index i+j with j in 0..n-1 mod L)
    windows = set()
    dup = 0
    for i in range(L):
        w = tuple(seq[(i + j) % L] for j in range(n))
        if w in windows:
            dup += 1
        windows.add(w)
    rep["distinct_windows"] = len(windows)
    rep["duplicate_window_positions"] = dup

    # reverse-conflict check: w in set iff rev(w) in set -> conflict (also palindromes)
    revconf = [w for w in windows if rev(w) in windows]
    rep["reverse_conflicts"] = len(revconf)
    rep["reverse_examples"] = [''.join(w) for w in revconf[:3]]

    # count checks
    rep["count_matches_declared"] = (len(windows) == declared_period)

    # bounds: strictly greater than best_known, <= upper_bound
    rep["gt_best_known"] = (declared_period > best_known)
    rep["le_upper_bound"] = (declared_period <= upper_bound)

    ok = (rep["alphabet_ok"] and rep["count_matches_declared"]
          and rep["reverse_conflicts"] == 0 and rep["gt_best_known"] and rep["le_upper_bound"])
    rep["ok"] = ok

    # sanity attack: if asked, mutate one letter and confirm rejection
    if mutate and ok:
        # deterministic probe positions: spread across the sequence
        attacks = []
        for pos in [0, L//3, L//2, 2*L//3, L-1]:
            orig = seq[pos]
            for d in range(1, k):
                newc = str((int(orig) + d) % k)
                mseq = seq[:pos] + newc + seq[pos+1:]
                mrep = check(mseq, k, n, declared_period, best_known, upper_bound, label + f" [mut@{pos}->{newc}]")
                attacks.append({"pos": pos, "new_char": newc,
                                "rejected": not mrep["ok"],
                                "why": {kk: mrep[kk] for kk in
                                        ("count_matches_declared","reverse_conflicts",
                                         "duplicate_window_positions")}})
        rep["mutations_tested"] = len(attacks)
        rep["all_mutations_rejected"] = all(a["rejected"] for a in attacks)
        rep["mutation_details"] = attacks
    return rep

def main():
    base = "results"
    cases = []

    j = json.load(open(base + "/win_4_4.json"))
    cases.append((j["sequence"], j["k"], j["n"], j["period"],
                  j["best_known_before"], j["upper_bound_2507T7"],
                  f"win_4_4.json (k={j['k']},n={j['n']})"))

    for line in open(base + "/kary_attack.jsonl"):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        if r.get("win") is True and r.get("period", 0) > 0:
            cases.append((r["sequence"], r["k"], r["n"], r["period"],
                          r["best_known"], r["upper_bound"],
                          f"kary_attack.jsonl (k={r['k']},n={r['n']})"))

    print(f"Loaded {len(cases)} sequences to verify\n")
    results = []
    for seq, k, n, p, bk, ub, label in cases:
        assert len(seq) > 0, label
        rep = check(seq, k, n, p, bk, ub, label, mutate=True)
        results.append(rep)
        print(f"{label}: declared={p} measured={rep['distinct_windows']} "
              f"len={rep['seq_len']} rev_conflicts={rep['reverse_conflicts']} "
              f"count_match={rep['count_matches_declared']} "
              f"bounds({bk}<{p}<={ub}): {rep['gt_best_known'] and rep['le_upper_bound']} "
              f"-> {'VALID' if rep['ok'] else 'INVALID'}")
        print(f"   mutations: {rep.get('mutations_tested',0)} tested, "
              f"all_rejected={rep.get('all_mutations_rejected')}")
        if not rep.get("all_mutations_rejected", True):
            for a in rep["mutation_details"]:
                if not a["rejected"]:
                    print(f"   !!! UNDETECTED MUTATION {a}")
        print()
    json.dump(results, open("panel/verify_raw.json","w"), indent=1)
    print("ALL_OK" if all(r["ok"] and r.get("all_mutations_rejected") for r in results) else "SOME_FAILED")

main()
