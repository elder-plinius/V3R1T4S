# Receipts (real output)

Full run_checks.sh.

```
== sanity: (3,3) ==
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity: tr(TMD^l) = number of ALL matchings of the quotient graph, (2,2,4) (3,2,4) (2,2,6) 
PASS certificate lines are exactly the orbits of the 18-element group (canonical = minimum mask), cover all 512 states, all values positive; 44 orbits 
peak state bits 13
PASS 40 sampled rows (including the all-ones state) agree with a separate pure-Python expansion of the permanent definition 
RESULT mdcert dims=3,3 states=512 orbits=44 argmax_state=255 ratio=731051554747087/618837374495
ratio decimal (15 places) = 1181.330644975441207
log(ratio)/9 = 0.786044083039586946   (12 places, rounded up: 0.78604408304; 7 places, rounded up: 0.7860441)
PASS exact ratio 731051554747087/618837374495 
PASS claimed 7-place bound 0.7860441 
PASS h3 <= 0.7860441 is below FKLM 0.7862023450 by 0.0001582450 (needed: at least 1e-6) 
elapsed seconds: total 0.8, of which C matrix-vector step 0.2
ALL CHECKS PASS
== claim: (5,4) ==
PASS part cert_md_h3_54.txt.part00 900000 bytes
PASS part cert_md_h3_54.txt.part01 414630 bytes
PASS whole certificate 1314630 bytes sha256 4db684405f609065a95ffe192fcdf672742b3910e7dfff37ed80b02ec0f74c0c
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity: tr(TMD^l) = number of ALL matchings of the quotient graph, (2,2,4) (3,2,4) (2,2,6) 
PASS certificate lines are exactly the orbits of the 20-element group (canonical = minimum mask), cover all 1048576 states, all values positive; 52488 orbits 
peak state bits 25
PASS 40 sampled rows (including the all-ones state) agree with a separate pure-Python expansion of the permanent definition 
RESULT mdcert dims=5,4 states=1048576 orbits=52488 argmax_state=524031 ratio=1891821269973664/281869529
ratio decimal (15 places) = 6711691.315784843135705
log(ratio)/20 = 0.785968076808533207   (12 places, rounded up: 0.785968076809; 7 places, rounded up: 0.7859681)
PASS exact ratio 1891821269973664/281869529 
PASS claimed 7-place bound 0.7859681 
PASS h3 <= 0.7859681 is below FKLM 0.7862023450 by 0.0002342450 (needed: at least 1e-6) 
elapsed seconds: total 17.3, of which C matrix-vector step 14.4
ALL CHECKS PASS
sh verify-it-yourself/run_checks.sh  15.63s user 1.14s system 90% cpu 18.476 total
```

## Rebuild test (2026-12-21)

Real output of the rebuild sequence added on 2026-12-21, run on a 28-core Apple M3 Ultra (macOS on arm64, Apple clang 21.0.0); several of the runs were going at the same time. The package checker did not change, so the receipts above still describe it. The lines starting `$`, `exit status` and `elapsed seconds` were added by the test runner.

The generator prints its own figures to ten places without rounding up: for (5,4) it prints `h_3 <= 0.7859680768`, and the exact value is 0.785968076808533... The claim is the value rounded up to seven places, 0.7859681, as printed by the checker. The generator's lines for the other cross-sections are not part of this claim.

### The rebuild script, from a clean copy of the package

