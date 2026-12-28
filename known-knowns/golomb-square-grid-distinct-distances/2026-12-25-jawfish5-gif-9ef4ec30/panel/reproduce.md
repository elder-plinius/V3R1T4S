context: fresh independent REPRODUCE skeptic, started in its own new subagent context for this role only
skeptic: reproduce
pass: true

# REPRODUCE audit: A193838(21) <= 35

Package: 2026-12-25-jawfish5-gif-9ef4ec30
Witness: object/A193838_21_k35.txt
Auditor: independent REPRODUCE skeptic. The check below was written from scratch in a temporary folder and does not call the package verifiers.

## Independent exact-integer recomputation

- Points listed: 21 (expected 21). Every line is an integer pair. Distinct points: 21.
- Coordinate ranges: min_x = 0, max_x = 34, min_y = 0, max_y = 34.
- Translated grid side: max(max_x - min_x, max_y - min_y) + 1 = max(34, 34) + 1 = 35, which is <= 35.
- Canonical position: min_x = 0 and min_y = 0.
- Pairs: C(21, 2) = 210. Squared distances computed: 210. Distinct squared distances: 210. Duplicates: none.
- Arithmetic: Python int (arbitrary precision). No floating point.
- Minimum squared distance: 1. Maximum squared distance: 2245.
- Witness SHA-256: 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4
- Folder prefix 9ef4ec30: MATCH.

## Package checks

- `sha256sum -c SHA256SUMS`: all 7 listed files OK, exit 0.
- `bash verify-it-yourself/run_checks.sh`: last line PASS, exit 0.
- Both packaged verifiers accept the witness with exit 0 and the exact ACCEPT line for A193838(21) <= 35, bounding box 35 x 35, all 210 squared distances pairwise distinct, and k = 35 < U = 36.

## Negative controls

Inspected `verify-it-yourself/run_checks.sh`. The four controls are real mutations of a cmp-checked copy of the witness, and each rejection must exit with status exactly 1 and print the exact mathematical rejection line, on both the C and the Python verifier. Rebuilt the same mutations independently in a temporary folder and reran both verifiers:

| Control | Mutation | Independent diagnosis | C | Python |
|---|---|---|---|---|
| (a) duplicate point | line 2 replaced by line 1 | 21 listed, 20 distinct; (0, 4) twice | exit 1: REJECT: duplicate point: (0, 4) appears on point 1 and point 2 | same, exit 1 |
| (b) duplicate squared distance | line 1 "0 4" -> "0 0" | d^2 = 1700 for points 1 and 13 and for points 2 and 14 | exit 1: REJECT: duplicate squared distance: d^2 = 1700 occurs for points 1 and 13 and for points 2 and 14 | same, exit 1 |
| (c) out-of-bounds | last point (34, 34) -> (35, 35) | (35, 35) is outside {0, ..., 34}^2 | exit 1: REJECT: out-of-bounds coordinate: point 21 (35, 35) is outside {0, ..., 34}^2 for k = 35 | same, exit 1 |
| (d) wrong point count | last line deleted | 20 points, expected 21 | exit 1: REJECT: wrong point count: file lists 20 points, expected n = 21 | same, exit 1 |

Usage errors exit 2 in both verifiers, distinct from a mathematical rejection.

## Cleanliness

After the checks, the package contained no `__pycache__`, no `*.pyc`, no ELF binary, and no hidden files. The C verifier is compiled into a mktemp directory under a temporary folder and removed by a trap. `SHA256SUMS` was still all OK afterwards. This report is the only file added, under `panel/`. `SHA256SUMS`, `README.md`, and `gate.md` were not modified.

## Verdict

pass: true. The witness is 21 distinct integer lattice points whose translated grid side is 35, and all 210 squared distances are pairwise distinct.

pass: true
