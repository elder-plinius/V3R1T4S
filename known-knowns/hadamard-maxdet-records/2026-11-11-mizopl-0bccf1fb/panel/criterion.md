# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 97`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 97`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=97`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=97`, `file = object/M097.txt`, `sha256 = 0bccf1fb933a82ae4e0ed717679d578e67556b7db88d19640826f6c3f4589c4d`), `object/` holds only order `n = 97` artifacts, and `verify-it-yourself/verify.py` verifies `object/M097.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M097.txt` is an explicit `97 x 97` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^96` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 193 * 96^96` (Barba ratio `0.791797`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
