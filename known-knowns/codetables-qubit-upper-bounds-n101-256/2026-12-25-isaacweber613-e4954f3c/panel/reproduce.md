# Reproduce skeptic report: codetables-qubit-upper-bounds-n101-256, cell [[102,4]]

context: subagent (fresh session started for this panel role)

## LP definition checked (quoted from claim/README.md)

> Variables A_0..A_n >= 0 (stabilizer weight enumerator), S = 2^(n-k), S_j = 2^-(n-k) sum_i (-1)^i K_j(i) A_i (shadow):
> A_0 = 1; sum_i A_i = S; sum_i K_j(i) A_i - S A_j = 0 for 1 <= j < d;
> sum_i K_j(i) A_i - S A_j >= 0 for d <= j <= n; sum_i (-1)^i K_j(i) A_i >= 0 for 0 <= j <= n,
> with K_j(i) the quaternary Krawtchouk polynomial (coefficient of z^j in (1+3z)^(n-i)(1-z)^i).

## Methods

Before opening any author code (`claim/verify-it-yourself/*.py`, `claim/code/*.py`), I wrote two independent stdlib-only scripts in a private temp directory:

1. `check_farkas.py`: parses `claim/object/cert_*.json`, independently expands K_j(i) via exact binomial convolution, requires v_G[j] >= 0 and v_H[j] >= 0 for all inequality multipliers, checks key ranges (u_Q in 1..d-1, v_G in d..n, v_H in 0..n), computes the combined coefficient
   c_i = u_E0*[i=0] + u_E1 + sum_{j in u_Q} u_Q[j]*(K_j(i) - S*[i=j]) + sum_{j in v_G} v_G[j]*(K_j(i) - S*[i=j]) + sum_{j in v_H} v_H[j]*(-1)^i*K_j(i)
   for all i=0..n, and the constant V = u_E0 + u_E1*S. It passes only if every c_i <= 0, V > 0, and all structural/sign conditions hold. Since then sum_i c_i A_i = V contradicts A_i >= 0, c_i <= 0, V > 0.
2. `tamper_test.py`: rebuilds every LP row explicitly (all rows j=0..n), re-derives the multiplier combination from row vectors, and runs tampered certificates through the checker.
3. `check_table.py`: independently parses the saved full table HTML (`claim/data/qubit_table_full_live.html`) by locating rows whose first cell is `<B>n</B>`, checking each link's `title="n=..., k=..."` against its position, extracting lower/upper from the cell text, then computing the least fixed point of the three stated propagation rules (R1: d(n,k)<=d(n,k-1) for k>=2; R2: d(n,k)<=d(n+1,k); R3: d(n,k)<=d(n-1,k+1)+1) both from the live upper bounds and after adding the 68 known-knowns claimed values from `claim/data/closure_known.json`.

## Evidence: certificates (my checker's real output)

```
FILE claim/object/cert_102_4_34_sh.json
  n=102 k=4 d=34 S=2^98 shadow=True
  multiplier counts u_Q=33 v_G=1 v_H=32
  v_G all >=0: True; v_H all >=0: True
  V = u_E0 + u_E1*S > 0: True (digits=478)
  max column coefficient over i=0..102: 0 at i=[40]
  all column coefficients <= 0: True
  RESULT: PASS
FILE claim/object/cert_102_4_35_sh.json
  n=102 k=4 d=35 S=2^98 shadow=True
  multiplier counts u_Q=34 v_G=1 v_H=31
  v_G all >=0: True; v_H all >=0: True
  V = u_E0 + u_E1*S > 0: True (digits=448)
  max column coefficient over i=0..102: 0 at i=[0]
  all column coefficients <= 0: True
  RESULT: PASS
```

Explicit full-row rebuild agreed: `explicit LP-row combination (d=34): rhs=positive digits=478 max_col=0 at i=[40]`. All multipliers in both JSON files are integer strings (68 per certificate). Because the d=34 LP's equality rows include all j<34 and inequality rows include j>=34, its infeasibility also rules out every d >= 34 (any d>34 feasible point would satisfy the d=34 rows); the d=35 certificate directly rules out the literal live upper bound 35.

Tamper tests (every one rejected with exit code 1): flip sign of v_G multiplier; flip sign of v_H multiplier; zero a u_Q multiplier; flip sign of u_E1; add 1 to u_E1; zero v_G[36]; zero v_G entry with index outside d..n; zero v_H[10]; flip sign of v_H[0] at d=35; zero u_E0. `ALL TAMPERS REJECTED: True`.

