# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-04T13:49:57Z (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
n = 25, d = 4, w = 6, words read: 7891
pairs checked: 31129995 (all of them)
distance distribution: 4:502468 6:3347696 8:10259366 10:12237670 12:4782795
minimum distance: 4
table lower bound 7800, upper bound 8379, size 7891: margin over the lower bound 91
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 18 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-04T13:50:26Z (GCC 14.2 (g++ -O2) on Linux x86-64, one core at nice 10, 284 s from start to end):

```
fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 matches)
start words: 7800
improvements logged: 84
last improvement: NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847
output equals the object file byte for byte (sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d)
PASS
```
