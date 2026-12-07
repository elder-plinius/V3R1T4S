# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-07 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 c1059f1e64583aa60391bd93af0a339cb085d88ffce4c6f22dbdbb894508fac2
m = 4 binary places, n = 10 ternary places, d = 7, words read: 89
pairs checked: 3916 of 3916 (all of them)
distance distribution: 7:1150 8:834 9:814 10:470 11:394 12:194 13:60
minimum distance: 7
deletion test (no two words equal after deleting any 6 places): holds
table lower bound 86, upper bound 224, size 89: margin over the lower bound 3
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 5 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-07 (Linux x86-64, gcc 14.2, Python 3.13):

```
group file equals how-we-built-it/spec.txt
L=14 N=944784 d=7 maxsize=224 gens=1 seed=1 iters=8000
orbits: 47270, of size <= 224: 47270 (944784 points)
admissible orbits: 7116 (141866 points)
candidates=7116 ball(d-1)=108336 mode=pairwise
algorithm=tabu+drop
target reached at it=110
done: best=89 words=89
CPU seconds of all steps (user+system): 2.1
search output equals the object (without its first line), byte for byte
PASS
```
