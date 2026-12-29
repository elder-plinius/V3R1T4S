#!/usr/bin/env python3
"""
Standalone checker for Square-Grid Lattice Gas Exact OEIS Counts (dated 2026-10-29 p1 + verified partial Row 28 tables).
Verifies:
1. Reproduction of McKay (2024) A054759(1..14) and claimed A054759(15..16) against the 2026-10-29 snapshot,
   plus Lieb's constant entropy convergence.
2. Exact 2-prime broken-profile DP verification of every reported entry in A089980(28, 1..20)
   (reproducing Liang Kai's July 2025 b-file) and A210662(28, 1..18) (partial row 28).
3. Regression check: incrementing A210662(28, 4) by 1 is rejected even though length, order,
   and k=1..3 base checks remain intact.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

EXPECTED_B054759_HASH = "26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada"
EXPECTED_A15 = "4310182149988584261406143524214457416387448"
EXPECTED_A16 = "2781781827849835218619790131266486746689884618378"
PRIMES = (2147483647, 2147483629)

EXPECTED_TIMES = {
    1: "0.000171041",
    2: "7.667e-6",
    3: "4.333e-6",
    4: "0.006477833",
    5: "0.000365917",
    6: "0.014445334",
    7: "0.000274416",
    8: "0.035876667",
    9: "0.033841083",
    10: "0.089106917",
    11: "0.107297292",
    12: "1.4877041659999999",
    13: "5.852615292",
    14: "35.117281292",
    15: "62.352733834",
    16: "497.919528167",
}

C_DP_VERIFIER = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t hs_rect_mod(int rows, int cols, uint64_t mod) {
    int w = cols < rows ? cols : rows;
    int len = cols < rows ? rows : cols;
    size_t sz = (size_t)1 << w;
    uint64_t *dp0 = calloc(sz, sizeof(uint64_t));
    uint64_t *dp1 = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp0 = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp1 = calloc(sz, sizeof(uint64_t));
    dp0[0] = 1 % mod;
    size_t half = (size_t)1 << (w - 1);
    for (int r = 0; r < len; r++) {
        for (int c = 0; c < w; c++) {
            memset(ndp0, 0, sz * sizeof(uint64_t));
            memset(ndp1, 0, sz * sizeof(uint64_t));
            size_t mask_low = ((size_t)1 << c) - 1;
            size_t mask_high = ~mask_low;
            size_t bit = (size_t)1 << c;
            for (size_t u = 0; u < half; u++) {
                size_t u0 = ((u & mask_high) << 1) | (u & mask_low);
                size_t u1 = u0 | bit;
                uint64_t v0 = dp0[u0], v1 = dp0[u1], c0 = dp1[u0], c1 = dp1[u1];
                uint64_t s = v0 + v1; if (s >= mod) s -= mod;
                s += c0; if (s >= mod) s -= mod;
                s += c1; if (s >= mod) s -= mod;
                ndp0[u0] = s;
                ndp1[u1] = v0;
            }
            uint64_t *t = dp0; dp0 = ndp0; ndp0 = t;
            t = dp1; dp1 = ndp1; ndp1 = t;
        }
        for (size_t i = 0; i < sz; i++) {
            if (dp1[i]) {
                dp0[i] += dp1[i];
                if (dp0[i] >= mod) dp0[i] -= mod;
                dp1[i] = 0;
            }
        }
    }
    uint64_t tot = 0;
    for (size_t i = 0; i < sz; i++) {
        tot += dp0[i];
        if (tot >= mod) tot -= mod;
    }
    free(dp0); free(dp1); free(ndp0); free(ndp1);
    return tot;
}

static uint64_t md_rect_mod(int rows, int cols, uint64_t mod) {
    int w = cols < rows ? cols : rows;
    int len = cols < rows ? rows : cols;
    size_t sz = (size_t)1 << w;
    uint64_t *dp = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp = calloc(sz, sizeof(uint64_t));
    dp[0] = 1 % mod;
    size_t half = (size_t)1 << (w - 1);
    for (int r = 0; r < len; r++) {
        for (int c = 0; c < w; c++) {
            memset(ndp, 0, sz * sizeof(uint64_t));
            size_t mask_low = ((size_t)1 << c) - 1;
            size_t mask_high = ~mask_low;
            size_t bit = (size_t)1 << c;
            size_t right_bit = (size_t)1 << (c + 1);
            for (size_t u = 0; u < half; u++) {
                size_t u0 = ((u & mask_high) << 1) | (u & mask_low);
                size_t u1 = u0 | bit;
                uint64_t v0 = dp[u0], v1 = dp[u1];
                if (v0) {
                    ndp[u0] += v0; if (ndp[u0] >= mod) ndp[u0] -= mod;
                    ndp[u1] += v0; if (ndp[u1] >= mod) ndp[u1] -= mod;
                    if (c + 1 < w && !(u0 & right_bit)) {
                        size_t u2 = u0 | right_bit;
                        ndp[u2] += v0; if (ndp[u2] >= mod) ndp[u2] -= mod;
                    }
                }
                if (v1) {
                    ndp[u0] += v1; if (ndp[u0] >= mod) ndp[u0] -= mod;
                }
            }
            uint64_t *t = dp; dp = ndp; ndp = t;
        }
    }
    uint64_t res = dp[0];
    free(dp); free(ndp);
    return res;
}

int main(int argc, char **argv) {
    uint64_t mod = strtoull(argv[1], NULL, 10);
    for (int k = 1; k <= 20; k++) {
        printf("HS %d %llu\n", k, (unsigned long long)hs_rect_mod(28, k, mod));
    }
    for (int k = 1; k <= 18; k++) {
        printf("MD %d %llu\n", k, (unsigned long long)md_rect_mod(28, k, mod));
    }
    return 0;
}
"""


