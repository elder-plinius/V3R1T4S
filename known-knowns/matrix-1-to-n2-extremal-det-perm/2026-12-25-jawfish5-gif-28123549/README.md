# Matrices filled with 1..n^2 (Pfoertner's OEIS family): partial win p1, A350859(7) (maximum permanent of a 7 x 7 matrix filled with the first 49 primes), permanent 734767410804026256 against the p1 reference 706643486981929248

Submission id: 2026-12-25-jawfish5-gif-28123549
Target: matrix-1-to-n2-extremal-det-perm
Claim type: partial win p1 (one cell only: A350859(7))

## What

Claimed scope (one cell only):

> Partial win p1 only, one cell: data/A350859_7_matrix.txt is a 7 x 7 matrix whose 49 entries are exactly the first 49 primes, each once, and whose exact permanent is 734767410804026256, which is strictly larger than the p1 reference value 706643486981929248 obtained by putting the first 49 primes into the rank pattern of the A350566(7) record matrix (the k-th smallest entry replaced by the k-th prime); this is a candidate for partial win p1 on A350859(7), not a main win of matrix-1-to-n2-extremal-det-perm, not a bound published in the OEIS, and not an exact value of A350859(7).

Status: CONFIRMED_PARTIAL. The completed three-skeptic panel is recorded in panel/criterion.md, panel/reproduce.md, panel/novelty.md and panel/gate.md; all three independent skeptics returned pass: true (3/3), and panel/gate.md records status: CONFIRMED_PARTIAL.

A350859(7) is the maximum permanent of a 7 x 7 matrix whose entries are a permutation of the first 49 prime numbers. The OEIS entry lists A350859 only up to n = 6, and partial win p1 of the target defines the comparison: an explicit matrix whose exact permanent beats the reference value obtained by putting the primes into the rank pattern of the A350566(7) record matrix, the k-th smallest entry being replaced by the k-th prime. The verifiers recompute this reference.

- Object: data/A350859_7_matrix.txt, seven lines of seven decimal integers (sha256 28123549cf5daee4d5bd89a949295bbc3d9d501c9a2ad7b9449aa851a285f9f7). object/A350859_7_matrix.txt is a byte-identical copy kept for the kit layout (kit/SUBMIT.md section 1 asks for object/).
- Witness: the 7 x 7 matrix

    193  17  83 139 107 173   7
    191  11  73 149 101 181   3
    137  37 109 167 131 151  23
     97  53 163 127 179 103  43
     79  67 197 113 157  89  59
      5 223  61  31  41  19 211
      2 199  71  29  47  13 227

- Reference: the A350566(7) record matrix (Pontus von Broemssen, Mar 20 2025: a(7) >= 38677691168324)

      1  4 14 25 39 42 45
      5  6 16 26 38 40 43
     11 12 22 29 35 36 37
     17 19 23 41 30 28 27
     33 34 44 24 18 15 13
     48 46 32 21 10  8  3
     49 47 31 20  9  7  2

  becomes, after replacing the k-th smallest entry by the k-th prime,

      2   7  43  97 167 181 197
     11  13  53 101 163 173 191
     31  37  79 109 149 151 157
     59  67  83 179 113 107 103
    137 139 193  89  61  47  41
    223 199 131  73  29  19   5
    227 211 127  71  23  17   3

  whose permanent is 706643486981929248.
- Check: two independently written verifiers with no external dependencies. verify-it-yourself/verify_ryser.py (pure Python standard library) computes both permanents with Ryser's formula; verify-it-yourself/verify_glynn.c (standalone C11, __int128) computes both with Glynn's formula. Each generates the first 49 primes by trial division, checks the 7 x 7 shape and exact multiset equality, rebuilds the reference from the embedded A350566(7) rank pattern, and checks the strict inequality. Both find witness permanent 734767410804026256 > reference permanent 706643486981929248, a difference of +28123923822097008.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: iterated local search followed by tabu search over pair swaps in how-we-built-it/sa.c, started from the p1 reference matrix. See HOW_WE_FOUND_IT.md, PROVENANCE.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh into a temporary folder, has both verifiers accept the witness, and runs tightened negative controls on both verifiers: (a) a wrong multiset (one prime replaced by another prime already present), (b) a non-prime entry (227 replaced by 228), (c) wrong dimensions (last row dropped), and (d) a valid 49-prime matrix that only ties the reference (the p1 reference matrix itself). Every copy into the temporary folder is checked with cmp, each mutation is checked to change only the intended line(s), and each rejection must exit with status 1 and print the exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | comparison value | this package | fetched (UTC) |
|---|---|---|---|---|
| OEIS A350859 (https://oeis.org/A350859), data through n = 6 only | A350859(7), maximum permanent, first 49 primes | no published bound | 734767410804026256 | 2026-12-25T17:37:33Z |
| p1 reference recomputed from the A350566(7) record matrix (https://oeis.org/A350566) | A350859(7), partial win p1 | 706643486981929248 | 734767410804026256 | 2026-12-25T17:37:33Z |

Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- Not a main win of matrix-1-to-n2-extremal-det-perm: none of the main cells A085000(8), A085000(9), A085000(10), A180128(8), A350566(7), A350565(7), A358487(7) or A301371(10) is claimed.
- Not the other p1 cell A350858(7) (minimum permanent); that cell, if claimed, has its own separate package.
- No exact value of A350859(7), and no claim that 734767410804026256 is optimal; the local search is heuristic.
- No bound is submitted to the OEIS; submitting to the OEIS is an action for a human.
- Nothing beyond the claimed scope quoted under "## What".

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- The OEIS Foundation Inc., entries A350859 (https://oeis.org/A350859), A350566 (https://oeis.org/A350566), and A350858 (https://oeis.org/A350858); A350859 by Stefano Spezia, with a(4)-a(6) from Hugo Pfoertner; the A350566(7) record matrix by Pontus von Broemssen, Mar 20 2025.
- Hugo Pfoertner, curator of this family of OEIS entries on extremal determinants and permanents.
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif, with AI assistance from Grok Bot (Newton). See AI_DISCLOSURE.md.

## Three-skeptic panel

Completed. The three independent skeptics each returned `pass: true` (3/3): `panel/criterion.md` (CRITERION), `panel/reproduce.md` (REPRODUCE) and `panel/novelty.md` (NOVELTY). The honesty gate `panel/gate.md` records `status: CONFIRMED_PARTIAL`.


## Confirmed Scope

> confirmed_scope: Partial win p1 on the single cell A350859(7) only: data/A350859_7_matrix.txt is a 7 x 7 matrix containing each of the first 49 primes exactly once, and its exact permanent 734767410804026256 is strictly larger than the reference permanent 706643486981929248 obtained by replacing the k-th smallest entry of the live OEIS A350566(7) record matrix (Pontus von Bromssen, Mar 20 2025) with the k-th prime; this is not a main win, not an OEIS-published bound, and not an exact value of A350859(7).
