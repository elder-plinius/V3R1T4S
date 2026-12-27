#!/usr/bin/env python3
"""
100% standalone independent verifier for:
  known-knowns/ame-states-open-cells-huber-table/2026-10-29-mizopl-61e59c7d

Design guarantees:
  - Python 3.9+ standard library only; ZERO imports or reads of any builder code.
  - Verifies object/huber_wyderka_settled_blanks_audit.json from first principles:
      1. Pinned external source digests (17 URLs) and direct raw-HTML/Lean parsing
         via --fetch-pinned-sources (live HTTPS, polite single-request fetch) or
         --sources-dir <dir> (local cached pinned files), plus exact canonical
         fingerprints derived independently from those pinned sources in offline mode.
      2. Full 1,008-cell Huber-Wyderka grid (485 populated, 523 blank; (8,6) and (11,3)
         strictly Unknown) and exact integer Scott bound A_{floor(n/2)+2} sweep.
      3. Pairwise symplectic commutativity and exhaustive C(n, floor(n/2)) cut-rank
         verification (25,503 total cuts across all 8 stabilizer matrices).
      4. Mathematical anti-promotion enforcement rejecting (8,6) Unknown->Yes and
         rejecting promotion of either impure [[15,0,8]] example ([[15,0,8]]_5 with
         w_pure=7, 190/6,435 bad cuts; pre-2026-10-21 direct-sum [[15,0,8]]_7 with
         w_pure=1, 3,003/6,435 bad cuts).
      5. Independent algebraic verification of literature certificates (AME(7,6),
         AME(7,10), AME(12,5) 923 F_25 minors + Hermitian self-duality, [[11,1,6]]_5,
         AME(11,10), AME(9,10)) and deterministic null/perturbation controls.
      6. Optional --self-test-mutations suite proving explicit rejection of targeted
         mutations ((8,6) Unknown->Yes and promoting either impure [[15,0,8]] example).
"""

import argparse
import copy
import hashlib
import json
import os
import random
import re
import sys
import urllib.request
from itertools import combinations
from math import comb

PKG_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ_PATH = os.path.join(PKG_DIR, "object", "huber_wyderka_settled_blanks_audit.json")

USER_AGENT = "V3R1T4S-standalone-verifier/1.0 (Python-urllib)"

# All 17 pinned external sources recorded in the audit object.
# For FormalConjectures/OpenQuantumProblems/35.lean, the immutable commit URL
# d9f6ffa8dd7fc2b8b597dd1f7a824d27b12b88af reproduces exact sha256 aee9d33c...
PINNED_SOURCES = [
    ("huber_wyderka_live_ame_table", "https://tp.nt.uni-siegen.de/ame/table.html", 230252, "e71dda90edc6f6664bc512aaa039beea2b986c5998ca16674a8aa7c896c77082"),
    ("codetables_qecc_index", "https://www.codetables.de/QECC/", 5136, "f2d9822e9e448297c9b808a0fa16525aa3b99d770e103690d7ec823ac56adffc"),
    ("codetables_D3_n11_k0", "https://www.codetables.de/QECC/QECC.php?q=9&n=11&k=0", 2496, "97ba3a0d14e0be2d0f1c92819a2e07358090937e3eeeed89415e28212a1395e0"),
    ("codetables_D4_n8_k0", "https://www.codetables.de/QECC/QECC.php?q=16&n=8&k=0", 2709, "6d50e0f766b0e35da028394d6763bb0c385df21fd1b0b728bba2d88b0ba1409f"),
    ("codetables_D4_n11_k0", "https://www.codetables.de/QECC/QECC.php?q=16&n=11&k=0", 3913, "1463c83d7313eb3e8df2561fcc4d28516da94f884adc39e9d38f75331c8e902f"),
    ("codetables_D5_n9_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=9&k=0", 1953, "035eca0e654dbad5b9d716ee3ce5909cdd4bba3445b4a7dbc7ee8eb7713f9f55"),
    ("codetables_D5_n11_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=11&k=0", 2228, "4567757b63a1deca932498e3f58d2c56bcab3688b025afda199360a11be3d477"),
    ("codetables_D5_n13_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=13&k=0", 2497, "f4f2f1a5bbb5b2f18ae306030d96717d14564fd14396ddadb07138c0aee024ff"),
    ("codetables_D5_n14_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=14&k=0", 2552, "45f5667bd45a165e2d02f27f7571614ef6abbec70ffdc76815769b5546eaa08d"),
    ("codetables_D5_n15_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=15&k=0", 2825, "e2877a2731fae0b79afffddd6e82093b10df08af554f82d7707d0a82bcf67706"),
    ("codetables_D5_n17_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=17&k=0", 3003, "c9075d44ad3b096f670d4f475bf202b78d761a1416873fbaea81e7b9808bdd5f"),
    ("codetables_D5_n18_k0", "https://www.codetables.de/QECC/QECC.php?q=25&n=18&k=0", 3135, "fd1b1d64b8cac8369f6ccea6048a5037115481469a2530a0f7ff62dec22cb823"),
    ("codetables_D7_n14_k0", "https://www.codetables.de/QECC/QECC.php?q=49&n=14&k=0", 2574, "2e4bccc419b34e86a942aeca26ae59800bf770b470c9718ba636b76ef1573675"),
    ("codetables_D7_n15_k0", "https://www.codetables.de/QECC/QECC.php?q=49&n=15&k=0", 2707, "c4511cff304494b4ce074bc38f403676802c1a4d0a9d77880447c43fd4ac54d4"),
    ("codetables_D7_n17_k0", "https://www.codetables.de/QECC/QECC.php?q=49&n=17&k=0", 3042, "aaac3ff9201aca63667534f977c389b5fcc6c340f1bbe3906468c95ce2521146"),
    ("codetables_D7_n18_k0", "https://www.codetables.de/QECC/QECC.php?q=49&n=18&k=0", 3132, "3aca9d9904fb296ed29478e8fe9c020711791fcc486bb8c54cd577e6ed3c218f"),
    ("formal_conjectures_oqp_35_lean", "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/OpenQuantumProblems/35.lean", 40112, "aee9d33c3ec607271a61a7d11752490e486f2689b2b42b58bb34f81b9e19e69e"),
]

IMMUTABLE_FETCH_URLS = {
    "formal_conjectures_oqp_35_lean": (
        "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/"
        "d9f6ffa8dd7fc2b8b597dd1f7a824d27b12b88af/FormalConjectures/OpenQuantumProblems/35.lean"
    ),
}

# Canonical SHA-256 fingerprints extracted directly from the pinned raw HTML sources
# (table.html sha256 e71dda90... and the codetables.de QECC.php pages above).
PINNED_TABLE_485_CANON_SHA256 = "e7f746afee0bfa4063da5f7863bc2b8a4cd22182d2067a8acf2625e421175a98"
PINNED_CODETABLES_MATRIX_SHA256 = {
    "D4_n11_k0": "ab4d3dd6f1bddb16e8f811a3bfe066bb872f3fb24f11812dc029a1db9fd13ad3",
    "D5_n9_k0": "20b1f9fccf368bbc186adf31bfc5777401a498439dd72576b442a1bba423e3c8",
    "D5_n11_k0": "f7335633958d6a79d79f0ac5e40b6a94f39d9fd7185d7824757b878f9a3e265c",
    "D5_n13_k0": "f81941b0e8a342a18b023f63a03d5ce8f23223898d3c5a7abf76a4e51951dc1d",
    "D5_n14_k0": "ce90d43c710d5dfc4aff0b1a43a6eeae6a46a98326d75013f745f10be8d20802",
    "D5_n15_k0": "48d45eb3fbe50595fa61dc9f14972072a8b53a11569273201f4b443d3362ab5a",
    "D7_n15_k0_2026_10_21_cyclic": "b2b5ba101c9dbcda6b3dacd68ecac937430bf06a1feb74afbfbb6505044070c3",
    "D7_n15_k0_2026_10_20_direct_sum": "2d3ec821548bea97c88ee6bb210f77d54f1732478c024f7beb10959ed68df874",
}

