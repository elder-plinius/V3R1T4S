# Receipts: real output of `sh verify-it-yourself/run_checks.sh` on the packaging machine

Run at 2026-11-29T02:38:17Z (UTC) with Python 3.13.9 on Windows AMD64, from a clean copy of this package.

```
sha256 of object/object.prefs: 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79 (as in INDEX.csv)
n = 10  stable matchings = 1008  (enumeration from the definition)
PASS
n = 10  rotations = 43  stable matchings = 1008  (down-sets of the rotation poset)
PASS
n = 10: 1008 distinct stable matchings verified
n=10 stable_matchings=1008
order 10: 43 rotations, 1008 down-sets
order 10: 3628800 perfect matchings visited, 1008 of them stable
list check: 1008 lines, 0 rejected, 1008 distinct stable matchings
stable pairs: 96; lengths of the men's stable lists: [8, 8, 10, 10, 10, 10, 10, 10, 10, 10]
B1  direct sum: stable-pair graph is connected -> ruled out
B2w weak twin test: men without a twin 0, women without a twin 0 -> present (proves nothing, see the docstring)
B2a doubling H[K2] (consistent adjacent couples on both sides): ruled out
B2b product K2[H] (stable lists split half and half by a 2-colouring, both sides): ruled out
PASS
```
