# Build commands

The search used the published 35x35 pattern as a seed (credit: Frank Rubin, Contest Center
`https://www.contestcen.com/kn35.htm`). From the package root:

```sh
python3 how-we-built-it/parse_seed.py > seed_35x35.txt
g++ -O3 -march=native -std=c++17 -o local_search how-we-built-it/local_search.cpp
./local_search 35 35 181 1 60 out seed_35x35.txt sa
```

On the recorded run (2026-12-16 UTC, seed 1), the local search found a zero-uncovered
181-knight set after 10.80 s and 9,434,418 iterations; the result is `object/knights_35x35_181.txt`.
`local_search.cpp` is a standard-library C++17 program. `parse_seed.py` is standard-library Python 3
and makes one honest GET to the public page with User-Agent `V3R1T4S`.
