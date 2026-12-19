# Arithmetic replay

From the package root at 2026-12-19T03:25:29.665898+00:00 UTC, with Python 3.15.3. Elapsed time was 0.291 seconds. Exit status was zero.

```sh
sh verify-it-yourself/run_checks.sh
```

```text
Standard integer product, shape [2, 6, 7] products 65
Matrix-unit pairs 504 entries 7056 ones 84 zeros 6972
Maximum absolute stored coefficient 1 1 1
Additions 54 101 106 total 261 naive 805
SHA-256 1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8
PASS
PASS {"coefficients": 7056, "format": [2, 6, 7], "layers": [54, 101, 106], "naive": 805, "ones": 84, "products": 65, "reduced": 261} sha256=1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8
Selected object matches 1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8
scheme.json {'format': [2, 6, 7], 'products': 65, 'layers': [54, 101, 106], 'naive': 805, 'reduced': 261, 'coefficients': 7056, 'ones': 84}
REJECT false-addition-count - metadata mismatch {'naive': 805, 'reduced': 261}
REJECT non-integral-metadata - rank or ring
REJECT ring - rank or ring
REJECT rank - rank or ring
REJECT extra-op - scheme fields
REJECT out-of-range - w final 0 index
REJECT reference-to-self - u fresh 0 index
REJECT negative-index - v final 0 index
REJECT numeric-sign - v final 0 sign
REJECT boolean-sign - u final 0 sign
REJECT scalar - v final 0 sign
REJECT repeat-term - w final 0 index
REJECT dead-node - v unused register
REJECT output-count - w length
REJECT wrong-entry - wrong output C[0,0]
REJECT wrong-sign - wrong output C[0,6]
REJECT missing-term - w final 0 arity
REJECT duplicate-json-key - repeated JSON key
REJECT tied-count - not strictly below 261
PASS 19 rejections, paired negation, reverse permutation and 400 exact integer replays
PASS
```
