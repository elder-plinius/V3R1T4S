# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a
n = 24, d = 4, w = 5, words read: 1928
pairs checked: 1857628 (all of them)
distance distribution: 4:82933 6:416169 8:850875 10:507651
minimum distance: 4
table lower bound 1926, upper bound 2011, size 1928: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-24-4-5-1928words.txt 24 4 5 1928 1926 2011 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a
python3 verify-it-yourself/planted_bugs.py object/A-24-4-5-1928words.txt 24 4 5 1928 1926 2011
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound used (here the Johnson bound), expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, Python 3.10 or later and GCC with libstdc++ (`CXX` may name another g++). It downloads the 7800-word A(25,4,6) code and checks its sha256, compiles the three replay programs, replays the A(25,4,6) search (1696699 iterations), shortens, runs the five exchanges, replays the independent-set walk (438390 iterations) and the fixed-size search (300088 iterations of thread 0), deletes the minimum cover, checks each stage's output against its recorded sha256 and compares the last output with the object byte for byte. Output of one replay:

```
fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 matches)
stage 1 last improvement: NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847
stage 1 output sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
s24.txt 1900 distinct 1900
stage 2 output sha256 6595c04f9aea628b52f0086b2da17ef5cba7986dce52a79470c574f2b2ce15e6
no move at 1905 iter 5 time 1.7012732028961182
wrote s24aug.txt 1905
stage 3 output sha256 cb3084ecd0d3777c3dd180db90f691f05ddeb0d7ac60b25601f272d0d1904345
stage 4: tid 0 iter 438390 best 1915 final 1915 tight 44 free 0 swaps 297385 imp 10 perts 4 bad 0
stage 4 output sha256 66efad3f2de838cc271d62a069d98e3ac2401f7bdb60c9b6425b5c720404aa9e
stage 5 last improvement: bestconf 7 tid 0 iter 300088 swaps 300087
stage 5 output sha256 fce9fa3936853a5cff418ed1e0d2a5ad3f4763fcd90815d78fe43979fb407b6c
input 1935 conflict_edges 7 cover 7 [30, 143, 198, 896, 1017, 1618, 1926] validout 1928
output equals the object file byte for byte (sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the original commands and how the replay differs from them; how-we-built-it/logs/ holds the original logs and the output of a replay.
