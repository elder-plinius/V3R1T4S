# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-08 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8
m = 2 binary places, n = 12 ternary places, d = 8, words read: 76
pairs checked: 2850 of 2850 (all of them)
distance distribution: 8:1556 9:384 10:342 11:384 12:69 14:115
minimum distance: 8
deletion test (no two words equal after deleting any 7 places): holds
table lower bound 75, upper bound 134, size 76: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 3 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-08 (macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2):

```
group file equals how-we-built-it/spec.txt
== search
L=14 N=2125764 d=8 maxsize=1000000 gens=2 seed=1 iters=8000
orbits: 355131, of size <= 1000000: 355131 (2125764 points)
admissible orbits: 113886 (679338 points)
candidates=113886 ball(d-1)=420036 mode=pairwise
algorithm=tabu+drop
target reached at it=3833
done: best=76 words=76
CPU seconds of all steps (user+system): 16.2
search output equals the object (without its first line), byte for byte
PASS
```
