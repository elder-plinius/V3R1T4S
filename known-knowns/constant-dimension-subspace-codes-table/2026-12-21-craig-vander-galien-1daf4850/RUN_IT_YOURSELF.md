# Verify the code

Use Python 3.8 or later (standard library only). Run from this directory.

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output

```text
planes 1353 rank 3 distinct_lines 9471
pairs 914628 dim_cap_0 743331 dim_cap_1 171297 min_distance 4
{"check": "exterior", "size": 1353, "lines": 9471, "min_distance_at_least": 4}
PASS
```

## Format of `object/codewords.txt`

The file has 1,353 lines. Each line contains three 8-bit binary generator rows separated by single spaces (most significant bit first), specifying one 3-dimensional subspace of GF(2)^8. `verify_a2_843.py` reduces every matrix to RREF over GF(2), confirms rank 3, pairwise distinctness, 9,471 distinct 2-dimensional subspaces, and evaluates all 914,628 unordered pairs (743,331 disjoint pairs and 171,297 pairs meeting in a 1-dimensional subspace). `exterior.py` independently checks all 1,353 nonzero distinct Plücker trivectors and 9,471 distinct exterior 2-vectors after running built-in negative self-tests.

## Regenerate from the compact orbit certificate

Run with Python 3.8+ (standard library only):

```sh
python3 -I how-we-built-it/certificate.py
python3 -I how-we-built-it/certificate.py --emit | cmp - object/codewords.txt
```

A successful `cmp` prints nothing and exits 0.

## Replay the tabu search

Requires GCC (C++17 with libstdc++):

```sh
g++ -std=c++17 -O3 -Ihow-we-built-it how-we-built-it/focus.cpp -o focus
./focus 63 3 133 120000000 winner
awk 'NR%63==1 || NR==1333 {print (NR<1324?63:NR==1324?9:21),$0}' winner.full | cmp - how-we-built-it/winner.orbits
```
