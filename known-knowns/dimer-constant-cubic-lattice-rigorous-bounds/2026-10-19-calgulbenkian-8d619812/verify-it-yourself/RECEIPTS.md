# Receipts (real output)

Runs of 2026-12-20, after the review fixes, on a 28-core Apple M3 Ultra. Several of these runs were going at the same time, so the machine was heavily loaded and the times are slow. Each block is the real output of `sh verify-it-yourself/run_checks.sh`, then the time taken and the exit status of the script.

Earlier timings, kept from the first version of this file: Python sector 12 alone took 158 s on 24 processes on a less loaded machine; Python sectors 11, 10, 9 (16 processes, loaded) took 293 s, 687 s, 214 s.

## 1. Full run with a C compiler (Python: sector 12; C program: all 13 sectors)

```
all object/ files match SHA256SUMS
PASS object parts and whole sha256 8d6198121bb490e8f44f352114144556fd75cc33aa98b4f698335ca274342661
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity tr(T^l) = matchings of the quotient graph 
RESULT propc dims=3,3 |G|=54 HOLDS (dimer and monomer-dimer)
PASS property C on the full (3,3) matrices 
orbit tables built, 35070 orbits in sector 12 (11s)
second layer done (178s)
RESULT certfull dims=5,5 sector=12 orbits=35070 listed_mismatches=0 u=53 ratio=68004910275217693829986/10405826313374 bound=0.4520095976 ceil6=0.45201 (240s)
PASS sector 12 exact ratio equals 68004910275217693829986/10405826313374 240s
NOTE sectors 0..11 were NOT checked by this program (CW_SMALL is not 1); sector 12 alone gives 0.4520095976
INCOMPLETE: no check that ran found an error, but only sector 12 of the 13 sectors was checked by this program
m=5 n=5 |G|=150 sector=12 orbits=35070/35070 threads=28
LISTED_VALUE_MISMATCHES 0 of 35070
CHECK sector=12 p=0 u=53 ratio=68004910275217693829986/10405826313374 approx=6535272474.019190788 l3bound=0.4520095976
m=5 n=5 |G|=150 sector=0 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=1 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=2 orbits=4/4 threads=28
m=5 n=5 |G|=150 sector=3 orbits=24/24 threads=28
m=5 n=5 |G|=150 sector=4 orbits=102/102 threads=28
m=5 n=5 |G|=150 sector=5 orbits=388/388 threads=28
m=5 n=5 |G|=150 sector=6 orbits=1252/1252 threads=28
m=5 n=5 |G|=150 sector=7 orbits=3320/3320 threads=28
m=5 n=5 |G|=150 sector=8 orbits=7374/7374 threads=28
m=5 n=5 |G|=150 sector=9 orbits=13868/13868 threads=28
m=5 n=5 |G|=150 sector=10 orbits=22108/22108 threads=28
m=5 n=5 |G|=150 sector=11 orbits=30064/30064 threads=28
PASS C implementation, all 13 sectors: maximum 0.4520095976 in sector 12, rounded up 0.45201 (claimed 0.452010)
ALL CHECKS PASS

real	4m34.866s
user	52m1.968s
sys	0m8.305s
exit status: 0
```

## 2. Full run without a C compiler (all 13 sectors in Python)

Run with a PATH that holds no `cc`, and `CW_PROCS=10`.