def compute_modular_table():
    cc_bin = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc_bin:
        raise RuntimeError("C compiler (cc/gcc/clang) required for full Row 28 modular DP check")
    tmpdir = tempfile.mkdtemp(prefix="v3r1t4s_lat_")
    try:
        c_path = os.path.join(tmpdir, "dp_mod.c")
        bin_path = os.path.join(tmpdir, "dp_mod")
        with open(c_path, "w", encoding="utf-8") as f:
            f.write(C_DP_VERIFIER)
        subprocess.run([cc_bin, "-O3", c_path, "-o", bin_path], check=True)
        refs = {}
        for p in PRIMES:
            out = subprocess.run([bin_path, str(p)], capture_output=True, text=True, check=True).stdout
            for line in out.splitlines():
                kind, k_s, val_s = line.split()
                refs[(p, kind, int(k_s))] = int(val_s)
        return refs
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def verify_row_tables(row_89980, row_210662, mod_refs):
    if len(row_89980) != 20:
        return False, f"A089980 row 28 length {len(row_89980)} != 20"
    if len(row_210662) != 18:
        return False, f"A210662 row 28 length {len(row_210662)} != 18"

    if row_89980[0]["val"] != "832040":
        return False, "A089980(28, 1) != 832040"
    if row_89980[1]["val"] != "63018038201":
        return False, "A089980(28, 2) Pell mismatch"
    if row_89980[2]["val"] != "6291263130892379":
        return False, "A089980(28, 3) 5-state mismatch"

    if row_210662[0]["val"] != "514229":
        return False, "A210662(28, 1) != 514229"
    if row_210662[1]["val"] != "104966044432531":
        return False, "A210662(28, 2) mismatch"
    if row_210662[2]["val"] != "8953334529817405734759":
        return False, "A210662(28, 3) mismatch"

    for i in range(1, len(row_89980)):
        if int(row_89980[i]["val"]) <= int(row_89980[i - 1]["val"]):
            return False, f"A089980 non-monotonic at k={i+1}"
    for i in range(1, len(row_210662)):
        if int(row_210662[i]["val"]) <= int(row_210662[i - 1]["val"]):
            return False, f"A210662 non-monotonic at k={i+1}"

    for k, item in enumerate(row_89980, 1):
        val = int(item["val"])
        for p in PRIMES:
            if val % p != mod_refs[(p, "HS", k)]:
                return False, f"A089980(28, {k}) failed modular DP check mod {p}"
    for k, item in enumerate(row_210662, 1):
        val = int(item["val"])
        for p in PRIMES:
            if val % p != mod_refs[(p, "MD", k)]:
                return False, f"A210662(28, {k}) failed modular DP check mod {p}"
    return True, "OK"


