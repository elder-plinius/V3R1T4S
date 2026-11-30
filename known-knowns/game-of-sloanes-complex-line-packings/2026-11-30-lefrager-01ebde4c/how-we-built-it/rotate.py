#!/usr/bin/env python3
"""Apply one global unitary U(4) rotation (keeps every |<phi_j, phi_k>| unchanged) so that no coordinate is close to
zero, then write the table's submission format: one number per line, 21 significant digits.
The rotation is the first Haar-random unitary from numpy's default_rng(350) with every |coordinate| > 0.01.
Usage: python3 rotate.py polished.txt 4x44_new.txt      (needs numpy)
"""
import sys
import numpy as np
d, n = 4, 44
x = np.array([float(t) for t in open(sys.argv[1]).read().split()])
V = (x[:d * n] + 1j * x[d * n:]).reshape(n, d)
rng = np.random.default_rng(350)
for _ in range(1000):
    Z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Q, R = np.linalg.qr(Z)
    Q = Q @ np.diag(np.diag(R) / np.abs(np.diag(R)))
    W = V @ Q.T
    if min(np.abs(W.real).min(), np.abs(W.imag).min()) > 0.01:
        break
W = W / np.linalg.norm(W, axis=1, keepdims=True)
with open(sys.argv[2], "w") as f:
    for z in list(W.real.ravel()) + list(W.imag.ravel()):
        f.write(f"{z:.21g}\n")