```
$ sh how-we-built-it/rebuild.sh ../rebuild-h3
== build: cc -O2 -o cubic_md_h3 cubic_md_h3.c -lm
== mkdir -p results
== run: ./cubic_md_h3   (about two minutes)
=== 3D MONOMER-DIMER ENTROPY h_3 UPPER BOUNDS (Published: <= 0.7862023450) ===
(m,n)=(2,2) [NV= 4, orbits=    6]: h_3 <= 0.7875213012 (spread [0.7875213012, 0.7875213012]), max ratio 6569077928250837 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,2) [NV= 6, orbits=   14]: h_3 <= 0.7865699342 (spread [0.7865699342, 0.7865699342]), max ratio 31554237076853152 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,3) [NV= 9, orbits=   44]: h_3 <= 0.7860440830 (spread [0.7860440830, 0.7860440830]), max ratio 731051554747087 / 618837374495 at oid=42 [0.00s]
(m,n)=(4,2) [NV= 8, orbits=   40]: h_3 <= 0.7864887879 (spread [0.7864887879, 0.7864887879]), max ratio 1876829950380335 / 3474425469056 at oid=36 [0.00s]
(m,n)=(4,3) [NV=12, orbits=  352]: h_3 <= 0.7859979651 (spread [0.7859979651, 0.7859979651]), max ratio 281474976710656 / 22551988607 at oid=351 [0.02s]
(m,n)=(4,4) [NV=16, orbits= 2209]: h_3 <= 0.7859709766 (spread [0.7859709765, 0.7859709766]), max ratio 281474976710656 / 972644338 at oid=2208 [0.76s]
(m,n)=(5,3) [NV=15, orbits= 2192]: h_3 <= 0.7859926284 (spread [0.7859926284, 0.7859926284]), max ratio 281474976710656 / 2133810619 at oid=2191 [0.45s]
(m,n)=(5,4) [NV=20, orbits=52488]: h_3 <= 0.7859680768 (spread [0.7859680766, 0.7859680768]), max ratio 1891821269973664 / 281869529 at oid=52485 [123.26s]
== check the output results/cert_md_h3_54.txt
data rows: 52488 (expected 52488)
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity: tr(TMD^l) = number of ALL matchings of the quotient graph, (2,2,4) (3,2,4) (2,2,6) 
PASS certificate lines are exactly the orbits of the 20-element group (canonical = minimum mask), cover all 1048576 states, all values positive; 52488 orbits 
peak state bits 25
PASS 40 sampled rows (including the all-ones state) agree with a separate pure-Python expansion of the permanent definition 
RESULT mdcert dims=5,4 states=1048576 orbits=52488 argmax_state=524031 ratio=1891821269973664/281869529
ratio decimal (15 places) = 6711691.315784843135705
log(ratio)/20 = 0.785968076808533207   (12 places, rounded up: 0.785968076809; 7 places, rounded up: 0.7859681)
PASS exact ratio 1891821269973664/281869529 
PASS claimed 7-place bound 0.7859681 
PASS h3 <= 0.7859681 is below FKLM 0.7862023450 by 0.0002342450 (needed: at least 1e-6) 
elapsed seconds: total 15.8, of which C matrix-vector step 13.2
ALL CHECKS PASS
the rebuilt file is byte-identical to the shipped object (its two parts joined)
REBUILD OK
exit status: 0
elapsed seconds: 142
```

### The same steps typed by hand, from a clean copy of the package

