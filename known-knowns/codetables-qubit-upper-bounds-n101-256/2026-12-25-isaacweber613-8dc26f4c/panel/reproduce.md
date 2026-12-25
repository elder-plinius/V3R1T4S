# VERDICT (REPRODUCE skeptic)

context: subagent (fresh context, claim copy only)

## Core check: independent Farkas checker written before author code

Wrote `script` only under scratch2 using the LP definition: quaternary (q=4) Krawtchouk
`K_j(i) = sum_l (-1)^l 3^(j-l) C(i,l) C(n-i,j-l)`, rows Q (`1<=j<d`, free `u_Q`),
G (`j>=d`, `sum_i K_j(i) A_i - 2^(n-k) A_j >= 0`, `v_G>=0`), shadow H (`(-1)^i K_j(i) A_i`,
`v_H>=0`), column coefficient
`c_i = u_E0[i=0] + u_E1 + sum_j u_Q[j](K_j(i)-2^(n-k)[i=j]) + sum_j v_G[j](K_j(i)-2^(n-k)[i=j]) + sum_j v_H[j](-1)^i K_j(i) <= 0`,
value `u_E0 + u_E1*2^(n-k) > 0` (all exact ints, explicit binomial sums).

- `object/cert_189_1_63_sh.json`: n,k,d = 189,1,63, shadow=True; keys u_Q 1..62 (62), v_G {65,66}, v_H 1..68 (63); all v_G,v_H >= 0; max column coefficient = 0 at i=63; value > 0 with 2865 digits. OWN CHECK PASS.
- `object/cert_189_1_62_sh.json`: n,k,d = 189,1,62, shadow=True; keys u_Q 1..61 (61), v_G {64,65}, v_H 0..67 (62); all v_G,v_H >= 0; max column coefficient = 0 at i=62; value > 0 with 2209 digits. OWN CHECK PASS.
- Repeat run gave identical outputs (deterministic exact integer arithmetic).
- `object/cert_189_1_62_sh.json` proves no [[189,1,d]] stabilizer code exists for d >= 62, hence upper bound <= 61. `object/cert_189_1_63_sh.json` also certifies infeasibility at the literal live bound 63.

## Claim hashes and files

- `object/cert_189_1_63_sh.json` sha256 = 5fd59abbf0b98b085319cbb6540eb2c894f3f34948f8d998fcf1575cd5094cd9 (matches CLAIM.md).
- `object/cert_189_1_62_sh.json` sha256 = 8dc26f4c86fa2c663efeec6a9ae5ea90ca103f75eb8dcd453fa38c451c122aeb (matches CLAIM.md).
- `data/qubit_table_full_n1-256.html` sha256 = 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6 (matches CLAIM.md).
- `data/QECC_q4_n189_k1_claimtime.html` sha256 = e71e5b3b29df202e1a0243231cc8c18b22580ce4494ceb898dcc38dfe1367283 (matches CLAIM.md).

## Author checkers

```
VERIFIED [[189,1,63]] shadow=True: value=2865 digits, max column coefficient <= 0, 62+2+63 multipliers
check2 PASS [[189,1,63]] value>0: True max column: <=0
VERIFIED [[189,1,62]] shadow=True: value=2209 digits, max column coefficient <= 0, 61+2+62 multipliers
check2 PASS [[189,1,62]] value>0: True max column: <=0
```

Both author scripts agree with the independent checker. Note `check_cert.py` uses q=4 Krawtchouk (correct for qubit stabilizer weight enumerators); its formula matches the kit definition.

## Saved table cell, propagation closure, Hexagon rows

- `check/parse_table.py data/qubit_table_full_n1-256.html ...`: `cells 33152 n-range 1 256`.
- Parsed cell (189,1) = [37, 63]. Saved cell page contains `lower bound: 37`, `upper bound: 63`, `[[189,1,37]]`.
- Live closure via `check/propagate.py`: `(189,1) = 63` (k>=1 cells 32896, 1075 live-above-implied).
- Accepted overrides (`data/accepted_overrides.json`, 68 entries, no `189,1`): closure `(189,1) = 63` (1403 live-above-implied).
- `data/hexagon_grassl_updates_v2.csv`: 1355 rows; direct entry for (189,1): none. Merged overrides (68 accepted + 1355 Hexagon rows -> 1395 unique keys): closure `(189,1) = 63`, no violation at (189,1).
- Therefore 61 is not implied by live propagation, accepted known-knowns, or all Hexagon updates (closure remains 63).

## Tamper control

Negated the first nonzero `v_H` multiplier in a scratch copy of the d=63 certificate (`scratch2/tamper_neg.json`): independent checker raised `AssertionError: negative v_H`; author `check/check_cert.py` printed `FAILED [[189,1,63]] shadow=True: negative inequality multiplier`. Both reject tampering.

## Scope note

Rebuilding the solver / checking the auxiliary "feasible at d=61" claim was not done (solver source `qlp.py` is not in the claim folder and is not needed: infeasibility at d=62 alone implies upper bound <= 61).

pass: true
