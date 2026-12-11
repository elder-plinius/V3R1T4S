# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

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

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-5-9-7-78words.txt 5 9 7 78 73 174 6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b
python3 verify-it-yourself/planted_bugs_mixed.py object/N-5-9-7-78words.txt 5 9 7 78 73 174
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group file again and compares it with how-we-built-it/spec.txt, reruns the search with random seed 1 and 30000 steps, and compares the code it writes with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; Linux x86-64, gcc 14.2, Python 3.13; 6.7 CPU seconds in all, compiling and writing the group file included):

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

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
