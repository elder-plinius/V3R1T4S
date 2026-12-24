# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79
n = 25, d = 6, w = 11, words read: 8867
pairs checked: 39307411 (all of them)
distance distribution: 6:677729 8:2761755 10:8202834 12:12291176 14:9860051 16:4437352 18:966712 20:108358 22:1444
minimum distance: 6
table lower bound 8817, upper bound 24630, size 8867: margin over the lower bound 50
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-25-6-11-8867words.txt 25 6 11 8867 8817 24630 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79
python3 verify-it-yourself/planted_bugs.py object/A-25-6-11-8867words.txt 25 6 11 8867 8817 24630
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

or, with a local copy of the hosted start code, `sh how-we-built-it/rebuild.sh /path/to/a25.6.11.8817H`. Needs a C++17 compiler with threads, Python 3 and (without the argument) curl and network access; 3 threads for stage 1 (in the run below it took 4m41.210000s user CPU time with compiling), then one core. It downloads https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H, the table's 8817-word code of Warren Smith (not included in this package), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, compiles the two programs, runs stage 1 (the orbit search), stage 2 (fill, then ruin and recreate, reading stage 1's output file) and stage 3 (ruin and recreate again, reading stage 2's output file), checks the sha256 of each stage's output file, and compares the last output file with the object byte for byte (the object is that output file, header line included). If the hosted file has been changed or removed since, its sha256 check fails and the script stops; the sha256 to expect is in how-we-built-it/COMMANDS.md.

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64 (g++ 14.2.0, Python 3.13.5); 208m32.560000s user and 0m0.490000s system CPU, 12513.0 CPU seconds, compiling included; the progress lines printed every chunk or every 100 rounds are left out here, they are in the log):

```
started 2026-12-24T03:37:08Z
hosted file sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df
a25.6.11.8817H: 8817 words of length 25
start file sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, the 8817-word code as 0/1 rows
== stage 1: orb2, group T,L,Q,B (order 625), random seed 1001, 3 threads
cell n 25 d 6 w 11 group T,L,Q,B order 625
orbits 7176
  size 25: 6 orbits, 0 self-compatible
  size 125: 48 orbits, 0 self-compatible
  size 625: 7122 orbits, 4830 self-compatible
start code 8817 words; full orbits inside it: 3 (1875 words)
graph V 4830 E 6145610 degree min 1931 mean 2544.8 max 2805
incumbent invariant code: 3 full orbits + 0 short-orbit words = 1875
IMPROVE thread 1 chunk 0 orbits 13 words 8125 (short-orbit words 0)
IMPROVE thread 2 chunk 0 orbits 13 words 8125 (short-orbit words 0)
IMPROVE thread 0 chunk 0 orbits 13 words 8125 (short-orbit words 0)
THREAD 0 start smith best orbits 13 words 8125
THREAD 1 start scratch best orbits 13 words 8125
THREAD 2 start smith best orbits 13 words 8125
RESULT cell 25 6 11 group T,L,Q,B order 625 incumbent 3 best thread 0 orbits 13 words 8125
after stage 1, 2026-12-24T03:41:50Z; times:
0m0.000000s 0m0.000000s
4m41.210000s 0m0.290000s
stage 1 output sha256 df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f, the 8125-word code
== stage 2: rr, random seed 5101, 1310 rounds
start M 8125 ball 5160 blocker hash
fill: 28400 free words, added 681, M 8806
IMPROVE round 0 M 8806
IMPROVE round 1 M 8808
IMPROVE round 4 M 8809
IMPROVE round 11 M 8811
IMPROVE round 12 M 8814
IMPROVE round 15 M 8815
IMPROVE round 25 M 8816
IMPROVE round 31 M 8817
IMPROVE round 42 M 8818
IMPROVE round 43 M 8819
IMPROVE round 46 M 8820
IMPROVE round 66 M 8821
IMPROVE round 97 M 8822
IMPROVE round 115 M 8823
IMPROVE round 140 M 8824
IMPROVE round 153 M 8825
IMPROVE round 181 M 8826
IMPROVE round 222 M 8827
IMPROVE round 262 M 8828
IMPROVE round 312 M 8829
IMPROVE round 323 M 8830
IMPROVE round 345 M 8831
IMPROVE round 405 M 8832
IMPROVE round 444 M 8833
IMPROVE round 571 M 8834
IMPROVE round 628 M 8835
IMPROVE round 785 M 8836
IMPROVE round 790 M 8837
IMPROVE round 892 M 8838
IMPROVE round 1014 M 8839
IMPROVE round 1133 M 8840
IMPROVE round 1172 M 8841
IMPROVE round 1174 M 8842
IMPROVE round 1219 M 8843
IMPROVE round 1227 M 8844
IMPROVE round 1241 M 8845
IMPROVE round 1281 M 8846
IMPROVE round 1310 M 8847
RESULT start 8125 best 8847 rounds 1310
after stage 2, 2026-12-24T04:05:40Z; times:
0m0.000000s 0m0.000000s
24m30.020000s 0m0.390000s
stage 2 output sha256 d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0, the 8847-word code
== stage 3: rr, random seed 7101, 12654 rounds
start M 8847 ball 5160 blocker hash
fill: 0 free words, added 0, M 8847
IMPROVE round 79 M 8848
IMPROVE round 95 M 8849
IMPROVE round 158 M 8850
IMPROVE round 777 M 8851
IMPROVE round 843 M 8852
IMPROVE round 935 M 8853
IMPROVE round 1213 M 8854
IMPROVE round 1902 M 8855
IMPROVE round 3233 M 8856
IMPROVE round 3555 M 8857
IMPROVE round 3606 M 8858
IMPROVE round 4009 M 8859
IMPROVE round 4032 M 8860
IMPROVE round 4509 M 8861
IMPROVE round 5543 M 8862
IMPROVE round 5612 M 8863
IMPROVE round 7212 M 8864
IMPROVE round 7512 M 8865
IMPROVE round 10877 M 8866
IMPROVE round 12654 M 8867
RESULT start 8847 best 8867 rounds 12654
after stage 3, 2026-12-24T07:44:48Z; times:
0m0.000000s 0m0.010000s
208m32.560000s 0m0.490000s
stage 3 output sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79, the 8867-word code
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the choice of group, the programs and the exact commands of the three stages; how-we-built-it/logs/ holds the logs of the original runs, the output of how-we-built-it/structure.py on the start code and the output of the rebuild above.
