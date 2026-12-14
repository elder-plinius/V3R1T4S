# Receipts: real output of `sh verify-it-yourself/run_checks.sh` on the packaging machine

Run at 2026-12-14T23:49:30Z (UTC) with Python 3.13.9 on Windows AMD64, from a clean copy of this package.

```
sha256 of object/object.prefs: 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1 (as in INDEX.csv)
n = 11  stable matchings = 1883  (enumeration from the definition)
PASS
n = 11  rotations = 53  stable matchings = 1883  (down-sets of the rotation poset)
PASS
n = 11: 1883 distinct stable matchings verified
n=11 stable_matchings=1883
order 11: 53 rotations, 1883 down-sets
order 11: 39916800 perfect matchings visited, 1883 of them stable
list check: 1883 lines, 0 rejected, 1883 distinct stable matchings
stable pairs: 117; lengths of the men's stable lists: [10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11]
B1  direct sum: stable-pair graph is connected -> ruled out
B2w weak twin test: men without a twin 2, women without a twin 3 -> product with an order-2 instance ruled out
B2a doubling H[K2] (consistent adjacent couples on both sides): ruled out
B2b product K2[H] (stable lists split half and half by a 2-colouring, both sides): ruled out
PASS
```