CODETABLES_SRC_TO_OBJ_KEY = [
    ("codetables_D4_n11_k0", "D4_n11_k0", 6, 6, "2024-05-12"),
    ("codetables_D5_n9_k0", "D5_n9_k0", 5, 5, "2014-10-16"),
    ("codetables_D5_n11_k0", "D5_n11_k0", 6, 6, "2024-06-15"),
    ("codetables_D5_n13_k0", "D5_n13_k0", 7, 7, "2024-05-23"),
    ("codetables_D5_n14_k0", "D5_n14_k0", 8, 8, "2024-05-23"),
    ("codetables_D5_n15_k0", "D5_n15_k0", 7, 8, "2026-10-21"),
    ("codetables_D7_n15_k0", "D7_n15_k0_2026_10_21_cyclic", 8, 8, "2026-10-21"),
]

# GF(4) multiplication & trace tables (0=0, 1=1, 2=a, 3=a^2; a^2 + a + 1 = 0).
GF4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
GF4_TR = (0, 0, 1, 1)


def canon_sha256(obj) -> str:
    return hashlib.sha256(json.dumps(obj, separators=(",", ":")).encode("utf-8")).hexdigest()


def parse_huber_wyderka_html(raw_bytes: bytes) -> dict:
    html = raw_bytes.decode("utf-8", errors="strict")
    m = re.search(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        raise ValueError("Could not locate Bokeh application/json payload in table.html")
    doc = json.loads(m.group(1))
    root_obj = next(iter(doc.values()))
    cds_data = None
    for ref in root_obj.get("roots", {}).get("references", []):
        if ref.get("type") == "ColumnDataSource":
            data = ref.get("attributes", {}).get("data", {})
            if {"n", "D", "exists"}.issubset(data.keys()):
                cds_data = data
                break
    if cds_data is None:
        raise ValueError("Could not locate ColumnDataSource(n, D, exists) in table.html")
    by_status = {}
    for n_v, d_v, status in zip(cds_data["n"], cds_data["D"], cds_data["exists"]):
        by_status.setdefault(str(status), []).append([int(n_v), int(d_v)])
    for st in by_status:
        by_status[st].sort()
    return by_status


def parse_codetables_qecc_html(raw_bytes: bytes) -> dict:
    txt = raw_bytes.decode("utf-8", errors="replace")
    lb_m = re.search(r"lower bound:</TD><TD>(\d+)</TD>", txt)
    ub_m = re.search(r"upper bound:</TD><TD>(\d+)</TD>", txt)
    lm_m = re.search(r"last modified:\s*([0-9-]+)", txt)
    tok_map = {"0": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "a": 2, "a^2": 3}
    matrix = []
    for line in txt.splitlines():
        mm = re.match(r"^\s*\[([^\]|]+)\|([^\]]+)\]\s*$", line)
        if mm:
            left = [tok_map[t] for t in mm.group(1).split()]
            right = [tok_map[t] for t in mm.group(2).split()]
            matrix.append(left + right)
    return {
        "lower_bound": int(lb_m.group(1)) if lb_m else None,
        "upper_bound": int(ub_m.group(1)) if ub_m else None,
        "last_modified": lm_m.group(1) if lm_m else None,
        "matrix": matrix,
    }


def load_pinned_sources(sources_dir=None, fetch_live=False, save_dir=None) -> dict:
    raw_by_id = {}
    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
    for src_id, url, exp_size, exp_sha in PINNED_SOURCES:
        if sources_dir is not None:
            candidates = [
                os.path.join(sources_dir, src_id + ".raw"),
                os.path.join(sources_dir, src_id + ".html"),
                os.path.join(sources_dir, src_id + ".lean"),
                os.path.join(sources_dir, src_id),
            ]
            fp = next((c for c in candidates if os.path.isfile(c)), None)
            if fp is None:
                raise ValueError(f"Missing pinned source file for {src_id} in {sources_dir}")
            data = open(fp, "rb").read()
        elif fetch_live:
            fetch_url = IMMUTABLE_FETCH_URLS.get(src_id, url)
            req = urllib.request.Request(fetch_url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=25) as resp:
                if resp.status != 200:
                    raise ValueError(f"HTTP {resp.status} fetching {fetch_url}")
                data = resp.read()
            if save_dir:
                with open(os.path.join(save_dir, src_id + ".raw"), "wb") as fout:
                    fout.write(data)
        else:
            raise ValueError("Internal error: load_pinned_sources called without sources_dir or fetch_live")

        got_sha = hashlib.sha256(data).hexdigest()
        if len(data) != exp_size or got_sha != exp_sha:
            raise ValueError(
                f"Pinned source mismatch for {src_id}: got ({len(data)} B, {got_sha}), "
                f"expected ({exp_size} B, {exp_sha})"
            )
        raw_by_id[src_id] = data

    # Parse all pinned sources independently from raw bytes.
    table_by_status = parse_huber_wyderka_html(raw_by_id["huber_wyderka_live_ame_table"])
    ct_parsed = {}
    for src_id, _, _, _ in PINNED_SOURCES:
        if src_id.startswith("codetables_D"):
            ct_parsed[src_id] = parse_codetables_qecc_html(raw_by_id[src_id])

    # Reconstruct pre-2026-10-21 direct-sum [[15,0,8]]_7 = [[14,0,8]]_7 (+) 1-qudit X_14
    m14 = ct_parsed["codetables_D7_n14_k0"]["matrix"]
    if len(m14) != 14:
        raise ValueError(f"Expected 14 rows in codetables_D7_n14_k0, got {len(m14)}")
    direct_sum_15_7 = [r[:14] + [0] + r[14:] + [0] for r in m14] + [[0] * 14 + [1] + [0] * 15]

    matrices = {}
    for src_id, obj_key, exp_lb, exp_ub, exp_lm in CODETABLES_SRC_TO_OBJ_KEY:
        info = ct_parsed[src_id]
        if info["lower_bound"] != exp_lb or info["upper_bound"] != exp_ub or info["last_modified"] != exp_lm:
            raise ValueError(
                f"Pinned codetables metadata mismatch on {src_id}: {info['lower_bound']}..{info['upper_bound']} "
                f"({info['last_modified']}) != {exp_lb}..{exp_ub} ({exp_lm})"
            )
        matrices[obj_key] = info["matrix"]
    matrices["D7_n15_k0_2026_10_20_direct_sum"] = direct_sum_15_7

    # Check upper-bound exclusion pages and Ball (2020) pages directly from raw HTML
    if ct_parsed["codetables_D3_n11_k0"]["upper_bound"] != 5:
        raise ValueError("codetables_D3_n11_k0 upper bound != 5")
    if ct_parsed["codetables_D4_n8_k0"]["upper_bound"] != 4:
        raise ValueError("codetables_D4_n8_k0 upper bound != 4")
    for src_id, exp_d in [
        ("codetables_D5_n17_k0", 9),
        ("codetables_D5_n18_k0", 10),
        ("codetables_D7_n17_k0", 9),
        ("codetables_D7_n18_k0", 10),
    ]:
        if ct_parsed[src_id]["lower_bound"] != exp_d or ct_parsed[src_id]["upper_bound"] != exp_d:
            raise ValueError(f"{src_id} bounds mismatch (expected {exp_d}..{exp_d})")

    lean_txt = raw_by_id["formal_conjectures_oqp_35_lean"].decode("utf-8", errors="strict")
    if "niketp03/atlas-fc-verified" not in lean_txt or "KitaKen1/ame-11-10-lean" not in lean_txt:
        raise ValueError("Pinned 35.lean missing prior September 2026 Lean 4 citations")

    return {
        "table_by_status": table_by_status,
        "matrices": matrices,
        "codetables_parsed": ct_parsed,
    }


def gf2_bit_rank(rows_bits) -> int:
    pivots = {}
    for v in rows_bits:
        x = v
        while x:
            b = x.bit_length() - 1
            if b in pivots:
                x ^= pivots[b]
            else:
                pivots[b] = x
                break
    return len(pivots)


def fp_rank(rows, ncols: int, p: int) -> int:
    pivots = {}
    for row in rows:
        cur = [x % p for x in row]
        for c in range(ncols):
            val = cur[c]
            if val:
                if c in pivots:
                    prow = pivots[c]
                    for j in range(c, ncols):
                        cur[j] = (cur[j] - val * prow[j]) % p
                else:
                    inv = pow(val, -1, p)
                    for j in range(c, ncols):
                        cur[j] = (cur[j] * inv) % p
                    pivots[c] = cur
                    break
    return len(pivots)


def fp_det(mat, p: int) -> int:
    n = len(mat)
    a = [[x % p for x in row] for row in mat]
    det = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if a[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            det = (-det) % p
        det = (det * a[i][i]) % p
        inv = pow(a[i][i], -1, p)
        for r in range(i + 1, n):
            if a[r][i] != 0:
                fac = (a[r][i] * inv) % p
                for c in range(i, n):
                    a[r][c] = (a[r][c] - fac * a[i][c]) % p
    return det


def symp_inner_fp(u, v, n: int, p: int) -> int:
    return sum(u[j] * v[n + j] - u[n + j] * v[j] for j in range(n)) % p


def symp_weight(row, n: int) -> int:
    return sum(1 for j in range(n) if row[j] != 0 or row[n + j] != 0)


def symp_support(row, n: int) -> list:
    return [j for j in range(n) if row[j] != 0 or row[n + j] != 0]


def verify_gf4_stabilizer(rows, n: int):
    if len(rows) != 2 * n:
        raise ValueError(f"GF(4) stabilizer expected {2 * n} F_2-generators, got {len(rows)}")
    for r in rows:
        if len(r) != 2 * n or any(x not in (0, 1, 2, 3) for x in r):
            raise ValueError("Invalid GF(4) generator row")
    full_bits = []
    for r in rows:
        v = 0
        for c in range(n):
            v = (v << 4) | (r[c] << 2) | r[n + c]
        full_bits.append(v)
    if gf2_bit_rank(full_bits) != 2 * n:
        raise ValueError("GF(4) stabilizer generators are not linearly independent over F_2")
    non_comm = 0
    for i in range(2 * n):
        for j in range(i + 1, 2 * n):
            acc = 0
            for c in range(n):
                t1 = GF4_TR[GF4_MUL[rows[i][c]][rows[j][n + c]]]
                t2 = GF4_TR[GF4_MUL[rows[j][c]][rows[i][n + c]]]
                acc ^= (t1 ^ t2)
            if acc != 0:
                non_comm += 1
    if non_comm != 0:
        raise ValueError(f"GF(4) stabilizer has {non_comm} non-commuting generator pairs")

    k = n // 2
    bad_cuts = 0
    total_cuts = 0
    for s_cut in combinations(range(n), k):
        total_cuts += 1
        s_set = set(s_cut)
        sc = [c for c in range(n) if c not in s_set]
        bits = []
        for r in rows:
            v = 0
            for c in sc:
                v = (v << 4) | (r[c] << 2) | r[n + c]
            bits.append(v)
        if gf2_bit_rank(bits) < 2 * n:
            bad_cuts += 1
    min_gen_wt = min(symp_weight(r, n) for r in rows)
    return non_comm, total_cuts, bad_cuts, min_gen_wt


def verify_fp_stabilizer(rows, n: int, p: int):
    if len(rows) != n:
        raise ValueError(f"F_{p} stabilizer expected {n} rows, got {len(rows)}")
    for r in rows:
        if len(r) != 2 * n or any((not isinstance(x, int) or x < 0 or x >= p) for x in r):
            raise ValueError(f"Invalid F_{p} generator row")
    if fp_rank(rows, 2 * n, p) != n:
        raise ValueError(f"F_{p} stabilizer rows are not linearly independent")
    non_comm = 0
    for i in range(n):
        for j in range(i + 1, n):
            if symp_inner_fp(rows[i], rows[j], n, p) != 0:
                non_comm += 1
    if non_comm != 0:
        raise ValueError(f"F_{p} stabilizer has {non_comm} non-commuting pairs")

    k = n // 2
    ncols = 2 * (n - k)
    bad_cuts = 0
    total_cuts = 0
    rank_hist = {}
    for s_cut in combinations(range(n), k):
        total_cuts += 1
        s_set = set(s_cut)
        sc = [c for c in range(n) if c not in s_set]
        sub = [[r[c] for c in sc] + [r[n + c] for c in sc] for r in rows]
        rk = fp_rank(sub, ncols, p)
        rank_hist[str(rk)] = rank_hist.get(str(rk), 0) + 1
        if rk < n:
            bad_cuts += 1
    min_gen_wt = min(symp_weight(r, n) for r in rows)
    return non_comm, total_cuts, bad_cuts, rank_hist, min_gen_wt


def verify_f25_hermitian_mds(a5):
    if len(a5) != 6 or any(len(r) != 6 for r in a5):
        raise ValueError("A5 must be 6x6 over F_25")
    for r in a5:
        if any((not isinstance(x, int) or x < 0 or x >= 25) for x in r):
            raise ValueError("A5 entry out of range 0..24")

    # F_25 = F_5[alpha]/(alpha^2 + alpha + 2), element u = a + 5*b
    def add25(u, v):
        return ((u % 5 + v % 5) % 5) + 5 * ((u // 5 + v // 5) % 5)

    def sub25(u, v):
        return ((u % 5 - v % 5) % 5) + 5 * ((u // 5 - v // 5) % 5)

    def mul25(u, v):
        a, b = u % 5, u // 5
        c, d = v % 5, v // 5
        return ((a * c + 3 * b * d) % 5) + 5 * ((a * d + b * c + 4 * b * d) % 5)

    def conj25(u):
        a, b = u % 5, u // 5
        return ((a + 4 * b) % 5) + 5 * ((4 * b) % 5)

    inv25 = [0] * 25
    for x in range(1, 25):
        for y in range(1, 25):
            if mul25(x, y) == 1:
                inv25[x] = y
                break

    for i in range(6):
        for j in range(6):
            s = 0
            for t in range(6):
                s = add25(s, mul25(a5[i][t], conj25(a5[j][t])))
            if s != (4 if i == j else 0):
                raise ValueError(f"A5 Hermitian self-duality failed at ({i},{j}): got {s}")

    def det25(mat):
        m = len(mat)
        b = [row[:] for row in mat]
        det = 1
        for i in range(m):
            piv = next((r for r in range(i, m) if b[r][i] != 0), None)
            if piv is None:
                return 0
            if piv != i:
                b[i], b[piv] = b[piv], b[i]
                det = sub25(0, det)
            det = mul25(det, b[i][i])
            inv = inv25[b[i][i]]
            for r in range(i + 1, m):
                if b[r][i] != 0:
                    fac = mul25(b[r][i], inv)
                    for c in range(i, m):
                        b[r][c] = sub25(b[r][c], mul25(fac, b[i][c]))
        return det

    minors = 0
    for sz in range(1, 7):
        for r_idx in combinations(range(6), sz):
            for c_idx in combinations(range(6), sz):
                sub = [[a5[r][c] for c in c_idx] for r in r_idx]
                if det25(sub) == 0:
                    raise ValueError(f"Singular {sz}x{sz} minor of A5 at rows={r_idx}, cols={c_idx}")
                minors += 1
    if minors != 923:
        raise ValueError(f"Expected 923 non-zero F_25 square minors, got {minors}")
    return minors


def verify_audit_object(loaded: dict, parsed_sources=None) -> None:
    # 1. Scope & domain metadata
    if loaded.get("target_id") != "ame-states-open-cells-huber-table":
        raise ValueError("target_id mismatch")
    if loaded.get("claim_scope") != "p2_only_table_maintenance_cell_audit_and_15_0_8_purity_erratum":
        raise ValueError("claim_scope mismatch")
    dom = loaded.get("domain", {})
    if dom != {"n_min": 2, "n_max": 113, "D_min": 2, "D_max": 10, "total_cells": 1008}:
        raise ValueError(f"Unexpected domain: {dom}")

    # 2. All 17 pinned external source records
    refs = loaded.get("referenced_source_pages_urls_and_sha256", [])
    if len(refs) != len(PINNED_SOURCES):
        raise ValueError(f"Expected {len(PINNED_SOURCES)} pinned source records, got {len(refs)}")
    ref_by_id = {r["id"]: r for r in refs}
    for src_id, exp_url, exp_size, exp_sha in PINNED_SOURCES:
        if src_id not in ref_by_id:
            raise ValueError(f"Missing pinned source record: {src_id}")
        rec = ref_by_id[src_id]
        if rec.get("url") != exp_url or rec.get("size_bytes") != exp_size or rec.get("sha256") != exp_sha:
            raise ValueError(f"Pinned source metadata mismatch for {src_id}")
        if rec.get("http_status") != 200 or not re.fullmatch(r"[0-9a-f]{64}", rec["sha256"]):
            raise ValueError(f"Invalid HTTP status or SHA-256 format for {src_id}")

    # 3. 1,008-cell Huber-Wyderka table verification + Scott bound sweep
    lts = loaded["live_table_summary"]
    if (
        lts.get("url") != "https://tp.nt.uni-siegen.de/ame/table.html"
        or lts.get("sha256") != "e71dda90edc6f6664bc512aaa039beea2b986c5998ca16674a8aa7c896c77082"
        or lts.get("size_bytes") != 230252
    ):
        raise ValueError("live_table_summary header mismatch")

    pop_by_st = lts["populated_cells_by_status"]
    live_map = {}
    for st, coords in pop_by_st.items():
        for pair in coords:
            if not (isinstance(pair, list) and len(pair) == 2):
                raise ValueError(f"Malformed coordinate in {st}: {pair}")
            n_val, d_val = int(pair[0]), int(pair[1])
            if not (2 <= n_val <= 113 and 2 <= d_val <= 10):
                raise ValueError(f"Out-of-domain coordinate ({n_val}, {d_val})")
            if (n_val, d_val) in live_map:
                raise ValueError(f"Duplicate coordinate ({n_val}, {d_val}) in populated_cells_by_status")
            live_map[(n_val, d_val)] = st

    if parsed_sources is not None:
        src_by_st = parsed_sources["table_by_status"]
        obj_norm = {k: sorted(v) for k, v in pop_by_st.items()}
        if obj_norm != src_by_st:
            raise ValueError("populated_cells_by_status disagrees with raw Bokeh table parsed from pinned table.html")

    # Explicit structural check on the two Unknown cells (8, 6) and (11, 3) before hash check
    if live_map.get((8, 6)) != "Unknown" or live_map.get((11, 3)) != "Unknown":
        raise ValueError(f"Pinned table cells (8,6) and (11,3) must be Unknown; got {(live_map.get((8, 6)), live_map.get((11, 3)))}")
    if sorted(lts.get("unknown_cells", [])) != [[8, 6], [11, 3]]:
        raise ValueError(f"unknown_cells mismatch: {lts.get('unknown_cells')}")

    # Canonical 485-cell fingerprint independent of builder code (rejects any single-cell flip
    # across all 1,008 cells even in offline mode).
    canon_cells = sorted((n_v, d_v, st) for (n_v, d_v), st in live_map.items())
    if canon_sha256(canon_cells) != PINNED_TABLE_485_CANON_SHA256:
        raise ValueError("485-cell Huber-Wyderka table does not match pinned table.html canonical digest")
    if lts.get("populated_cells") != len(live_map) or len(live_map) != 485:
        raise ValueError(f"Expected 485 populated cells, got {len(live_map)}")
    if lts.get("blank_cells") != 1008 - len(live_map) or lts.get("blank_cells") != 523:
        raise ValueError(f"Expected 523 blank cells, got {lts.get('blank_cells')}")
    if lts.get("blank_or_unknown_cells") != 525:
        raise ValueError("blank_or_unknown_cells mismatch")
    exp_counts = {"Yes": 73, "No (Scott)": 379, "No (Shadow)": 30, "No": 1, "Unknown": 2}
    if lts.get("status_counts") != exp_counts:
        raise ValueError(f"status_counts mismatch: {lts.get('status_counts')} != {exp_counts}")
    for st, cnt in exp_counts.items():
        if len(pop_by_st.get(st, [])) != cnt:
            raise ValueError(f"Count mismatch for status {st}")

    # Exact integer Scott bound A_{floor(n/2)+2} across all 1,008 cells
    unrec_scott = 0
    for n_val in range(2, 114):
        k_val = n_val // 2
        if k_val + 2 <= n_val:
            j = k_val + 2
            for d_val in range(2, 11):
                st = live_map.get((n_val, d_val), "Blank")
                a_j = sum(((-1) ** (j - i)) * comb(j, i) * (d_val ** min(i, n_val - i)) for i in range(j + 1))
                if st in ("Blank", "Unknown") and a_j < 0:
                    unrec_scott += 1
    if unrec_scott != 0 or lts.get("unrecorded_shadow_or_scott_violations_among_blanks") != 0:
        raise ValueError(f"Scott bound violation mismatch: recomputed={unrec_scott}")

    # 4. Exhaustive symplectic cut-rank verification for all 8 codetables.de stabilizer matrices
    ct_ver = loaded["codetables_stabilizer_purity_verifications"]
    if set(ct_ver.keys()) != set(PINNED_CODETABLES_MATRIX_SHA256.keys()):
        raise ValueError(f"Unexpected stabilizer verification keys: {sorted(ct_ver.keys())}")

    recomputed_ct = {}
    for key, entry in ct_ver.items():
        n_val = entry["n"]
        d_val = entry["D"]
        k_val = entry["k"]
        rows = entry["generators_x_z"]
        if k_val != n_val // 2:
            raise ValueError(f"{key}: k={k_val} != floor({n_val}/2)")

        if d_val == 4:
            non_comm, tot_cuts, bad_cuts, min_gen_wt = verify_gf4_stabilizer(rows, n_val)
            rank_hist = None
        elif d_val in (5, 7):
            non_comm, tot_cuts, bad_cuts, rank_hist, min_gen_wt = verify_fp_stabilizer(rows, n_val, d_val)
        else:
            raise ValueError(f"{key}: unsupported stabilizer dimension D={d_val}")

        if entry.get("non_commuting_pairs") != non_comm or non_comm != 0:
            raise ValueError(f"{key}: non_commuting_pairs mismatch")
        if entry.get("total_cuts") != tot_cuts or tot_cuts != comb(n_val, k_val):
            raise ValueError(f"{key}: total_cuts mismatch ({tot_cuts} != {comb(n_val, k_val)})")
        if entry.get("bad_cuts") != bad_cuts:
            raise ValueError(f"{key}: claimed bad_cuts={entry.get('bad_cuts')} != recomputed {bad_cuts}")

        target_d = k_val + 1
        if bad_cuts == 0:
            if min_gen_wt < target_d or entry.get("verified_pure_distance") != target_d:
                raise ValueError(f"{key}: pure distance inconsistent with 0 bad cuts")
        else:
            if min_gen_wt >= target_d or entry.get("verified_pure_distance") != min_gen_wt:
                raise ValueError(f"{key}: impure code pure distance mismatch (min_gen_wt={min_gen_wt})")

        if parsed_sources is not None:
            if rows != parsed_sources["matrices"][key]:
                raise ValueError(f"{key}: generators_x_z disagrees with matrix parsed directly from pinned codetables.de HTML")
        if canon_sha256(rows) != PINNED_CODETABLES_MATRIX_SHA256[key]:
            raise ValueError(f"{key}: generators_x_z does not match pinned codetables.de matrix digest")

        recomputed_ct[key] = {
            "n": n_val,
            "D": d_val,
            "bad_cuts": bad_cuts,
            "total_cuts": tot_cuts,
            "rank_hist": rank_hist,
            "min_gen_wt": min_gen_wt,
            "source_sha256": entry["source_sha256"],
        }

    # Explicit mathematical confirmation of the two impure examples vs. the pure 2026-10-21 replacement
    if recomputed_ct["D5_n15_k0"]["bad_cuts"] != 190 or recomputed_ct["D5_n15_k0"]["rank_hist"] != {"14": 190, "15": 6245}:
        raise ValueError("D5_n15_k0 impurity verification failed")
    if recomputed_ct["D7_n15_k0_2026_10_20_direct_sum"]["bad_cuts"] != 3003 or recomputed_ct["D7_n15_k0_2026_10_20_direct_sum"]["min_gen_wt"] != 1:
        raise ValueError("Pre-2026-10-21 D7_n15_k0 direct-sum impurity verification failed")
    if recomputed_ct["D7_n15_k0_2026_10_21_cyclic"]["bad_cuts"] != 0 or recomputed_ct["D7_n15_k0_2026_10_21_cyclic"]["min_gen_wt"] < 8:
        raise ValueError("Post-2026-10-21 D7_n15_k0 cyclic purity verification failed")

    # 5. Impure false-positives section (must preserve both impure examples and never promote either)
    imp = loaded.get("impure_codetables_false_positives", [])
    if loaded.get("impure_codetables_false_positives_count") != 2 or len(imp) != 2:
        raise ValueError(f"Expected 2 impure false positives, got {len(imp)}")

    imp_by_nd = {(x["n"], x["D"]): x for x in imp}
    if (15, 5) not in imp_by_nd or (15, 7) not in imp_by_nd:
        raise ValueError("impure_codetables_false_positives must contain both (15,5) and pre-2026-10-21 (15,7)")

    imp15_5 = imp_by_nd[(15, 5)]
    row9 = ct_ver["D5_n15_k0"]["generators_x_z"][9]
    if (
        imp15_5.get("explicit_low_weight_generator_row_0indexed") != 9
        or imp15_5.get("explicit_low_weight_generator_x_z") != row9
        or imp15_5.get("nonzero_support_0indexed") != symp_support(row9, 15)
        or imp15_5.get("symplectic_weight") != symp_weight(row9, 15)
        or symp_weight(row9, 15) != 7
        or imp15_5.get("rank_deficient_7party_cuts") != 190
        or imp15_5.get("cut_rank_histogram") != {"14": 190, "15": 6245}
    ):
        raise ValueError("Impure (15,5) erratum record disagrees with recomputation")

    imp15_7 = imp_by_nd[(15, 7)]
    row14 = ct_ver["D7_n15_k0_2026_10_20_direct_sum"]["generators_x_z"][14]
    if (
        imp15_7.get("explicit_low_weight_generator_row_0indexed") != 14
        or imp15_7.get("explicit_low_weight_generator_x_z") != row14
        or imp15_7.get("nonzero_support_0indexed") != symp_support(row14, 15)
        or imp15_7.get("symplectic_weight") != symp_weight(row14, 15)
        or symp_weight(row14, 15) != 1
        or imp15_7.get("rank_deficient_7party_cuts") != 3003
        or imp15_7.get("post_2026_10_21_replacement_bad_cuts") != 0
        or imp15_7.get("post_2026_10_21_replacement_pure_distance") != 8
    ):
        raise ValueError("Impure pre-2026-10-21 (15,7) erratum record disagrees with recomputation")

    # 6. Settled positive blank cells (must all be Blank, pure, unique, and never promote impure examples)
    settled = loaded.get("settled_positive_blank_cells", [])
    if loaded.get("settled_positive_blank_cells_pre_2026_10_21_count") != 22:
        raise ValueError("settled_positive_blank_cells_pre_2026_10_21_count != 22")
    if loaded.get("settled_positive_blank_cells_count") != len(settled) or len(settled) != 23:
        raise ValueError(f"Expected 23 settled_positive_blank_cells, got {len(settled)}")

    seen_settled = set()
    post_erratum_count = 0
    for row in settled:
        nd = (row["n"], row["D"])
        if nd in seen_settled:
            raise ValueError(f"Duplicate settled cell {nd}")
        seen_settled.add(nd)
        if live_map.get(nd, "Blank") != "Blank" or row.get("live_table_status") != "Blank":
            raise ValueError(f"Settled cell {nd} is not Blank in the live Huber-Wyderka table (status={live_map.get(nd)})")
        k_val = row["n"] // 2
        if (
            row.get("k") != k_val
            or row.get("target_d") != k_val + 1
            or row.get("total_cuts") != comb(row["n"], k_val)
            or row.get("bad_cuts") != 0
            or row.get("pure_distance", 0) < k_val + 1
        ):
            raise ValueError(f"Invalid cut/distance parameters on settled cell {nd}")

        # Reject promoting impure [[15,0,8]]_5 under any guise
        if nd == (15, 5):
            raise ValueError("Impure false positive (15,5) must never be promoted into settled_positive_blank_cells")

        # For any settled cell backed by a verified codetables.de stabilizer matrix, enforce 0 recomputed bad cuts
        if nd == (15, 7):
            post_erratum_count += 1
            if (
                row.get("category") != "codetables_pure_k0_restored_2026_10_21"
                or row.get("source_sha256") != ct_ver["D7_n15_k0_2026_10_21_cyclic"]["source_sha256"]
                or recomputed_ct["D7_n15_k0_2026_10_21_cyclic"]["bad_cuts"] != 0
            ):
                raise ValueError("Settled (15,7) must point strictly to the pure 2026-10-21 cyclic replacement")
        elif row.get("category") == "codetables_pure_k0":
            matching = [
                rec for rec in recomputed_ct.values()
                if rec["n"] == row["n"] and rec["D"] == row["D"] and rec["source_sha256"] == row.get("source_sha256")
            ]
            if len(matching) != 1 or matching[0]["bad_cuts"] != 0 or matching[0]["min_gen_wt"] < k_val + 1:
                raise ValueError(f"Settled codetables_pure_k0 cell {nd} lacks a pure 0-bad-cut stabilizer verification")

    if len(settled) - post_erratum_count != 22:
        raise ValueError("Pre-2026-10-21 settled count mismatch")

    # 7. Stabilizer upper-bound exclusions, cross-reference source digests & prior Lean 4 citations
    ref_by_url = {r["url"]: r for r in refs}
    for row in settled:
        u = row.get("source_url")
        if u in ref_by_url and row.get("source_sha256") != ref_by_url[u]["sha256"]:
            raise ValueError(f"Settled cell {(row['n'], row['D'])} source_sha256 disagrees with pinned source {u}")
    for x in imp:
        u = x.get("source_url")
        if u not in ref_by_url or x.get("source_sha256") != ref_by_url[u]["sha256"] or x.get("source_last_modified") != ref_by_url[u]["last_modified"]:
            raise ValueError(f"Impure erratum {(x['n'], x['D'])} source metadata disagrees with pinned source")
    for key, entry in ct_ver.items():
        if key != "D7_n15_k0_2026_10_20_direct_sum":
            u = entry.get("source_url")
            if u not in ref_by_url or entry.get("source_sha256") != ref_by_url[u]["sha256"] or entry.get("source_last_modified") != ref_by_url[u]["last_modified"]:
                raise ValueError(f"Stabilizer {key} source metadata disagrees with pinned source")

    excls = loaded.get("stabilizer_upper_bound_exclusions", [])
    if len(excls) != 2:
        raise ValueError(f"Expected 2 stabilizer_upper_bound_exclusions, got {len(excls)}")
    for ex in excls:
        nd = (ex["n"], ex["D"])
        if live_map.get(nd, "Blank") != ex.get("live_table_status"):
            raise ValueError(f"Exclusion {nd} live_table_status mismatch")
        u = ex.get("source_url")
        if u not in ref_by_url or ex.get("source_sha256") != ref_by_url[u]["sha256"] or ex.get("source_last_modified") != ref_by_url[u]["last_modified"]:
            raise ValueError(f"Exclusion {nd} source_url/sha256/last_modified disagrees with pinned source")

    prior = loaded["prior_public_lean4_and_literature_resolutions"]
    if prior["AME_9_10"]["prior_lean4_repo"] != "https://github.com/niketp03/atlas-fc-verified":
        raise ValueError("Missing AME(9,10) prior Lean 4 attribution")
    if prior["AME_11_10"]["prior_lean4_repo"] != "https://github.com/KitaKen1/ame-11-10-lean":
        raise ValueError("Missing AME(11,10) prior Lean 4 attribution")
    if (
        prior["AME_9_10"].get("formal_conjectures_sha256") != ref_by_id["formal_conjectures_oqp_35_lean"]["sha256"]
        or prior["AME_11_10"].get("formal_conjectures_sha256") != ref_by_id["formal_conjectures_oqp_35_lean"]["sha256"]
    ):
        raise ValueError("Prior Lean 4 formal_conjectures_sha256 disagrees with pinned 35.lean digest")

    # 8. Literature certificates (independent first-principles finite-field verification)
    lit = loaded["literature_certificates"]

    # 8a. AME(7,6) & AME(7,10) from arXiv:2608.01011
    c7_obj = lit["AME_7_6_and_7_10_arXiv_2608_01011"]
    gamma7 = c7_obj["Gamma_7"]
    c7 = c7_obj["c_7"]
    fano_set = {tuple(x) for x in c7_obj["fano_lines_0indexed"]}
    if len(gamma7) != 7 or len(c7) != 7 or len(fano_set) != 7:
        raise ValueError("Invalid AME(7,6)/AME(7,10) certificate dimensions")
    for p in (3, 5):
        for s_cut in combinations(range(7), 3):
            sc = [i for i in range(7) if i not in s_cut]
            sub_g = [[gamma7[r][col] % p for col in s_cut] for r in sc]
            if fp_rank(sub_g, 3, p) != 3:
                raise ValueError(f"AME(7,{2 * p}) rank failure on cut {s_cut}")
            if s_cut in fano_set:
                aug4 = [[gamma7[r][col] % p for col in s_cut] + [c7[r] % p] for r in sc]
                if fp_det(aug4, p) == 0:
                    raise ValueError(f"AME(7,{2 * p}) singular Fano augmented determinant on {s_cut}")

    # 8b. AME(12,5), [[11,1,6]]_5 (arXiv:2608.05781) & AME(11,10) (KitaKen1/ame-11-10-lean)
    c11_obj = lit["AME_12_5_and_11_1_6_5_arXiv_2608_05781_and_AME_11_10_KitaKen1"]
    minors = verify_f25_hermitian_mds(c11_obj["parent_hermitian_mds_A5_over_F25"])
    if c11_obj.get("verified_non_zero_f25_square_minors") != minors:
        raise ValueError("F_25 minors count mismatch")

    parent12 = c11_obj["parent_12_generators_x_z_over_F5"]
    if len(parent12) != 12 or fp_rank(parent12, 24, 5) != 12:
        raise ValueError("Invalid parent [[12,0,7]]_5 stabilizer basis")
    for g1 in parent12:
        for g2 in parent12:
            if symp_inner_fp(g1, g2, 12, 5) != 0:
                raise ValueError("Non-commuting parent [[12,0,7]]_5 generators")
    gamma12 = c11_obj["parent_adjacency_matrix_Gamma_12"]
    if len(gamma12) != 12 or any(len(r) != 12 for r in gamma12):
        raise ValueError("Invalid parent_adjacency_matrix_Gamma_12 shape")
    if any(gamma12[i][j] != gamma12[j][i] for i in range(12) for j in range(12)):
        raise ValueError("parent_adjacency_matrix_Gamma_12 is not symmetric")
    if [r[:11] for r in gamma12[:11]] != c11_obj["adjacency_matrix_Gamma_11"]:
        raise ValueError("adjacency_matrix_Gamma_11 is not the leading 11x11 submatrix of Gamma_12")

    basis11 = c11_obj["binary_11_1_5_2_generators_x_z"]
    zbar11 = c11_obj["binary_11_1_5_2_logical_Z"]
    if len(basis11) != 10 or fp_rank(basis11, 22, 2) != 10:
        raise ValueError("Invalid binary [[11,1,5]]_2 basis")
    for g1 in basis11:
        for g2 in basis11:
            if symp_inner_fp(g1, g2, 11, 2) != 0:
                raise ValueError("Non-commuting binary [[11,1,5]]_2 generators")
        if symp_inner_fp(g1, zbar11, 11, 2) != 0:
            raise ValueError("Logical Z_11 does not commute with stabilizer")

    wts11 = {}
    for mask in range(1 << 10):
        vec = [0] * 22
        for i in range(10):
            if (mask >> i) & 1:
                vec = [a ^ b for a, b in zip(vec, basis11[i])]
        w = symp_weight(vec, 11)
        wts11[str(w)] = wts11.get(str(w), 0) + 1
    if wts11 != c11_obj["binary_11_1_5_2_weight_distribution"] or any(int(w) < 6 for w in wts11 if int(w) > 0):
        raise ValueError("Binary [[11,1,5]]_2 weight distribution mismatch")

    stab11_5 = c11_obj["shortened_11_1_6_5_stabilizer_generators_x_z"]
    if len(stab11_5) != 10 or fp_rank(stab11_5, 22, 5) != 10:
        raise ValueError("Invalid shortened [[11,1,6]]_5 stabilizer")
    for g1 in stab11_5:
        for g2 in stab11_5:
            if symp_inner_fp(g1, g2, 11, 5) != 0:
                raise ValueError("Non-commuting [[11,1,6]]_5 generators")

    gamma11 = c11_obj["adjacency_matrix_Gamma_11"]
    c11 = c11_obj["shift_vector_c_11"]
    gens11_all = basis11 + [zbar11]
    bin_off_zero_11 = 0
    affected_129 = []
    dets_11 = []
    for s_cut in combinations(range(11), 5):
        sc = [i for i in range(11) if i not in s_cut]
        pi_s = [[r[c] for c in s_cut] + [r[11 + c] for c in s_cut] for r in basis11]
        pi_sc_all = [[r[c] for c in sc] + [r[11 + c] for c in sc] for r in gens11_all]
        if (10 - fp_rank(pi_s, 10, 2)) == (11 - fp_rank(pi_sc_all, 12, 2)):
            bin_off_zero_11 += 1
        else:
            affected_129.append((s_cut, sc))
        aug6 = [[gamma11[r][col] for col in s_cut] + [c11[r]] for r in sc]
        d6 = fp_det(aug6, 5)
        if d6 == 0:
            raise ValueError(f"AME(11,10) singular cut determinant on {s_cut}")
        dets_11.append(d6)
        proj_sc = [[r[col] for col in sc] + [r[11 + col] for col in sc] for r in stab11_5]
        if fp_rank(proj_sc, 12, 5) != 10:
            raise ValueError(f"[[11,1,6]]_5 rank failure on {s_cut}")
    if (
        bin_off_zero_11 != 333
        or len(affected_129) != 129
        or c11_obj.get("binary_offdiag_zero_cuts") != 333
        or c11_obj.get("binary_offdiag_nonzero_cuts") != 129
        or c11_obj.get("cuts_determinants_mod5") != dets_11
    ):
        raise ValueError("AME(11,10) cut determinants or off-diagonal partition mismatch")

    # 8c. AME(9,10) (niketp03/atlas-fc-verified)
    c9_obj = lit["AME_9_10_prior_lean4_niketp03_atlas_fc_verified"]
    basis9 = c9_obj["binary_9_2_3_2_generators_x_z"]
    zb1, zb2 = c9_obj["binary_9_2_3_2_logical_Z_generators"]
    if len(basis9) != 7 or fp_rank(basis9, 18, 2) != 7:
        raise ValueError("Invalid binary [[9,2,3]]_2 basis")
    for g1 in basis9:
        for g2 in basis9:
            if symp_inner_fp(g1, g2, 9, 2) != 0:
                raise ValueError("Non-commuting binary [[9,2,3]]_2 generators")
        if symp_inner_fp(g1, zb1, 9, 2) != 0 or symp_inner_fp(g1, zb2, 9, 2) != 0:
            raise ValueError("Logical Z_9 does not commute with stabilizer")
    if symp_inner_fp(zb1, zb2, 9, 2) != 0:
        raise ValueError("Logical Z generators for [[9,2,3]]_2 do not commute")

    wts9 = {}
    for mask in range(1 << 7):
        vec = [0] * 18
        for i in range(7):
            if (mask >> i) & 1:
                vec = [a ^ b for a, b in zip(vec, basis9[i])]
        w = symp_weight(vec, 9)
        wts9[str(w)] = wts9.get(str(w), 0) + 1
    if wts9 != c9_obj["binary_9_2_3_2_weight_distribution"] or any(int(w) < 5 for w in wts9 if int(w) > 0):
        raise ValueError("Binary [[9,2,3]]_2 weight distribution mismatch")

    gamma9 = c9_obj["adjacency_matrix_Gamma_9"]
    c9 = c9_obj["shift_vector_c_9"]
    rows_9_5 = c9_obj["codetables_9_0_5_5_generators_x_z"]
    if rows_9_5 != ct_ver["D5_n9_k0"]["generators_x_z"]:
        raise ValueError("AME(9,10) quinary factor disagrees with D5_n9_k0")
    mf = [r[:] for r in rows_9_5]
    for r in range(9):
        for j in c9_obj["local_fourier_subset_F"]:
            xj, zj = mf[r][j], mf[r][9 + j]
            mf[r][j] = zj
            mf[r][9 + j] = (-xj) % 5
    if fp_rank(mf, 18, 5) != 9:
        raise ValueError("Local Fourier transformed [[9,0,5]]_5 lost rank")
    for i in range(9):
        target_row = [1 if j == i else 0 for j in range(9)] + gamma9[i]
        if fp_rank(mf + [target_row], 18, 5) != 9:
            raise ValueError(f"Gamma_9 row {i} not in local-Fourier stabilizer span")

    gens9_all = basis9 + [zb1, zb2]
    bin_off_zero_9 = 0
    affected_72 = []
    dets_9 = []
    for s_cut in combinations(range(9), 4):
        sc = [i for i in range(9) if i not in s_cut]
        pi_s = [[r[c] for c in s_cut] + [r[9 + c] for c in s_cut] for r in basis9]
        pi_sc_all = [[r[c] for c in sc] + [r[9 + c] for c in sc] for r in gens9_all]
        if (8 - fp_rank(pi_s, 8, 2)) == (9 - fp_rank(pi_sc_all, 10, 2)):
            bin_off_zero_9 += 1
        else:
            affected_72.append((s_cut, sc))
        mat5 = [[gamma9[r][col] for col in s_cut] + [c9[r]] for r in sc]
        d5 = fp_det(mat5, 5)
        if d5 == 0:
            raise ValueError(f"AME(9,10) singular cut determinant on {s_cut}")
        dets_9.append(d5)
    if (
        bin_off_zero_9 != 54
        or len(affected_72) != 72
        or c9_obj.get("binary_offdiag_zero_cuts") != 54
        or c9_obj.get("binary_offdiag_nonzero_cuts") != 72
        or c9_obj.get("cuts_determinants_mod5") != dets_9
    ):
        raise ValueError("AME(9,10) cut determinants or off-diagonal partition mismatch")

    # 9. Null & perturbation controls
    nulls = loaded["null_and_perturbation_controls"]
    zero_c9 = sum(1 for s_cut, sc in affected_72 if fp_det([[gamma9[r][col] for col in s_cut] + [0] for r in sc], 5) != 0)
    zero_c11 = sum(1 for s_cut, sc in affected_129 if fp_det([[gamma11[r][col] for col in s_cut] + [0] for r in sc], 5) != 0)
    if zero_c9 != 0 or nulls.get("zero_shift_c9_survival_on_72_affected_cuts") != 0:
        raise ValueError("Zero-shift c9 null control mismatch")
    if zero_c11 != 0 or nulls.get("zero_shift_c11_survival_on_129_affected_cuts") != 0:
        raise ValueError("Zero-shift c11 null control mismatch")

    rng = random.Random(nulls["random_seed"])
    rand_pass = 0
    max_surv = 0
    for _ in range(nulls["random_f5_9_vectors_tested"]):
        rc = [rng.randrange(5) for _ in range(9)]
        surv = sum(
            1 for s_cut, sc in affected_72
            if fp_det([[gamma9[r][col] for col in s_cut] + [rc[r]] for r in sc], 5) != 0
        )
        if surv > max_surv:
            max_surv = surv
        if surv == 72:
            rand_pass += 1
    if (
        nulls.get("random_seed") != 42
        or nulls.get("random_f5_9_vectors_tested") != 400
        or rand_pass != 0
        or nulls.get("random_vectors_passing_all_72_cuts") != 0
        or max_surv != nulls.get("max_random_cuts_survived")
    ):
        raise ValueError(f"Random F_5^9 null control mismatch (pass={rand_pass}, max_surv={max_surv})")


def run_negative_mutation_self_tests(clean_obj: dict, parsed_sources=None) -> list:
    """Prove the standalone verifier explicitly rejects critical adversarial mutations."""
    results = []

    def expect_reject(name: str, mutate_fn):
        mut = copy.deepcopy(clean_obj)
        mutate_fn(mut)
        try:
            verify_audit_object(mut, parsed_sources=parsed_sources)
        except Exception as exc:
            results.append((name, str(exc)))
            return
        raise RuntimeError(f"Negative mutation '{name}' was NOT rejected!")

    # 1. Change (8,6) from Unknown to Yes (updating all counts consistently)
    def mut_8_6_unknown_to_yes(m):
        lts = m["live_table_summary"]
        lts["populated_cells_by_status"]["Unknown"].remove([8, 6])
        lts["populated_cells_by_status"]["Yes"].append([8, 6])
        lts["populated_cells_by_status"]["Yes"].sort()
        lts["status_counts"]["Unknown"] -= 1
        lts["status_counts"]["Yes"] += 1
        lts["unknown_cells"] = [[11, 3]]
        lts["blank_or_unknown_cells"] -= 1

    # 2. Promote impure [[15,0,8]]_5 into settled_positive_blank_cells (count-preserving swap so length stays 23)
    def mut_promote_impure_15_5(m):
        m["settled_positive_blank_cells"][0] = {
            "n": 15, "D": 5, "k": 7, "target_d": 8,
            "live_table_status": "Blank",
            "settled_status": "Yes (Promoted Impure)",
            "category": "codetables_pure_k0",
            "code_or_construction": "[[15, 0, 8]]_5",
            "source_citation": "falsified promotion",
            "source_url": "https://www.codetables.de/QECC/QECC.php?q=25&n=15&k=0",
            "source_sha256": "e2877a2731fae0b79afffddd6e82093b10df08af554f82d7707d0a82bcf67706",
            "source_last_modified": "2026-10-21",
            "total_cuts": 6435, "bad_cuts": 0, "pure_distance": 8,
        }

    # 3. Falsify impure [[15,0,8]]_5 matrix report as bad_cuts=0, pure_distance=8
    def mut_falsify_15_5_pure(m):
        e = m["codetables_stabilizer_purity_verifications"]["D5_n15_k0"]
        e["bad_cuts"] = 0
        e["verified_pure_distance"] = 8

    # 4. Promote pre-2026-10-21 impure direct-sum [[15,0,8]]_7 into the pure 2026-10-21 slot
    def mut_promote_impure_15_7_direct_sum(m):
        ds = copy.deepcopy(m["codetables_stabilizer_purity_verifications"]["D7_n15_k0_2026_10_20_direct_sum"]["generators_x_z"])
        m["codetables_stabilizer_purity_verifications"]["D7_n15_k0_2026_10_21_cyclic"]["generators_x_z"] = ds

    # 5. Falsify pre-2026-10-21 impure direct-sum [[15,0,8]]_7 as pure and drop from impure erratum
    def mut_falsify_15_7_pre_pure(m):
        e = m["codetables_stabilizer_purity_verifications"]["D7_n15_k0_2026_10_20_direct_sum"]
        e["bad_cuts"] = 0
        e["verified_pure_distance"] = 8

    expect_reject("change_(8,6)_Unknown_to_Yes", mut_8_6_unknown_to_yes)
    expect_reject("promote_impure_15_5_to_settled", mut_promote_impure_15_5)
    expect_reject("falsify_impure_15_5_as_pure", mut_falsify_15_5_pure)
    expect_reject("promote_impure_15_7_direct_sum_as_pure", mut_promote_impure_15_7_direct_sum)
    expect_reject("falsify_impure_15_7_pre_as_pure", mut_falsify_15_7_pre_pure)
    return results


def fail(msg):
    print("ERROR: " + str(msg))
    print("FAIL")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Standalone independent p2 verifier (zero builder imports).")
    parser.add_argument("--object", default=OBJ_PATH, help="Path to huber_wyderka_settled_blanks_audit.json")
    parser.add_argument("--sources-dir", default=os.environ.get("AME_SOURCES_DIR"), help="Directory containing the 17 pinned source files")
    parser.add_argument("--fetch-pinned-sources", action="store_true", help="Fetch and parse all 17 pinned external sources over HTTPS")
    parser.add_argument("--save-sources-dir", default=None, help="Optional directory to save fetched pinned sources")
    parser.add_argument("--self-test-mutations", action="store_true", help="Verify rejection of (8,6) Unknown->Yes and promoting either impure [[15,0,8]] example")
    args = parser.parse_args()

    try:
        if not os.path.isfile(args.object):
            fail(f"Missing audit object: {args.object}")
        with open(args.object, "r", encoding="utf-8") as f:
            loaded = json.load(f)

        parsed_sources = None
        if args.sources_dir or args.fetch_pinned_sources:
            parsed_sources = load_pinned_sources(
                sources_dir=args.sources_dir,
                fetch_live=args.fetch_pinned_sources,
                save_dir=args.save_sources_dir,
            )

        verify_audit_object(loaded, parsed_sources=parsed_sources)

        mut_summary = ""
        if args.self_test_mutations:
            mut_results = run_negative_mutation_self_tests(loaded, parsed_sources=parsed_sources)
            mut_summary = f"; rejected {len(mut_results)}/{len(mut_results)} negative mutations ((8,6) Unknown->Yes and promoting either impure [[15,0,8]] example)"

        src_mode = (
            "17/17 pinned external sources fetched & parsed live"
            if args.fetch_pinned_sources
            else (f"17/17 pinned external sources parsed from {args.sources_dir}" if args.sources_dir else "17 pinned source digests + independent canonical fingerprints")
        )
    except Exception as e:
        fail(e)

    print(
        f"Standalone verification (0 builder imports; {src_mode}): "
        f"1,008-cell Huber-Wyderka audit (485 populated, 523 blank, (8,6)&(11,3) Unknown, 0 Scott violations), "
        f"25,503 symplectic cuts across 8 stabilizer codes, [[15,0,8]]_5 (w_pure=7, 190/6,435 bad cuts) & "
        f"[[15,0,8]]_7 (pre-2026-10-21 w_pure=1, 3,003/6,435 bad cuts -> 2026-10-21 cyclic w_pure=8, 0/6,435 bad cuts) "
        f"purity erratum, literature certificates & 400 null controls{mut_summary}."
    )
    print("PASS")


if __name__ == "__main__":
    main()
