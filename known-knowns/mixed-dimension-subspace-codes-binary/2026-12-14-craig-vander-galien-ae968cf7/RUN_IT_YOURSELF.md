# Verify the code

Use Python 3.10 or later. Run from this directory.

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output

```text
dimensions {0: 1, 3: 704, 4: 5005, 5: 701, 8: 1}
words 6412 pairs 20553666 distances 0..8 [0, 0, 0, 149959, 1528199, 2411537, 7633954, 4473339, 4356678]
PASS
```

The file lists one full generator matrix per line. Rows are eight-bit strings in coordinate order separated by spaces. The empty line represents the zero space. Count it as a word.

## Rebuild from the public inputs

Use GNU C++17 with OpenMP for the search. The verification above works offline without running the search. Extract `codes/a2_8_4_4_5005.txt` from the [VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) ZIP into this directory as `a2_8_4_4_5005.txt`. Retain the MIT notice.

```sh
grep -v '^#' a2_8_4_4_5005.txt | grep -v '^$' > seed.txt
g++ -std=c++17 -O3 -fopenmp how-we-built-it/pack.cpp -o pack
./pack seed.txt rebuilt.txt 0 220000 0
cmp rebuilt.txt object/mixed8_6412.txt
```

The zero trial count selects the recorded winning start, seed 1650. Replace the first zero with 5200 for the original search. A successful comparison prints nothing.