```
all object/ files match SHA256SUMS
NOTE no working C compiler: Python checks all 13 sectors (slow, tens of minutes)
PASS object parts and whole sha256 8d6198121bb490e8f44f352114144556fd75cc33aa98b4f698335ca274342661
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity tr(T^l) = matchings of the quotient graph 
RESULT propc dims=3,3 |G|=54 HOLDS (dimer and monomer-dimer)
PASS property C on the full (3,3) matrices 
orbit tables built, 35070 orbits in sector 12 (11s)
second layer done (347s)
RESULT certfull dims=5,5 sector=12 orbits=35070 listed_mismatches=0 u=53 ratio=68004910275217693829986/10405826313374 bound=0.4520095976 ceil6=0.45201 (459s)
PASS sector 12 exact ratio equals 68004910275217693829986/10405826313374 459s
orbit tables built, 30064 orbits in sector 11 (10s)
second layer done (417s)
RESULT certfull dims=5,5 sector=11 orbits=30064 listed_mismatches=0 u=5 ratio=282404744906972997897/49494065286 bound=0.4492950875 ceil6=0.449296 (466s)
PASS sector 11 exact ratio computed, bound 0.4492950875 
orbit tables built, 22108 orbits in sector 10 (7s)
second layer done (347s)
RESULT certfull dims=5,5 sector=10 orbits=22108 listed_mismatches=0 u=909 ratio=301133314805378772813/69324082204 bound=0.4438405312 ceil6=0.443841 (358s)
PASS sector 10 exact ratio computed, bound 0.4438405312 
orbit tables built, 13868 orbits in sector 9 (4s)
second layer done (295s)
RESULT certfull dims=5,5 sector=9 orbits=13868 listed_mismatches=0 u=2568 ratio=363203564097052574687/126318622370 bound=0.4355884367 ceil6=0.435589 (298s)
PASS sector 9 exact ratio computed, bound 0.4355884367 
orbit tables built, 7374 orbits in sector 8 (2s)
second layer done (216s)
RESULT certfull dims=5,5 sector=8 orbits=7374 listed_mismatches=0 u=7372 ratio=1810458936730089991767/1099511627776 bound=0.4244396020 ceil6=0.42444 (216s)
PASS sector 8 exact ratio computed, bound 0.4244396020 
orbit tables built, 3320 orbits in sector 7 (1s)
second layer done (143s)
RESULT certfull dims=5,5 sector=7 orbits=3320 listed_mismatches=0 u=3319 ratio=890145714042288695043/1099511627776 bound=0.4102405925 ceil6=0.410241 (143s)
PASS sector 7 exact ratio computed, bound 0.4102405925 
orbit tables built, 1252 orbits in sector 6 (0s)
second layer done (67s)
RESULT certfull dims=5,5 sector=6 orbits=1252 listed_mismatches=0 u=1234 ratio=371543122904963931522/1099511627776 bound=0.3927661877 ceil6=0.392767 (67s)
PASS sector 6 exact ratio computed, bound 0.3927661877 
orbit tables built, 388 orbits in sector 5 (0s)
second layer done (39s)
RESULT certfull dims=5,5 sector=5 orbits=388 listed_mismatches=0 u=59 ratio=44787823456335543066/380178651804 bound=0.3716912173 ceil6=0.371692 (39s)
PASS sector 5 exact ratio computed, bound 0.3716912173 
orbit tables built, 102 orbits in sector 4 (0s)
second layer done (24s)
RESULT certfull dims=5,5 sector=4 orbits=102 listed_mismatches=0 u=100 ratio=36833237229030342642/1099511627776 bound=0.3465409015 ceil6=0.346541 (24s)
PASS sector 4 exact ratio computed, bound 0.3465409015 
orbit tables built, 24 orbits in sector 3 (0s)
second layer done (10s)
RESULT certfull dims=5,5 sector=3 orbits=24 listed_mismatches=0 u=2 ratio=3625163223009524421/483680069128 bound=0.3165948295 ceil6=0.316595 (10s)
PASS sector 3 exact ratio computed, bound 0.3165948295 
orbit tables built, 4 orbits in sector 2 (0s)
second layer done (1s)
RESULT certfull dims=5,5 sector=2 orbits=4 listed_mismatches=0 u=0 ratio=1049114943155251148/843382812592 bound=0.2806758354 ceil6=0.280676 (1s)
PASS sector 2 exact ratio computed, bound 0.2806758354 
orbit tables built, 1 orbits in sector 1 (0s)
second layer done (0s)
RESULT certfull dims=5,5 sector=1 orbits=1 listed_mismatches=0 u=0 ratio=150878284098306048/1099511627776 bound=0.2365872524 ceil6=0.236588 (0s)
PASS sector 1 exact ratio computed, bound 0.2365872524 
orbit tables built, 1 orbits in sector 0 (0s)
second layer done (0s)
RESULT certfull dims=5,5 sector=0 orbits=1 listed_mismatches=0 u=0 ratio=8381577138536448/1099511627776 bound=0.1787785054 ceil6=0.178779 (0s)
PASS sector 0 exact ratio computed, bound 0.1787785054 
PASS maximum over 13 sectors 0.4520095976, rounded up 0.45201, claimed 0.452010; margin to He 0.452130 is 0.0001204 
ALL CHECKS PASS
ALL CHECKS PASS

real	34m43.108s
user	241m11.128s
sys	0m30.394s
exit status: 0
```

