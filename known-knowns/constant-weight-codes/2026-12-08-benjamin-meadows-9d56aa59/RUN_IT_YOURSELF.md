# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the cell (bar 89, see README.md; upper bound 93)
file sha256 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1
n = 75, d = 14, w = 8, words read: 90
pairs checked: 4005 (all of them)
distance distribution: 14:3136 16:869
minimum distance: 14
bar to beat 89, table upper bound 93, size 90: margin over the bar 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-75-14-8-90words.txt 75 14 8 90 89 93 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1
python3 verify-it-yourself/planted_bugs.py object/A-75-14-8-90words.txt 75 14 8 90 89 93
```

check_cw.py arguments: code file, n, d, w, claimed size, bar to beat (89, see README.md), table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3. It builds the 89-word start code with how-we-built-it/w8starts.py and checks its sha256 (456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a), compiles how-we-built-it/ppsearch.c, replays the tabu step (random seed 51) and compares the result with the object byte for byte. Output of one replay (how-we-built-it/logs/rebuild-run.log; Linux x86-64, gcc 14.2, Python 3.13; 9.5 CPU seconds in all, compiling and building the start code included):

```
compiler: cc (Debian 14.2.0-19) 14.2.0; Python 3.13.5; Linux x86_64
start code sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a (89 words)
ppsearch n=75 w=8 mode=tabu seed=51 start=start.txt
start size 89, target 90
iter 272231: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
final: least cost (clashing position pairs) at size 90 was 0
CPU seconds of all steps (user+system): 9.5
search output equals the object (without its first line), byte for byte
PASS
```

A replay on macOS arm64 (Apple clang 21.0, Python 3.15) printed the same lines apart from the first line (compiler, Python and system) and the CPU time (1.7 seconds): how-we-built-it/logs/rebuild-run-macos.log.

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands; how-we-built-it/logs/ holds the output of the two replays.
