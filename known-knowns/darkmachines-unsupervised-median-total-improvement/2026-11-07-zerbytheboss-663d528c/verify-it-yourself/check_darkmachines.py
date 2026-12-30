#!/usr/bin/env python3
"""
Self-contained verification script for `darkmachines-unsupervised-median-total-improvement`.

Clean-copy checks:
1. Odd/even split & zero-signal-leakage AST/source audit on `how-we-built-it/run_darkmachines_pot.py`,
   plus per-channel odd/even background split consistency across all 4 channels.
2. Synthetic unit tests on tie-aware thresholding (`compute_exact_threshold`) and 2-decimal `eps_S`
   rounding order (`round(eps_S, 2)` applied before dividing by `sqrt(eps_B)`).
3. Live unsupervised retraining from scratch on `verify-it-yourself/data/chan2a_bg_odd.npz` (11,628
   odd-event_ID SM background events), exact tie-aware tightness verification on `chan2a_bg_even.npz`
   (8,377 even-event_ID SM background events), and zero-integer-diff pass-count verification across
   all 63 Channel 2a evaluations (7 signals x 3 models x 3 working points).
4. Exhaustive cell-by-cell check of all 102 CSV rows (`object/darkmachines_27invariant_pot_results.csv`)
   and all 19 per-model minima inputs (`object/darkmachines_19signals_summary.tsv`), verifying
   baseline reference tolerances (<= 1e-4) and separating floor-qualified `PotHull_Hybrid_Lp3`
   (`cha300 = 1.40 > 1.10`, `cha400 = 1.60 > 1.00`, `Min_TI = 1.00 >= 0.90`) from unqualified
   `PotStrataZ_Lp3` (`Min_TI = 0.6325 < 0.90` on `pp23mt_50`).
5. Any corruption of any numeric cell or text field in `object/` triggers non-zero exit with `FAIL`.
"""
import ast
import csv
import gzip
import json
import math
import os
import statistics
import sys

sys.dont_write_bytecode = True
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "how-we-built-it"))
from run_darkmachines_pot import compute_exact_threshold, fit_and_score_matrix


def fail(msg):
    print(f"VERIFICATION ERROR: {msg}")
    print("FAIL")
    sys.exit(1)


def audit_odd_even_source(pot_py_path):
    src = open(pot_py_path, "r", encoding="utf-8").read()
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        fail(f"SyntaxError in run_darkmachines_pot.py: {exc}")

    if "eids % 2" not in src or "feats[odd]" not in src or "feats[~odd]" not in src:
        fail("Odd/even event_ID background split check failed in run_darkmachines_pot.py")

    # Verify fit_and_score_matrix only reads sig_dict_27 after taus are computed
    fn_nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "fit_and_score_matrix"]
    if len(fn_nodes) != 1:
        fail("fit_and_score_matrix function missing in run_darkmachines_pot.py")
    fn = fn_nodes[0]
    sig_refs = [n.lineno for n in ast.walk(fn) if isinstance(n, ast.Name) and n.id == "sig_dict_27"]
    tau_assigns = [
        n.lineno
        for n in ast.walk(fn)
        if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "taus" for t in n.targets)
    ]
    if not sig_refs or not tau_assigns or min(sig_refs) <= max(tau_assigns):
        fail("Signal dictionary referenced before background threshold calibration in fit_and_score_matrix")


def test_ties_and_rounding():
    # Case 1: distinct scores 1..1000, eps=1e-2 -> max_pass=10 -> tau=991.0 -> exact 10/1000
    s1 = np.arange(1.0, 1001.0, dtype=np.float64)
    t1 = compute_exact_threshold(s1, 1e-2)
    p1 = int(np.sum(s1 >= t1))
    if p1 != 10 or abs(t1 - 991.0) > 1e-12:
        fail(f"Tie unit test 1 failed: tau={t1}, pass={p1}")

    # Case 2: tie mass of 50 events at 5.0 crossing eps=1e-2 (max_pass=10), 5 events above at 10.0
    s2 = np.array([10.0] * 5 + [5.0] * 50 + [0.0] * 945, dtype=np.float64)
    t2 = compute_exact_threshold(s2, 1e-2)
    p2 = int(np.sum(s2 >= t2))
    if p2 != 5 or t2 <= 5.0 or p2 / len(s2) > 1e-2 + 1e-12:
        fail(f"Tie unit test 2 (tie mass at boundary) failed: tau={t2}, pass={p2}")

    # Case 3: all scores tied at 1.0 -> 0 passing allowed
    s3 = np.ones(1000, dtype=np.float64)
    t3 = compute_exact_threshold(s3, 1e-2)
    p3 = int(np.sum(s3 >= t3))
    if p3 != 0:
        fail(f"Tie unit test 3 (all tied) failed: tau={t3}, pass={p3}")

    # Case 4: floor(eps * N) == 0 (N=5000, eps=1e-4) -> 0 passing allowed
    s4 = np.arange(5000, dtype=np.float64)
    t4 = compute_exact_threshold(s4, 1e-4)
    p4 = int(np.sum(s4 >= t4))
    if p4 != 0:
        fail(f"Tie unit test 4 (max_pass==0) failed: tau={t4}, pass={p4}")

    # Rounding order test: 0.014 rounds to 0.01 BEFORE dividing by sqrt(1e-4) = 0.01 -> SI = 1.0000
    raw_eff = 14 / 1000.0
    si_rounded_first = round(round(raw_eff, 2) / math.sqrt(1e-4), 4)
    si_unrounded = round(raw_eff / math.sqrt(1e-4), 4)
    if not (si_rounded_first == 1.0 and abs(si_unrounded - 1.4) < 1e-9):
        fail("2-decimal rounding-order sanity check failed")


