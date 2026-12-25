# Matrices filled with 1..n^2 (Pfoertner's OEIS family): partial win p1, A350858(7) (minimum permanent of a 7 x 7 matrix filled with the first 49 primes), permanent 25858416181497744 against the p1 reference 25891882449166752

Submission id: 2026-12-25-jawfish5-gif-3ff9a45a
Target: matrix-1-to-n2-extremal-det-perm
Claim type: partial win p1 (one cell only: A350858(7))

## What

Claimed scope (one cell only):

> Partial win p1 only, one cell: data/A350858_7_matrix.txt is a 7 x 7 matrix whose 49 entries are exactly the first 49 primes, each once, and whose exact permanent is 25858416181497744, which is strictly smaller than the p1 reference value 25891882449166752 obtained by putting the first 49 primes into the rank pattern of the A350565(7) record matrix (the k-th smallest entry replaced by the k-th prime); this is a candidate for partial win p1 on A350858(7), not a main win of matrix-1-to-n2-extremal-det-perm, not a bound published in the OEIS, and not an exact value of A350858(7).

Status: CONFIRMED_PARTIAL. The completed three-skeptic panel is recorded in panel/criterion.md, panel/reproduce.md, panel/novelty.md and panel/gate.md; all three independent skeptics returned pass: true (3/3), and panel/gate.md records status: CONFIRMED_PARTIAL.

A350858(7) is the minimum permanent of a 7 x 7 matrix whose entries are a permutation of the first 49 prime numbers. The OEIS entry lists A350858 only up to n = 6, and partial win p1 of the target defines the comparison: an explicit matrix whose exact permanent beats the reference value obtained by putting the primes into the rank pattern of the A350565(7) record matrix, the k-th smallest entry being replaced by the k-th prime. The verifiers recompute this reference.

- Object: data/A350858_7_matrix.txt, seven lines of seven decimal integers (sha256 3ff9a45a86c73807a8bb3cb75f0df05c1dd463427ab367577199fa39fdf9ff37). object/A350858_7_matrix.txt is a byte-identical copy kept for the kit layout (kit/SUBMIT.md section 1 asks for object/).
- Witness: the 7 x 7 matrix

      2   3   5   7  11  13  17
     19  43  61  79 113 127 149
     23  47  73  97 137 151 173
     29  53  83 107 157 167 193
     31  59  89 109 163 179 199
     37  67 101 131 181 197 223
     41  71 103 139 191 211 227

- Reference: the A350565(7) record matrix (Pontus von Broemssen, Aug 30 2025: a(7) <= 4755379618016)

      1  2  3  4  5  6  7
      8 14 19 23 29 33 36
      9 15 21 26 32 37 41
     10 16 22 28 35 40 44
     11 17 24 30 38 43 46
     12 18 25 31 39 45 48
     13 20 27 34 42 47 49

  becomes, after replacing the k-th smallest entry by the k-th prime,

      2   3   5   7  11  13  17
     19  43  67  83 109 137 151
     23  47  73 101 131 157 179
     29  53  79 107 149 173 193
     31  59  89 113 163 191 199
     37  61  97 127 167 197 223
     41  71 103 139 181 211 227

  whose permanent is 25891882449166752.
- Check: two independently written verifiers with no external dependencies. verify-it-yourself/verify_ryser.py (pure Python standard library) computes both permanents with Ryser's formula; verify-it-yourself/verify_glynn.c (standalone C11, __int128) computes both with Glynn's formula. Each generates the first 49 primes by trial division, checks the 7 x 7 shape and exact multiset equality, rebuilds the reference from the embedded A350565(7) rank pattern, and checks the strict inequality. Both find witness permanent 25858416181497744 < reference permanent 25891882449166752, a difference of -33466267669008.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: iterated local search (steepest descent over pair swaps, then random kicks) in how-we-built-it/sa.c, started from the p1 reference matrix. See HOW_WE_FOUND_IT.md, PROVENANCE.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh into a temporary folder, has both verifiers accept the witness, and runs tightened negative controls on both verifiers: (a) a wrong multiset (one prime replaced by another prime already present), (b) a non-prime entry (227 replaced by 228), (c) wrong dimensions (last row dropped), and (d) a valid 49-prime matrix that only ties the reference (the p1 reference matrix itself). Every copy into the temporary folder is checked with cmp, each mutation is checked to change only the intended line(s), and each rejection must exit with status 1 and print the exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | comparison value | this package | fetched (UTC) |
|---|---|---|---|---|
| OEIS A350858 (https://oeis.org/A350858), data through n = 6 only | A350858(7), minimum permanent, first 49 primes | no published bound | 25858416181497744 | 2026-12-25T17:37:33Z |
| p1 reference recomputed from the A350565(7) record matrix (https://oeis.org/A350565) | A350858(7), partial win p1 | 25891882449166752 | 25858416181497744 | 2026-12-25T17:37:33Z |

Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- Not a main win of matrix-1-to-n2-extremal-det-perm: none of the main cells A085000(8), A085000(9), A085000(10), A180128(8), A350566(7), A350565(7), A358487(7) or A301371(10) is claimed.
- Not the other p1 cell A350859(7) (maximum permanent); that cell, if claimed, has its own separate package.
- No exact value of A350858(7), and no claim that 25858416181497744 is optimal; the local search is heuristic.
- No bound is submitted to the OEIS; submitting to the OEIS is an action for a human.
- Nothing beyond the claimed scope quoted under "## What".

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- The OEIS Foundation Inc., entries A350858 (https://oeis.org/A350858), A350565 (https://oeis.org/A350565), and A350859 (https://oeis.org/A350859); A350858 by Stefano Spezia, with a(4)-a(6) from Hugo Pfoertner; the A350565(7) record matrix by Pontus von Broemssen, Aug 30 2025.
- Hugo Pfoertner, curator of this family of OEIS entries on extremal determinants and permanents.
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif, with AI assistance from Grok Bot (Newton). See AI_DISCLOSURE.md.

## Three-skeptic panel

Completed. The three independent skeptics each returned `pass: true` (3/3): `panel/criterion.md` (CRITERION), `panel/reproduce.md` (REPRODUCE) and `panel/novelty.md` (NOVELTY). The honesty gate `panel/gate.md` records `status: CONFIRMED_PARTIAL`.


## Confirmed Scope

> confirmed_scope: Partial win p1 on the single cell A350858(7) only: data/A350858_7_matrix.txt is a 7 x 7 matrix containing each of the first 49 primes exactly once, and its exact permanent 25858416181497744 is strictly smaller than the reference permanent 25891882449166752 obtained by replacing the k-th smallest entry of the live OEIS A350565(7) record matrix (Pontus von Bromssen, Aug 30 2025) with the k-th prime; this is not a main win, not an OEIS-published bound, and not an exact value of A350858(7).
