# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-06T14:11:09Z (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
n = 22, d = 4, w = 8, words read: 16545
pairs checked: 136860240 (all of them)
distance distribution: 4:1258083 6:8426685 8:30373787 10:47690069 12:36101085 14:11718790 16:1291741
minimum distance: 4
table lower bound 16527, upper bound 20674, size 16545: margin over the lower bound 18
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 8) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 8, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-06T14:13:33Z (GCC 14.2 (g++ -O2) on Linux x86-64, one core at nice 10, 15 s from start to end):

```
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/d.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ag.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ap.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/j.pk (sha256 matches)
stage 1 output sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff
stage 2: SUCCESS tid 0 iter 84294 size 16529
stage 2 output sha256 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad
stage 3: SUCCESS tid 0 iter 329047 size 16545
output equals the object file byte for byte (sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677)
PASS
```
