# Offline reproduction

Use Python 3.10 or later and a C++17 compiler named c++. From this directory run

```sh
sh verify-it-yourself/run_checks.sh
```

The last line must be PASS. The check reads the object, verifies its explicit set and period, compiles both programs, exhausts the row in disjoint blocks of 1,048,576, and tests the 400 controls plus the first maximising assignment. The original sweep used blocks of 262,144. Neither program stops a game on a guessed bound. A timeout, memory error or overflow is a failed check.

Rebuild the full object without reading it. Each comparison should exit successfully.

```sh
python3 -B how-we-built-it/rebuild.py window > window.txt
cmp window.txt object/A389690_27.txt
python3 -B how-we-built-it/rebuild.py replay > replay.txt
cmp replay.txt object/A389690_27.txt
```

For the earlier maxima from 1 through 26 and the row 23 and 26 histogram checks, run

```sh
python3 -B how-we-built-it/rebuild.py window --earlier
python3 -B how-we-built-it/rebuild.py replay --earlier
```

Each line of how-we-built-it/earlier.txt is n, earlier maximum and either a dash or the SHA-256 of the increasing positive count rows including a final newline. Public sources are the OEIS table to 22, V3R1T4S PRs [781](https://github.com/elder-plinius/V3R1T4S/pull/781) and [859](https://github.com/elder-plinius/V3R1T4S/pull/859) for 23–25 and [1515](https://github.com/elder-plinius/V3R1T4S/pull/1515) for 26. The window and replay programs extend the two separately authored programs in the last draft. The earlier witness with lower mask 10048978 gains the additional move 27 in the present object. The other earlier maximiser has lower mask 31281558.

For the independent assignment comparison on every lower mask and the deliberate swap on a four-set example, run

```sh
c++ -std=c++17 -O3 how-we-built-it/check_labels.cpp -o labels
./labels tiny
if ./labels swapped; then exit 1; else test "$?" -eq 1; fi
./labels full
c++ -std=c++17 -O3 how-we-built-it/repeat.cpp -o repeat
./repeat
```

The swapped case must report equal counts and two mismatches. The full pass must report zero mismatches. Run the exact fixed diagnostic separately with `python3 -B how-we-built-it/control_check.py`. Its result belongs to the extra screening condition in PREREG.md. No sampling claim is made. The full enumeration decides the maximum.

Each program accepts n, lo and hi. Include n, and include each d from 1 through n−1 iff bit d−1 of the mask is set. Process lo inclusively to hi exclusively. Output is n, lo, hi, number processed, maximum period, least mask attaining it and multiplicity. The remaining lines are increasing period and positive count pairs.
