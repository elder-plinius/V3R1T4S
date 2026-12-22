# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 105`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 105`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=105`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=105`, `file = object/M105.txt`, `sha256 = c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d`), `object/` holds only order `n = 105` artifacts, and `verify-it-yourself/verify.py` verifies `object/M105.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M105.txt` is an explicit `105 x 105` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^104` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 209 * 104^104` (Barba ratio `0.758532`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
