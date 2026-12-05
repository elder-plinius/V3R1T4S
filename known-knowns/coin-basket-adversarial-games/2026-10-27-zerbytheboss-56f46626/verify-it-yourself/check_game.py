#!/usr/bin/env python3
"""Standalone clean-room verifier for OEIS A392305 and OEIS A391538.
Recomputes both games from first principles for n = 1..6, and checks n >= 7
in object/A392305_table.json and object/A391538_table.json against values
and Zenodo strategy-table archive metadata hard-coded in this script (plus
the conjectured A391538 formula).
"""
import json
import os
import sys

EXPECTED_ARCHIVE = {
    "doi": "10.5281/zenodo.24733935",
    "url": "https://doi.org/10.5281/zenodo.24733935",
    "record_url": "https://zenodo.org/records/24733935",
    "files": {
        "a392305_n17_placer.bin.gz": {
            "n": 17,
            "role": "placer",
            "bytes": 257944,
            "sha256": "64b4d2f344fa8901c893c856668b28a8e9094501cfc78a75481d71b6eb7164ad",
            "uncompressed_bytes": 696472,
            "uncompressed_sha256": "e89b3eeed3cb42cba4a185c514bc3829996635454edd836399f5055c1fd7cc51",
            "rules_count": 99496,
            "visited_states": 35562,
            "terminal_states": 1844,
        },
        "a392305_n17_presenter.bin.gz": {
            "n": 17,
            "role": "presenter",
            "bytes": 18813820,
            "sha256": "0c287d1cdfd6e0a2ca30f310e17e425f4fe148f10563802881e5887d7b7e5ced",
            "uncompressed_bytes": 46210920,
            "uncompressed_sha256": "9434bbe81cdecdb6a57dd532b0323b32dc2fe1f7aa9bcfaea6f53dd4e6b4a50a",
            "rules_count": 7701820,
            "visited_states": 7701971,
            "terminal_states": 151,
        },
        "a392305_n18_placer.bin.gz": {
            "n": 18,
            "role": "placer",
            "bytes": 642184,
            "sha256": "d41618b67931d5a61e2eacc830291f1706c99c9a2bd07329c9e27047ada4b2e6",
            "uncompressed_bytes": 1689709,
            "uncompressed_sha256": "0067178c6c2158966b49375bed5106dc6f97df4ba6e85e49514f9569edbff17d",
            "rules_count": 241387,
            "visited_states": 84037,
            "terminal_states": 2308,
        },
        "a392305_n18_presenter.bin.gz": {
            "n": 18,
            "role": "presenter",
            "bytes": 64115454,
            "sha256": "3b45d7e2de86b01d09e2b2d30a0e826c17864005b65a1776d8950cad081bcf8d",
            "uncompressed_bytes": 155915268,
            "uncompressed_sha256": "988f3f81007a828ab0e6d988cb90e4b3c93d2f06c29afb8f96170164d98aebd4",
            "rules_count": 25985878,
            "visited_states": 25986077,
            "terminal_states": 199,
        },
    },
}


def solve_margin(n):
    total = n * (n + 1) // 2
    memo = {}
    def dfs(mask, s0, s1, c_rem):
        placed = total - c_rem
        s2 = placed - s0 - s1
        if mask == 0:
            return s2 - s1
        key = (mask, s0, s1)
        if key in memo:
            return memo[key]
        baskets = sorted(list(set([s0, s1, s2])))
        best_presenter = 999999
        for b in baskets:
            other = [s0, s1, s2]
            other.remove(b)
            o0, o1 = min(other), max(other)
            best_placer = -1
            for c in range(1, n + 1):
                bit = 1 << (c - 1)
                if mask & bit:
                    nb = b + c
                    ns = sorted([nb, o0, o1])
                    val = dfs(mask ^ bit, ns[0], ns[1], c_rem - c)
                    if val > best_placer:
                        best_placer = val
            if best_placer < best_presenter:
                best_presenter = best_placer
        memo[key] = best_presenter
        return best_presenter
    return dfs((1 << n) - 1, 0, 0, total)

