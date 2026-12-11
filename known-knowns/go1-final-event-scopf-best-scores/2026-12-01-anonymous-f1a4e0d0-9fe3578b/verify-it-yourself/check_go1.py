#!/usr/bin/env python3
"""Standalone verifier for ARPA-E GO Competition Challenge 1, Network_03 scenario 55.
Invoked by verify-it-yourself/run_checks.sh from the package root directory.
Uses untouched official GOCompetition/Evaluation (commit 6449d3c5) plus independent go1.py.
"""
import os, sys, lzma, hashlib, tempfile, contextlib, io
import numpy as np
import openpyxl

if not hasattr(np, "float_"):
    np.float_ = np.float64

EVAL_DIR = sys.argv[1]
RT_DIR = sys.argv[2]
OF_DIR = sys.argv[3]
XLSX_PATH = sys.argv[4]
SOL1 = sys.argv[5]
SOL2_XZ = sys.argv[6]

PIN_EVAL_PY = "8d5d3dd1a97605f0ed154ac8ae2be375ebc1878c2bfbf8aa7606c0ecce55f9f4"
PIN_DATA_PY = "510b29433d052067ca5ff0f857c87dc92c5e86947813925d6d859a289e88fd91"
PIN_XLSX = "cff10169df2cefa8d25447c6deb495ba4973e0f7038a890e363f5b5b355cf086"
PIN_RT = {
    "case.raw": "863f2bbe148c1d8b",
    "case.rop": "328137c874426500",
    "case.con": "a8bab9678eb22c56",
    "case.inl": "13cfb1087b94838a",
}
PIN_OF = {
    "case.raw": "3257900eb05b4e34",
    "case.rop": "328137c874426500",
    "case.con": "a8bab9678eb22c56",
    "case.inl": "13cfb1087b94838a",
}


def sha256_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def run_official(evaluation, case_dir, s1, s2):
    with tempfile.TemporaryDirectory() as td:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            res = evaluation.run(
                os.path.join(case_dir, "case.raw"),
                os.path.join(case_dir, "case.rop"),
                os.path.join(case_dir, "case.con"),
                os.path.join(case_dir, "case.inl"),
                sol1_name=s1,
                sol2_name=s2,
                summary_name=os.path.join(td, "summary.csv"),
                detail_name=os.path.join(td, "detail.csv"),
            )
        return tuple(float(x) if hasattr(x, "item") else x for x in res)


