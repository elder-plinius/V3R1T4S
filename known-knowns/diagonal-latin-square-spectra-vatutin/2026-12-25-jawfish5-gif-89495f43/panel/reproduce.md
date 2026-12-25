---
role: reproduce
date: 2026-12-25
package: 2026-12-25-jawfish5-gif-89495f43
cell: A307163(21)
claimed_value: 7
baseline_value: 11
context: subagent
pass: true
---

# Skeptic 1 (REPRODUCE): diagonal-latin-square-spectra-vatutin, A307163(21) <= 7

context: subagent, a fresh independent skeptic context started separately from the session that built the package and from the other panel skeptics; it read the V3R1T4S kit rules and this claim package, worked only on a copy in a fresh temporary folder, and checked the object with its own code written from the definition.
verdict_utc: 2026-12-25T15:58:00Z

Claim audited: object/A307163_n21.txt is a diagonal Latin square of order 21 with 7 intercalates, so A307163(21) <= 7, which strictly improves the bound A307163(21) <= 11 given by the live OEIS A307163 comment, by the OEIS proving list a307163_4.txt and by Eduard I. Vatutin's live proving list (updated Nov 14 2026).

Definition used (quoted from README.md of this package, and the same as the standard one): "A diagonal Latin square is a Latin square whose main diagonal and anti-diagonal are both transversals. An intercalate is a 2 x 2 Latin subsquare. OEIS A307163(n) is the minimum number of intercalates in a diagonal Latin square of order n." So the object must be an n x n array with symbols 0..n-1 in which every row, every column, the main diagonal and the anti-diagonal is a permutation of 0..n-1, and the number of pairs of distinct rows and pairs of distinct columns whose four entries form a Latin subsquare (each of the two rows and two columns of the block has two distinct symbols, and the block uses exactly two symbols) must be exactly 7.

## 1. Package check script on a clean copy

The package was copied with cp -a to a fresh temporary folder made with mktemp, and the script was run from that copy:

    bash verify-it-yourself/run_checks.sh

Result: exit code 0, last line PASS. Tools: gcc (Debian 14.2.0-19) 14.2.0, Python 3.13.5. The copy's file list and hashes were identical before and after the run. The output is identical, line for line, to verify-it-yourself/RECEIPTS.md (compared with diff). Summary of the output:

- "== 1. sha256sum -c SHA256SUMS": "SHA256SUMS: all OK".
- "== 2.": "gcc -O2 verify-it-yourself/verify_dls_intercalates.c: compiled".
- "== 3.": both verifiers print "ACCEPT: diagonal Latin square of order 21 with 7 intercalates == 7 and 7 < 11"; both report Vatutin's live baseline n = 21 square as a diagonal Latin square with 11 intercalates.
- "== 4.": every copy reports "copy OK (cmp identical, before mutations)" and "copy OK (cmp identical, after mutations)"; the mutation self-check line is printed; controls (a), (b), (c), (d), (e), (e2), (f1), (f2) were each rejected by both verifiers with exit 1 and the exact rejection line; usage errors exit 2.
- "== 5.": no stray artifacts, "SHA256SUMS: still all OK after the checks", then PASS.

## 2. Independent checker written from scratch

I wrote my own Python checker in the temporary folder, using only the standard library and none of the package's code. It:

- reads the bytes, requires exactly 21 non-empty lines of exactly 21 tokens each, requires every token to be an unsigned decimal integer, and requires every value to be in 0..20;
- checks that each of the 21 rows, each of the 21 columns, the main diagonal (i, i) and the anti-diagonal (i, 20 - i) is, when sorted, exactly [0, 1, ..., 20];
- counts intercalates by brute force over all C(21, 2) x C(21, 2) = 44,100 choices of two rows and two columns, testing the definition above directly;
- recounts by a second, independent method: for each row pair, the map sigma sending the symbol in the first row to the symbol in the same column of the second row, counting the 2-cycles of sigma (in a Latin square each 2-cycle corresponds to exactly one intercalate);
- computes SHA-256 of the object bytes.

Results:

| file | shape and symbols | rows | columns | main diagonal | anti-diagonal | intercalates (brute force) | intercalates (2-cycle method) |
|---|---|---|---|---|---|---|---|
| object/A307163_n21.txt | 21 x 21, 0..20 | all permutations | all permutations | permutation | permutation | 7 | 7 |
| how-we-built-it/controls/vatutin_proving_list_n21_11.txt | 21 x 21, 0..20 | all permutations | all permutations | permutation | permutation | 11 | 11 |

The brute-force intercalates of the object are at (rows, columns): (3, 9; 8, 11), (3, 10; 9, 13), (6, 17; 3, 20), (9, 13; 2, 19), (14, 19; 2, 8), (17, 18; 3, 17), (19, 20; 4, 14).

So the object is a diagonal Latin square of order 21 with exactly 7 intercalates, and 7 < 11: A307163(21) <= 7 is reproduced from the saved file. The packaged baseline square, described as Vatutin's live proving-list square for n = 21, is a diagonal Latin square with 11 intercalates, as the package says.

SHA-256 of object/A307163_n21.txt: 89495f43815acdc2f4b1aa6d79f5366192e7dd914d3b946ac948d025a93bded8. It begins with the folder suffix 89495f43, equals the SHA256SUMS entry for the object, and equals the sha256 column of INDEX.csv and the hash quoted in README.md. SHA256SUMS lists every one of the 16 files in the package (before the panel files were added) and every listed hash matches; there are no extra entries.

## 3. Negative controls in run_checks.sh are genuine

