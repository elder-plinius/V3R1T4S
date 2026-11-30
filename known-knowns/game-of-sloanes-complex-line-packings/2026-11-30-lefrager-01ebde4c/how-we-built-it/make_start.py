#!/usr/bin/env python3
"""Rebuild the exact starting point that led to object/4x44_new.txt.

It is the upstream record 4x44_hlc.txt plus complex Gaussian noise of amplitude 0.03 (start #133 of the
"perturbation, eps = 0.03" batch). The random stream is numpy's default_rng(4044); before this batch the run drew
480 random starts (2 normal(44x4) arrays each) and 133 earlier perturbations (2 normal(44x4) arrays each).
Usage: python3 make_start.py 4x44_hlc.txt start_4x44.txt      (needs numpy)
"""
import sys
import numpy as np
d, n = 4, 44
x = np.array([float(t) for t in open(sys.argv[1]).read().split()])
B = (x[:d * n] + 1j * x[d * n:]).reshape(n, d)
B = B / np.linalg.norm(B, axis=1, keepdims=True)
rng = np.random.default_rng(1000 * d + n)
for _ in range(480):                      # the 480 random starts drawn first in the same run
    rng.normal(size=(n, d)); rng.normal(size=(n, d))
for k in range(134):                      # perturbations 0..133 of the eps = 0.03 batch
    Z = rng.normal(size=B.shape) + 1j * rng.normal(size=B.shape)
V = B + 0.03 * Z / np.sqrt(2)
with open(sys.argv[2], "w") as f:
    f.write(" ".join(f"{z:.17g}" for z in V.real.ravel()) + " " + " ".join(f"{z:.17g}" for z in V.imag.ravel()) + "\n")
