# Receipts (real output)

Runs of 2026-12-20, after the review fixes, on a 28-core Apple M3 Ultra. Several of these runs were going at the same time, so the machine was heavily loaded and the times are slow. Each block is the real output of `sh verify-it-yourself/run_checks.sh`, then the time taken and the exit status of the script.

In runs 2 to 4a the long `RESULT`, `layer` and `sector` lines are left out; every one of them also occurs in run 1 (the bracketed timings aside). Nothing else is cut.

## 1. Full run with a C compiler: all 12 entries

The (5,5) entry at p = 2 in C; the 11 other entries in Python.

```
all object/ files match SHA256SUMS
ITER sector=8 p=4 u=60 ratio=68503433980211620062885223659329/32880253853764992245217665 approx=2083421.687827618 l3bound=0.4546725669
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
PASS trace identity [2, 2] l=4 
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
PASS trace identity [3, 2] l=4 
layer [2, 2] |G|=24 N=4
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 1 orbits (0.0s)
RESULT dims=2,2 p=0 bound=0.4864775373 ceil6=0.486478 sector=2 ratio=49/1
RESULT dims=2,2 p=1 bound=0.4864775373 ceil6=0.486478 sector=2 ratio=2401/49
RESULT dims=2,2 p=2 bound=0.4864775373 ceil6=0.486478 sector=2 ratio=117649/2401
RESULT dims=2,2 p=3 bound=0.4864775373 ceil6=0.486478 sector=2 ratio=5764801/117649
RESULT dims=2,2 p=4 bound=0.4864775373 ceil6=0.486478 sector=2 ratio=282475249/5764801
PASS (2,2) p=4: bound 0.4864775373, rounded up 0.486478, He 0.486478 0s
layer [3, 2] |G|=6 N=6
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 3 orbits (0.0s)
  sector 3: 4 orbits (0.0s)
RESULT dims=3,2 p=0 bound=0.4777784397 ceil6=0.477779 sector=3 ratio=309/1
RESULT dims=3,2 p=1 bound=0.4717193099 ceil6=0.47172 sector=3 ratio=88785/309
RESULT dims=3,2 p=2 bound=0.4714231501 ceil6=0.471424 sector=3 ratio=25420101/88785
RESULT dims=3,2 p=3 bound=0.4714085903 ceil6=0.471409 sector=3 ratio=7276776993/25420101
RESULT dims=3,2 p=4 bound=0.4714078777 ceil6=0.471408 sector=3 ratio=2083037775573/7276776993
PASS (3,2) p=4: bound 0.4714078777, rounded up 0.471408, He 0.471408 0s
layer [3, 3] |G|=54 N=9
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 2 orbits (0.0s)
  sector 3: 5 orbits (0.0s)
  sector 4: 5 orbits (0.0s)
RESULT dims=3,3 p=0 bound=0.4691456944 ceil6=0.469146 sector=4 ratio=4650/1
RESULT dims=3,3 p=1 bound=0.4586466325 ceil6=0.458647 sector=4 ratio=17899116/4650
RESULT dims=3,3 p=2 bound=0.4585591256 ceil6=0.45856 sector=4 ratio=56174213624/14616468
RESULT dims=3,3 p=3 bound=0.4585572455 ceil6=0.458558 sector=4 ratio=215882215160976/56174213624
RESULT dims=3,3 p=4 bound=0.4585572161 ceil6=0.458558 sector=4 ratio=829653023890234848/215882215160976
PASS (3,3) p=4: bound 0.4585572161, rounded up 0.458558, He 0.458558 0s
layer [4, 2] |G|=16 N=8
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 4 orbits (0.0s)
  sector 3: 5 orbits (0.0s)
  sector 4: 9 orbits (0.0s)
RESULT dims=4,2 p=0 bound=0.4770553441 ceil6=0.477056 sector=4 ratio=2065/1
RESULT dims=4,2 p=1 bound=0.4669815361 ceil6=0.466982 sector=4 ratio=3573201/2033
RESULT dims=4,2 p=2 bound=0.4660748234 ceil6=0.466075 sector=4 ratio=6189805889/3573201
RESULT dims=4,2 p=3 bound=0.4659799492 ceil6=0.46598 sector=4 ratio=10706249493409/6189805889
RESULT dims=4,2 p=4 bound=0.4659699158 ceil6=0.46597 sector=4 ratio=18515181366727313/10706249493409
PASS (4,2) p=4: bound 0.4659699158, rounded up 0.46597, He 0.465970 0s
layer [4, 3] |G|=12 N=12
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 6 orbits (0.0s)
  sector 3: 19 orbits (0.0s)
  sector 4: 43 orbits (0.0s)
  sector 5: 66 orbits (0.1s)
  sector 6: 80 orbits (0.1s)
RESULT dims=4,3 p=0 bound=0.4719379811 ceil6=0.471938 sector=6 ratio=82993/1
RESULT dims=4,3 p=1 bound=0.4579348851 ceil6=0.457935 sector=6 ratio=4921842497/82993
RESULT dims=4,3 p=2 bound=0.4574037561 ceil6=0.457404 sector=6 ratio=288189375915569/4921842497
RESULT dims=4,3 p=3 bound=0.4573803337 ceil6=0.457381 sector=6 ratio=16864912328390669185/288189375915569
RESULT dims=4,3 p=4 bound=0.4573792680 ceil6=0.45738 sector=6 ratio=846699678458420022859905/14468862220137186113
PASS (4,3) p=4: bound 0.4573792680, rounded up 0.45738, He 0.457380 0s
layer [4, 4] |G|=96 N=16
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 3 orbits (0.0s)
  sector 3: 11 orbits (0.1s)
  sector 4: 29 orbits (0.4s)
  sector 5: 56 orbits (0.7s)
  sector 6: 103 orbits (1.1s)
  sector 7: 140 orbits (1.6s)
  sector 8: 157 orbits (1.8s)
RESULT dims=4,4 p=0 bound=0.4711382303 ceil6=0.471139 sector=8 ratio=3528641/1
RESULT dims=4,4 p=1 bound=0.4555592123 ceil6=0.45556 sector=8 ratio=7563220166593/3528641
RESULT dims=4,4 p=2 bound=0.4547188187 ceil6=0.454719 sector=8 ratio=15780716012420401665/7563220166593
RESULT dims=4,4 p=3 bound=0.4546748175 ceil6=0.454675 sector=8 ratio=32880253853764992245217665/15780716012420401665
RESULT dims=4,4 p=4 bound=0.4546725669 ceil6=0.454673 sector=8 ratio=68503433980211620062885223659329/32880253853764992245217665
PASS (4,4) p=4: bound 0.4546725669, rounded up 0.454673, He 0.454673 2s
layer [5, 2] |G|=10 N=10
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 5 orbits (0.0s)
  sector 3: 12 orbits (0.0s)
  sector 4: 22 orbits (0.0s)
  sector 5: 26 orbits (0.0s)
RESULT dims=5,2 p=0 bound=0.4757034011 ceil6=0.475704 sector=5 ratio=13549/1
RESULT dims=5,2 p=1 bound=0.4652227629 ceil6=0.465223 sector=5 ratio=148860961/13549
RESULT dims=5,2 p=2 bound=0.4636918411 ceil6=0.463692 sector=5 ratio=1586196458909/148860961
RESULT dims=5,2 p=3 bound=0.4634422087 ceil6=0.463443 sector=5 ratio=16817632374276801/1586196458909
RESULT dims=5,2 p=4 bound=0.4634000925 ceil6=0.463401 sector=5 ratio=178158651316700768909/16817632374276801
PASS (5,2) p=4: bound 0.4634000925, rounded up 0.463401, He 0.463401 0s
layer [5, 3] |G|=15 N=15
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 7 orbits (0.1s)
  sector 3: 31 orbits (0.2s)
  sector 4: 91 orbits (0.6s)
  sector 5: 201 orbits (1.2s)
  sector 6: 335 orbits (2.0s)
  sector 7: 429 orbits (2.9s)
RESULT dims=5,3 p=0 bound=0.4698516415 ceil6=0.469852 sector=7 ratio=1323181/1
RESULT dims=5,3 p=1 bound=0.4555031002 ceil6=0.455504 sector=7 ratio=908701115075/1056201
RESULT dims=5,3 p=2 bound=0.4547345211 ceil6=0.454735 sector=7 ratio=763979768229237025/908701115075
RESULT dims=5,3 p=3 bound=0.4546685473 ceil6=0.454669 sector=7 ratio=640948229742059327185873/763873980292468985
RESULT dims=5,3 p=4 bound=0.4546627762 ceil6=0.454663 sector=7 ratio=537711094586762569104572469073/640948229742059327185873
PASS (5,3) p=4: bound 0.4546627762, rounded up 0.454663, He 0.454663 3s
layer [5, 4] |G|=20 N=20
  sector 0: 1 orbits (0.1s)
  sector 1: 1 orbits (0.1s)
  sector 2: 10 orbits (0.8s)
  sector 3: 57 orbits (5.0s)
  sector 4: 245 orbits (22.6s)
  sector 5: 776 orbits (65.9s)
  sector 6: 1944 orbits (131.3s)
  sector 7: 3876 orbits (226.6s)
  sector 8: 6310 orbits (348.8s)
  sector 9: 8398 orbits (505.2s)
  sector 10: 9252 orbits (593.0s)
RESULT dims=5,4 p=0 bound=0.4709623513 ceil6=0.470963 sector=10 ratio=151863713/1
RESULT dims=5,4 p=1 bound=0.4546101562 ceil6=0.454611 sector=10 ratio=11990610713616329/151863713
RESULT dims=5,4 p=2 bound=0.4534591257 ceil6=0.45346 sector=10 ratio=904134716258441153840137/11990610713616329
RESULT dims=5,4 p=3 bound=0.4533710806 ceil6=0.453372 sector=10 ratio=67935298534683666420926169877921/904134716258441153840137
RESULT dims=5,4 p=4 bound=0.4533641368 ceil6=0.453365 sector=10 ratio=5103136731813448309317920437607654367953/67935298534683666420926169877921
PASS (5,4) p=4: bound 0.4533641368, rounded up 0.453365, He 0.453365 593s
layer [6, 2] |G|=24 N=12
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 5 orbits (0.0s)
  sector 3: 13 orbits (0.0s)
  sector 4: 28 orbits (0.0s)
  sector 5: 40 orbits (0.0s)
  sector 6: 50 orbits (0.0s)
RESULT dims=6,2 p=0 bound=0.4766818969 ceil6=0.476682 sector=6 ratio=93001/1
RESULT dims=6,2 p=1 bound=0.4645343679 ceil6=0.464535 sector=6 ratio=6298485313/90649
RESULT dims=6,2 p=2 bound=0.4625386531 ceil6=0.462539 sector=6 ratio=417164894626297/6298485313
RESULT dims=6,2 p=3 bound=0.4621081583 ceil6=0.462109 sector=6 ratio=27345905681368662913/417164894626297
RESULT dims=6,2 p=4 bound=0.4620097563 ceil6=0.46201 sector=6 ratio=1788344641542861787332697/27345905681368662913
PASS (6,2) p=4: bound 0.4620097563, rounded up 0.46201, He 0.462010 0s
layer [6, 3] |G|=36 N=18
  sector 0: 1 orbits (0.0s)
  sector 1: 1 orbits (0.0s)
  sector 2: 7 orbits (0.1s)
  sector 3: 29 orbits (0.4s)
  sector 4: 99 orbits (1.3s)
  sector 5: 256 orbits (3.3s)
  sector 6: 558 orbits (6.7s)
  sector 7: 922 orbits (11.0s)
  sector 8: 1275 orbits (15.9s)
  sector 9: 1404 orbits (18.6s)
RESULT dims=6,3 p=0 bound=0.4717119292 ceil6=0.471712 sector=9 ratio=23715264/1
RESULT dims=6,3 p=1 bound=0.4560483383 ceil6=0.456049 sector=9 ratio=320008805893920/23715264
RESULT dims=6,3 p=2 bound=0.4547979424 ceil6=0.454798 sector=9 ratio=3276135354423583325824/253967013921312
RESULT dims=6,3 p=3 bound=0.4546389388 ceil6=0.454639 sector=9 ratio=42020421245073499802945257920/3276135354423583325824
RESULT dims=6,3 p=4 bound=0.4546174279 ceil6=0.454618 sector=9 ratio=538545811558333872646115285961911552/42020421245073499802945257920
PASS (6,3) p=4: bound 0.4546174279, rounded up 0.454618, He 0.454618 19s
PASS (5,5) p=2: 13 sectors, maximum 0.4521291626 in sector 12, rounded up 0.45213, He 0.452130 
ALL CHECKS PASS

real	12m8.737s
user	28m40.143s
sys	0m4.709s
exit status: 0
```

