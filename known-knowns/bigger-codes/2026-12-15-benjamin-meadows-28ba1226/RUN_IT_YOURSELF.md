# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b
n = 25, d = 4, w = 6, words read: 7956
pairs checked: 31644990 (all of them)
distance distribution: 4:510010 6:3402407 8:10430823 10:12441788 12:4859962
minimum distance: 4
table lower bound 7954, upper bound 8379, size 7956: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 6) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 4, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 2 is against the table's lower bound 7954 (label Ali), the value run_checks.sh passes to the checker. The table prints no upper bound for this cell; the value 8379 passed as the upper bound is the Johnson bound floor(25/6 floor(24/5 floor(23/4 floor(22/3 floor(21/2))))). The largest claim on this cell in this repository before this one, pull request #1394, has 7954 words.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-25-4-6-7956words.txt 25 4 6 7956 7954 8379 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b
python3 verify-it-yourself/planted_bugs.py object/A-25-4-6-7956words.txt 25 4 6 7956 7954 8379
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler, Python 3 and curl; one core. It downloads https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H (or reads a local copy given as the first argument: that file, or any file with the same 7954 words as hexadecimal numbers one per line, such as the object of pull request #1394), decodes it and checks it by sha256 (3a07b4c81e3e41a58d729533b6bdf4942b7b693186a7bad7407e7dad33572f4f after decoding), checks how-we-built-it/start-own-7891words.txt, and replays the four steps of how-we-built-it/COMMANDS.md, checking each intermediate file by sha256 and the final output against the object byte for byte. The run in how-we-built-it/logs/rebuild-run.log (Linux x86-64, g++ 13.3.0, nice 5) took 20.6 CPU seconds for the program and the compiler, from 2026-12-15T01:28:16Z to 2026-12-15T01:28:38Z (UTC). Its last lines:

```
finished 2026-12-15T01:28:38Z
step 4 output equals the object, byte for byte (sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the programs and the exact commands of all four steps; how-we-built-it/logs/ holds the logs of the two original search runs (original-*.err) and the output of the rebuild above.
