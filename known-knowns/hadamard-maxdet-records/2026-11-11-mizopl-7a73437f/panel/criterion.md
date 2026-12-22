# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 101`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 101`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=101`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=101`, `file = object/M101.txt`, `sha256 = 7a73437f328d439894c0371878c17a9e83e0a93b2c04e0fdf90d8fbb8effc8b4`), `object/` holds only order `n = 101` artifacts, and `verify-it-yourself/verify.py` verifies `object/M101.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M101.txt` is an explicit `101 x 101` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^100` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 201 * 100^100` (Barba ratio `0.860635`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
