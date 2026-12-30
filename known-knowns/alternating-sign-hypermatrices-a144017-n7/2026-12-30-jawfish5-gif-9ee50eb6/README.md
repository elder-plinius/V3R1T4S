# Alternating sign hypermatrices: A144017(7) = 57106401448859236 (full win)

- Target: `alternating-sign-hypermatrices-a144017-n7` (`known-unknowns/recreational-math/alternating-sign-hypermatrices-a144017-n7.md`)
- Submission id: `2026-12-30-jawfish5-gif-9ee50eb6`
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton)
- Status: **CONFIRMED_SOLUTION**. Three fresh isolated skeptics (reproduce, novelty, criterion) passed this full win; see `panel/`.

## What
> confirmed_scope: Two independent C++ implementations (forward row-major exact 128-bit meet-in-the-middle DP in claim/code/ashm_m1.cpp and backward column-major materialized 2-prime CRT DP in claim/code/ashm_m2.cpp) each reproduce A144017(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360 and report A144017(7) = 57106401448859236, which is absent from the live OEIS A144017 DATA as of 2026-12-30 and literally satisfies the full success criterion subject to REPRODUCE confirming the n = 7 value and NOVELTY confirming absence from the literature.

### Note on the paths and conditions in the confirmed_scope
The confirmed_scope names paths relative to the reviewed claim folder. In this package, `claim/code/ashm_m1.cpp` is `code/ashm_m1.cpp` and `claim/code/ashm_m2.cpp` is `code/ashm_m2.cpp`, byte for byte the same files (sha256 `ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617` and `57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c`). The claimed object `object/witness.json` is likewise byte for byte the reviewed one (sha256 `9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c`).

Both conditions named in the confirmed_scope were met:
- REPRODUCE confirmed the n = 7 value (`panel/reproduce.md`, pass: true). The reproduce skeptic wrote its own meet-in-the-middle DP, before reading the author's code, and computed a(7) modulo the fresh prime 999999999999999989, getting 57106401448859236. It also reran the author's `code/ashm_m2.cpp` at n = 7 and got A144017(7) = 57106401448859236, and checked a(0)..a(5) with an independent brute force from the definition.
- NOVELTY confirmed absence from the literature (`panel/novelty.md`, pass: true). It found a(7) absent from live OEIS A144017 (DATA, revision history and drafts), from V3R1T4S (TROPHY_CASE.md, known-knowns/, releases, and open and closed pull requests) and from the searched 2025-2026 literature and code.

An alternating sign hypermatrix (ASHM) of order n is an n x n x n array over {0, 1, -1} whose nonzero entries alternate in sign, starting and ending with +1, along every line in all three directions. OEIS A144017 counts them. Each horizontal slice is an alternating sign matrix, and the partial sums of the slices along the vertical direction stay in {0, 1}.

Method 1, `code/ashm_m1.cpp`, is a forward partial-sum dynamic program over D_4 orbits, row-major, with a read-only meet-in-the-middle sum from layer 3 to layer 4 in exact 128-bit arithmetic. Method 2, `code/ashm_m2.cpp`, is a backward partial-sum dynamic program over D_4 orbits, column-major, which materializes the middle layer and reconstructs the count from residues modulo two primes (2^61 - 1 and 10^18 + 3) by the Chinese remainder theorem. Both primes are larger than the result. In the author's run, method 1 took 583.7 s and method 2 took 625.7 s at n = 7 on 3 threads, and both printed A144017(7) = 57106401448859236.

### Caveat on independence
The criterion skeptic noted that both programs belong to the same algorithmic family (a D_4-orbit partial-sum dynamic program with a meet-in-the-middle step that uses vertical reversal) and were written by the same author. The success criterion explicitly lists "the same DP under a different layer order" as a valid example of different methods, and the two programs differ in layer direction, state orientation, transition operator, middle-layer execution, canonicalization, hashing and arithmetic. The reproduce skeptic's own program, written before reading the author's code, gives a third computation of the same value.

## Check it yourself
From this folder, in a fresh shell (needs `sh`, coreutils, `python3` with only the standard library, and `g++` with C++20 support):
```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Rough laptop time: about 10 to 11 minutes, mostly one full n = 7 recomputation with method 1 (about 10 minutes on 3 threads). The script checks `SHA256SUMS` and pinned hashes, checks the content of `object/witness.json`, compiles both programs, runs both for n <= 6 and compares with OEIS A144017(0..6), runs an independent brute-force count from the definition for n <= 5, requires five negative controls to be rejected, recomputes A144017(0..7) with method 1 and checks the n = 7 layer invariants, and checks that the recorded method 2 result and its CRT residues equal the claimed value. If an integrity or content check fails, it prints `FAIL` and exits before the long computation. Method 2 is not rerun at n = 7 by the script; the reproduce skeptic reran it at n = 7 and obtained the same value. Real output is in `verify-it-yourself/RECEIPTS.md`.

## Compared to
| source | cell | value | URL |
|---|---|---|---|
| OEIS A144017, DATA (status source) | a(0)..a(6) | 1, 1, 2, 14, 924, 852960, 27729279360; a(7) absent | https://oeis.org/A144017 |
| this package | a(7) | 57106401448859236 | object/witness.json |

OEIS A144017 was fetched on 2026-12-30T18:15:39Z (HTTP 200, revision 19, last changed 2026-02-11); a(7) was absent, the b-file ended at n = 6, and the draft page showed no pending changes. Fetch details and the page sha256 are in `the-record-we-beat/record.md`. The page itself is not included.

## Not claimed
- No value of A389236 (ASHM Latin-like squares), including the partial win p1, A389236(6).
- No value of A144017(n) for n >= 8.
- No closed formula or recurrence for A144017.
- No claim that the two programs are algorithmically unrelated beyond what the success criterion asks (see the caveat above).

## Credits
- Samuel Zbarsky, who entered A144017 in the OEIS (2008).
- R. A. Brualdi and G. Dahl, "Alternating sign matrices and hypermatrices, and a generalization of Latin squares", Advances in Applied Mathematics 95 (2018), https://doi.org/10.1016/j.aam.2017.11.005.
- Cian O'Brien, for work on alternating sign hypermatrices and Latin-like squares, including A389236 (2020, 2023), https://doi.org/10.1016/j.aam.2020.102097.
- Ludovic Schwob, who computed A144017(6) = 27729279360 (OEIS, 11 Feb 2026).
- Angela Carnevale and Cian O'Brien, "A Bruhat order for Latin squares and alternating sign hypermatrices", arXiv:2605.25727, whose table lists ASHM counts through n = 6.
- Protocol: V3R1T4S, https://github.com/elder-plinius/V3R1T4S.
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton).
