# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f
n = 25, d = 6, w = 9, words read: 4308
pairs checked: 9277278 (all of them)
distance distribution: 6:272498 8:960598 10:2554055 12:3039050 14:1876135 16:522547 18:52395
minimum distance: 6
table lower bound 4260, upper bound 12620, size 4308: margin over the lower bound 48
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 10) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-25-6-9-4308words.txt 25 6 9 4308 4260 12620 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f
python3 verify-it-yourself/planted_bugs.py object/A-25-6-9-4308words.txt 25 6 9 4308 4260 12620
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

or, with a local copy of the hosted start code, `sh how-we-built-it/rebuild.sh /path/to/a25.6.9.4260H`. Needs a C++17 compiler with threads, Python 3 and (without the argument) curl and network access; 3 threads and about 1.4 GB of memory for stage 1, then one core for stages 2 and 3. It downloads https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H, the table's 4260-word code for this cell (not included in this package), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, compiles the two programs, runs stage 1 (the orbit search), stage 2 (fill, then ruin and recreate, reading stage 1's output file) and stage 3 (the same program with another seed, reading stage 2's output file), checks the sha256 of each stage's output file, and compares the last output file with the object byte for byte (the object is that output file, header line included). If the hosted file has been changed or removed since, its sha256 check fails and the script stops; the sha256 to expect is in how-we-built-it/COMMANDS.md.

To check where the start code comes from (no compiler needed), download https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5760H and https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H and run `python3 how-we-built-it/shorten.py a26.6.9.5760H a25.6.9.4260H 25`; the third line of its output should read `shortened code equals it as a set: True; in the same order: True` (how-we-built-it/logs/start-code-as-shortening.txt).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64 (g++ 13.3.0, Python 3.12.3); 269m11.780000s user and 3m22.790000s system CPU, 16354.6 CPU seconds, compiling included; the progress lines printed every chunk or every 100 rounds are left out here, they are in the log):

```
started 2026-12-24T03:41:38Z
hosted file sha256 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f
a25.6.9.4260H: 4260 words of length 25
start file sha256 31b93d0efe7beef7366c090729e2b5140f0f36a2a88d02613b8930ab9f5affc6, the 4260-word code as 0/1 rows
== stage 1: orb3, group of the 25 translations (g25.txt), random seed 3003, 3 threads
cell n 25 d 6 w 9 group @scan/gens/25.6.9/g25.txt order 25
orbits 81719
  size 25: 81719 orbits, 80615 self-compatible
start code 4260 words; full orbits inside it: 168 (4200 words)
graph V 80615 E 175621340 degree min 4003 mean 4357.0 max 4446
incumbent invariant code: 168 full orbits + 0 short-orbit words = 4200
IMPROVE thread 0 chunk 0 orbits 168 words 4200 (short-orbit words 0)
IMPROVE thread 2 chunk 0 orbits 168 words 4200 (short-orbit words 0)
IMPROVE thread 1 chunk 0 orbits 144 words 3600 (short-orbit words 0)
IMPROVE thread 0 chunk 1 orbits 170 words 4250 (short-orbit words 0)
IMPROVE thread 1 chunk 1 orbits 147 words 3675 (short-orbit words 0)
IMPROVE thread 1 chunk 2 orbits 149 words 3725 (short-orbit words 0)
THREAD 0 start smith best orbits 170 words 4250
THREAD 1 start scratch best orbits 149 words 3725
THREAD 2 start smith best orbits 168 words 4200
RESULT cell 25 6 9 group @scan/gens/25.6.9/g25.txt order 25 incumbent 168 best thread 0 orbits 170 words 4250
after stage 1, 2026-12-24T03:51:49Z; times:
0m0.000000s 0m0.000000s
18m28.260000s 0m24.730000s
stage 1 output sha256 d2eaf6a4247f8feea41410a96dc5cdc972aee012dc62f4c9b7991ae0470978ed, the 4250-word code
== stage 2: rr, random seed 5305, 1301 rounds
start M 4250 ball 4465 blocker hash
fill: 150 free words, added 15, M 4265
IMPROVE round 0 M 4265
IMPROVE round 2 M 4267
IMPROVE round 3 M 4268
IMPROVE round 4 M 4269
IMPROVE round 5 M 4270
IMPROVE round 7 M 4272
IMPROVE round 10 M 4273
IMPROVE round 11 M 4274
IMPROVE round 12 M 4275
IMPROVE round 15 M 4276
IMPROVE round 16 M 4277
IMPROVE round 17 M 4278
IMPROVE round 19 M 4279
IMPROVE round 22 M 4280
IMPROVE round 25 M 4281
IMPROVE round 30 M 4282
IMPROVE round 37 M 4283
IMPROVE round 46 M 4284
IMPROVE round 56 M 4285
IMPROVE round 82 M 4286
IMPROVE round 86 M 4287
IMPROVE round 102 M 4288
IMPROVE round 285 M 4289
IMPROVE round 325 M 4290
IMPROVE round 334 M 4291
IMPROVE round 395 M 4292
IMPROVE round 415 M 4293
IMPROVE round 484 M 4294
IMPROVE round 530 M 4295
IMPROVE round 1100 M 4296
IMPROVE round 1101 M 4297
IMPROVE round 1227 M 4298
IMPROVE round 1301 M 4299
RESULT start 4250 best 4299 rounds 1301
after stage 2, 2026-12-24T04:05:54Z; times:
0m0.000000s 0m0.000000s
32m18.290000s 0m28.140000s
stage 2 output sha256 c8c7c5a0aae1293e02f134868a78c06ba88c9f4f3bd5d1d825350e5bd6ea5220, the 4299-word code
== stage 3: rr, random seed 7301, 19359 rounds
start M 4299 ball 4465 blocker hash
fill: 0 free words, added 0, M 4299
IMPROVE round 470 M 4300
IMPROVE round 622 M 4301
IMPROVE round 1082 M 4302
IMPROVE round 1357 M 4303
IMPROVE round 3626 M 4304
IMPROVE round 5841 M 4305
IMPROVE round 6917 M 4306
IMPROVE round 13567 M 4307
IMPROVE round 19359 M 4308
RESULT start 4299 best 4308 rounds 19359
after stage 3, 2026-12-24T08:32:43Z; times:
0m0.000000s 0m0.000000s
269m11.780000s 3m22.790000s
stage 3 output sha256 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f, the 4308-word code
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code and its parent, the choice of group, the programs and the exact commands of the three stages; how-we-built-it/logs/ holds the logs of the original runs, the output of how-we-built-it/structure.py and how-we-built-it/shorten.py on the start code and the output of the rebuild above.
