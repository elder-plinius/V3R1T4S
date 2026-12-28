# Run it yourself

From this package folder in a fresh shell (Windows git-bash or any sh, Python 3.8+):

```
sh verify-it-yourself/run_checks.sh
```

Expected output (real, see verify-it-yourself/RECEIPTS.md):

```
sink states: [11]
exact reset threshold (BFS over subsets): 99
witness length: 99 final set popcount: 1
bar ceil(n^2/4 + 2n - 9) = 98
PASS
```

To rebuild the object: object/object_n17_rt99.json is the JSON {n, a, b}; the
human-readable object/object_n17_rt99.txt lists the same two letters. The
search that produced it is how-we-built-it/n17_longsa.go (Go 1.25): a long
anneal from a saved n = 17 object with the sink held fixed, then a complete
2-opt over single-transition pairs. Run it with

```
go run how-we-built-it/n17_longsa.go how-we-built-it/n17_longsa_seed1_99.json 3000 1
```

(it is a randomized search: the exact saved object reproduces, a fresh run may not).
