# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-07 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6
m = 10 binary places, n = 4 ternary places, d = 5, words read: 244
pairs checked: 29646 of 29646 (all of them)
distance distribution: 5:3892 6:6332 7:3072 8:4702 9:7096 10:3316 11:912 12:204 13:24 14:96
minimum distance: 5
deletion test (no two words equal after deleting any 4 places): holds
table lower bound 235, upper bound 390, size 244: margin over the lower bound 9
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 7 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-07 (Linux x86-64, gcc 14.2, Python 3.13):

```
group file equals how-we-built-it/spec.txt
L=14 N=82944 d=5 maxsize=390 gens=2 seed=6 iters=60000
orbits: 14016, of size <= 390: 14016 (82944 points)
admissible orbits: 8352 (48960 points)
candidates=8352 ball(d-1)=3506 mode=pairwise
algorithm=tabu+drop
it=20000 cur=210 best=244 (at 7324) restarts=1
it=40000 cur=230 best=244 (at 7324) restarts=3
it=60000 cur=204 best=244 (at 7324) restarts=5
done: best=244 words=244
CPU seconds of all steps (user+system): 56.9
search output equals the object (without its first line), byte for byte
PASS
```
