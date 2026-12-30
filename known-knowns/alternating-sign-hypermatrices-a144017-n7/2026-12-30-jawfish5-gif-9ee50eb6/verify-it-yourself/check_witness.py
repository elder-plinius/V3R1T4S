#!/usr/bin/env python3
"""check_witness.py: structural and consistency check of object/witness.json.

Checks that the witness states the claimed value, the OEIS calibration a(0)..a(6),
two independent runs that both report the claimed value, the recorded CRT residues,
the source hashes of code/ashm_m1.cpp and code/ashm_m2.cpp, and the preregistration hash.
Standard library only. Last line: WITNESS: OK or WITNESS: FAIL.
"""
import hashlib
import json
import sys

VALUE = "57106401448859236"
CAL = {"0": "1", "1": "1", "2": "2", "3": "14", "4": "924", "5": "852960", "6": "27729279360"}
PINS = {
    "code/ashm_m1.cpp": "ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617",
    "code/ashm_m2.cpp": "57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c",
    "how-we-built-it/PREREG.md": "67650dce16f51ebd64db302ffe414e6d1e54e97a84879588e2d047932a29b63f",
}
PRIMES = ["2305843009213693951", "1000000000000000003"]

errors = []


def err(msg):
    errors.append(msg)
    print("CHECK FAILED: " + msg)


def sha(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return "unreadable"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "object/witness.json"
    try:
        with open(path, "r", encoding="utf-8") as f:
            w = json.load(f)
    except Exception as e:  # noqa: BLE001
        err("%s is not readable JSON: %s" % (path, e))
        print("WITNESS: FAIL")
        return 1
    if not isinstance(w, dict):
        err("witness is not a JSON object")
        print("WITNESS: FAIL")
        return 1

    def expect(key, want):
        got = w.get(key)
        if got != want:
            err("witness field %s is %r, expected %r" % (key, got, want))
        else:
            print("witness %s = %r OK" % (key, got))

    expect("target_id", "alternating-sign-hypermatrices-a144017-n7")
    expect("tier", "main")
    expect("sequence", "OEIS A144017")
    expect("n", 7)
    expect("value", VALUE)
    expect("calibration", CAL)
    expect("prereg_sha256", PINS["how-we-built-it/PREREG.md"])

    runs = w.get("independent_runs")
    if not isinstance(runs, list) or len(runs) != 2:
        err("witness independent_runs must list exactly two runs")
        runs = []
    by_src = {}
    for r in runs:
        if isinstance(r, dict):
            by_src[r.get("source")] = r
    for src, name in (("ashm_m1.cpp", "method_1_forward_mitm"), ("ashm_m2.cpp", "method_2_backward_materialized_crt")):
        r = by_src.get(src)
        if r is None:
            err("witness has no independent run for %s" % src)
            continue
        if r.get("name") != name:
            err("run %s has name %r, expected %r" % (src, r.get("name"), name))
        if r.get("result_n7") != VALUE:
            err("run %s records result_n7 %r, expected %s" % (src, r.get("result_n7"), VALUE))
        else:
            print("witness run %s (%s) result_n7 = %s OK" % (src, name, VALUE))
        if r.get("calibration_n0_to_n6_match") is not True:
            err("run %s does not record calibration_n0_to_n6_match true" % src)
        want = PINS["code/" + src]
        if r.get("source_sha256") != want:
            err("run %s records source_sha256 %r, expected %s" % (src, r.get("source_sha256"), want))
        got = sha("code/" + src)
        if got != want:
            err("code/%s sha256 %s differs from %s" % (src, got, want))
        else:
            print("code/%s sha256 %s matches the witness OK" % (src, got))
    m2 = by_src.get("ashm_m2.cpp")
    if m2 is not None:
        if m2.get("crt_primes") != PRIMES:
            err("method 2 crt_primes %r differ from %r" % (m2.get("crt_primes"), PRIMES))
        res = m2.get("crt_residues")
        if res != [VALUE, VALUE]:
            err("method 2 crt_residues %r differ from [%s, %s]" % (res, VALUE, VALUE))
        else:
            print("witness method 2 CRT residues mod %s and mod %s are both %s OK" % (PRIMES[0], PRIMES[1], VALUE))
        # CRT uniqueness: both primes exceed the value, and the value is below p1*p2
        if not (int(VALUE) < int(PRIMES[0]) and int(VALUE) < int(PRIMES[1])):
            err("CRT primes do not both exceed the value")
    inv = w.get("n7_layer_invariants")
    if not isinstance(inv, dict):
        err("witness n7_layer_invariants missing")
    else:
        for k, v in (("L1_d4_orbits", 694), ("L2_d4_orbits", 390816), ("L3_d4_orbits", 8627003),
                     ("L3_states", 68938800), ("max_F3_single_state", 13027), ("max_F4_single_state", 16061648)):
            if inv.get(k) != v:
                err("witness n7_layer_invariants.%s is %r, expected %r" % (k, inv.get(k), v))
        if inv.get("all_orbit_divisibility_checks_passed") is not True:
            err("witness does not record all_orbit_divisibility_checks_passed true")
        if not errors:
            print("witness n7 layer invariants OK (L3: 8627003 D4 orbits, 68938800 states)")
    got = sha("how-we-built-it/PREREG.md")
    if got != PINS["how-we-built-it/PREREG.md"]:
        err("how-we-built-it/PREREG.md sha256 %s differs from %s" % (got, PINS["how-we-built-it/PREREG.md"]))
    print("WITNESS: FAIL" if errors else "WITNESS: OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