## 3. A failing sector 11 cannot pass

These three runs used copies of the package with `verify-it-yourself/sectors/vec_55_s11.txt` changed. The shipped files are unchanged.

### 3a. With a C compiler, one entry changed

Line 3 of the vector file changed from `0 2047 30708744813` to `0 2047 1` (`CW_PROCS=12`). The vector is still valid, but its bound is far above the claim.

```
all object/ files match SHA256SUMS
PASS object parts and whole sha256 8d6198121bb490e8f44f352114144556fd75cc33aa98b4f698335ca274342661
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity tr(T^l) = matchings of the quotient graph 
RESULT propc dims=3,3 |G|=54 HOLDS (dimer and monomer-dimer)
PASS property C on the full (3,3) matrices 
orbit tables built, 35070 orbits in sector 12 (13s)
second layer done (184s)
RESULT certfull dims=5,5 sector=12 orbits=35070 listed_mismatches=0 u=53 ratio=68004910275217693829986/10405826313374 bound=0.4520095976 ceil6=0.45201 (278s)
PASS sector 12 exact ratio equals 68004910275217693829986/10405826313374 278s
NOTE sectors 0..11 were NOT checked by this program (CW_SMALL is not 1); sector 12 alone gives 0.4520095976
INCOMPLETE: no check that ran found an error, but only sector 12 of the 13 sectors was checked by this program
m=5 n=5 |G|=150 sector=12 orbits=35070/35070 threads=28
LISTED_VALUE_MISMATCHES 0 of 35070
CHECK sector=12 p=0 u=53 ratio=68004910275217693829986/10405826313374 approx=6535272474.019190788 l3bound=0.4520095976
m=5 n=5 |G|=150 sector=0 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=1 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=2 orbits=4/4 threads=28
m=5 n=5 |G|=150 sector=3 orbits=24/24 threads=28
m=5 n=5 |G|=150 sector=4 orbits=102/102 threads=28
m=5 n=5 |G|=150 sector=5 orbits=388/388 threads=28
m=5 n=5 |G|=150 sector=6 orbits=1252/1252 threads=28
m=5 n=5 |G|=150 sector=7 orbits=3320/3320 threads=28
m=5 n=5 |G|=150 sector=8 orbits=7374/7374 threads=28
m=5 n=5 |G|=150 sector=9 orbits=13868/13868 threads=28
m=5 n=5 |G|=150 sector=10 orbits=22108/22108 threads=28
m=5 n=5 |G|=150 sector=11 orbits=30064/30064 threads=28
FAIL C implementation, all 13 sectors: maximum 0.9322512841 in sector 11, rounded up 0.932252 (claimed 0.452010)
the C results do not confirm the bound over all 13 sectors
SOME CHECK FAILED

real	5m12.698s
user	48m33.430s
sys	0m7.990s
exit status: 1
```

### 3b. With a C compiler, the vector incomplete

The last line of the vector file (`30063 3939978 1032280776203`) removed (`CW_PROCS=12`).

