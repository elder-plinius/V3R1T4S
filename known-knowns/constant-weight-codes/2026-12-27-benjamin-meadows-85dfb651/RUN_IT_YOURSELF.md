# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
n = 19, d = 4, w = 7, words read: 3327
pairs checked: 5532801 (all of them)
distance distribution: 4:180894 6:803141 8:1945302 10:1797727 12:719405 14:86332
minimum distance: 4
table lower bound 3317, upper bound 3876, size 3327: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 5, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

About 1 second on a laptop. The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-19-4-7-3327words.txt 19 4 7 3327 3317 3876 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
python3 verify-it-yourself/planted_bugs.py object/A-19-4-7-3327words.txt 19 4 7 3327 3317 3876
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound, expected sha256 (optional). The table shows no upper bound for this cell; 3876 is the recursive Johnson bound.

## Rebuild the object

```sh
sh how-we-built-it/rebuild.sh            # downloads https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H
sh how-we-built-it/rebuild.sh FILE       # or uses a local copy of that file
```

Needs a C++17 compiler (`CXX`, default `c++`), curl (unless a local copy is given) and Python 3. The script checks the sha256 of Porto's hosted code (821776af...) and of its 0/1 rows (718b4764...), compiles rr.cpp, runs it with random seed 202 for 23 rounds and compares the output with the object: every word line byte for byte, and the header line with only `--rounds 1000000000` changed to `--rounds 23`. Last line: PASS or FAIL. Expected rr output:

```
start M 3312 ball 85 blocker hash
IMPROVE round 2 M 3313
IMPROVE round 3 M 3319
IMPROVE round 8 M 3320
IMPROVE round 9 M 3322
IMPROVE round 15 M 3324
IMPROVE round 18 M 3325
IMPROVE round 22 M 3326
IMPROVE round 23 M 3327
RESULT start 3312 best 3327 rounds 23
```

One core; the run in how-we-built-it/logs/rebuild-run.log used 15.2 s of user CPU time (plus 1.3 s system), compiling included. To repeat the original command itself, which writes a file identical to the object byte for byte (how-we-built-it/logs/replay-of-original-command.log), see how-we-built-it/COMMANDS.md.