## 2. Quick run with a C compiler (`CW_QUICK=1`): partial, 11 of 12 entries

```
all object/ files match SHA256SUMS
ITER sector=8 p=4 u=60 ratio=68503433980211620062885223659329/32880253853764992245217665 approx=2083421.687827618 l3bound=0.4546725669
PASS trace identity [2, 2] l=4 
PASS trace identity [3, 2] l=4 
PASS (2,2) p=4: bound 0.4864775373, rounded up 0.486478, He 0.486478 0s
PASS (3,2) p=4: bound 0.4714078777, rounded up 0.471408, He 0.471408 0s
PASS (3,3) p=4: bound 0.4585572161, rounded up 0.458558, He 0.458558 0s
PASS (4,2) p=4: bound 0.4659699158, rounded up 0.46597, He 0.465970 0s
PASS (4,3) p=4: bound 0.4573792680, rounded up 0.45738, He 0.457380 0s
PASS (4,4) p=4: bound 0.4546725669, rounded up 0.454673, He 0.454673 1s
PASS (5,2) p=4: bound 0.4634000925, rounded up 0.463401, He 0.463401 0s
PASS (5,3) p=4: bound 0.4546627762, rounded up 0.454663, He 0.454663 2s
SKIP (5,4) (CW_QUICK=1)
PASS (6,2) p=4: bound 0.4620097563, rounded up 0.46201, He 0.462010 0s
PASS (6,3) p=4: bound 0.4546174279, rounded up 0.454618, He 0.454618 23s
PASS (5,5) p=2: 13 sectors, maximum 0.4521291626 in sector 12, rounded up 0.45213, He 0.452130 
INCOMPLETE: 11 of 12 entries checked, no error found; not checked: (5,4)

real	1m42.556s
user	21m37.584s
sys	0m3.713s
exit status: 3
```