```
all object/ files match SHA256SUMS
PASS object parts and whole sha256 8d6198121bb490e8f44f352114144556fd75cc33aa98b4f698335ca274342661
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity tr(T^l) = matchings of the quotient graph 
RESULT propc dims=3,3 |G|=54 HOLDS (dimer and monomer-dimer)
PASS property C on the full (3,3) matrices 
orbit tables built, 35070 orbits in sector 12 (12s)
second layer done (203s)
RESULT certfull dims=5,5 sector=12 orbits=35070 listed_mismatches=0 u=53 ratio=68004910275217693829986/10405826313374 bound=0.4520095976 ceil6=0.45201 (315s)
PASS sector 12 exact ratio equals 68004910275217693829986/10405826313374 315s
NOTE sectors 0..11 were NOT checked by this program (CW_SMALL is not 1); sector 12 alone gives 0.4520095976
INCOMPLETE: no check that ran found an error, but only sector 12 of the 13 sectors was checked by this program
m=5 n=5 |G|=150 sector=12 orbits=35070/35070 threads=28
LISTED_VALUE_MISMATCHES 0 of 35070
CHECK sector=12 p=0 u=53 ratio=68004910275217693829986/10405826313374 approx=6535272474.019190788 l3bound=0.4520095976
m=5 n=5 |G|=150 sector=0 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=1 orbits=1/1 threads=28
m=5 n=5 |G|=150 sector=2 orbits=4/4 threads=28
m=5 n=5 |G|=150 sector=3 orbits=24/24 threads=28
m=5 n=5 |G|=150 sector=4 orbits=102/102 threads=28
m=5 n=5 |G|=150 sector=5 orbits=388/388 threads=28
m=5 n=5 |G|=150 sector=6 orbits=1252/1252 threads=28
m=5 n=5 |G|=150 sector=7 orbits=3320/3320 threads=28
m=5 n=5 |G|=150 sector=8 orbits=7374/7374 threads=28
m=5 n=5 |G|=150 sector=9 orbits=13868/13868 threads=28
m=5 n=5 |G|=150 sector=10 orbits=22108/22108 threads=28
m=5 n=5 |G|=150 sector=11 orbits=30064/30064 threads=28
the C check of sector 11 failed
SOME CHECK FAILED

real	5m38.483s
user	48m47.206s
sys	0m7.343s
exit status: 1
```

### 3c. Without a C compiler, one entry changed

Same change as 3a, PATH without `cc`, `CW_PROCS=10`.