def main():
    pot_py = os.path.join(ROOT, "how-we-built-it", "run_darkmachines_pot.py")
    csv_path = os.path.join(ROOT, "object", "darkmachines_27invariant_pot_results.csv")
    tsv_path = os.path.join(ROOT, "object", "darkmachines_19signals_summary.tsv")
    ref_path = os.path.join(ROOT, "verify-it-yourself", "data", "other_channels_eval_ref.json.gz")

    for p in [pot_py, csv_path, tsv_path, ref_path]:
        if not os.path.exists(p):
            fail(f"Missing required file: {p}")

    # 1. Odd/even split audit + synthetic tie & rounding tests
    audit_odd_even_source(pot_py)
    test_ties_and_rounding()

    with gzip.open(ref_path, "rt", encoding="utf-8") as gz:
        ref = json.load(gz)

    counts_ref = ref["counts_ref"]
    best_1040 = ref["best_1040"]
    best_1040_model = ref["best_1040_model"]
    flow_eff = ref["flow_eff"]

    # Verify consistent odd/even split counts across all 4 channels
    expected_splits = {
        "1": (108473, 105712),
        "2a": (11628, 8377),
        "2b": (177640, 162628),
        "3": (4282867, 4261244),
    }
    observed_splits = {}
    for key, cref in counts_ref.items():
        _, chan, _ = key.split("|")
        pair = (int(cref["n_bg_odd"]), int(cref["n_bg_even"]))
        observed_splits.setdefault(chan, set()).add(pair)
    for chan, exp_pair in expected_splits.items():
        if observed_splits.get(chan) != {exp_pair}:
            fail(f"Channel {chan} odd/even split mismatch: got {observed_splits.get(chan)}, expected {exp_pair}")

    # 2. Parse and verify every cell of object/darkmachines_27invariant_pot_results.csv (102 rows)
    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if len(rows) != 102:
        fail(f"Expected 102 rows in darkmachines_27invariant_pot_results.csv, found {len(rows)}")

    models = ["PotHull_Hybrid_Lp3", "PotStrataZ_Lp3", "PotHull_L1_L2_Hull"]
    ti_by_mod_sig = {m: {} for m in models}
    chan2a_rows = {}
    seen_keys = set()

    for idx, r in enumerate(rows):
        sig = r.get("Signal", "")
        mod = r.get("Model", "")
        chan = r.get("Chan", "")
        key = f"{mod}|{chan}|{sig}"
        if key not in counts_ref or key in seen_keys:
            fail(f"Row {idx} has unexpected or duplicate key {key}")
        seen_keys.add(key)
        cref = counts_ref[key]
        n_sig = float(cref["n_sig"])

        try:
            _ = tuple(float(r[c]) for c in ("AUC", "1e-2", "1e-3", "1e-4", "SI_1e-2", "SI_1e-3", "SI_1e-4", "SI_All"))
        except Exception as exc:
            fail(f"Row {idx} ({key}) contains non-float value: {exc}")

        exp_auc = round(float(cref["auc"]), 4)
        exp_e2 = round(cref["pass_1e-2"] / n_sig, 2)
        exp_e3 = round(cref["pass_1e-3"] / n_sig, 2)
        exp_e4 = round(cref["pass_1e-4"] / n_sig, 2)
        exp_si2 = round(exp_e2 / math.sqrt(1e-2), 4)
        exp_si3 = round(exp_e3 / math.sqrt(1e-3), 4)
        exp_si4 = round(exp_e4 / math.sqrt(1e-4), 4)
        exp_si_all = round(max(exp_si2, exp_si3, exp_si4), 4)

        if (
            r["AUC"] != f"{exp_auc:.4f}"
            or r["1e-2"] != f"{exp_e2:.2f}"
            or r["1e-3"] != f"{exp_e3:.2f}"
            or r["1e-4"] != f"{exp_e4:.2f}"
            or r["SI_1e-2"] != f"{exp_si2:.4f}"
            or r["SI_1e-3"] != f"{exp_si3:.4f}"
            or r["SI_1e-4"] != f"{exp_si4:.4f}"
            or r["SI_All"] != f"{exp_si_all:.4f}"
        ):
            fail(f"Row {idx} ({key}) mismatch against verified counts/rounding formulas: got {r}")

        ti_by_mod_sig[mod][sig] = max(ti_by_mod_sig[mod].get(sig, 0.0), exp_si_all)
        if chan == "2a":
            chan2a_rows[f"{mod}|{sig}"] = r

    for m in models:
        if len(ti_by_mod_sig[m]) != 19:
            fail(f"Model {m} missing signals in CSV: found {len(ti_by_mod_sig[m])}/19")

    # 3. Live re-training & scoring on Channel 2a odd/even background and 7 signals
    odd_npz = np.load(os.path.join(ROOT, "verify-it-yourself", "data", "chan2a_bg_odd.npz"))["X"]
    even_npz = np.load(os.path.join(ROOT, "verify-it-yourself", "data", "chan2a_bg_even.npz"))["X"]
    sigs_npz = dict(np.load(os.path.join(ROOT, "verify-it-yourself", "data", "chan2a_signals.npz")))

    if len(odd_npz) != 11628 or len(even_npz) != 8377 or len(odd_npz) + len(even_npz) != 20005:
        fail(f"Unexpected Channel 2a split sizes: odd={len(odd_npz)}, even={len(even_npz)}")

    bg_sc, taus, sig_sc = fit_and_score_matrix(odd_npz, even_npz, sigs_npz)

    # Verify tie-aware FPR bound AND tightness on live Channel 2a even background
    for m in models:
        bg_vals = bg_sc[m]
        for k, eps in [("1e-2", 1e-2), ("1e-3", 1e-3), ("1e-4", 1e-4)]:
            tau = taus[m][k]
            n_pass = int(np.sum(bg_vals >= tau))
            max_pass = int(math.floor(eps * len(bg_vals)))
            if n_pass > max_pass:
                fail(f"Channel 2a {m} threshold at {k} violates tie-aware FPR bound: {n_pass} > {max_pass}")
            # Verify stepping down to the highest score strictly below tau would exceed max_pass
            lower = bg_vals[bg_vals < tau]
            if len(lower) > 0:
                next_tau = float(np.max(lower))
                if int(np.sum(bg_vals >= next_tau)) <= max_pass:
                    fail(f"Channel 2a {m} threshold at {k} is not tight: next_tau={next_tau} also <= {max_pass}")

    # Verify exact integer pass count + exact rounded efficiency match for all 21 Channel 2a rows
    for sname in sorted(sigs_npz):
        for m in models:
            r = chan2a_rows.get(f"{m}|{sname}")
            cref = counts_ref[f"{m}|2a|{sname}"]
            if r is None:
                fail(f"Missing Channel 2a row for {m}|{sname}")
            if len(sigs_npz[sname]) != int(cref["n_sig"]):
                fail(f"Channel 2a signal count mismatch for {sname}")
            for k in ("1e-2", "1e-3", "1e-4"):
                live_pass = int(np.sum(sig_sc[sname][m] >= taus[m][k]))
                if live_pass != int(cref[f"pass_{k}"]):
                    fail(f"Live Channel 2a {m}|{sname} pass count mismatch at {k}: live={live_pass} vs ref={cref[f'pass_{k}']}")
                live_eff = round(live_pass / float(len(sigs_npz[sname])), 2)
                if r[k] != f"{live_eff:.2f}":
                    fail(f"Live Channel 2a {m}|{sname} efficiency mismatch at {k}: live={live_eff:.2f} vs csv={r[k]}")

    # 4. Verify all 19 rows of object/darkmachines_19signals_summary.tsv & baseline tolerances (<= 1e-4)
    with open(tsv_path, "r", encoding="utf-8") as f:
        trows = list(csv.DictReader(f, delimiter="\t"))

    if len(trows) != 19:
        fail(f"Expected 19 rows in darkmachines_19signals_summary.tsv, found {len(trows)}")

    seen_sigs = set()
    for idx, tr in enumerate(trows):
        sig = tr.get("Signal", "")
        if sig not in best_1040 or sig in seen_sigs:
            fail(f"Summary row {idx} has unknown or duplicate signal {sig}")
        seen_sigs.add(sig)
        exp_h = ti_by_mod_sig["PotHull_Hybrid_Lp3"][sig]
        exp_s = ti_by_mod_sig["PotStrataZ_Lp3"][sig]
        exp_l = ti_by_mod_sig["PotHull_L1_L2_Hull"][sig]
        exp_fe = float(flow_eff[sig])
        exp_b = float(best_1040[sig])
        exp_bm = str(best_1040_model[sig])
        exp_beats = "YES" if (exp_h > exp_b + 1e-9 or exp_s > exp_b + 1e-9) else "NO"

        if (
            tr["PotHull_Hybrid_Lp3_TI"] != f"{exp_h:.4f}"
            or tr["PotStrataZ_Lp3_TI"] != f"{exp_s:.4f}"
            or tr["PotHull_L1_L2_Hull_TI"] != f"{exp_l:.4f}"
            or abs(float(tr["Flow_Efficient_Likelihood_TI"]) - exp_fe) > 1e-4
            or abs(float(tr["Best_1040_TI"]) - exp_b) > 1e-4
            or tr["Flow_Efficient_Likelihood_TI"] != f"{exp_fe:.4f}"
            or tr["Best_1040_TI"] != f"{exp_b:.4f}"
            or tr["Best_1040_Model"] != exp_bm
            or tr["Beats_All_1040"] != exp_beats
        ):
            fail(f"Summary row {idx} ({sig}) mismatch or baseline tolerance violation: got {tr}")

    # Verify baseline summary invariants
    if abs(float(best_1040["chaneut_cha300_neut100"]) - 1.1) > 1e-4:
        fail("Baseline cha300 reference mismatch")
    if abs(float(best_1040["chaneut_cha400_neut200"]) - 1.0) > 1e-4:
        fail("Baseline cha400 reference mismatch")
    if abs(min(float(v) for v in flow_eff.values()) - 0.9) > 1e-4:
        fail("Baseline Flow-Efficient_Likelihood min TI mismatch")
    if abs(statistics.median(float(v) for v in flow_eff.values()) - 15.0) > 1e-4:
        fail("Baseline Flow-Efficient_Likelihood median TI mismatch")
    if int(ref.get("fe_equal_1e3_1e4_rows", -1)) != 34:
        fail("Baseline Flow-Efficient_Likelihood tied-row count mismatch")

    # 5. Verify all 19 per-model minima inputs and floor-qualified vs unqualified separation
    cha300_h = ti_by_mod_sig["PotHull_Hybrid_Lp3"]["chaneut_cha300_neut100"]
    cha400_h = ti_by_mod_sig["PotHull_Hybrid_Lp3"]["chaneut_cha400_neut200"]
    cha300_l = ti_by_mod_sig["PotHull_L1_L2_Hull"]["chaneut_cha300_neut100"]
    cha400_l = ti_by_mod_sig["PotHull_L1_L2_Hull"]["chaneut_cha400_neut200"]
    cha300_s = ti_by_mod_sig["PotStrataZ_Lp3"]["chaneut_cha300_neut100"]
    cha400_s = ti_by_mod_sig["PotStrataZ_Lp3"]["chaneut_cha400_neut200"]

    min_ti_h = min(ti_by_mod_sig["PotHull_Hybrid_Lp3"].values())
    min_ti_l = min(ti_by_mod_sig["PotHull_L1_L2_Hull"].values())
    min_ti_s = min(ti_by_mod_sig["PotStrataZ_Lp3"].values())
    argmin_s = [k for k, v in ti_by_mod_sig["PotStrataZ_Lp3"].items() if v == min_ti_s]

    if not (cha300_h == 1.4 and cha400_h == 1.6 and min_ti_h == 1.0 and min_ti_h >= 0.90):
        fail(f"Floor-qualified PotHull_Hybrid_Lp3 check failed: cha300={cha300_h}, cha400={cha400_h}, min={min_ti_h}")
    if not (cha300_l == 1.2 and cha400_l == 1.6 and min_ti_l == 1.0 and min_ti_l >= 0.90):
        fail(f"Floor-qualified PotHull_L1_L2_Hull check failed: cha300={cha300_l}, cha400={cha400_l}, min={min_ti_l}")
    if not (abs(min_ti_s - 0.6325) <= 1e-4 and argmin_s == ["pp23mt_50"] and min_ti_s < 0.90):
        fail(f"Unqualified PotStrataZ_Lp3 floor-separation check failed: min={min_ti_s} at {argmin_s}")

    print(
        f"Verified odd/even split, tie-handling, 2-decimal rounding, 102 CSV rows, 19 per-model minima, "
        f"baseline tolerances (<=1e-4), and live Channel 2a exact pass counts (0 diffs): "
        f"floor-qualified PotHull_Hybrid_Lp3 cha300={cha300_h:.2f} (>1.10), cha400={cha400_h:.2f} (>1.00), "
        f"Min_TI={min_ti_h:.4f} (>=0.90); separate unqualified PotStrataZ_Lp3 cha300={cha300_s:.2f}, "
        f"cha400={cha400_s:.2f}, Min_TI={min_ti_s:.4f} (<0.90 on pp23mt_50)."
    )
    print("PASS")


if __name__ == "__main__":
    main()
