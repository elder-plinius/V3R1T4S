#!/usr/bin/env python3
"""Standalone checker for a Game of Sloanes packing, written from the definition. Python standard library only.

Reads the file as the table's own tool does (MatlabTools/convertToMat.m): all numbers in order, first half real
parts, second half imaginary parts, d consecutive numbers per vector; normalises each vector; computes
mu = max_{j<k} |<phi_j, phi_k>| with decimal.Decimal at 80 significant digits from the decimal strings of the file
(the coordinates themselves are float64 values written in decimal; the digits printed are those of these strings).

Usage: python3 check_submission.py --file F --d D --n N --table T --lb L [--best B] [--sha256 HEX]
       [--no-digits-check]
Exit 0 and last line PASS if: 2dn finite numbers, every coordinate has >= 16 significant digits,
mu <= T - 1e-8, mu <= B - 1e-8 when --best is given, mu >= L. Otherwise exit 1 and FAIL.
"""
import argparse, hashlib, sys
from decimal import Decimal, getcontext
getcontext().prec = 80
ap = argparse.ArgumentParser()
ap.add_argument("--file", required=True)
ap.add_argument("--d", type=int, required=True)
ap.add_argument("--n", type=int, required=True)
ap.add_argument("--table", required=True, help="Best Coherence of the live table row")
ap.add_argument("--lb", required=True, help="lower bound of the live table row")
ap.add_argument("--best", default=None, help="best coherence among published files, if lower than the table")
ap.add_argument("--sha256", default=None)
ap.add_argument("--no-digits-check", action="store_true", help="skip the >=16 significant digits rule (for table files)")
a = ap.parse_args()
d, n = a.d, a.n
raw = open(a.file, "rb").read()
ok = True
print("file:", a.file.split("/")[-1], "sha256:", hashlib.sha256(raw).hexdigest())
if a.sha256 and hashlib.sha256(raw).hexdigest() != a.sha256:
    print("sha256 mismatch"); ok = False
toks = raw.decode().split()
if len(toks) != 2 * d * n:
    print(f"FAIL: {len(toks)} numbers, expected {2*d*n}"); sys.exit(1)
def sigdigits(t):
    m = t.lower().split("e")[0].lstrip("+-").replace(".", "").lstrip("0")
    return len(m)
mind = min(sigdigits(t) for t in toks)
print("min significant digits per coordinate (as written):", mind)
if mind < 16 and not a.no_digits_check:
    print("fewer than 16 significant digits"); ok = False
try:
    x = [Decimal(t) for t in toks]
except Exception:
    print("FAIL: a coordinate is not a decimal number"); sys.exit(1)
if not all(u.is_finite() for u in x):
    print("FAIL: non-finite coordinate"); sys.exit(1)
re, im = x[:d * n], x[d * n:]
V = []
maxdev = Decimal(0)
for j in range(n):
    r = re[j * d:(j + 1) * d]; i = im[j * d:(j + 1) * d]
    nrm = sum(u * u for u in r + i).sqrt()
    if nrm == 0:
        print("FAIL: zero vector", j); sys.exit(1)
    maxdev = max(maxdev, abs(nrm - 1))
    V.append(([u / nrm for u in r], [u / nrm for u in i]))
print("max | ||phi_j|| - 1 | in file:", f"{maxdev:.3e}")
best, arg, vals = Decimal(0), None, []
for j in range(n):
    rj, ij = V[j]
    for k in range(j + 1, n):
        rk, ik = V[k]
        sr = sum(rj[c] * rk[c] + ij[c] * ik[c] for c in range(d))   # Re <phi_j, phi_k>
        si = sum(rj[c] * ik[c] - ij[c] * rk[c] for c in range(d))   # Im
        s = (sr * sr + si * si).sqrt()
        vals.append(s)
        if s > best:
            best, arg = s, (j, k)
mu = best
tied = sum(1 for s in vals if mu - s <= Decimal("1e-8"))
print("mu (from the decimal strings, 30 digits shown):", f"{mu:.30f}")
print("worst pair (0-based):", arg, "; pairs within 1e-8 of mu:", tied)
T, LB = Decimal(a.table), Decimal(a.lb)
print("table value:", a.table, "; table - mu =", f"{T - mu:.6e}", "; required >= 1e-8")
if not T - mu >= Decimal("1e-8"):
    ok = False
if a.best is not None:
    B = Decimal(a.best)
    print("best published file:", a.best, "; best - mu =", f"{B - mu:.6e}", "; required >= 1e-8")
    if not B - mu >= Decimal("1e-8"):
        ok = False
if mu < LB:
    print("below the lower bound: a bug"); ok = False
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
