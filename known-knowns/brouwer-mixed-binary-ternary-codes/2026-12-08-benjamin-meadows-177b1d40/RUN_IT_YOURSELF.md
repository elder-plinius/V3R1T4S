# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6
m = 3 binary places, n = 11 ternary places, d = 7, words read: 109
pairs checked: 5886 of 5886 (all of them)
distance distribution: 7:1412 8:1311 9:1160 10:943 11:666 12:265 13:108 14:21
minimum distance: 7
deletion test (no two words equal after deleting any 6 places): holds
table lower bound 108, upper bound 288, size 109: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 5 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-3-11-7-109words.txt 3 11 7 109 108 288 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-11-7-109words.txt 3 11 7 109 108 288
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group files again and compares them with the files in how-we-built-it/, reruns the 2 steps of the search (each step after the first starts from the code the step before wrote, and the sha256 of each of those codes is checked), and compares the code of the last step with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2; 30.0 CPU seconds in all, compiling and writing the group files included):

```
group file equals how-we-built-it/spec-step1.txt
group file equals how-we-built-it/spec-step2.txt
== step 1
L=14 N=1417176 d=7 maxsize=288 gens=1 seed=32 iters=40000
orbits: 70902, of size <= 288: 70902 (1417176 points)
admissible orbits: 16912 (337472 points)
candidates=16912 ball(d-1)=138168 mode=pairwise
algorithm=tabu+drop
it=20000 cur=68 best=108 (at 4256) restarts=1
it=40000 cur=88 best=108 (at 4256) restarts=4
done: best=108 words=108
step 1 code: 108 words, sha256 364a085f04eff4d0c44cc4e09ce482a958f18b336430a74c7010166f7edd837a
== step 2
L=14 N=1417176 d=7 maxsize=288 gens=0 seed=1 iters=40000
orbits: 1417176, of size <= 288: 1417176 (1417176 points)
admissible orbits: 1417176 (1417176 points)
candidates=1417176 ball(d-1)=138168 mode=ball
algorithm=tabu+drop
init: 108 words read, 0 not in a candidate orbit, start code 108 words in 108 orbits
target reached at it=4
done: best=109 words=109
CPU seconds of all steps (user+system): 30.0
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
