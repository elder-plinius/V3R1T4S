#!/usr/bin/env python3
"""check_object.py — standalone consistency checker for the CRIM n<=75 verification package.

Checks the object files against each other and against quantities derivable from the
definition (partition numbers via the pentagonal recurrence) and against the recorded
external baselines. No third-party packages. Exit 0 + last line "ALL CHECKS PASS" on
success; exit 1 with FAIL lines otherwise.

Run from the package folder:  python3 verify-it-yourself/check_object.py
Full re-derivation (rebuilds both C solvers and reruns the sweep, ~4-5 min single core):
  FULL=1 sh verify-it-yourself/run_checks.sh
"""
import json
import os
import subprocess
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ = os.path.join(PKG, "object")
HWI = os.path.join(PKG, "how-we-built-it")

failures = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    if not ok:
        failures.append(name)

# ---------- load ----------
def load(path):
    rows = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            rows[r["n"]] = r
    return rows

try:
    A = load(os.path.join(OBJ, "results_a_2_75.jsonl"))
    B = load(os.path.join(OBJ, "results_b_2_75.jsonl"))
except Exception as e:
    print("FAIL object files parse: %r" % e)
    sys.exit(1)

# ---------- 1. structure: contiguous n = 0..75 ----------
ok = set(A) == set(range(76)) and set(B) == set(range(76))
check("structure: both files cover exactly n = 0..75 with no gaps", ok)

# ---------- 2. partition numbers p(n) from the pentagonal recurrence ----------
NMAX = 75
p = [0] * (NMAX + 1)
p[0] = 1
for n in range(1, NMAX + 1):
    total, k = 0, 1
    while True:
        g1 = k * (3 * k - 1) // 2
        g2 = k * (3 * k + 1) // 2
        if g1 > n and g2 > n:
            break
        sign = 1 if k % 2 == 1 else -1
        if g1 <= n:
            total += sign * p[n - g1]
        if g2 <= n:
            total += sign * p[n - g2]
        k += 1
    p[n] = total
bad = [(n, A[n]["p"], p[n]) for n in range(76) if A[n]["p"] != p[n]]
bad += [(n, B[n]["p"], p[n]) for n in range(76) if B[n]["p"] != p[n]]
check("p(n) equals the pentagonal-recurrence partition number for every n (both files)",
      not bad, "first bad: %r" % bad[:1])
check("p(75) = 8,118,264 (bank-quoted anchor)", p[75] == 8118264, "computed %d" % p[75])

# ---------- 3. A vs B agreement on every field ----------
FIELDS = ["p", "P", "odd_rank_P", "psc", "psc_N", "viol_a", "viol_b", "oae", "oae_in_N",
          "eao_bad", "meld2", "meld2_bad", "stack", "stack_bad", "stack_we", "hash"]
bad = []
for n in range(76):
    for f in FIELDS:
        if A[n].get(f, 0) != B[n].get(f, 0):
            bad.append((n, f, A[n].get(f), B[n].get(f)))
    ra, rb = A[n].get("rank_hist") or [], B[n].get("rank_hist") or []
    if ra != rb:
        bad.append((n, "rank_hist", ra[:6], rb[:6]))
check("solvers A and B agree on all 16 statistic fields + rank_hist at every n", not bad,
      "first bad: %r" % bad[:1])

# ---------- 4. conjecture checks: violation fields all zero ----------
VF = ["odd_rank_P", "viol_a", "viol_b", "meld2_bad", "stack_bad", "oae_in_N", "eao_bad"]
bad = [(f, n) for n in range(76) for f in VF if A[n].get(f, 0) != 0]
check("zero violations: odd_rank_P (C1), viol_a/viol_b (C9), meld2_bad (C7), "
      "stack_bad (C8), oae_in_N (Thm 1), eao_bad (Thm 2) at every n", not bad,
      "first bad: %r" % bad[:1])

# ---------- 5. rank_hist internal consistency ----------
# Pinned convention at n = 0 (documented in CLAIM.md): rank_hist is not applicable to the
# single empty partition (Dyson rank 0; its P-membership is carried by P(0) = 1) — solver A
# omits the field, solver B writes an empty list. Enforced here, not skipped.
n0_ok = ("rank_hist" not in A[0]) and (B[0].get("rank_hist", []) == [])         and A[0]["P"] == 1 and B[0]["P"] == 1         and A[0]["hash"] == 14695981039346656037 == B[0]["hash"]
check("n = 0 convention: rank_hist absent (A) / empty (B), P(0) = 1, "
      "hash(0) = FNV basis", n0_ok)
bad = []
for n in range(1, 76):
    rh = A[n]["rank_hist"]
    if len(rh) != n + 1:  # Dyson ranks 0..n
        bad.append((n, "width", len(rh)))
    if any(rh[k] != 0 for k in range(1, len(rh), 2)):
        bad.append((n, "odd-rank entries nonzero"))
    if sum(rh) != A[n]["P"]:
        bad.append((n, "sum %d != P %d" % (sum(rh), A[n]["P"])))
check("rank_hist: width n+1 (Dyson ranks 0..n), all odd-rank entries zero, sums to P", not bad,
      "first bad: %r" % bad[:1])

