# Receipts (real output)

Runs of 2026-12-21, after the review fixes, on a 28-core Apple M3 Ultra (macOS on arm64, Apple clang 21.0.0); several of the runs were going at the same time. Each block is real output; the lines starting `$`, `exit status` and `elapsed seconds` were added by the test runner.

The `bound=` fields of the RESULT lines, the line `maximum 0.5840147693` and, in section 4, the generator's own output line `l_4 <= 0.5840147693` print the value to ten places without rounding up (the exact value is 0.584014769338...). The claim is the value rounded up, 0.5840147694, as printed in the lines `l4 <= 0.5840147694 (ten places, rounded up)` and `bound from this ratio, ten places, rounded up: 0.5840147694`.

## 1. Full run: all ten sectors

```
$ sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 16s
layer [3, 3, 2] |G|=36 N=18
  sector 0: 1 orbits (0.5s)
  sector 1: 1 orbits (1.0s)
  sector 2: 7 orbits (4.2s)
  sector 3: 29 orbits (16.0s)
  sector 4: 99 orbits (46.5s)
  sector 5: 256 orbits (99.2s)
  sector 6: 558 orbits (166.5s)
  sector 7: 922 orbits (223.5s)
  sector 8: 1275 orbits (264.9s)
  sector 9: 1404 orbits (282.3s)
RESULT dims=3,3,2 p=0 bound=0.5928456205 ceil6=0.592846 sector=9 ratio=1857397848/1
RESULT dims=3,3,2 p=1 bound=0.5842605035 ceil6=0.584261 sector=9 ratio=1833311847985449088/1344486016
RESULT dims=3,3,2 p=2 bound=0.5840228596 ceil6=0.584023 sector=9 ratio=2478568546142049439853627392/1833311847985449088
RESULT dims=3,3,2 p=3 bound=0.5840150050 ceil6=0.584016 sector=9 ratio=3349983888759867418883092542107779072/2478568546142049439853627392
RESULT dims=3,3,2 p=4 bound=0.5840147693 ceil6=0.584015 sector=9 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072
PASS all sectors at p=4: maximum 0.5840147693 in sector 9; equals the shipped ratio 
PASS all ten sectors 0..9 gave a ratio at p=4 (10 of 10 did) and none of sectors 0..8 exceeds the shipped sector-9 ratio (9 of 9 are at or below it) 
ALL CHECKS PASS
exit status: 0
elapsed seconds: 320
```

## 2. Quick run (`CW_QUICK=1`): incomplete

```
$ CW_QUICK=1 sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 17s
INCOMPLETE: no check that ran found an error, but sectors 0 to 8 were not compared with sector 9 (CW_QUICK=1)
exit status: 3
elapsed seconds: 37
```

## 3. A failed sector 8 blocks the full run

Sector 8 is computed by the checker from the definitions; no shipped file holds it. So these runs used copies of the package in which the function `cmd_iter` of `verify-it-yourself/cwcheck.py` was changed to make sector 8 go wrong. The shipped files are unchanged.

### 3a. Sector 8 too large

In the copy, the products of sector 8 at p = 4 are multiplied by 1000.

```
$ sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 16s
layer [3, 3, 2] |G|=36 N=18
  sector 0: 1 orbits (0.5s)
  sector 1: 1 orbits (1.0s)
  sector 2: 7 orbits (4.3s)
  sector 3: 29 orbits (16.1s)
  sector 4: 99 orbits (46.4s)
  sector 5: 256 orbits (98.8s)
  sector 6: 558 orbits (165.7s)
  sector 7: 922 orbits (222.7s)
  sector 8: 1275 orbits (264.0s)
  sector 9: 1404 orbits (281.4s)
RESULT dims=3,3,2 p=0 bound=0.5928456205 ceil6=0.592846 sector=9 ratio=1857397848/1
RESULT dims=3,3,2 p=1 bound=0.5842605035 ceil6=0.584261 sector=9 ratio=1833311847985449088/1344486016
RESULT dims=3,3,2 p=2 bound=0.5840228596 ceil6=0.584023 sector=9 ratio=2478568546142049439853627392/1833311847985449088
RESULT dims=3,3,2 p=3 bound=0.5840150050 ceil6=0.584016 sector=9 ratio=3349983888759867418883092542107779072/2478568546142049439853627392
RESULT dims=3,3,2 p=4 bound=0.7732335332 ceil6=0.773234 sector=8 ratio=2694073929259476885792386304829540219325775872000/2193872922782736799396987540293541888
FAIL all sectors at p=4: maximum 0.7732335332 in sector 8; equals the shipped ratio 
FAIL all ten sectors 0..9 gave a ratio at p=4 (10 of 10 did) and none of sectors 0..8 exceeds the shipped sector-9 ratio (8 of 9 are at or below it) 
SOME CHECK FAILED
exit status: 1
elapsed seconds: 318
```

