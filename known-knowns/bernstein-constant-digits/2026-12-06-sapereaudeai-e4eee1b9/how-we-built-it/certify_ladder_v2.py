"""Bridge v2: run Remez, certify each requested row with certify_extrema_v2, then re-prove
the row in exact integer arithmetic. certify_ladder.py (v1) is left untouched.

This is the p1 feasibility test. p1 needs EVERY row n <= 200 bracketed to a relative width
below 1e-60, so a row with no bracket is a failure of the run, not a row to skip.

    python -I -u certify_ladder_v2.py [NS] [DPS] [PREC] [ROWCACHE] [options]

    NS        degrees to certify: comma-separated, ranges allowed, e.g. "2,3,5,10-20"
              (default 2,3,5,10,20,30,40)
    DPS       mpmath digits for the Remez solve       (default 120)
    PREC      Arb bits for the certifier; 0 = choose per row with recommended_prec
              (default 0). A value below the recommendation is raised to it.
    ROWCACHE  optional JSON-lines file of solved rows ("-" or omitted = none). Read if
              present, appended to otherwise. The certifier re-proves every row from its
              strings, so a stale or wrong cache can cost a row but cannot produce a
              false PASS.
    --solver=MODULE    module with remez_n(n, seeds, dps) -> (c, h, u, spread, err), the
                       remez3 interface (default remez3). The solver is not trusted.
    --recheck=MODE     exact integer re-check of every bracket: auto (default; Python
                       integers up to n = 50, GMP integers above), int, fmpz, or off.
    --certs=PATH       append one JSON line per bracketed row: strings, L, U, root
                       intervals, verdicts. Enough to re-prove the row without a solver.

What differs from the v1 bridge, and why
----------------------------------------
* The solver is walked through EVERY degree 1..max(NS), warm-starting each from the one
  before, and only the requested degrees are certified. v1 passed the previous REQUESTED
  row as the warm start; remez3.warm_seeds silently goes cold unless that row is degree
  n-1, and from cold seeds remez3 failed at every n >= 7 tried (7, 8, 9, 10, 12, 20 at
  DPS=120: duplicate node, or spread 0.48 to 1.0 after 40 sweeps). That, not the
  certifier, is what failed n = 10 and n = 20.
* The warm start advances when the SOLVER converges (spread below 10^-(DPS-12), remez3's
  own acceptance test), not when the certifier accepts.
* The solver's convergence flag is reported next to every row but is not the judge: any
  row that comes with a polynomial and points is handed to the certifier, and only the
  certificate decides. A refusal on a row the solver did not converge on is labelled as
  such, so the certifier is not blamed for the solver's failure.
* PASS needs all of: a bracket; the degree and point count the row was labelled with; all
  n roots isolated; the certifier's own rigorous verdict (U - L) < 1e-60 * L; a relative
  width that is >= 0; and (unless --recheck=off) the exact integer re-check confirming the
  row and clearing 1e-60 on its own bracket. v1 printed PASS for any width below 1e-60,
  including a negative one.
* The closing lines count rows without a bracket and require none. v1 took the maximum
  over bracketed rows only, so a run with failed rows could end on "clears".
* Exit status is 0 only if every requested row passed.
"""
import importlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True           # importing a solver must not add files to code/
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import mpmath as mp                                                     # noqa: E402
from flint import arb, ctx                                              # noqa: E402

from certify_extrema_v2 import (VERSION, certified_bracket,             # noqa: E402
                                outward_decimals, recheck_exact, recommended_prec)
from remez3 import cheb_seeds, warm_seeds                               # noqa: E402

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTO_INT_MAX_N = 50          # --recheck=auto: pure Python integers up to here, GMP above


def parse_degrees(text):
    out = set()
    for tok in text.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "-" in tok:
            lo, hi = tok.split("-", 1)
            out.update(range(int(lo), int(hi) + 1))
        else:
            out.add(int(tok))
    return sorted(out)