I read verify-it-yourself/run_checks.sh and then rebuilt each mutation myself from the object, outside the script, and checked with my own code which cells changed and which properties broke. I then ran both package verifiers (the C verifier compiled fresh with gcc -O2) on my own copies of the mutations.

| control | cells changed (my check) | property broken (my check) | C verifier | Python verifier |
|---|---|---|---|---|
| (a) row violation | (1,0), (2,0) | rows 1 and 2 not permutations; columns and both diagonals intact | exit 1, "REJECT: row 1 is not a permutation of 0..20 (repeats symbol 7)" | exit 1, "REJECT: row 1 is not a permutation of 0..20" |
| (b) column violation | (0,1), (0,2) | columns 1 and 2 not permutations; rows and both diagonals intact | exit 1, "REJECT: column 1 is not a permutation of 0..20 (repeats symbol 5)" | exit 1, "REJECT: column 1 is not a permutation of 0..20" |
| (c) main-diagonal violation | 14 cells in rows 0 and 1, columns 1, 3, 4, 5, 6, 8, 17 | still Latin, anti-diagonal intact, main diagonal not a permutation | exit 1, "REJECT: main diagonal is not a permutation of 0..20 (repeats symbol 8)" | exit 1, "REJECT: main diagonal is not a permutation of 0..20" |
| (d) anti-diagonal violation | (3,8), (3,11), (9,8), (9,11) | still Latin, main diagonal intact, anti-diagonal not a permutation | exit 1, "REJECT: anti-diagonal is not a permutation of 0..20 (repeats symbol 13)" | exit 1, "REJECT: anti-diagonal is not a permutation of 0..20" |
| (e) baseline square vs --expect 7 | none (valid DLS, 11 intercalates) | intercalate count 11 differs from 7 | exit 1, "REJECT: intercalate count 11 does not equal expected 7" | same, exit 1 |
| (e2) object vs --bar 7 | none | 7 is not strictly less than 7 | exit 1, "REJECT: intercalate count 7 is not strictly less than 7" | same, exit 1 |
| (f1) out-of-range symbol | (4,9) set to 21 | entry outside 0..20 | exit 1, "REJECT: entry out of range at (4,9): 21 is not in 0..20" | same, exit 1 |
| (f2) wrong dimension | last line removed (20 lines) | 20 rows instead of 21 | exit 1, "REJECT: expected 21 rows, got 20" | same, exit 1 |

Every mutation breaks exactly the property its label names, and each rejection is exit status 1 with the mathematical reason for that property. The object with --bar 11 is accepted by both verifiers, as it should be. Usage errors (no arguments) exit 2 in both verifiers, distinct from a rejection.

The cmp checks are real: the script's copy helper copies each file and then requires cmp -s between source and copy, and after the mutations it runs cmp -s again on each untouched copy (the object, the baseline square, and both verifier sources); a failed copy or a difference calls the failure routine, which makes the script print FAIL and exit 1. The mutation self-check is a Python block whose assertions check the changed cells and the broken properties, and a failed assertion is likewise recorded as a failure.

Extra faults of my own, not in the script, were also rejected by both verifiers with exit 1: an entry -1 at (4,9), the last column removed from every row, one extra row appended, and a non-integer token "3x". The transpose of the object is itself a diagonal Latin square with 7 intercalates, and both verifiers accept it, which is consistent.

## 4. Provenance audit: README.md, how-we-built-it/BUILD.md, INDEX.csv

README.md, BUILD.md and HOW_WE_FOUND_IT.md agree with each other and with the logs. The recorded log (logs/recorded_log_21.txt) shows seed 2108 starting at 11 and reaching 7 (10 at iteration 274973, 8 at 277477, 7 at 277805), seed 2115 reaching 8 and seed 2122 staying at 7, as described. The 12-second packaging rerun log reports the object identical to the recorded output, and the 45-second rerun log reports "new best 6 at iter 10711845" and an output that differs from the object. The package states plainly that this later 6-intercalate square is a different object and is not claimed, and that the stopping point depends on wall-clock speed. The start square is described as Vatutin's posted n = 21 square, and no provenance gap is claimed or hidden. I found no false statement about the object, its count, the baseline count or the comparison 7 < 11.

INDEX.csv has one data row: target diagonal-latin-square-spectra-vatutin, cell A307163(21), value 7, table_value 11, fetched 2026-12-25T15:47:10Z, file object/A307163_n21.txt, and the object's full sha256. All of these agree with the object and with README.md.

I rebuilt how-we-built-it/ls_dls_search.c myself with gcc -O2 in the temporary folder and reran the documented command: ls_dls_search 21 2108 12 0 how-we-built-it/controls/vatutin_proving_list_n21_11.txt, which gave "RESULT n=21 seed=2108 start=11 best=7" with improvements at iterations 274973, 277477 and 277805. The output was byte-identical to object/A307163_n21.txt (cmp), and the improvement iterations matched the recorded log. This supports the provenance statements; the claim itself rests on the object file, which is checked directly above.

Nits, none affecting the claim: the README status line still says the panel has not been run, which was true when it was written; and SHA256SUMS will need to list the panel files once the panel is complete.

## Conclusion

The object reproduces. The check script passes on a clean copy (exit 0, PASS). My own checker, written from the definition with two counting methods, finds object/A307163_n21.txt a valid diagonal Latin square of order 21 with exactly 7 intercalates, and the packaged baseline a valid diagonal Latin square with 11 intercalates. The object's SHA-256 matches the folder suffix and SHA256SUMS. The negative controls are genuine, and the provenance text is honest, including the disclosed later 6-intercalate rerun that is not claimed. 7 < 11, so A307163(21) <= 7 is reproduced. Label: NUMERICAL.

pass: true
