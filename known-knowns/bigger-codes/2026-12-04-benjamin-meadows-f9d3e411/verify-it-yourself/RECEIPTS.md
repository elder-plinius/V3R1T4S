# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-04T13:50:01Z (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
n = 22, d = 4, w = 7, words read: 8348
pairs checked: 34840378 (all of them)
distance distribution: 4:513974 6:3166851 8:9837367 10:12834306 12:7171698 14:1316182
minimum distance: 4
table lower bound 8338, upper bound 10032, size 8348: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-04T13:50:26Z (GCC 14.2 (g++ -O2) on Linux x86-64, one core at nice 10, 56 s from start to end):

```
fetched https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk (sha256 matches)
stage 1 output sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0
stage 2 last improvement: newbest 8347 thread 0 iter 5773
stage 2 output sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0
stage 3: SUCCESS tid 0 iter 9402 size 8348
output equals the object file byte for byte (sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024)
PASS
```