def load_tsv():
    """E_n from result/ladder.tsv (an earlier, uncertified run). Display only."""
    out = {}
    path = os.path.join(RUN, "result", "ladder.tsv")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 2 and parts[0].isdigit():
                    out[int(parts[0])] = parts[1]
    return out


def load_cache(path, dps):
    rows = {}
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                row = json.loads(line)
                if row.get("dps", dps) == dps:
                    rows[int(row["n"])] = row
    return rows


def solve_row(remez_n, solver_name, n, dps, prev_inner):
    """One solve, warm if the previous degree converged, with remez3's cold retry."""
    mp.mp.dps = dps
    t0 = time.perf_counter()
    warm = prev_inner is not None and len(prev_inner) == n - 1
    attempts = [("warm", warm_seeds(n, prev_inner))] if warm else []
    attempts.append(("cold", cheb_seeds(n)))
    start = c = u = sp = err = None
    ok = False
    for start, seeds in attempts:
        try:
            c, h, u, sp, err = remez_n(n, seeds, dps)
        except Exception as exc:                  # a solver crash costs this row, not the run
            c = u = sp = None
            err = f"solver raised {type(exc).__name__}: {exc}"
        mp.mp.dps = dps                           # a solver may have changed it
        tol = mp.mpf(10) ** (-(dps - 12))         # built after dps is set
        ok = err is None and c is not None and sp is not None and sp < tol
        if ok:
            break
    return {
        "n": n, "dps": dps, "ok": bool(ok), "err": err, "start": start, "solver": solver_name,
        "spread": mp.nstr(sp, 4) if sp is not None else None,
        "sec": time.perf_counter() - t0,
        "c": [mp.nstr(x, dps - 5) for x in c] if c is not None else None,
        "u": [mp.nstr(x, dps - 5) for x in u] if u is not None else None,
    }


def certify_row(row, prec):
    """Certify, with one retry at double precision if the first attempt does not clear."""
    t0 = time.perf_counter()
    L, U, rep = certified_bracket(row["c"], row["u"], prec=prec)
    if L is None or not rep["clears_1e-60"]:
        L2, U2, rep2 = certified_bracket(row["c"], row["u"], prec=2 * prec)
        if L2 is not None and (L is None or rep2["relative_width"] < rep["relative_width"]):
            L, U, rep = L2, U2, rep2
    rep["certify_seconds"] = time.perf_counter() - t0
    return L, U, rep


