# Run it yourself

From this package folder in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The script runs:

```sh
python3 -I verify-it-yourself/check_covering.py object/knights_35x35_181.txt
awk -f verify-it-yourself/check_covering.awk object/knights_35x35_181.txt
```

Both checkers enumerate all 1225 squares of the 35x35 board and every legal knight attack from the 181 saved coordinates; both reject a corrupted coordinate line. Raw checker output is in `verify-it-yourself/RECEIPTS.md`.

To rebuild the search from the published seed (needs network for the one public page request):

```sh
python3 how-we-built-it/parse_seed.py > seed_35x35.txt
g++ -O3 -march=native -std=c++17 -o local_search how-we-built-it/local_search.cpp
./local_search 35 35 181 1 60 out seed_35x35.txt sa
```

The search is a heuristic seed plus swap local search; exact verification of its saved coordinates is the check above.
