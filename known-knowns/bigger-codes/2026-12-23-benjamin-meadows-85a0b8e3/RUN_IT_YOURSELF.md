# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4
n = 26, d = 6, w = 11, words read: 13926
pairs checked: 96959775 (all of them)
distance distribution: 6:1200717 8:5397014 10:17457171 12:29331096 14:26169050 16:13612835 18:3353607 20:422033 22:16252
minimum distance: 6
table lower bound 13887, upper bound 42017, size 13926: margin over the lower bound 39
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-6-11-13926words.txt 26 6 11 13926 13887 42017 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-13926words.txt 26 6 11 13926 13887 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

or, with a local copy of the hosted start code, `sh how-we-built-it/rebuild.sh /path/to/a26.6.11.13887H`. Needs a C++17 compiler with threads, Python 3 and (without the argument) curl and network access; one core. It downloads https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H, the table's 13887-word code of Warren Smith (not included in this package), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, compiles the two programs, runs stage 1 (the orbit search) and stage 2 (fill, then ruin and recreate, reading stage 1's output file), checks the sha256 of each stage's output file, and compares the last output file with the object byte for byte (the object is that output file, header line included). If the hosted file has been changed or removed since, its sha256 check fails and the script stops; the sha256 to expect is in how-we-built-it/COMMANDS.md.

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64 (g++ 14.2.0, Python 3.13.5); 282m25.870000s user and 0m2.190000s system CPU, 16948.1 CPU seconds, compiling included; the progress lines printed every chunk or every 100 rounds are left out here, they are in the log):

```
started 2026-12-23T09:55:15Z
hosted file sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422
a26.6.11.13887H: 13887 words of length 26
start file sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, the 13887-word code as 0/1 rows
== stage 1: orb, group T,L,Q,B (order 625), random seed 11, one thread, one chunk
group T,L,Q,B order 625
orbits 12464
  size 5: 2 orbits, 2 self-compatible
  size 25: 6 orbits, 0 self-compatible
  size 125: 118 orbits, 10 self-compatible
  size 625: 12338 orbits, 7820 self-compatible
start code 13887 words; full orbits inside it: 15 (9375 words)
graph V 7820 E 11310700 degree min 2320 mean 2892.8 max 3304
incumbent invariant code: 15 full orbits + 10 short-orbit words = 9385
IMPROVE thread 0 chunk 0 orbits 21 words 13135 (short-orbit words 10)
RESULT group T,L,Q,B order 625 incumbent 15 best orbits 21
after stage 1, 2026-12-23T09:58:35Z; times:
0m0.000000s 0m0.000000s
3m18.070000s 0m0.440000s
stage 1 output sha256 21023fd0370341792ec38b70e4b0245bb7ebc9ade1160eafb7e1af77f6d15938, the 13135-word code
== stage 2: rr, random seed 202, 16067 rounds
start M 13135 ball 5941 blocker hash
fill: 13750 free words, added 719, M 13854
IMPROVE round 0 M 13854
IMPROVE round 19 M 13857
IMPROVE round 31 M 13861
IMPROVE round 45 M 13863
IMPROVE round 49 M 13875
IMPROVE round 61 M 13877
IMPROVE round 78 M 13878
IMPROVE round 85 M 13879
IMPROVE round 93 M 13889
IMPROVE round 110 M 13893
IMPROVE round 115 M 13894
IMPROVE round 136 M 13895
IMPROVE round 170 M 13896
IMPROVE round 182 M 13897
IMPROVE round 241 M 13898
IMPROVE round 367 M 13899
IMPROVE round 369 M 13900
IMPROVE round 396 M 13901
IMPROVE round 434 M 13902
IMPROVE round 456 M 13904
IMPROVE round 462 M 13905
IMPROVE round 549 M 13906
IMPROVE round 611 M 13907
IMPROVE round 783 M 13908
IMPROVE round 889 M 13909
IMPROVE round 944 M 13910
IMPROVE round 1088 M 13911
IMPROVE round 1311 M 13912
IMPROVE round 1362 M 13913
IMPROVE round 1960 M 13914
IMPROVE round 2480 M 13915
IMPROVE round 3114 M 13916
IMPROVE round 3208 M 13917
IMPROVE round 3283 M 13918
IMPROVE round 3927 M 13919
IMPROVE round 4045 M 13920
IMPROVE round 5566 M 13921
IMPROVE round 6571 M 13922
IMPROVE round 7431 M 13923
IMPROVE round 8842 M 13924
IMPROVE round 9484 M 13925
IMPROVE round 16067 M 13926
RESULT start 13135 best 13926 rounds 16067
after stage 2, 2026-12-23T15:55:53Z; times:
0m0.000000s 0m0.000000s
282m25.870000s 0m2.190000s
stage 2 output sha256 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4, the 13926-word code
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the choice of group, the programs and the exact commands of the two stages; how-we-built-it/logs/ holds the logs of the original runs, the output of how-we-built-it/structure.py on the start code and the output of the rebuild above.