def verdict(n, L, U, rep, exact):
    """(passed, text). Every condition is needed; none is implied by another.

    exact is the recheck_exact result, or None when the re-check is switched off.
    """
    if L is None:
        return False, "NO BRACKET"
    rel = rep["relative_width"]
    problems = []
    if rep["n"] != n or rep["points"] != n + 2:
        problems.append("row is not the degree it is labelled with")
    if rep["roots_certified"] != n or rep["roots_expected"] != n or rep["failures"]:
        problems.append("root count incomplete")
    if not (L <= U):
        problems.append("L > U")
    if not (rel >= 0.0):
        problems.append("relative width is not >= 0")
    if not (rep["clears_1e-60"] and rel < 1e-60):
        problems.append("width not below 1e-60")
    if exact is not None:
        if not exact["ok"]:
            problems.append("exact re-check FAILED: " + "; ".join(exact["problems"]))
        elif not exact["clears_1e-60"]:
            problems.append("exact re-check bracket not below 1e-60")
    if problems:
        return False, "fails p1 (" + "; ".join(problems) + ")"
    return True, "PASS"


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "") for a in argv
                if a.startswith("--"))
    unknown = set(opts) - {"solver", "recheck", "certs"}
    if unknown:
        print(f"unknown option(s): {sorted(unknown)}")
        return 2
    NS = parse_degrees(pos[0] if len(pos) > 0 else "2,3,5,10,20,30,40")
    DPS = int(pos[1]) if len(pos) > 1 else 120
    PREC = int(pos[2]) if len(pos) > 2 else 0
    CACHE = pos[3] if len(pos) > 3 and pos[3] != "-" else None
    SOLVER = opts.get("solver", "remez3")
    RECHECK = opts.get("recheck", "auto")
    CERTS = opts.get("certs") or None
    if not NS or min(NS) < 0:
        print("no valid degrees requested")
        return 2
    if RECHECK not in ("auto", "int", "fmpz", "off"):
        print("--recheck must be auto, int, fmpz or off")
        return 2
    remez_n = importlib.import_module(SOLVER).remez_n

    shown = NS if len(NS) <= 12 else f"{NS[:4]} ... {NS[-3:]} ({len(NS)} degrees)"
    print(f"{VERSION}; solver {SOLVER} (warm chain through every degree)")
    print(f"certifying n = {shown} at dps={DPS}, Arb prec="
          f"{'recommended_prec(n)' if not PREC else f'max({PREC}, recommended_prec(n))'} bits,"
          f" exact re-check: {RECHECK}")
    print("p1 needs relative width < 1e-60 on every row\n")
    print(f"  {'n':>4}  {'rel width':<11} {'<1e-60':<6} {'roots':<8} {'max root w':<10}"
          f" {'prec':<5} {'solver spread':<14} {'start':<5} {'solve s':<7} {'cert s':<6}"
          f" {'exact re-check':<22} {'|L-tsv|/L':<9} verdict")

    tsv = load_tsv()
    cache = load_cache(CACHE, DPS)
    want = set(NS)
    prev = None
    passed, bracketed, no_bracket, not_clear = [], [], [], []
    reasons = {}
    worst = None
    lines = []
    for n in range(0, max(NS) + 1):
        if n == 0:
            if 0 not in want:
                continue
            row = solve_row(remez_n, SOLVER, 0, DPS, None)
        elif n in cache:
            row = cache[n]
        else:
            row = solve_row(remez_n, SOLVER, n, DPS, prev)
            if CACHE:
                with open(CACHE, "a", encoding="utf-8", newline="\n") as fh:
                    fh.write(json.dumps(row) + "\n")
        conv = bool(row.get("ok"))
        if n >= 1:
            mp.mp.dps = DPS
            prev = [mp.mpf(x) for x in row["u"][1:-1]] if conv and row.get("u") else None
        if n not in want:
            if not conv:
                print(f"  {n:>4}  (not requested) solver did not converge:"
                      f" err={row.get('err')} spread={row.get('spread')};"
                      f" the next degree starts cold")
            continue

        solver_note = "" if conv else (f"   [solver did NOT converge: err={row.get('err')},"
                                       f" spread={row.get('spread')}, start={row.get('start')}]")
        if not row.get("c") or not row.get("u"):
            no_bracket.append(n)
            reasons[n] = f"solver returned no polynomial (err={row.get('err')})"
            print(f"  {n:>4}  NO BRACKET: {reasons[n]}; nothing to certify")
            continue
        prec = max(PREC, recommended_prec(n, DPS))
        L, U, rep = certify_row(row, prec)
        if L is None:
            no_bracket.append(n)
            reasons[n] = f"certifier refused: {rep['error']}" + solver_note
            print(f"  {n:>4}  NO BRACKET: certifier refused: {rep['error']}"
                  f"   (prec {rep['prec_bits']}){solver_note}")
            continue
        exact, ex_text = None, "off"
        if RECHECK != "off":
            backend = RECHECK if RECHECK != "auto" else ("int" if n <= AUTO_INT_MAX_N else "fmpz")
            t0 = time.perf_counter()
            try:
                exact = recheck_exact(row["c"], row["u"], rep, backend=backend)
            except Exception as exc:              # a crash in the re-check is a failed re-check
                exact = {"ok": False, "backend": backend, "clears_1e-60": False,
                         "relative_width": None,
                         "problems": [f"re-check raised {type(exc).__name__}: {exc}"]}
            ex_text = (f"{'ok' if exact['ok'] else 'FAILED'} {backend}"
                       f" {time.perf_counter() - t0:.1f}s")
            if exact["relative_width"] is not None:
                ex_text += f" {exact['relative_width']:.2e}"
        ok, text = verdict(n, L, U, rep, exact)
        bracketed.append(n)
        rel = rep["relative_width"]
        worst = rel if worst is None else max(worst, rel)
        (passed if ok else not_clear).append(n)
        if not ok:
            reasons[n] = text + solver_note
        agree = "-"
        if n in tsv:
            ctx.prec = rep["prec_bits"]
            agree = f"{abs(float((arb(tsv[n]) - L) / L)):.1e}"
        print(f"  {n:>4}  {rel:<11.3e} {str(rep['clears_1e-60']):<6}"
              f" {str(rep['roots_certified']) + '/' + str(rep['roots_expected']):<8}"
              f" {rep['max_root_width_str']:<10} {rep['prec_bits']:<5} {str(row.get('spread')):<14}"
              f" {str(row.get('start')):<5} {row.get('sec', 0.0):<7.1f}"
              f" {rep['certify_seconds']:<6.2f} {ex_text:<22} {agree:<9} {text}{solver_note}")
        lo, hi = outward_decimals(L, U, 70)
        lines.append(f"  E_{n:<3} in [{lo},\n          {hi}]")
        if CERTS:
            lo80, hi80 = outward_decimals(L, U, 80)
            cert = {
                "n": n, "version": rep["version"], "prec_bits": rep["prec_bits"], "dps": DPS,
                "solver": row.get("solver", SOLVER), "solver_converged": conv,
                "coefficients": row["c"], "points": row["u"],
                "L_rounded_down": lo80, "U_rounded_up": hi80,
                # exact dyadic numbers as [mantissa (decimal string), exponent of 2]
                "L_man_exp": [str(rep["L_man_exp"][0]), rep["L_man_exp"][1]],
                "U_man_exp": [str(rep["U_man_exp"][0]), rep["U_man_exp"][1]],
                "root_intervals": [[[str(a[0]), a[1]], [str(b[0]), b[1]]]
                                   for a, b in rep["root_intervals"]],
                "relative_width": rel, "clears_1e-60": rep["clears_1e-60"],
                "exact_recheck": None if exact is None else {
                    "ok": exact["ok"], "backend": exact["backend"],
                    "clears_1e-60": exact["clears_1e-60"],
                    "relative_width": exact["relative_width"], "problems": exact["problems"]},
                "verdict": text,
            }
            with open(CERTS, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(cert) + "\n")

    if len(lines) <= 12:
        print("\nBrackets, L rounded down and U rounded up to 70 decimals:")
        for text in lines:
            print(text)

    failed = sorted(set(no_bracket) | set(not_clear))
    print(f"\n  requested rows       : {len(NS)}")
    print(f"  with a bracket       : {len(bracketed)}")
    print(f"  cleared 1e-60 (PASS) : {len(passed)}")
    print(f"  bracket too wide or re-check failed : {not_clear if not_clear else 'none'}")
    print(f"  NO bracket           : {no_bracket if no_bracket else 'none'}")
    if worst is not None:
        print(f"  worst relative width over the {len(bracketed)} bracketed rows: {worst:.3e}")
    if failed:
        below = [n for n in NS if n < failed[0]]
        print(f"  first requested n that fails: {failed[0]}  ({reasons.get(failed[0], '?')})")
        print(f"  highest requested n with every requested row up to it passing:"
              f" {below[-1] if below else 'none'}")
    else:
        print(f"  first requested n that fails: none; every requested row up to n = {NS[-1]}"
              f" passes")
    all_pass = len(passed) == len(NS) and not failed
    print(f"\n  1e-60 bar on this list: "
          f"{'CLEARED by every requested row' if all_pass else 'NOT cleared'}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