def read_bars(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    out = {}
    for tab, net in [("Division 1", "Network_03R-200"), ("Division 2", "Network_03O-200")]:
        ws = wb[tab]
        for r in range(1, 10):
            row = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
            if any(str(x).strip().lower() == "best score" for x in row if x is not None):
                hrow = r
                hdr = [str(x).strip().lower() if x is not None else "" for x in row]
                break
        c_best = hdr.index("best score") + 1
        c_by = hdr.index("by team") + 1
        for r in range(hrow + 1, ws.max_row + 1):
            if str(ws.cell(r, 1).value).strip() == net and int(ws.cell(r, 2).value) == 55:
                out[tab] = (float(ws.cell(r, c_best).value), str(ws.cell(r, c_by).value).strip().replace("\n", " "))
                break
    return out


def main():
    ok = True
    # 1. Verify upstream hashes
    if sha256_file(os.path.join(EVAL_DIR, "evaluation.py")) != PIN_EVAL_PY:
        print("ERROR: evaluation.py sha256 mismatch (expected commit 6449d3c5)")
        ok = False
    if sha256_file(os.path.join(EVAL_DIR, "data.py")) != PIN_DATA_PY:
        print("ERROR: data.py sha256 mismatch (expected commit 6449d3c5)")
        ok = False
    if sha256_file(XLSX_PATH) != PIN_XLSX:
        print("ERROR: workbook sha256 mismatch")
        ok = False
    for fn, pref in PIN_RT.items():
        if not sha256_file(os.path.join(RT_DIR, fn)).startswith(pref):
            print(f"ERROR: RT {fn} hash mismatch")
            ok = False
    for fn, pref in PIN_OF.items():
        if not sha256_file(os.path.join(OF_DIR, fn)).startswith(pref):
            print(f"ERROR: OF {fn} hash mismatch")
            ok = False
    if not ok:
        print("FAIL")
        sys.exit(1)

    sys.path.insert(0, EVAL_DIR)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import evaluation
    import go1

    # 2. Required smoke test: examples/case2
    c2 = os.path.join(EVAL_DIR, "examples", "case2")
    res_c2 = run_official(evaluation, c2, os.path.join(c2, "sol1.txt"), os.path.join(c2, "sol2.txt"))
    print(f"smoke_test examples/case2: obj={res_c2[0]:.8f} cost={res_c2[1]:.8f} pen={res_c2[2]:.8f} infeas={res_c2[5]}")
    if res_c2[5] != 0 or abs(res_c2[0] - 87932692.73915075) > 1e-4:
        print("ERROR: examples/case2 smoke test failed")
        print("FAIL")
        sys.exit(1)

    # 3. Decompress solution2.txt.xz and run official evaluation on RT and OF
    with tempfile.TemporaryDirectory() as td:
        raw2 = lzma.decompress(open(SOL2_XZ, "rb").read())
        s2_tmp = os.path.join(td, "solution2.txt")
        open(s2_tmp, "wb").write(raw2)
        h2 = hashlib.sha256(raw2).hexdigest()
        print(f"decompressed solution2.txt: bytes={len(raw2)} sha256={h2}")

        try:
            res_rt = run_official(evaluation, RT_DIR, SOL1, s2_tmp)
            res_of = run_official(evaluation, OF_DIR, SOL1, s2_tmp)
        except Exception as e:
            print(f"ERROR: official evaluator exception: {type(e).__name__}: {e}")
            print("FAIL")
            sys.exit(1)

        print(f"official RT (Network_03R-200 scn 55): obj={res_rt[0]:.9f} cost={res_rt[1]:.9f} pen={res_rt[2]:.9f} max_nonobj_viol={res_rt[4]:.3e} infeas={res_rt[5]}")
        print(f"official OF (Network_03O-200 scn 55): obj={res_of[0]:.9f} cost={res_of[1]:.9f} pen={res_of[2]:.9f} max_nonobj_viol={res_of[4]:.3e} infeas={res_of[5]}")

        # 4. Independent go1.py cross-check
        D_rt = go1.read_case(RT_DIR)
        b_rt, c_rt = go1.read_solution(D_rt, SOL1, s2_tmp)
        E_rt = go1.evaluate(D_rt, b_rt, c_rt)
        diff_ind = abs(res_rt[0] - E_rt["obj"])
        print(f"independent go1.py: obj={E_rt['obj']:.9f} feasible={E_rt['feasible']} diff_vs_official={diff_ind:.3e}")

        # 5. Workbook comparison
        bars = read_bars(XLSX_PATH)
        d1_bar, d1_by = bars["Division 1"]
        d2_bar, d2_by = bars["Division 2"]
        bar = min(d1_bar, d2_bar)
        thresh = bar - 1e-6 * abs(bar)
        print(f"workbook D1_best={d1_bar:.9f} ({d1_by}); D2_best={d2_bar:.9f} ({d2_by}); min_bar={bar:.9f}; threshold={thresh:.9f}")
        print(f"margin_vs_min_bar={bar - res_rt[0]:.9f} ({(bar - res_rt[0])/abs(bar):.6e} relative)")

        if res_rt[5] != 0 or res_of[5] != 0:
            print("ERROR: official evaluator nonzero infeasibility")
            ok = False
        if not (res_rt[0] < thresh and res_of[0] < thresh):
            print("ERROR: objective does not strictly beat min(D1,D2) - 1e-6*|bar|")
            ok = False
        if not E_rt["feasible"] or diff_ind > 1e-4:
            print("ERROR: independent go1.py disagreement or infeasibility")
            ok = False

    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