### 3b. Sector 8 missing

In the copy, sector 8 is skipped.

```
$ sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 16s
layer [3, 3, 2] |G|=36 N=18
  sector 0: 1 orbits (0.5s)
  sector 1: 1 orbits (1.0s)
  sector 2: 7 orbits (4.3s)
  sector 3: 29 orbits (16.0s)
  sector 4: 99 orbits (46.4s)
  sector 5: 256 orbits (99.1s)
  sector 6: 558 orbits (166.2s)
  sector 7: 922 orbits (223.2s)
  sector 9: 1404 orbits (240.7s)
RESULT dims=3,3,2 p=0 bound=0.5928456205 ceil6=0.592846 sector=9 ratio=1857397848/1
RESULT dims=3,3,2 p=1 bound=0.5842605035 ceil6=0.584261 sector=9 ratio=1833311847985449088/1344486016
RESULT dims=3,3,2 p=2 bound=0.5840228596 ceil6=0.584023 sector=9 ratio=2478568546142049439853627392/1833311847985449088
RESULT dims=3,3,2 p=3 bound=0.5840150050 ceil6=0.584016 sector=9 ratio=3349983888759867418883092542107779072/2478568546142049439853627392
RESULT dims=3,3,2 p=4 bound=0.5840147693 ceil6=0.584015 sector=9 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072
PASS all sectors at p=4: maximum 0.5840147693 in sector 9; equals the shipped ratio 
FAIL all ten sectors 0..9 gave a ratio at p=4 (9 of 10 did) and none of sectors 0..8 exceeds the shipped sector-9 ratio (8 of 9 are at or below it) 
SOME CHECK FAILED
exit status: 1
elapsed seconds: 278
```

For comparison, the checker as it was before this fix, with the same change (sector 8 skipped). It still ended `ALL CHECKS PASS`; the new check closes this.

```
$ sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 16s
layer [3, 3, 2] |G|=36 N=18
  sector 0: 1 orbits (0.5s)
  sector 1: 1 orbits (1.0s)
  sector 2: 7 orbits (4.3s)
  sector 3: 29 orbits (16.1s)
  sector 4: 99 orbits (46.5s)
  sector 5: 256 orbits (99.1s)
  sector 6: 558 orbits (166.3s)
  sector 7: 922 orbits (223.5s)
  sector 9: 1404 orbits (241.1s)
RESULT dims=3,3,2 p=0 bound=0.5928456205 ceil6=0.592846 sector=9 ratio=1857397848/1
RESULT dims=3,3,2 p=1 bound=0.5842605035 ceil6=0.584261 sector=9 ratio=1833311847985449088/1344486016
RESULT dims=3,3,2 p=2 bound=0.5840228596 ceil6=0.584023 sector=9 ratio=2478568546142049439853627392/1833311847985449088
RESULT dims=3,3,2 p=3 bound=0.5840150050 ceil6=0.584016 sector=9 ratio=3349983888759867418883092542107779072/2478568546142049439853627392
RESULT dims=3,3,2 p=4 bound=0.5840147693 ceil6=0.584015 sector=9 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072
PASS all sectors at p=4: maximum 0.5840147693 in sector 9; equals the shipped ratio 
ALL CHECKS PASS
exit status: 0
elapsed seconds: 278
```

### 3c. An exception in sector 8

In the copy, sector 8 raises `RuntimeError("forced failure in sector 8")`. The folder of the test copy is cut from the traceback lines.

```
$ sh verify-it-yourself/run_checks.sh
all object/ files match SHA256SUMS
RESULT trace dims=2,2,2 l=4 vertices=32 perfect_matchings=546803712 tr(T^l)=546803712 all_matchings=1880275257729 tr(TMD^l)=1880275257729 EQUAL
PASS trace identity (2,2,2), l=4 
RESULT propc dims=2,2,2 |G|=192 HOLDS (dimer and monomer-dimer)
PASS property C (2,2,2) 
RESULT propc dims=3,2,2 |G|=24 HOLDS (dimer and monomer-dimer)
PASS property C (3,2,2) 
RESULT cert dims=3,3,2 sector=9 orbits=1404 listed_mismatches=0 u=1382 ratio=4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 bound=0.5840147693 ceil6=0.584015
PASS sector 9 exact ratio equals the shipped one; l4 <= 0.5840147694 (ten places, rounded up), rounded up to six places 0.584015 16s
layer [3, 3, 2] |G|=36 N=18
  sector 0: 1 orbits (0.5s)
  sector 1: 1 orbits (1.0s)
  sector 2: 7 orbits (4.3s)
  sector 3: 29 orbits (16.1s)
  sector 4: 99 orbits (46.4s)
  sector 5: 256 orbits (98.9s)
  sector 6: 558 orbits (166.0s)
  sector 7: 922 orbits (223.0s)
Traceback (most recent call last):
  File "verify-it-yourself/check_z4.py", line 47, in <module>
    best = cw.cmd_iter([3, 3, 2], 4, per)
  File "verify-it-yourself/cwcheck.py", line 206, in cmd_iter
    raise RuntimeError("forced failure in sector 8")
RuntimeError: forced failure in sector 8
exit status: 1
elapsed seconds: 260
```

