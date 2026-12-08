# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78
m = 3 binary places, n = 10 ternary places, d = 5, words read: 767
pairs checked: 293761 of 293761 (all of them)
distance distribution: 5:25810 6:37752 7:25261 8:80641 9:65557 10:34847 11:18214 12:5144 13:535
minimum distance: 5
deletion test (no two words equal after deleting any 4 places): holds
table lower bound 736, upper bound 1519, size 767: margin over the lower bound 31
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 6 set to word 2's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-3-10-5-767words.txt 3 10 5 767 736 1519 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-10-5-767words.txt 3 10 5 767 736 1519
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It compiles how-we-built-it/orbit_ils.c, writes the group files again and compares them with the files in how-we-built-it/, reruns the 4 steps of the search (each step after the first starts from the code the step before wrote, and the sha256 of each of those codes is checked), and compares the code of the last step with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; macOS 27.2.1 arm64, Apple clang 21.0.0, Python 3.15.2; 52.6 CPU seconds in all, compiling and writing the group files included):

```
group file equals how-we-built-it/spec-step1.txt
group file equals how-we-built-it/spec-step2.txt
group file equals how-we-built-it/spec-step3.txt
== step 1
L=13 N=472392 d=5 maxsize=1000000 gens=2 seed=1 iters=8000
orbits: 43866, of size <= 1000000: 43866 (472392 points)
admissible orbits: 3348 (26460 points)
candidates=3348 ball(d-1)=8628 mode=pairwise
algorithm=tabu+drop
target reached at it=2964
done: best=738 words=738
step 1 code: 738 words, sha256 0beedddad12d9a403dcae9103eacc89ba0514030753eb2d9cc9394132c612e6d
== step 2
L=13 N=472392 d=5 maxsize=1000000 gens=2 seed=1 iters=40000
orbits: 123930, of size <= 1000000: 123930 (472392 points)
admissible orbits: 33048 (119556 points)
candidates=33048 ball(d-1)=8628 mode=pairwise
algorithm=tabu+drop
init: 738 words read, 0 not in a candidate orbit, start code 738 words in 247 orbits
it=20000 cur=742 best=756 (at 11257) restarts=1
it=40000 cur=743 best=764 (at 27378) restarts=2
done: best=764 words=764
step 2 code: 764 words, sha256 77f8ab3b44d58495e10ce44146c67bb2e712ab050e422682bbce4767126bac8d
== step 3
L=13 N=472392 d=5 maxsize=1000000 gens=1 seed=1 iters=40000
orbits: 240570, of size <= 1000000: 240570 (472392 points)
admissible orbits: 131220 (253692 points)
candidates=131220 ball(d-1)=8628 mode=ball
algorithm=tabu+drop
init: 764 words read, 0 not in a candidate orbit, start code 764 words in 428 orbits
it=20000 cur=765 best=765 (at 14322) restarts=4
it=40000 cur=765 best=765 (at 14322) restarts=8
done: best=765 words=765
step 3 code: 765 words, sha256 c8a6977269b68eed35d49c8ab2f4894b521b9352709535f4ca4f0513c1e66dea
== step 4
L=13 N=472392 d=5 maxsize=1000000 gens=1 seed=1 iters=40000
orbits: 240570, of size <= 1000000: 240570 (472392 points)
admissible orbits: 131220 (253692 points)
candidates=131220 ball(d-1)=8628 mode=ball
algorithm=tabu+drop
init: 765 words read, 0 not in a candidate orbit, start code 765 words in 429 orbits
it=20000 cur=765 best=767 (at 11299) restarts=4
it=40000 cur=765 best=767 (at 11299) restarts=9
done: best=767 words=767
CPU seconds of all steps (user+system): 52.6
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