```
$ mkdir ../rebuild-h3 && cd ../rebuild-h3
$ cc -O2 -o cubic_md_h3 ../2026-10-19-calgulbenkian-4db68440/how-we-built-it/cubic_md_h3.c -lm
exit status: 0
$ mkdir -p results
$ ./cubic_md_h3
=== 3D MONOMER-DIMER ENTROPY h_3 UPPER BOUNDS (Published: <= 0.7862023450) ===
(m,n)=(2,2) [NV= 4, orbits=    6]: h_3 <= 0.7875213012 (spread [0.7875213012, 0.7875213012]), max ratio 6569077928250837 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,2) [NV= 6, orbits=   14]: h_3 <= 0.7865699342 (spread [0.7865699342, 0.7865699342]), max ratio 31554237076853152 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,3) [NV= 9, orbits=   44]: h_3 <= 0.7860440830 (spread [0.7860440830, 0.7860440830]), max ratio 731051554747087 / 618837374495 at oid=42 [0.00s]
(m,n)=(4,2) [NV= 8, orbits=   40]: h_3 <= 0.7864887879 (spread [0.7864887879, 0.7864887879]), max ratio 1876829950380335 / 3474425469056 at oid=36 [0.00s]
(m,n)=(4,3) [NV=12, orbits=  352]: h_3 <= 0.7859979651 (spread [0.7859979651, 0.7859979651]), max ratio 281474976710656 / 22551988607 at oid=351 [0.02s]
(m,n)=(4,4) [NV=16, orbits= 2209]: h_3 <= 0.7859709766 (spread [0.7859709765, 0.7859709766]), max ratio 281474976710656 / 972644338 at oid=2208 [0.75s]
(m,n)=(5,3) [NV=15, orbits= 2192]: h_3 <= 0.7859926284 (spread [0.7859926284, 0.7859926284]), max ratio 281474976710656 / 2133810619 at oid=2191 [0.45s]
(m,n)=(5,4) [NV=20, orbits=52488]: h_3 <= 0.7859680768 (spread [0.7859680766, 0.7859680768]), max ratio 1891821269973664 / 281869529 at oid=52485 [123.10s]
exit status: 0
$ test -s results/cert_md_h3_54.txt
exit status: 0
$ grep -c -v '^#' results/cert_md_h3_54.txt
52488
$ H3_TMP="$PWD/check_tmp" python3 -I ../2026-10-19-calgulbenkian-4db68440/verify-it-yourself/check_h3.py 5 4 results/cert_md_h3_54.txt 1891821269973664 281869529 0.7859681
RESULT trace dims=2,2 l=4 vertices=16 perfect_matchings=4752 tr(T^l)=4752 all_matchings=306305 tr(TMD^l)=306305 EQUAL
RESULT trace dims=3,2 l=4 vertices=24 perfect_matchings=194244 tr(T^l)=194244 all_matchings=162589284 tr(TMD^l)=162589284 EQUAL
RESULT trace dims=2,2 l=6 vertices=24 perfect_matchings=190992 tr(T^l)=190992 all_matchings=162465104 tr(TMD^l)=162465104 EQUAL
PASS trace identity: tr(TMD^l) = number of ALL matchings of the quotient graph, (2,2,4) (3,2,4) (2,2,6) 
PASS certificate lines are exactly the orbits of the 20-element group (canonical = minimum mask), cover all 1048576 states, all values positive; 52488 orbits 
peak state bits 25
PASS 40 sampled rows (including the all-ones state) agree with a separate pure-Python expansion of the permanent definition 
RESULT mdcert dims=5,4 states=1048576 orbits=52488 argmax_state=524031 ratio=1891821269973664/281869529
ratio decimal (15 places) = 6711691.315784843135705
log(ratio)/20 = 0.785968076808533207   (12 places, rounded up: 0.785968076809; 7 places, rounded up: 0.7859681)
PASS exact ratio 1891821269973664/281869529 
PASS claimed 7-place bound 0.7859681 
PASS h3 <= 0.7859681 is below FKLM 0.7862023450 by 0.0002342450 (needed: at least 1e-6) 
elapsed seconds: total 15.9, of which C matrix-vector step 13.3
ALL CHECKS PASS
exit status: 0
$ shasum -a 256 results/cert_md_h3_54.txt
4db684405f609065a95ffe192fcdf672742b3910e7dfff37ed80b02ec0f74c0c  results/cert_md_h3_54.txt
elapsed seconds: 142
```

### Without `results/` the output is missing, and that fails the rebuild

The program alone, in a fresh directory with no `results/` folder: it ends with status 0 and writes no certificate.