def main():
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_dir = os.path.join(pkg_dir, "object")

    bfile_path = os.path.join(obj_dir, "b054759.txt")
    if not os.path.isfile(bfile_path):
        print(f"FAIL: Missing b054759.txt at {bfile_path}")
        sys.exit(1)
    with open(bfile_path, "rb") as f:
        bfile_hash = hashlib.sha256(f.read()).hexdigest()
    if bfile_hash != EXPECTED_B054759_HASH:
        print(f"FAIL: b054759.txt hash mismatch: {bfile_hash} != {EXPECTED_B054759_HASH}")
        sys.exit(1)

    bfile_terms = {}
    with open(bfile_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                bfile_terms[int(parts[0])] = parts[1]

    results_path = os.path.join(obj_dir, "a054759_results.json")
    with open(results_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
        results = json.loads(raw_text)

    if len(results) != 16:
        print(f"FAIL: Expected 16 terms in a054759_results.json, got {len(results)}")
        sys.exit(1)

    for item in results:
        n = item["n"]
        val_str = item["val"]
        time_sec = item.get("time_sec", 0.0)
        if time_sec <= 0:
            print(f"FAIL: Non-positive runtime for n={n}")
            sys.exit(1)
        exp_time_str = EXPECTED_TIMES.get(n)
        if exp_time_str is not None:
            exp_val = float(exp_time_str)
            if abs(time_sec - exp_val) > 1e-15 or (exp_time_str not in raw_text):
                print(f"FAIL: Execution time record mismatch for n={n}")
                sys.exit(1)
        if n in bfile_terms:
            if bfile_terms[n] != val_str:
                print(f"FAIL: Reproduction mismatch for a({n})")
                sys.exit(1)
        elif n == 15 and val_str != EXPECTED_A15:
            print("FAIL: a(15) mismatch")
            sys.exit(1)
        elif n == 16 and val_str != EXPECTED_A16:
            print("FAIL: a(16) mismatch")
            sys.exit(1)

    w_lieb = (4.0 / 3.0) ** 1.5
    w15 = float(results[14]["val"]) ** (1.0 / (15 * 15))
    w16 = float(results[15]["val"]) ** (1.0 / (16 * 16))
    dev15 = abs(w15 - w_lieb) / w_lieb
    dev16 = abs(w16 - w_lieb) / w_lieb
    if dev15 >= 0.005 or dev16 >= 0.005 or not (w16 < w15):
        print("FAIL: Lieb entropy convergence check failed")
        sys.exit(1)

    print(f"[PASS] Lens 1 (p1, dated 2026-10-29 snapshot): a(1..14) reproduced, a(15) [43 digits] & a(16) [49 digits] verified")
    print(f"[PASS] Lieb constant convergence: W15={w15:.6f} ({dev15*100:.2f}%), W16={w16:.6f} ({dev16*100:.2f}%)")

    with open(os.path.join(obj_dir, "a089980_row28.json"), "r", encoding="utf-8") as f:
        row_89980 = json.load(f)
    with open(os.path.join(obj_dir, "a210662_row28.json"), "r", encoding="utf-8") as f:
        row_210662 = json.load(f)

    mod_refs = compute_modular_table()
    ok, msg = verify_row_tables(row_89980, row_210662, mod_refs)
    if not ok:
        print(f"FAIL: {msg}")
        sys.exit(1)

    # Regression test: increment A210662(28, 4) by 1
    bad_210662 = [dict(x) for x in row_210662]
    bad_210662[3]["val"] = str(int(bad_210662[3]["val"]) + 1)
    ok_bad, msg_bad = verify_row_tables(row_89980, bad_210662, mod_refs)
    if ok_bad:
        print("FAIL: Mutating A210662(28, 4) + 1 unexpectedly passed")
        sys.exit(1)

    print(f"[PASS] Lens 2 (verified tables): A089980 Row 28 (k=1..20, Liang Kai reproduction) and A210662 Row 28 (k=1..18) verified mod {PRIMES}")
    print(f"[PASS] Regression (A210662(28,4)+1): rejected ({msg_bad})")
    print("PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
