context: subagent (fresh session started for this panel role)

# Criterion skeptic report: codetables-qubit-upper-bounds-n101-256, cell [[102,4]]

## Verdict and confirmed scope

verdict: SURVIVES

confirmed_scope: For the single live qubit cell (n,k)=(102,4) with live bounds 20-35, the exact integer shadow-inclusive Farkas certificates at d=35 and d=34 prove the quantum weight-enumerator LP infeasible at d=35 and d=34 (hence for all d>=34), lowering the upper bound to 33, which is strictly below the recomputed live-only and live-plus-known-knowns propagation closure of 34 and is absent from the recorded 68 known-knowns claims and the recorded open-PR snapshot.

The full criterion is met; no partial win is needed.

## Clause-by-clause analysis

### 1. Target range and live table values

- Cell `(n,k)=(102,4)` satisfies `101 <= n <= 256` and the target id `codetables-qubit-upper-bounds-n101-256`.
- Independent parsing of `claim/data/qubit_table_full_live.html` finds 33,152 cells spanning n=1..256, with every `title="n=..., k=..."` cell captured. The raw target cell is `20-35`.
- `claim/data/QECC_q4_n102_k4.html` states "Bounds on [[102,4]]" with "lower bound: 20" and "upper bound: 35". Saved headers record HTTP 200 with fetch dates 2026-12-23 15:16:33 GMT (full table) and 15:26:33 GMT (cell page), consistent with the README fetch timestamps, immediately before claiming.
- The SHA-256 values of both saved pages and both certificate files match `claim/README.md` and `claim/REPRODUCE.md`.

### 2. Literal live-upper-bound proof and lowering by at least 1

- `claim/object/cert_102_4_35_sh.json` is a certificate at d=35, exactly the saved live upper bound. It directly excludes [[102,4,35]].
- `claim/object/cert_102_4_34_sh.json` is a certificate at d=34. Infeasibility at d=34 also excludes every d>=34: any enumerator feasible for a larger d' must satisfy the d=34 LP because the extra equalities `B_j-A_j=0` for `34<=j<d'` imply the d=34 inequalities `B_j-A_j>=0`.
- Therefore no [[102,4,d]] stabilizer code exists for d>=34, so the upper bound is at most 33. Relative to live upper bound 35, this lowers it by 2, satisfying "at least 1".

### 3. Exact certificate content and independent arithmetic check

- Both certificates set `n=102`, `k=4`, `shadow=true`; have decimal-integer-string multipliers, no duplicate JSON keys, and no floats in the decision path. For d=34: `u_Q` covers indices 1..33 (33 values), `v_G` has index 36 (>=34), `v_H` has 32 nonnegative multipliers within 0..102. For d=35: `u_Q` covers 1..34 (34 values), `v_G` has index 37 (>=35), `v_H` has 31 nonnegative multipliers within 0..102.
- These are valid Farkas dual multipliers for the specified LP rows `E0: A_0=1`, `E1: sum A_i=2^(n-k)`, `Q_j` for `1<=j<d`, `G_j` for `d<=j<=n`, and shadow rows `H_j` for `0<=j<=n`, with `A_i>=0`.
- `sh verify-it-yourself/run_checks.sh`, run in `claim/`, printed `PASS`. All three checkers (`verify-it-yourself/qubit_check.py`, `check_cert.py`, `check2_recurrence.py`) independently verified both certificates using integer polynomial expansion, binomial sums, and recurrence plus exact `Fraction` arithmetic respectively.
- My own separate Python script (direct binomial definition of quaternary Krawtchouk values) also found for both certificates: all 103 column coefficients `c_i <= 0` (maximum exactly 0), and certificate value `u_E0 + u_E1*2^98 > 0` (478-digit value at d=34, 448-digit value at d=35).
- The certificates use rows `j<=d+7`, which is explicitly disclosed in `claim/README.md`. That is not an unstated cap: assigning zero multipliers to omitted rows gives a valid Farkas certificate for the full LP, since infeasibility of a constraint subset already contradicts feasibility of the full LP.

### 4. Novelty versus propagation and existing claims

- Independent fixed-point propagation from the raw live upper bounds over all `k>=1` cells using the three stated rules gives closure 34 at (102,4). Its neighboring closure values are `(102,3)=34`, `(103,4)=34`, and `(101,5)+1=34`.
- The explicit live chain is `(100,5)=32 -> R3 (101,4)<=33 -> R3 (102,3)<=34 -> R1 (102,4)<=34`, matching the recomputed closure and `claim/data/prop_live.json`.
- `claim/data/closure_known.json` contains 68 recorded known-knowns claimed values, none for `(102,4)`, each no larger than the corresponding live upper bound. Independently re-propagating live bounds plus those 68 values reproduces the saved `C_known` map exactly, with target closure still 34.
- The certified upper bound 33 is strictly below both closures 34, so it is not already implied by R1/R2/R3 from other live cells or from those known-knowns values.
- `claim/data/table_extract.json` records no `(102,4)` claim in known-knowns and, for the recorded 597-PR snapshot, no claim for the cell. No raw PR list is included in the package, so the PR-absence clause rests on that recorded snapshot assertion; the known-knowns absence is directly checkable from the 68-entry map.

### 5. Single-cell scope and sanity checks

- Only one table cell is claimed: `(102,4)`. The two certificate files are complementary d=35 and d=34 certificates for that same cell, not claims on multiple cells or targets. No other table cell is proposed for update.
- Sanity-gate evidence in `claim/data/lp_results_excerpt.jsonl` records LP feasible at live lower bound d=20 and at d=33 under window 8, with d=34 and d=35 infeasible. The d=20 feasibility is also supported by the live page's construction of a [[102,4,20]] code. No primal witness vector is stored for the d=33 solver run, so that particular record is not independently reproducible from the package; it is correctly characterized in the README as a window-8 relaxation check, not a code proof, and the success criterion does not require d=33 feasibility.
- This is a deterministic exact mathematical certificate, not a statistical or search claim, so no null model is applicable. The two certificates provide an all-columns, all-nonnegative-A contradiction, not a bounded search sample.
- Scope-creep audit: the package does not claim existence of a [[102,4,33]] code or optimality of 33; it claims only an upper bound of at most 33. The phrase "33 is the LP boundary" is qualified as window-8 relaxation evidence; any full-LP tightness question does not weaken the certified upper bound `<=33`.

pass: true
