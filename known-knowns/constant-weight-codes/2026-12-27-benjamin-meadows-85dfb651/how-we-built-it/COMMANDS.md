# Commands

All runs were on one Linux x86-64 machine (Ubuntu 24.04 under WSL, g++ 13.3.0), at nice 19, 2026-12-27.

## Program

rr.cpp (sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215) with cwlib.hpp (sha256 fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b), our own program, the same two files byte for byte as in pull request #1568 of this repository. Compiled with

```
g++ -O2 -mpopcnt -std=c++17 -o rr rr.cpp
```

This command, run again on the same machine on 2026-12-27, gave a binary with sha256 4eb5cd1a68a7e73ae30224be08b4b4d505ef36f88ea008e507abe2cd960e6206, the sha256 of the binary that made the object (logs/replay-of-original-command.log). How rr works is described at the top of rr.cpp: each round removes a region of the code (the words matching a random 0/1 pattern on 1 to 8 random coordinates, or the words sharing the most ones with a random code word, chosen at random), lists every weight-w word compatible with the rest of the code and closer than d to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. It has no clock, no threads and no time limit.

## Start file

```
python3 hex_to_rows.py a19.4.7.3312H 19 rows/19.4.7.txt
```

a19.4.7.3312H is https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H (sha256 821776afa9e624e2de08d620caae448c369b32c1ea15f0c2cc29ea2ad454050a); the rows file has sha256 718b47644cf9a72c1bee71268f9b10f0f4c28b426327acc5e52954643e429c9a.

## Runs, in order

1. Fill test (is the start code maximal?), log logs/original-fill-seed1-run.log:

```
timeout 1200 nice -n 19 ./rr 19 4 7 rows/19.4.7.txt maxi/19.4.7.txt --seed 1 --rounds 0
```

   Result: `fill: 0 free words, added 0, M 3312`. No output file is written when nothing is added, so the next run started from the rows file.

2. The run that found the object, log logs/original-rr-seed202-run.log:

```
timeout 600 nice -n 19 ./rr 19 4 7 rows/19.4.7.txt res/19-4-7-pbig.txt --seed 202 --iters 30000 --fmin 0.20 --fmax 0.40 --work 1e8 --rounds 1000000000 --no-fill
```

   It reached 3327 words in round 23 and nothing larger in the 600 seconds (between 200 and 300 rounds). The output file res/19-4-7-pbig.txt is the object (sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d).

3. A continuation from the object, log logs/original-rr-seed301-continuation.log:

```
timeout 5400 nice -n 19 ./rr 19 4 7 res/19-4-7-pbig.txt res/19-4-7-cbig301.txt --seed 301 --iters 30000 --fmin 0.20 --fmax 0.40 --work 1e8 --rounds 1000000000 --no-fill
```

   Nothing larger than 3327 in 90 minutes (about 1800 rounds).

A second probe from the same start with seed 201 and the default ruin sizes (`--seed 201 --iters 20000`) reached 3326 words; it is not in the ancestry of the object.

## Replays (2026-12-27, same machine, a fresh folder)

- `sh how-we-built-it/rebuild.sh` (logs/rebuild-run.log): run 2 for 23 rounds; PASS, the words equal the object's byte for byte and the header differs only in `--rounds 23`.
- Run 2 repeated exactly, with the freshly compiled binary and the start file made from a fresh download (logs/replay-of-original-command.log): 3327 in round 23, output file sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d, identical to the object byte for byte.