## 3. Run without a C compiler: partial, 11 of 12 entries

Run with a PATH that holds no `cc`.

```
all object/ files match SHA256SUMS
NOTE no working C compiler: the (5,5) entry cannot be checked, so at most 11 of the 12 entries are covered
PASS trace identity [2, 2] l=4 
PASS trace identity [3, 2] l=4 
PASS (2,2) p=4: bound 0.4864775373, rounded up 0.486478, He 0.486478 0s
PASS (3,2) p=4: bound 0.4714078777, rounded up 0.471408, He 0.471408 0s
PASS (3,3) p=4: bound 0.4585572161, rounded up 0.458558, He 0.458558 0s
PASS (4,2) p=4: bound 0.4659699158, rounded up 0.46597, He 0.465970 0s
PASS (4,3) p=4: bound 0.4573792680, rounded up 0.45738, He 0.457380 0s
PASS (4,4) p=4: bound 0.4546725669, rounded up 0.454673, He 0.454673 3s
PASS (5,2) p=4: bound 0.4634000925, rounded up 0.463401, He 0.463401 0s
PASS (5,3) p=4: bound 0.4546627762, rounded up 0.454663, He 0.454663 4s
PASS (5,4) p=4: bound 0.4533641368, rounded up 0.453365, He 0.453365 616s
PASS (6,2) p=4: bound 0.4620097563, rounded up 0.46201, He 0.462010 0s
PASS (6,3) p=4: bound 0.4546174279, rounded up 0.454618, He 0.454618 20s
SKIP (5,5) (no output of the compiled program was given)
INCOMPLETE: 11 of 12 entries checked, no error found; not checked: (5,5)

real	10m42.600s
user	8m14.153s
sys	0m1.775s
exit status: 3
```

