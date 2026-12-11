# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-08 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752
m = 9 binary places, n = 4 ternary places, d = 4, words read: 576
pairs checked: 165600 of 165600 (all of them)
distance distribution: 4:19008 5:6912 6:37440 7:20160 8:49824 9:14976 10:12096 11:4032 12:1152
minimum distance: 4
deletion test (no two words equal after deleting any 3 places): holds
table lower bound 573, upper bound 768, size 576: margin over the lower bound 3
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 9 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-08 (macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2):

```
group file equals how-we-built-it/spec.txt
== search
L=13 N=41472 d=4 maxsize=768 gens=1 seed=1 iters=20000
orbits: 5184, of size <= 768: 5184 (41472 points)
admissible orbits: 4800 (38400 points)
candidates=4800 ball(d-1)=770 mode=pairwise
algorithm=tabu+drop
target reached at it=1281
done: best=576 words=576
CPU seconds of all steps (user+system): 0.7
search output equals the object (without its first line), byte for byte
PASS
```
