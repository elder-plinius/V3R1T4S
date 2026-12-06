#!/usr/bin/env python3
"""
strict_verify.py — strict schema/type gate that runs the value gate only after the
provided expected object passes an exact recursive schema check against
DEFAULT_EXPECTED (from my own prior artifact checker.py).

Independently implemented strictness (not a copy of checker.py's compare):

  * EXACT recursive keys: at every object level the key set must match
    DEFAULT_EXPECTED with no missing and no extra keys.
  * EXACT JSON value types: each leaf value's type must equal the reference
    value's type, using Python type() identity, so bool is NOT accepted where an
    int is expected and vice versa (a JSON `1` loads as int and will not satisfy a
    `true` boolean field).
  * Only after both checks pass does it compute actual results and run a strict
    recursive value-equality gate.

Exit codes:
  0  schema OK and all values match
  1  schema OK but value mismatch (gate FAIL)  — the prior `compare(actual,{})`
     empty-object hole cannot occur here because an empty object fails schema.
  2  schema rejected (missing/extra key, or type mismatch incl. bool-vs-int)

Usage:
  python3 strict_verify.py [OBJECT_PATH]     (default: expected-valid.json)
"""
import sys
import json

import checker  # my own prior artifact: DEFAULT_EXPECTED and compute_actual()


def validate_schema(candidate, reference, path="root"):
    """Return a list of schema violation strings (empty = exact match)."""
    errors = []
    if isinstance(reference, dict):
        if not isinstance(candidate, dict):
            errors.append(
                f"{path}: expected object, got {type(candidate).__name__}")
            return errors
        ref_keys = set(reference.keys())
        cand_keys = set(candidate.keys())
        for k in sorted(ref_keys - cand_keys):
            errors.append(f"{path}.{k}: missing key")
        for k in sorted(cand_keys - ref_keys):
            errors.append(f"{path}.{k}: unexpected/extra key")
        for k in sorted(ref_keys & cand_keys):
            errors.extend(validate_schema(candidate[k], reference[k],
                                          f"{path}.{k}"))
    else:
        # exact type identity: bool != int, int != float
        if type(candidate) is not type(reference):
            errors.append(
                f"{path}: type mismatch got {type(candidate).__name__} "
                f"({candidate!r}) expected {type(reference).__name__}")
    return errors


def gate_values(actual, expected):
    """Strict recursive value equality over the (already schema-validated) tree."""
    mismatches = []

    def walk(a, e, path):
        if isinstance(e, dict):
            for k, v in e.items():
                walk(a[k], v, f"{path}.{k}")
        else:
            if a != e:
                mismatches.append(f"{path}: got {a!r}, expected {e!r}")

    walk(actual, expected, "root")
    return mismatches


def main(argv):
    path = argv[0] if argv else "expected-valid.json"
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key: " + key)
            result[key] = value
        return result
    try:
        with open(path) as f:
            obj = json.load(f, object_pairs_hook=unique_pairs)
    except (OSError, ValueError) as exc:
        print("STRICT OVERALL FAIL (input):", exc)
        sys.exit(2)

    schema_errors = validate_schema(obj, checker.DEFAULT_EXPECTED)
    if schema_errors:
        print(f"SCHEMA REJECT {path}")
        for e in schema_errors:
            print("  ", e)
        print("STRICT OVERALL FAIL (schema)")
        sys.exit(2)

    print(f"SCHEMA OK {path}")
    actual, _tips = checker.compute_actual()
    mismatches = gate_values(actual, obj)
    print("value mismatches:", json.dumps(mismatches, sort_keys=True))
    if mismatches:
        for m in mismatches:
            print("  MISMATCH:", m)
    ok = (len(mismatches) == 0)
    print("STRICT OVERALL", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