## Evidence: live table, closures, hashes, solver excerpt

sha256 computed from saved bytes matches every claimed hash:
- `claim/object/cert_102_4_34_sh.json`: e4954f3c950f300651bbfdf69b1c57fed47204e9bb3228b456046d2fcc93a2f2 (matches README/REPRODUCE)
- `claim/object/cert_102_4_35_sh.json`: edc26f6b247eae7050f515d5714340f8b02de35939dcecb1332fe7e4d0e225a1 (matches)
- `claim/data/qubit_table_full_live.html`: 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6 (matches)
- `claim/data/QECC_q4_n102_k4.html`: 501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162 (matches)

My independent parse of the full table snapshot:
```
parsed cells: 33152; max TD columns per row incl label: 258
exact cells: 3693; range cells: 29459
n range: 1..256; max k: 256
cell (102,4): lower=20 upper=35
saved parsed_live.json entries: 33152; diffs vs my parse: 0
live-only closure: rounds=16, cells=33152, closure(102,4)=34
  live upper (100, 5)=32 -> closure=32
  live upper (101, 4)=34 -> closure=33
  live upper (102, 3)=35 -> closure=34
  live upper (102, 4)=35 -> closure=34
claimed upper values: count=68; contains (102,4)=False
claimed values strictly tightening a live upper bound: 68
live+known-knowns closure: rounds=16, cells=33152, closure(102,4)=34
alternative (add any claimed cell not already present) closure(102,4)=34
live lower (102,4) = 20
new bound 33 < live-only closure: True
new bound 33 < live+known closure: True
```

Saved closure files agree on every k>=1 cell. The only differences between my closure (which also keeps live k=0 cells) and saved `claim/data/prop_live.json` / `claim/data/closure_known.json` are 256 k=0 entries absent from the saved maps (both sides checked: diffs = 256, all k==0, saved missing exactly those). Saved values at (102,4): `prop_live.json` closure = 34, `closure_known.json` C_known = 34; saved chain values (100,5)=32, (101,4)=34, (102,3)=35, (102,4)=35 match the live table upper bounds. `claim/data/table_extract.json` agrees with all recomputed numbers (20, 35, 34, 34, 33, excluded d=34, 68 claimed, chain).

Cell page `claim/data/QECC_q4_n102_k4.html` contains `<H3>Bounds on [[102,4]]_2</H3>` with `lower bound:</TD><TD>20` and `upper bound:</TD><TD>35`, and construction text includes `[[102,4,20]]`; headers record HTTP 200 and fetch date Wed, 23 Dec 2026 15:26:33 GMT. Solver excerpt `claim/data/lp_results_excerpt.jsonl` records d=34 infeasible, d=35 infeasible (both `shadow: true`, `window: 8`, with certificate checker strings reporting 478 and 448 digits and multiplier counts 33+1+32 and 34+1+31, all matching my values), d=33 feasible, d=20 feasible.

## Agreement with author code (inspected only after my checks passed)

`sh verify-it-yourself/run_checks.sh` printed VERIFIED for both certificates from `qubit_check.py`, `check_cert.py`, and `check2_recurrence.py`, then `PROPAGATION CHECK PASS`, ending with `PASS`. Author `qubit_check.py` (polynomial expansion), `check_cert.py` (explicit binomial sum), and `check2_recurrence.py` (Krawtchouk recurrence with exact Fractions, unscaled rows) are structurally different implementations and all agree with my checker; no mismatch found. Running author `code/parse_table.py` and `code/propagate.py` into temp files reproduced `parsed_live.json` and `prop_live.json` byte-for-value (closure at (102,4)=34).

## Provenance limitation (non-blocking)

The claim folder does not include raw snapshots of the open-PR list or the external known-knowns INDEX table; `claim/data/closure_known.json` holds the 68 saved claimed values (verified count 68, none at (102,4), used them in my closure recomputation), and `claim/data/table_extract.json` records the PR snapshot count 597 and no claim at (102,4). The open-PR absence and the external origin of the 68 claimed values are therefore recorded metadata, not independently re-fetched from saved raw files. All criterion-critical objects (both certificates, full live table snapshot, cell page, headers, parsed/closure data, solver excerpt) are present, match their hashes, and were recomputed independently.

All checks passed; no mismatch, missing required object, or non-determinism found.

verdict: SURVIVES

pass: true