```
all object/ files match SHA256SUMS
NOTE no working C compiler: Python checks all 13 sectors (slow, tens of minutes)
PASS object parts and whole sha256 8d6198121bb490e8f44f352114144556fd75cc33aa98b4f698335ca274342661
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity tr(T^l) = matchings of the quotient graph 
RESULT propc dims=3,3 |G|=54 HOLDS (dimer and monomer-dimer)
PASS property C on the full (3,3) matrices 
orbit tables built, 35070 orbits in sector 12 (11s)
second layer done (343s)
RESULT certfull dims=5,5 sector=12 orbits=35070 listed_mismatches=0 u=53 ratio=68004910275217693829986/10405826313374 bound=0.4520095976 ceil6=0.45201 (454s)
PASS sector 12 exact ratio equals 68004910275217693829986/10405826313374 454s
orbit tables built, 30064 orbits in sector 11 (9s)
second layer done (400s)
RESULT certfull dims=5,5 sector=11 orbits=30064 listed_mismatches=0 u=0 ratio=175218283230912888025/1 bound=0.9322512841 ceil6=0.932252 (455s)
PASS sector 11 exact ratio computed, bound 0.9322512841 
orbit tables built, 22108 orbits in sector 10 (11s)
second layer done (351s)
RESULT certfull dims=5,5 sector=10 orbits=22108 listed_mismatches=0 u=909 ratio=301133314805378772813/69324082204 bound=0.4438405312 ceil6=0.443841 (362s)
PASS sector 10 exact ratio computed, bound 0.4438405312 
orbit tables built, 13868 orbits in sector 9 (4s)
second layer done (294s)
RESULT certfull dims=5,5 sector=9 orbits=13868 listed_mismatches=0 u=2568 ratio=363203564097052574687/126318622370 bound=0.4355884367 ceil6=0.435589 (297s)
PASS sector 9 exact ratio computed, bound 0.4355884367 
orbit tables built, 7374 orbits in sector 8 (2s)
second layer done (215s)
RESULT certfull dims=5,5 sector=8 orbits=7374 listed_mismatches=0 u=7372 ratio=1810458936730089991767/1099511627776 bound=0.4244396020 ceil6=0.42444 (216s)
PASS sector 8 exact ratio computed, bound 0.4244396020 
orbit tables built, 3320 orbits in sector 7 (1s)
second layer done (143s)
RESULT certfull dims=5,5 sector=7 orbits=3320 listed_mismatches=0 u=3319 ratio=890145714042288695043/1099511627776 bound=0.4102405925 ceil6=0.410241 (143s)
PASS sector 7 exact ratio computed, bound 0.4102405925 
orbit tables built, 1252 orbits in sector 6 (0s)
second layer done (67s)
RESULT certfull dims=5,5 sector=6 orbits=1252 listed_mismatches=0 u=1234 ratio=371543122904963931522/1099511627776 bound=0.3927661877 ceil6=0.392767 (67s)
PASS sector 6 exact ratio computed, bound 0.3927661877 
orbit tables built, 388 orbits in sector 5 (0s)
second layer done (39s)
RESULT certfull dims=5,5 sector=5 orbits=388 listed_mismatches=0 u=59 ratio=44787823456335543066/380178651804 bound=0.3716912173 ceil6=0.371692 (39s)
PASS sector 5 exact ratio computed, bound 0.3716912173 
orbit tables built, 102 orbits in sector 4 (0s)
second layer done (24s)
RESULT certfull dims=5,5 sector=4 orbits=102 listed_mismatches=0 u=100 ratio=36833237229030342642/1099511627776 bound=0.3465409015 ceil6=0.346541 (24s)
PASS sector 4 exact ratio computed, bound 0.3465409015 
orbit tables built, 24 orbits in sector 3 (0s)
second layer done (10s)
RESULT certfull dims=5,5 sector=3 orbits=24 listed_mismatches=0 u=2 ratio=3625163223009524421/483680069128 bound=0.3165948295 ceil6=0.316595 (10s)
PASS sector 3 exact ratio computed, bound 0.3165948295 
orbit tables built, 4 orbits in sector 2 (0s)
second layer done (1s)
RESULT certfull dims=5,5 sector=2 orbits=4 listed_mismatches=0 u=0 ratio=1049114943155251148/843382812592 bound=0.2806758354 ceil6=0.280676 (1s)
PASS sector 2 exact ratio computed, bound 0.2806758354 
orbit tables built, 1 orbits in sector 1 (0s)
second layer done (0s)
RESULT certfull dims=5,5 sector=1 orbits=1 listed_mismatches=0 u=0 ratio=150878284098306048/1099511627776 bound=0.2365872524 ceil6=0.236588 (0s)
PASS sector 1 exact ratio computed, bound 0.2365872524 
orbit tables built, 1 orbits in sector 0 (0s)
second layer done (0s)
RESULT certfull dims=5,5 sector=0 orbits=1 listed_mismatches=0 u=0 ratio=8381577138536448/1099511627776 bound=0.1787785054 ceil6=0.178779 (0s)
PASS sector 0 exact ratio computed, bound 0.1787785054 
FAIL maximum over 13 sectors 0.9322512841, rounded up 0.932252, claimed 0.452010; margin to He 0.452130 is -0.4801213 
SOME CHECK FAILED
the Python checks failed or did not cover all 13 sectors (exit status 1)
SOME CHECK FAILED

real	34m30.388s
user	239m19.996s
sys	0m29.880s
exit status: 1
```
