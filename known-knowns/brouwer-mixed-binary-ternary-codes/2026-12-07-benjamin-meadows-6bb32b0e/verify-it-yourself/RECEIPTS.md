# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-07 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b
m = 5 binary places, n = 9 ternary places, d = 7, words read: 78
pairs checked: 3003 of 3003 (all of them)
distance distribution: 7:1092 8:528 9:504 10:456 11:264 12:87 13:72
minimum distance: 7
deletion test (no two words equal after deleting any 6 places): holds
table lower bound 73, upper bound 174, size 78: margin over the lower bound 5
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 4 set to word 4's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-07 (Linux x86-64, gcc 14.2, Python 3.13):

```
group file equals how-we-built-it/spec.txt
L=14 N=629856 d=7 maxsize=174 gens=2 seed=1 iters=30000
orbits: 52668, of size <= 174: 52668 (629856 points)
admissible orbits: 15732 (187596 points)
candidates=15732 ball(d-1)=84368 mode=pairwise
algorithm=tabu+drop
target reached at it=1359
done: best=78 words=78
CPU seconds of all steps (user+system): 6.7
search output equals the object (without its first line), byte for byte
PASS
```
