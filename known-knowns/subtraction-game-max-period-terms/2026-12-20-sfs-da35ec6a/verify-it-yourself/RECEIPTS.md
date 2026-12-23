# Verification runs

NUMERICAL. Single-process builds and serial calculations, low priority. The two trials used separate clean input directories, new temporary directories and the same program files. The times include compilation, disk I/O and the complete final comparison. A successful run has shell exit zero and ends with PASS. The timing directory under how-we-built-it has the raw standard output, UTC times, input object digests and exit codes.

## Unchanged input

The command `sh verify-it-yourself/run_checks.sh` ran from 2026-12-20T12:54:11.171983+00:00 through 2026-12-20T12:58:11.237410+00:00. It took 240.063898 seconds and exited 0. Standard error was empty. The complete standard output follows.

```text
legal play and literal recurrence 2 5 7 9 11 15 17 22 23 24 25 27 29 onset 252 period 18090
legal play and literal recurrence 2 5 7 9 11 17 21 22 23 24 25 27 29 onset 230 period 18090
compiled window 4aaaa728d24580e326b55e1c0e03f49217734ab79b6a11b0110f83c0bca309ff
compiled replay f4ba29e4ccf5841444188f149bbe61a0b91a4a96314366a4747adfef2935c75e
compiled timetables 0ef2a3fa8ef0435b0b121065f9c48ffc359b5ae5dc2431cfa67e625132d4d3b0
compiled outcome 513179aebae1855b1a6cfed47d47e5e19c148bb6e4ee7f8e78937a89fb26b654
nimber 23 all sets 4194304 first gap 3570 row 37fe91a14bbfeed4642cc39ba70f83662b813c3e66f7475aa11ae8b8285bebc9
outcome 25 16777216 1036 1 422 labels ce056fef8698e01c63aedf7832bb5d517f87d270cdddeadbf63f1a3e314afe7d
binary 25 full histogram 69d56b5ece755fac3ef4d82a4727c16484be20ff6819ebfff6f3388e366bb5a8
window all 400 controls and 4 recorded intervals matched
replay all 400 controls and 4 recorded intervals matched
independently regenerated through 8388608
independently regenerated through 16777216
independently regenerated through 25165824
independently regenerated through 33554432
independently regenerated through 41943040
independently regenerated through 50331648
independently regenerated through 58720256
independently regenerated through 67108864
independently regenerated through 75497472
independently regenerated through 83886080
independently regenerated through 92274688
independently regenerated through 100663296
independently regenerated through 109051904
independently regenerated through 117440512
independently regenerated through 125829120
independently regenerated through 134217728
independently regenerated through 142606336
independently regenerated through 150994944
independently regenerated through 159383552
independently regenerated through 167772160
independently regenerated through 176160768
independently regenerated through 184549376
independently regenerated through 192937984
independently regenerated through 201326592
independently regenerated through 209715200
independently regenerated through 218103808
independently regenerated through 226492416
independently regenerated through 234881024
independently regenerated through 243269632
independently regenerated through 251658240
independently regenerated through 260046848
independently regenerated through 268435456
ordered labels SHA-256 9ac68b5c3ac8ae1d38762d5bac60a59adcafb93cd6a5649b18d762e6d725d3b3
controls: 400
best_control: 468
real: 18090
real_beats_all_controls: yes
command: sh verify-it-yourself/run_checks.sh
independent sweep matched both sets of 512 interval records, all 268435456 labels
distinct periods 2388 maximising sets 2
terminal object comparison equal da35ec6ac14ca52d971c0eb5f6176756b867f2c60df46b1d0474b147a466b8fb
PASS
```

## Changed input

In a second copy, starting with the smallest period, select the first two non-extreme bins of count at least two. Decrease the first by one and increase the second by one. All counts remain positive, the total stays fixed, and the set of attaining moves is unchanged. The same command ran from 2026-12-20T12:58:19.395178+00:00 through 2026-12-20T13:02:19.522303+00:00. It took 240.127793 seconds and exited 1. The altered object's SHA-256 was 14d75fa2e68d6ad6aeda41089e8aa5bde83cc3ea67e6f1642faa8a7b2d22c04a. Standard output ended as follows.

```text
independently regenerated through 268435456
ordered labels SHA-256 9ac68b5c3ac8ae1d38762d5bac60a59adcafb93cd6a5649b18d762e6d725d3b3
controls: 400
best_control: 468
real: 18090
real_beats_all_controls: yes
command: sh verify-it-yourself/run_checks.sh
FAIL
```

The final diagnostic on standard error was `ValueError: final object differs from full regeneration`. The failure came after regenerating the last interval. The recorded-output check uses the same deterministic edit to verify the altered input digest.
