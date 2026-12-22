# REPRODUCE Verdict — OEIS A399997 `a(18) >= 133`

context: subagent

## Quoted Definition (OEIS A399997)
> "`a(n)` is the maximum number of distinct positive differences of an `n`-element subset of `{0, 1, ..., n*(n-1)/2}`"

For `n = 18`, `m = n*(n-1)/2 = 18*17/2 = 153`. A valid `18`-element subset `S ⊆ {0, 1, ..., 153}` with `|{S[j] - S[i] : 0 <= i < j < 18}| = 133` directly proves `a(18) >= 133`.

## Artifact Hash
- File: `claim/object/witness_a399997_n18_D133.json`
- SHA-256: `818c9bc2473568aa89c96fac43509b4fd5935c29d3d1d1579ab4e79033122c5a`

## Independent Verification (Run Before Reading Author Code)
Checked from scratch in Python against `claim/object/witness_a399997_n18_D133.json`:
- `n = 18`, `m = 18*17//2 = 153`
- `|S| = 18`, strictly increasing distinct integers in `[0, 153]` (`min = 0`, `max = 152`, `span = 152`)
- Exact count of distinct positive differences `|{S[j] - S[i] : 0 <= i < j < 18}| = 133` (19 missing integers in `1..152`, `152 - 19 = 133`)
- `133 > 129` (improves Ed Pegg Jr's published `129` by `+4`)

Command output:
```text
sha256: 818c9bc2473568aa89c96fac43509b4fd5935c29d3d1d1579ab4e79033122c5a
n=18, m=153, |S|=18, min=0, max=152, span=152
distinct_positive_diffs=133, pegg_lb=129, improvement=+4
missing_in_1..152 (count=19): [60, 71, 81, 84, 90, 95, 101, 103, 105, 109, 111, 112, 122, 123, 127, 139, 143, 144, 151]
INDEPENDENT CHECK: PASS
```

## Author Checker (`run_checks.sh`)
Command (from `claim/`): `sh verify-it-yourself/run_checks.sh`
- Result: **PASS** (exit code `0`)
```text
self_test: verified 6 OEIS examples and 3 negative controls
witness: A399997 n=18 m=153 span=152 D=133 > pegg_lb=129 (+4)
PASS
```

## 1-Digit Mutation Test
Mutated a temporary copy of `witness_a399997_n18_D133.json` in `panel/_tmp_reproduce_mut/mutated.json` by changing `150` to `151` in `S`, ran `verify-it-yourself/check_witness.py`, and deleted the temporary directory immediately afterward.
- Result: **PASS** (rejected with `FAIL`, exit code `1`; cleanup verified)
```text
self_test: verified 6 OEIS examples and 3 negative controls
witness: distinct difference count 127 != claimed_D 133
FAIL
mutation_exit_code=1
cleanup=ok
```

pass: true
