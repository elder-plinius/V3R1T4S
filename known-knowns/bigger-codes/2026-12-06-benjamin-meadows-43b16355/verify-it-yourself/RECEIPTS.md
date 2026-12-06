# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-06T14:05:47Z (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3
n = 22, d = 4, w = 7, words read: 8356
pairs checked: 34907190 (all of them)
distance distribution: 4:514225 6:3173677 8:9856549 10:12858894 12:7185344 14:1318501
minimum distance: 4
table lower bound 8338, upper bound 10032, size 8356: margin over the lower bound 18
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 6) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 6, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-06T14:01:33Z (GCC 14.2 (g++ -O2) on Linux x86-64, one core at nice 10, 574 s from start to end):

```
fetched https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk (sha256 matches)
stage 1 output sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0
stage 2 last improvement: newbest 8347 thread 0 iter 5773
stage 2 output sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0
stage 3: SUCCESS tid 0 iter 9402 size 8348
stage 3 output sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
stage 4: SUCCESS tid 0 iter 26960613 size 8356
output equals the object file byte for byte (sha256 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3)
PASS
```
