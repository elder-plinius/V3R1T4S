# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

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

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-10-4-5-244words.txt 10 4 5 244 235 390 26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6
python3 verify-it-yourself/planted_bugs_mixed.py object/N-10-4-5-244words.txt 10 4 5 244 235 390
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group file again and compares it with how-we-built-it/spec.txt, reruns the search with random seed 6 and 60000 steps, and compares the code it writes with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; Linux x86-64, gcc 14.2, Python 3.13; 56.9 CPU seconds in all, compiling and writing the group file included):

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

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
