# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863
m = 5 binary places, n = 8 ternary places, d = 7, words read: 40
pairs checked: 780 of 780 (all of them)
distance distribution: 7:376 8:248 9:36 10:48 11:36 12:20 13:16
minimum distance: 7
deletion test (no two words equal after deleting any 6 places): holds
table lower bound 39, upper bound 72, size 40: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 3 set to word 3's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-5-8-7-40words.txt 5 8 7 40 39 72 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863
python3 verify-it-yourself/planted_bugs_mixed.py object/N-5-8-7-40words.txt 5 8 7 40 39 72
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group file again and compares it with how-we-built-it/spec.txt, reruns the search with random seed 1 and 8000 steps, and compares the code it writes with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2; 1.9 CPU seconds in all, compiling and writing the group file included):

```
group file equals how-we-built-it/spec.txt
== search
L=13 N=209952 d=7 maxsize=1000000 gens=1 seed=1 iters=8000
orbits: 53136, of size <= 1000000: 53136 (209952 points)
admissible orbits: 5184 (19584 points)
candidates=5184 ball(d-1)=46128 mode=pairwise
algorithm=tabu+drop
target reached at it=1730
done: best=40 words=40
CPU seconds of all steps (user+system): 1.9
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