def solve_max_sum(n):
    total = n * (n + 1) // 2
    memo = {}
    def dfs(mask, s0, s1, c_rem):
        placed = total - c_rem
        s2 = placed - s0 - s1
        if mask == 0:
            return s2
        key = (mask, s0, s1)
        if key in memo:
            return memo[key]
        baskets = sorted(list(set([s0, s1, s2])))
        best_presenter = 999999
        for b in baskets:
            other = [s0, s1, s2]
            other.remove(b)
            o0, o1 = min(other), max(other)
            best_placer = -1
            for c in range(1, n + 1):
                bit = 1 << (c - 1)
                if mask & bit:
                    nb = b + c
                    ns = sorted([nb, o0, o1])
                    val = dfs(mask ^ bit, ns[0], ns[1], c_rem - c)
                    if val > best_placer:
                        best_placer = val
            if best_placer < best_presenter:
                best_presenter = best_placer
        memo[key] = best_presenter
        return best_presenter
    return dfs((1 << n) - 1, 0, 0, total)

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a392305_path = os.path.join(base_dir, "object", "A392305_table.json")
    a391538_path = os.path.join(base_dir, "object", "A391538_table.json")

    try:
        with open(a392305_path, "r", encoding="utf-8") as f:
            t392305 = json.load(f)
        with open(a391538_path, "r", encoding="utf-8") as f:
            t391538 = json.load(f)
    except Exception as e:
        print(f"Error loading object tables: {e}")
        print("FAIL")
        sys.exit(1)

    if t392305.get("sequence") != "A392305" or t391538.get("sequence") != "A391538":
        print(f"Sequence header mismatch: A392305 is '{t392305.get('sequence')}', A391538 is '{t391538.get('sequence')}'")
        print("FAIL")
        sys.exit(1)

    # 1. First-principles game rule verification on n=1..6
    for n in range(1, 7):
        m_val = solve_margin(n)
        s_val = solve_max_sum(n)
        if int(t392305["terms"][str(n)]) != m_val:
            print(f"Mismatch in A392305({n}): table has {t392305['terms'][str(n)]}, expected {m_val}")
            print("FAIL")
            sys.exit(1)
        if int(t391538["terms"][str(n)]) != s_val:
            print(f"Mismatch in A391538({n}): table has {t391538['terms'][str(n)]}, expected {s_val}")
            print("FAIL")
            sys.exit(1)

    # 2. Verify published calibration for A392305 (n=1..16)
    pub_392305 = [1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]
    for i, exp in enumerate(pub_392305, 1):
        actual = int(t392305["terms"].get(str(i), -1))
        if actual != exp:
            print(f"A392305 calibration error at n={i}: expected {exp}, got {actual}")
            print("FAIL")
            sys.exit(1)

    # 3. Verify published calibration for A391538 (n=1..14)
    pub_391538 = [1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44]
    for i, exp in enumerate(pub_391538, 1):
        actual = int(t391538["terms"].get(str(i), -1))
        if actual != exp:
            print(f"A391538 calibration error at n={i}: expected {exp}, got {actual}")
            print("FAIL")
            sys.exit(1)

    # 4. Verify conjectured formula for A391538 (n=5..21)
    for n in range(5, 22):
        formula_val = (n * (n - 1) // 6) + n
        actual = int(t391538["terms"].get(str(n), -1))
        if actual != formula_val:
            print(f"A391538 formula mismatch at n={n}: expected {formula_val}, got {actual}")
            print("FAIL")
            sys.exit(1)

    # 4b. Verify formula_verification dictionary entries in A391538
    if "formula_verification" in t391538:
        for k, entry in t391538["formula_verification"].items():
            n = int(k.split("=")[1])
            expected_f = (n * (n - 1) // 6) + n
            act = entry.get("actual")
            form = entry.get("formula") or entry.get(f"formula {expected_f}")
            if act != expected_f or form != expected_f:
                print(f"Corrupted formula_verification entry {k}: actual={act}, formula={form}, expected={expected_f}")
                print("FAIL")
                sys.exit(1)

    # 5. Verify confirmed partial win p2 terms for A392305 (n=17..18) and additional terms (n=19..20)
    expected_new = {"17": 7, "18": 7}
    for k, v in expected_new.items():
        actual = int(t392305["terms"].get(k, -1))
        if actual != v:
            print(f"A392305 new term error at n={k}: expected {v}, got {actual}")
            print("FAIL")
            sys.exit(1)

    for k, v in {"19": 8, "20": 8}.items():
        actual = int(t392305["terms"].get(k, -1))
        if actual != v:
            print(f"A392305 solver term error at n={k}: expected {v}, got {actual}")
            print("FAIL")
            sys.exit(1)

    # 5b. Verify new_terms dictionary in A392305
    if "new_terms" in t392305:
        for k, v in expected_new.items():
            full_k = f"A392305({k})"
            if t392305["new_terms"].get(full_k) != v:
                print(f"A392305 new_terms dictionary mismatch for {full_k}")
                print("FAIL")
                sys.exit(1)

    # 6. Verify Zenodo strategy-table archive metadata in A392305_table.json
    arch = t392305.get("strategy_tables_archive")
    if not isinstance(arch, dict):
        print("Missing strategy_tables_archive in A392305_table.json")
        print("FAIL")
        sys.exit(1)
    for k in ("doi", "url", "record_url"):
        if arch.get(k) != EXPECTED_ARCHIVE[k]:
            print(f"Archive metadata mismatch for {k}: got {arch.get(k)}, expected {EXPECTED_ARCHIVE[k]}")
            print("FAIL")
            sys.exit(1)
    files_list = arch.get("files")
    if not isinstance(files_list, list) or len(files_list) != len(EXPECTED_ARCHIVE["files"]):
        print("Archive files list missing or wrong length")
        print("FAIL")
        sys.exit(1)
    seen = set()
    for entry in files_list:
        name = entry.get("name")
        if name not in EXPECTED_ARCHIVE["files"] or name in seen:
            print(f"Unexpected or duplicate archive file entry: {name}")
            print("FAIL")
            sys.exit(1)
        seen.add(name)
        exp_entry = EXPECTED_ARCHIVE["files"][name]
        for field, exp_val in exp_entry.items():
            if entry.get(field) != exp_val:
                print(f"Archive entry mismatch for {name}.{field}: got {entry.get(field)}, expected {exp_val}")
                print("FAIL")
                sys.exit(1)

    print("All first-principles game rules, calibration sequences, p2 terms, and archive manifest verified successfully.")
    print("PASS")
    sys.exit(0)

if __name__ == "__main__":
    main()