## 4. Rebuild

### 4a. The rebuild script, from a clean copy of the package

```
$ sh how-we-built-it/rebuild.sh ../rebuild-l4
== build: cc -O2 -o hypercubic_d4 hypercubic_d4.c -lpthread -lm
== mkdir -p results
== run: ./hypercubic_d4
=== 4D HYPERCUBIC DIMER CONSTANT l_4 UPPER BOUNDS (Published: <= 0.66278769) ===
(2,2,2) [N= 8, |K|=192, max_orbits=    4]: p=4 -> l_4 <= 0.5969480667 (ceil_6 = 0.596949) [0.00s]
(3,2,2) [N=12, |K|= 24, max_orbits=   50]: p=4 -> l_4 <= 0.5893068961 (ceil_6 = 0.589307) [0.00s]
(4,2,2) [N=16, |K|= 96, max_orbits=  190]: p=4 -> l_4 <= 0.5866775970 (ceil_6 = 0.586678) [0.04s]
(3,3,2) [N=18, |K|= 36, max_orbits= 1404]: p=4 -> l_4 <= 0.5840147693 (ceil_6 = 0.584015) [0.45s]
== check the output results/cert_4d_332.txt
PASS 1404 data rows (expected 1404)
PASS the rows are exactly the 1404 orbits of sector 9, each with a positive entry and a listed product
PASS every listed product equals the recomputed one (0 mismatches)
PASS exact maximum ratio 4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 equals the claimed ratio
bound from this ratio, ten places, rounded up: 0.5840147694
sha256 of the rebuilt file:   f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed
sha256 of the shipped object: f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed (identical)
REBUILT CERTIFICATE VERIFIED
REBUILD OK
exit status: 0
```

### 4b. The same steps typed by hand, from a clean copy of the package

```
$ mkdir ../rebuild-l4 && cd ../rebuild-l4
$ cc -O2 -o hypercubic_d4 ../2026-10-19-calgulbenkian-f7f22efe/how-we-built-it/hypercubic_d4.c -lpthread -lm
$ mkdir -p results
$ ./hypercubic_d4
=== 4D HYPERCUBIC DIMER CONSTANT l_4 UPPER BOUNDS (Published: <= 0.66278769) ===
(2,2,2) [N= 8, |K|=192, max_orbits=    4]: p=4 -> l_4 <= 0.5969480667 (ceil_6 = 0.596949) [0.00s]
(3,2,2) [N=12, |K|= 24, max_orbits=   50]: p=4 -> l_4 <= 0.5893068961 (ceil_6 = 0.589307) [0.00s]
(4,2,2) [N=16, |K|= 96, max_orbits=  190]: p=4 -> l_4 <= 0.5866775970 (ceil_6 = 0.586678) [0.04s]
(3,3,2) [N=18, |K|= 36, max_orbits= 1404]: p=4 -> l_4 <= 0.5840147693 (ceil_6 = 0.584015) [0.46s]
$ test -s results/cert_4d_332.txt
exit status: 0
$ python3 -I ../2026-10-19-calgulbenkian-f7f22efe/how-we-built-it/check_rebuilt.py results/cert_4d_332.txt
PASS 1404 data rows (expected 1404)
PASS the rows are exactly the 1404 orbits of sector 9, each with a positive entry and a listed product
PASS every listed product equals the recomputed one (0 mismatches)
PASS exact maximum ratio 4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 equals the claimed ratio
bound from this ratio, ten places, rounded up: 0.5840147694
sha256 of the rebuilt file:   f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed
sha256 of the shipped object: f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed (identical)
REBUILT CERTIFICATE VERIFIED
exit status: 0
```

### 4c. Without `results/` the output is missing, and that fails the rebuild

The program alone, in a fresh directory with no `results/` folder: it ends with status 0 and writes no certificate.