## 4. Forced Python failures without a C compiler

Both runs used a copy of the package with `verify-it-yourself/check_table2.py` changed, and a PATH that holds no `cc`. The shipped files are unchanged.

### 4a. A wrong expected value

The expected value for (2,2) changed from 0.486478 to 0.486477 in the copy (`CW_QUICK=1`).

```
all object/ files match SHA256SUMS
NOTE no working C compiler: the (5,5) entry cannot be checked, so at most 11 of the 12 entries are covered
PASS trace identity [2, 2] l=4 
PASS trace identity [3, 2] l=4 
FAIL (2,2) p=4: bound 0.4864775373, rounded up 0.486478, He 0.486477 0s
PASS (3,2) p=4: bound 0.4714078777, rounded up 0.471408, He 0.471408 0s
PASS (3,3) p=4: bound 0.4585572161, rounded up 0.458558, He 0.458558 0s
PASS (4,2) p=4: bound 0.4659699158, rounded up 0.46597, He 0.465970 0s
PASS (4,3) p=4: bound 0.4573792680, rounded up 0.45738, He 0.457380 0s
PASS (4,4) p=4: bound 0.4546725669, rounded up 0.454673, He 0.454673 3s
PASS (5,2) p=4: bound 0.4634000925, rounded up 0.463401, He 0.463401 0s
PASS (5,3) p=4: bound 0.4546627762, rounded up 0.454663, He 0.454663 4s
SKIP (5,4) (CW_QUICK=1)
PASS (6,2) p=4: bound 0.4620097563, rounded up 0.46201, He 0.462010 0s
PASS (6,3) p=4: bound 0.4546174279, rounded up 0.454618, He 0.454618 62s
SKIP (5,5) (no output of the compiled program was given)
SOME CHECK FAILED

real	1m9.614s
user	0m25.099s
sys	0m0.156s
exit status: 1
```

### 4b. An exception

A line `raise RuntimeError('forced failure for the test')` added after the imports in the copy. The folder of the test copy is cut from the traceback line.

```
all object/ files match SHA256SUMS
NOTE no working C compiler: the (5,5) entry cannot be checked, so at most 11 of the 12 entries are covered
Traceback (most recent call last):
  File "verify-it-yourself/check_table2.py", line 19, in <module>
    raise RuntimeError('forced failure for the test')
RuntimeError: forced failure for the test

real	0m0.226s
user	0m0.123s
sys	0m0.061s
exit status: 1
```