```
$ cc -O2 -o cubic_md_h3 cubic_md_h3.c -lm   (fresh directory, no results/ folder)
$ ./cubic_md_h3
=== 3D MONOMER-DIMER ENTROPY h_3 UPPER BOUNDS (Published: <= 0.7862023450) ===
(m,n)=(2,2) [NV= 4, orbits=    6]: h_3 <= 0.7875213012 (spread [0.7875213012, 0.7875213012]), max ratio 6569077928250837 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,2) [NV= 6, orbits=   14]: h_3 <= 0.7865699342 (spread [0.7865699342, 0.7865699342]), max ratio 31554237076853152 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,3) [NV= 9, orbits=   44]: h_3 <= 0.7860440830 (spread [0.7860440830, 0.7860440830]), max ratio 731051554747087 / 618837374495 at oid=42 [0.00s]
(m,n)=(4,2) [NV= 8, orbits=   40]: h_3 <= 0.7864887879 (spread [0.7864887879, 0.7864887879]), max ratio 1876829950380335 / 3474425469056 at oid=36 [0.00s]
(m,n)=(4,3) [NV=12, orbits=  352]: h_3 <= 0.7859979651 (spread [0.7859979651, 0.7859979651]), max ratio 281474976710656 / 22551988607 at oid=351 [0.02s]
(m,n)=(4,4) [NV=16, orbits= 2209]: h_3 <= 0.7859709766 (spread [0.7859709765, 0.7859709766]), max ratio 281474976710656 / 972644338 at oid=2208 [0.76s]
(m,n)=(5,3) [NV=15, orbits= 2192]: h_3 <= 0.7859926284 (spread [0.7859926284, 0.7859926284]), max ratio 281474976710656 / 2133810619 at oid=2191 [0.45s]
(m,n)=(5,4) [NV=20, orbits=52488]: h_3 <= 0.7859680768 (spread [0.7859680766, 0.7859680768]), max ratio 1891821269973664 / 281869529 at oid=52485 [123.21s]
exit status: 0
$ ls
cubic_md_h3
elapsed seconds: 125
```

A test copy of `rebuild.sh` with the `mkdir -p results` step removed:

```
$ sh how-we-built-it/rebuild.sh ../rebuild-h3     (test copy of the script with the mkdir -p results step removed)
== build: cc -O2 -o cubic_md_h3 cubic_md_h3.c -lm
== run: ./cubic_md_h3   (about two minutes)
=== 3D MONOMER-DIMER ENTROPY h_3 UPPER BOUNDS (Published: <= 0.7862023450) ===
(m,n)=(2,2) [NV= 4, orbits=    6]: h_3 <= 0.7875213012 (spread [0.7875213012, 0.7875213012]), max ratio 6569077928250837 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,2) [NV= 6, orbits=   14]: h_3 <= 0.7865699342 (spread [0.7865699342, 0.7865699342]), max ratio 31554237076853152 / 281474976710656 at oid=0 [0.00s]
(m,n)=(3,3) [NV= 9, orbits=   44]: h_3 <= 0.7860440830 (spread [0.7860440830, 0.7860440830]), max ratio 731051554747087 / 618837374495 at oid=42 [0.00s]
(m,n)=(4,2) [NV= 8, orbits=   40]: h_3 <= 0.7864887879 (spread [0.7864887879, 0.7864887879]), max ratio 1876829950380335 / 3474425469056 at oid=36 [0.00s]
(m,n)=(4,3) [NV=12, orbits=  352]: h_3 <= 0.7859979651 (spread [0.7859979651, 0.7859979651]), max ratio 281474976710656 / 22551988607 at oid=351 [0.02s]
(m,n)=(4,4) [NV=16, orbits= 2209]: h_3 <= 0.7859709766 (spread [0.7859709765, 0.7859709766]), max ratio 281474976710656 / 972644338 at oid=2208 [0.76s]
(m,n)=(5,3) [NV=15, orbits= 2192]: h_3 <= 0.7859926284 (spread [0.7859926284, 0.7859926284]), max ratio 281474976710656 / 2133810619 at oid=2191 [0.45s]
(m,n)=(5,4) [NV=20, orbits=52488]: h_3 <= 0.7859680768 (spread [0.7859680766, 0.7859680768]), max ratio 1891821269973664 / 281869529 at oid=52485 [123.19s]
== check the output results/cert_md_h3_54.txt
the program did not write results/cert_md_h3_54.txt
REBUILD FAILED
exit status: 1
$ ls ../rebuild-h3
cubic_md_h3
elapsed seconds: 126
```
