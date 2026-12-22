# Run It Yourself (`n = 117`)

## 1. Full Verification + Built-In Duplicate-Row Negative Control

From this package folder, run:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected final line:

```text
PASS
```

## 2. Explicit Standalone Duplicate-Row Negative Control

To run the duplicate-row negative control (`row 1 := row 0`, singular `det = 0`) directly and confirm exit code `1` with final line `FAIL`:

```sh
python3 verify-it-yourself/verify.py --duplicate-row
```

You can also pass any custom `117 x 117` `+-` matrix file via `python3 verify-it-yourself/verify.py --matrix /path/to/matrix.txt`.

## 3. Standalone Algebraic Reconstruction from `generator_params`

To rebuild `object/M117.txt` directly from `object/record_n117.json`:

```sh
python3 how-we-built-it/reconstruct_n117.py
```
