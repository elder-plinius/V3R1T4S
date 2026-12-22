# Run It Yourself (`n = 97`)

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

You can also pass any custom `97 x 97` `+-` matrix file via `python3 verify-it-yourself/verify.py --matrix /path/to/matrix.txt`.

## 3. Standalone Algebraic Reconstruction from `generator_params`

To rebuild `object/M097.txt` directly from `object/record_n097.json`:

```sh
python3 how-we-built-it/reconstruct_n097.py
```
