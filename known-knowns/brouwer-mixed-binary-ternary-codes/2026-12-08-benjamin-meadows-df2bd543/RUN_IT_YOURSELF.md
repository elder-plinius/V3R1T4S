# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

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

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-2-12-8-76words.txt 2 12 8 76 75 134 df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8
python3 verify-it-yourself/planted_bugs_mixed.py object/N-2-12-8-76words.txt 2 12 8 76 75 134
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group file again and compares it with how-we-built-it/spec.txt, reruns the search with random seed 1 and 8000 steps, and compares the code it writes with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2; 16.2 CPU seconds in all, compiling and writing the group file included):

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

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
