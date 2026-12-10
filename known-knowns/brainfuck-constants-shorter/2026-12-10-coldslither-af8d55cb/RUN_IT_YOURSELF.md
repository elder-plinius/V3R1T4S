# Run it yourself

From this folder, in a fresh shell with python3 and cc on PATH:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output ends with:

```
CHECK PASS
10 LOOP
PASS
```

What it does: `check.py` reads `object/certificate.json` and `the-record-we-beat/cells.tsv`, runs every
witness through its own interpreter, checks each bar against the record, checks the ten cap hitters are
recorded non-halting, and checks the bucket partition. Then `run_checks.sh` compiles
`how-we-built-it/exact_t.c` and re-decides the ten cap hitters from `how-we-built-it/cap_L10.txt`,
expecting ten LOOP, zero HALT, zero UNRES.

To rebuild the enumeration itself (about three seconds):

```sh
cc -O2 -o enum_sound how-we-built-it/enum_sound.c
CAPLOG=cap.txt ./enum_sound 10 wrap 2000000
```

Expected header: `programs 2067601 halt 815209 cap 10 loop_state 205758 loop_front 52860 left_illegal
993764 left_unavail 0 maxreal 3112 maxreal_halt 10`. The cap file must have ten lines.
