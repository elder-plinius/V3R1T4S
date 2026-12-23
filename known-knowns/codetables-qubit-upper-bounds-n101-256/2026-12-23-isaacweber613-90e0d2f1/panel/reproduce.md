# VERDICT (REPRODUCE skeptic)

context: subagent (fresh context, claim copy only)

## Definition used and independent re-derivation

From CLAIM.md I wrote my own exact checker before opening `check/*.py`. For a
`[[n,k,d]]` qubit stabilizer code let `M = 2^(n-k)` and
`K_i(j) = [y^i x^(n-i)] (x+3y)^(n-j)(x-y)^j`. Necessary LP conditions are:

- `A_0 = 1`, `sum_j A_j = M`, `A_j >= 0`;
- `B_i = (1/M) sum_j K_i(j) A_j`, with `B_i = A_i` for `1 <= i < d` and `B_i >= A_i` for `d <= i <= n`;
- Rains shadow `S_i = (1/M) sum_j (-1)^j K_i(j) A_j >= 0` for `0 <= i <= n`.

Multiplying the rows by `M` gives integer rows: `Q_i/G_i: sum_j K_i(j)A_j - M A_i` and
`H_i: sum_j (-1)^j K_i(j)A_j`. A Farkas dual with `u_E0,u_E1,u_Q` free and `v_G,v_H >= 0`
must satisfy `value = u_E0 + M*u_E1 > 0` and every column coefficient
`u_E0*[j=0] + u_E1 + sum_i (K_i(j)-M*[j=i])*u_i + (-1)^j sum_i v_H[i]K_i(j) <= 0`.
My checker computed `K` both by the binomial sum and by independent polynomial
convolution; all entries agreed. Sanity check on the known `[[5,1,3]]` enumerator
`A=(1,0,0,0,15,0)` gave `B=(1,0,0,30,15,18)` exactly.

## Certificate results (own checker, exact integers)

- `object/cert_206_1_69_sh.json`: `PASS True`, d=69 shadow=True, multipliers `68+2+69`,
  value `>0` with 2662 digits, max column coefficient exactly `0` at j=69.
- `object/cert_206_1_68_sh.json`: `PASS True`, d=68 shadow=True, multipliers `67+2+68`,
  value `>0` with 3053 digits, max column coefficient exactly `0` at j=72.
- Structure checks passed: index ranges (`u_Q` in 1..d-1, `v_G` in d..n, `v_H` in 0..n),
  integer values, nonnegative `v_G,v_H`, `shadow` true.

## Author checkers and comparison

Ran from `claim/`:
`check/check_cert.py` and `check/check2_recurrence.py` on both objects, exit 0 each,
output exactly matching REPRODUCE.md:

```
VERIFIED [[206,1,69]] shadow=True: value=2662 digits, max column coefficient <= 0, 68+2+69 multipliers
check2 PASS [[206,1,69]] value>0: True max column: <=0
VERIFIED [[206,1,68]] shadow=True: value=3053 digits, max column coefficient <= 0, 67+2+68 multipliers
check2 PASS [[206,1,68]] value>0: True max column: <=0
```

They implement the same normalized LP and Farkas conditions as my checker (one uses
binomial `K`, the other the three-term recurrence with exact Fractions); results agree.

## Table, hashes, closure, bound logic

- SHA-256 matches CLAIM.md: full table `26245491...de4b0b6`; cell page `72590612...52353d`;
  d=69 cert `d400cb5a...23217874`; d=68 cert `90e0d2f1...0cb386ef9`.
- `data/qubit_table_full_n1-256.html` parse: 33152 cells, n-range 1..256, cell (206,1)
  is `[40,69]`. Cell page HTML independently shows lower 40, upper 69.
- Author `parse_table.py`/`propagate.py` and my independent parser/closure both give:
  live closure (206,1) = 69; accepted-overrides closure = 69; adding all 1355 Hexagon
  update rows (no direct (206,1) row) leaves closure = 69. Thus upper bound 67 is not
  implied by propagation.
- Since any `[[206,1,d']]` code with `d' >= 68` satisfies the d=68 LP constraints, the
  d=68 infeasibility certificate excludes all `d' >= 68`, so the upper bound is <= 67;
  the d=69 certificate also directly excludes the literal live upper bound 69.
- Caveat: the stated LP feasibility at d=67 is only a solver summary; the optional
  rebuild (`qlp.py`/python-flint scaffold) is not included in claim. It is not needed
  to establish the upper bound <= 67.

## Tamper/negative controls and determinism

Both author checkers and my checker rejected: `u_E1+1`, removed `u_Q[30]`, zeroed
`u_Q[68]`, d field changed to 68, negative `v_H`/`v_G`, `shadow=false`, wrong n,
zero value, and d=68 cert with `v_H[75]+1`. Adding 1 to `u_E0` or `v_H[0]` remains a
valid (non-tight) Farkas vector and is correctly accepted, showing semantic checking
rather than exact-file hashing. Re-running all checkers on both certificates produced
identical outputs and exit codes (deterministic).

pass: true
