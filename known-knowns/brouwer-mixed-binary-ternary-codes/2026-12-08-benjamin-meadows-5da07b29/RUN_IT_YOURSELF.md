# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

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

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-9-4-4-576words.txt 9 4 4 576 573 768 5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752
python3 verify-it-yourself/planted_bugs_mixed.py object/N-9-4-4-576words.txt 9 4 4 576 573 768
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group file again and compares it with how-we-built-it/spec.txt, reruns the search with random seed 1 and 20000 steps, and compares the code it writes with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2; 0.7 CPU seconds in all, compiling and writing the group file included):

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

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
