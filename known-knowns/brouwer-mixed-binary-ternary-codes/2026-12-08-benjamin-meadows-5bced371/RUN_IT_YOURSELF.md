# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 5bced371de9179b93be1883fc09b644d4bee06b62ef364238aff359719367916
m = 4 binary places, n = 10 ternary places, d = 7, words read: 108
pairs checked: 5778 of 5778 (all of them)
distance distribution: 7:1890 8:1458 9:108 10:1080 11:1134 13:108
minimum distance: 7
deletion test (no two words equal after deleting any 6 places): holds
table lower bound 86, upper bound 224, size 108: margin over the lower bound 22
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
python3 verify-it-yourself/check_mixed.py object/N-4-10-7-108words.txt 4 10 7 108 86 224 5bced371de9179b93be1883fc09b644d4bee06b62ef364238aff359719367916
python3 verify-it-yourself/planted_bugs_mixed.py object/N-4-10-7-108words.txt 4 10 7 108 86 224
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3 with numpy and networkx. It compiles how-we-built-it/orbit_ils.c, writes the two group files again and compares them with the files in how-we-built-it/, reruns steps A to J (each step works on the code the step before wrote, and the sha256 of every intermediate code is checked), and compares the code of the last step with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5 and networkx 3.7; 1825.1 CPU seconds in all, compiling included):

```
== step A
group file equals how-we-built-it/spec-stepA.txt
L=13 N=1594323 d=7 maxsize=1000000 gens=2 seed=1 iters=40000
orbits: 177147, of size <= 1000000: 177147 (1594323 points)
admissible orbits: 177147 (1594323 points)
candidates=177147 ball(d-1)=165075 mode=pairwise
algorithm=tabu+drop
target reached at it=3722
done: best=162 words=162
step A code: 162 words, sha256 be5e8a67c9252d7876cc9959c6c4d79238b841ba0ad4c3a51ea776b243f6432c
== step B
162 -> stepB.txt
step B code: 162 words, sha256 fce49e47c7dc22ef0cb32485490f77537803a3f52e4a4e0d09bc84fb02a2cb25
== step C
group file equals how-we-built-it/spec-stepC.txt
== step D
L=14 N=2125764 d=7 maxsize=1000000 gens=1 seed=1 iters=20000
orbits: 708588, of size <= 1000000: 708588 (2125764 points)
admissible orbits: 708588 (2125764 points)
candidates=708588 ball(d-1)=175044 mode=pairwise
algorithm=tabu+drop
init: 162 words read, 0 not in a candidate orbit, start code 162 words in 54 orbits
target reached at it=6141
done: best=165 words=165
step D code: 165 words, sha256 fd8f0e9afce97eaad0b1bb7a78aa07647d5d24d3211712768852ba7f6afd5ade
== step E
free points: 3
max addable set: 3
wrote 168
step E code: 168 words, sha256 e9aebffa4e0ddacc73bb36cd5f7c457443589f418b60a59d3438d30c04c20594
== step F
L=14 N=2125764 d=7 maxsize=1000000 gens=0 seed=1 iters=20000
orbits: 2125764, of size <= 1000000: 2125764 (2125764 points)
admissible orbits: 2125764 (2125764 points)
candidates=2125764 ball(d-1)=175044 mode=ball
algorithm=tabu+drop
init: 168 words read, 0 not in a candidate orbit, start code 168 words in 168 orbits
it=20000 cur=162 best=171 (at 6) restarts=4
done: best=171 words=171
step F code: 171 words, sha256 340f76a85e065ea1164028dcc0c9a9a0f68287dbaf1656fd3ffd0bf8b99ce5df
== step G
117 words written to stepG.txt
step G code: 117 words, sha256 4846f772d9a89b053f7d8e46f92c9813c89cfcf1e74f36cdb3058f04201acb89
== step H
L=14 N=1417176 d=7 maxsize=1000000 gens=0 seed=1 iters=20000
orbits: 1417176, of size <= 1000000: 1417176 (1417176 points)
admissible orbits: 1417176 (1417176 points)
candidates=1417176 ball(d-1)=138168 mode=ball
algorithm=tabu+drop
init: 117 words read, 0 not in a candidate orbit, start code 117 words in 117 orbits
it=20000 cur=117 best=126 (at 593) restarts=4
done: best=126 words=126
step H code: 126 words, sha256 d3d1408e76b62484ea73aeca623a3aec125f8e2301a81556d1ceda000ad5840a
== step I
99 words written to stepI.txt
step I code: 99 words, sha256 046ce43df80bcd8e439f63632bfc558261daa003f550453ed9cf29fc2cf31c90
== step J
free points: 9
max addable set: 9
wrote 108
step J code: 108 words, sha256 bce80e7191a824e8de47bbe07193da419eaaaf5d8748aa9947b9f35afb98a8bf
CPU seconds of all steps (user+system): 1825.1
step J output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the program, the helper scripts and the exact commands; how-we-built-it/logs/ holds the original run logs and the output of a replay.
