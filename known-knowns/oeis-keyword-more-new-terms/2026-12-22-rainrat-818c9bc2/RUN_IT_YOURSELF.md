# Run It Yourself

## 1. Verify the claimed lower bound (`a(18) >= 133`, < 1 second, CPU only)

From the root of this package directory in a fresh shell (requires Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```text
self_test: verified 6 OEIS examples and 3 negative controls
witness: A399997 n=18 m=153 span=152 D=133 > pegg_lb=129 (+4)
PASS
```

## 2. Rebuild / rediscover the witness (optional, requires NVIDIA CUDA GPU + `cuda-python` + `numpy`)

The witness was discovered using `how-we-built-it/gpu_pegg_hunter.py` (seeded with Twin-Golomb rulers `G ∪ (G + T) ∪ M` + simulated annealing + exact 1-opt polish):

```sh
python3 how-we-built-it/gpu_pegg_hunter.py --ns 18 --secs-each 120 --out a18_hunt.json
```

(On an RTX 5070 Laptop GPU, the 6-mark Twin-Golomb `D = 133` witness is typically found within a few minutes.)