# ---------- 6. recorded baselines ----------
def total(rows, field, hi):
    return sum(rows[n].get(field, 0) for n in range(hi + 1))

baseline65 = {"p": 14320697, "P": 4035765, "psc": 15587, "psc_N": 136,
              "meld2": 7709, "stack": 2074930}
bad = [(f, total(A, f, 65), v) for f, v in baseline65.items() if total(A, f, 65) != v]
check("n <= 65 baseline vs prior independent run (2026-11-16): partitions 14,320,697; "
      "P 4,035,765 (incl. []); psc 15,587 (incl. []); psc_N 136; melds 7,709; stacks 2,074,930",
      not bad, "first bad: %r" % bad[:1])

claim75 = {"p": 61537395, "P": 17320629, "psc": 36597, "psc_N": 216, "meld2": 23617,
           "stack": 8885042, "stack_we": 1369, "oae": 18551}
bad = [(f, total(A, f, 75), v) for f, v in claim75.items() if total(A, f, 75) != v]
check("n <= 75 claimed totals reproduce: 61,537,395 partitions; P 17,320,629; psc 36,597; "
      "psc_N 216; melds 23,617; stacks 8,885,042 (+1,369 degenerate); OAE 18,551",
      not bad, "first bad: %r" % bad[:1])

# ---------- 7. calibration receipts in the recorded stats files ----------
def stats_has(path, needles):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            txt = f.read()
    except OSError:
        return False, "unreadable"
    missing = [x for x in needles if x not in txt]
    return not missing, ("missing: %r" % missing[:2] if missing else "")

anchors_a = ["G([2,2,1]) = 3", "G([4,4,3,2,1]) = 3", "G([3,3,2,1]) = 2",
             "G([5,5,4,3,2,1]) = 5", "Prop10", "Thm11", "CALIB-FAILS: 0"]
anchors_b = ["G([2,2,1]) expected 3 computed 3 -> PASS",
             "G([4,4,3,2,1]) expected 3 computed 3 -> PASS",
             "G([3,3,2,1]) expected 2 computed 2 -> PASS",
             "G([5,5,4,3,2,1]) expected 5 computed 5 -> PASS",
             "G(PS_6=[6,6,5,4,3,2,1]) expected 1 computed 1 -> PASS",
             "G(PS_7=[7,7,6,5,4,3,2,1]) expected 3 computed 3 -> PASS",
             "Calibration 2 (Prop 10", "Calibration 3 (Thm 11"]
for name, fname, ancs in (("A", "stats_a_2_75.txt", anchors_a),
                          ("B", "stats_b_2_75.txt", anchors_b)):
    ok, detail = stats_has(os.path.join(OBJ, fname), ancs)
    check("recorded stats file %s carries the printed-Grundy calibration receipts, "
          "Prop10/Thm11 checks" % name, ok, detail)
try:
    with open(os.path.join(OBJ, "calib_extra_a.txt"), encoding="utf-8") as f:
        extra = f.read()
    ok = "G(PS_6=[6,6,5,4,3,2,1]) = 1" in extra and "G(PS_7=[7,7,6,5,4,3,2,1]) = 3" in extra
except OSError:
    ok = False
check("PS_6/PS_7 printed-value anchors for solver A (object/calib_extra_a.txt)", ok)

# ---------- 8. optional full re-derivation ----------
if os.environ.get("FULL") == "1":
    print("-- FULL=1: rebuilding both solvers and rerunning the sweep (~4-5 min) --")
    cc = os.environ.get("CC", "clang")
    # Solver A: `solver_a <NMAX> <outfile>`; solver B: `solver_b full` writes
    # out_b_75.jsonl + stats_b_75.txt into its working directory.
    import tempfile
    tmpdir = tempfile.mkdtemp(prefix="crim_repro_")
    jobs = (("solver_a.c", "solver_a_repro.exe", ["75", "repro_a.jsonl"], ["repro_a.jsonl"]),
            ("solver_b.c", "solver_b_repro.exe", ["full"],
             ["out_b_75.jsonl", "stats_b_75.txt"]))
    for src, exe, args, artifacts in jobs:
        exe_path = os.path.join(tmpdir, exe)
        r = subprocess.run([cc, "-O2", "-o", exe_path, os.path.join(HWI, src)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            check("build %s" % src, False, r.stderr[:200])
            continue
        r = subprocess.run([exe_path] + args, capture_output=True,
                           text=True, cwd=PKG)
        try:
            rows = load(os.path.join(PKG, artifacts[0]))
            same = all(all(rows[n].get(f, 0) == A[n].get(f, 0) for f in FIELDS)
                       and (rows[n].get("rank_hist") or []) == (A[n].get("rank_hist") or [])
                       for n in range(76))
            check("fresh sweep from %s reproduces the object on all fields" % src, same)
        except (OSError, ValueError) as e:
            check("fresh sweep from %s produced its object file" % src, False, repr(e))
        for a in artifacts:
            p = os.path.join(PKG, a)
            if os.path.exists(p):
                os.remove(p)  # keep the package byte-stable for SHA256SUMS

if failures:
    print("FAIL")
    sys.exit(1)
print("ALL CHECKS PASS")
