# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
n = 25, d = 6, w = 11, words read: 8905
pairs checked: 39645060 (all of them)
distance distribution: 6:679730 8:2790143 10:8261604 12:12415460 14:9941195 16:4471552 18:976132 20:107567 22:1677
minimum distance: 6
table lower bound 8867, upper bound 24630, size 8905: margin over the lower bound 38
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 7 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-25-6-11-8905words.txt 25 6 11 8905 8867 24630 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
python3 verify-it-yourself/planted_bugs.py object/A-25-6-11-8905words.txt 25 6 11 8905 8867 24630
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

No one-command rebuild is provided. how-we-built-it/ holds the programs that found the object (orbit searches groupils.cpp and groupilsx.cpp, ruin and recreate rr.cpp, one-orbit refill orbrefill.cpp, exchange search pwalk3.cpp, the headers cwlib.hpp and cwlib64.hpp, the two group files and the orbit list of step 6) and how-we-built-it/COMMANDS.md lists each step with its command, random seed and the sha256 of its output. The start codes and intermediate files are not included, and no end-to-end replay was run; COMMANDS.md says which steps a replay is not guaranteed to reproduce.