```
$ cc -O2 -o hypercubic_d4 hypercubic_d4.c -lpthread -lm   (fresh directory, no results/ folder)
$ ./hypercubic_d4
=== 4D HYPERCUBIC DIMER CONSTANT l_4 UPPER BOUNDS (Published: <= 0.66278769) ===
(2,2,2) [N= 8, |K|=192, max_orbits=    4]: p=4 -> l_4 <= 0.5969480667 (ceil_6 = 0.596949) [0.00s]
(3,2,2) [N=12, |K|= 24, max_orbits=   50]: p=4 -> l_4 <= 0.5893068961 (ceil_6 = 0.589307) [0.00s]
(4,2,2) [N=16, |K|= 96, max_orbits=  190]: p=4 -> l_4 <= 0.5866775970 (ceil_6 = 0.586678) [0.04s]
(3,3,2) [N=18, |K|= 36, max_orbits= 1404]: p=4 -> l_4 <= 0.5840147693 (ceil_6 = 0.584015) [0.45s]
exit status: 0
$ ls
hypercubic_d4
```

A test copy of `rebuild.sh` with the `mkdir -p results` step removed:

```
$ sh how-we-built-it/rebuild.sh ../rebuild-l4     (test copy of the script with the mkdir -p results step removed)
== build: cc -O2 -o hypercubic_d4 hypercubic_d4.c -lpthread -lm
== run: ./hypercubic_d4
=== 4D HYPERCUBIC DIMER CONSTANT l_4 UPPER BOUNDS (Published: <= 0.66278769) ===
(2,2,2) [N= 8, |K|=192, max_orbits=    4]: p=4 -> l_4 <= 0.5969480667 (ceil_6 = 0.596949) [0.00s]
(3,2,2) [N=12, |K|= 24, max_orbits=   50]: p=4 -> l_4 <= 0.5893068961 (ceil_6 = 0.589307) [0.00s]
(4,2,2) [N=16, |K|= 96, max_orbits=  190]: p=4 -> l_4 <= 0.5866775970 (ceil_6 = 0.586678) [0.04s]
(3,3,2) [N=18, |K|= 36, max_orbits= 1404]: p=4 -> l_4 <= 0.5840147693 (ceil_6 = 0.584015) [0.44s]
== check the output results/cert_4d_332.txt
the program did not write results/cert_4d_332.txt
REBUILD FAILED
exit status: 1
$ ls ../rebuild-l4
hypercubic_d4
```

### 4d. `check_rebuilt.py` on damaged copies of the certificate

Three copies of `object/cert_4d_332.txt`: the last data row removed (`short.txt`); the listed product of one row increased by 1 (`product_changed.txt`); the vector entry of one row increased by 1 (`entry_changed.txt`).

```
$ python3 -I how-we-built-it/check_rebuilt.py short.txt
FAIL 1403 data rows (expected 1404)
sha256 of the rebuilt file:   392f7be75a8b9cbcd9dd2d4ff5317a72c53e3b3324fbde55819e8e3f88775477
sha256 of the shipped object: f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed (DIFFERENT bytes)
REBUILT CERTIFICATE NOT VERIFIED
exit status: 1
```

```
$ python3 -I how-we-built-it/check_rebuilt.py product_changed.txt
PASS 1404 data rows (expected 1404)
PASS the rows are exactly the 1404 orbits of sector 9, each with a positive entry and a listed product
FAIL every listed product equals the recomputed one (1 mismatches)
PASS exact maximum ratio 4527733104115888037323625277988191910329450496/3349983888759867418883092542107779072 equals the claimed ratio
bound from this ratio, ten places, rounded up: 0.5840147694
sha256 of the rebuilt file:   6f48e9f33fcd01ff0d22507950b29bde87521afb8bfc1b61fe8ac6483afd57da
sha256 of the shipped object: f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed (DIFFERENT bytes)
REBUILT CERTIFICATE NOT VERIFIED
exit status: 1
```

```
$ python3 -I how-we-built-it/check_rebuilt.py entry_changed.txt
PASS 1404 data rows (expected 1404)
PASS the rows are exactly the 1404 orbits of sector 9, each with a positive entry and a listed product
FAIL every listed product equals the recomputed one (1404 mismatches)
FAIL exact maximum ratio 4527733104115888037323625277988191910330772272/3349983888759867418883092542107779072 equals the claimed ratio
bound from this ratio, ten places, rounded up: 0.5840147694
sha256 of the rebuilt file:   c8ee7352006acc0adda8ec9f2a1b03b4ac94cfd97a6c3c3a9d2498418d73c1f8
sha256 of the shipped object: f7f22efe7790df5f1edfa1868d03cf17d2d5079d77c7754c0fda2e06e666b1ed (DIFFERENT bytes)
REBUILT CERTIFICATE NOT VERIFIED
exit status: 1
```
