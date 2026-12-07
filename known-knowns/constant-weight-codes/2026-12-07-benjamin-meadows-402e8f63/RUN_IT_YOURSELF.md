# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the cell (bar 89, see README.md; upper bound 95)
file sha256 402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6
n = 76, d = 14, w = 8, words read: 90
pairs checked: 4005 (all of them)
distance distribution: 14:3126 16:879
minimum distance: 14
bar to beat 89, table upper bound 95, size 90: margin over the bar 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 2, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-76-14-8-90words.txt 76 14 8 90 89 95 402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6
python3 verify-it-yourself/planted_bugs.py object/A-76-14-8-90words.txt 76 14 8 90 89 95
```

check_cw.py arguments: code file, n, d, w, claimed size, bar to beat (89, see README.md), table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It builds the 89-word start code with how-we-built-it/ag29_start.py and checks its sha256 (c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50), compiles how-we-built-it/cwcsearch.c, replays the exchange step and the tabu step (random seed 4) and compares the result with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; Linux x86-64, gcc 14.2, Python 3.13; 103.8 CPU seconds in all, compiling and building the start code included):

```
start code sha256 c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50 (89 words)
cwcsearch NW=2 n=76 d=14 w=8 mode=exchange seed=4 start=start.txt
start size 89
span dimension 75
span dimension 75 > --span-maxdim 24: span/coset enumeration skipped
one-swap neighbours: 48416 new pool words
pool size 48416
round 0: no exchange applies
final size 89 (start 89) written to s2.txt
cwcsearch NW=2 n=76 d=14 w=8 mode=tabu seed=4 start=s2.txt
start size 89, target 90
iter 1000000: size 90 conflicts 3 (best 1 at this size)
iter 2000000: size 90 conflicts 2 (best 1 at this size)
iter 2047637: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
CPU seconds of all steps (user+system): 103.8
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands; how-we-built-it/logs/ holds the logs of the original run and the output of a replay.
