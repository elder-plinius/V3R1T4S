---
role: reproduce
date: 2026-12-25
package: 2026-12-25-jawfish5-gif-d57c747b
cell: A307163(18)
claimed_value: 3
baseline_value: 6
context: subagent
pass: true
---

# Skeptic 1 (REPRODUCE): diagonal-latin-square-spectra-vatutin, A307163(18) <= 3

context: subagent, a fresh independent skeptic context started separately from the session that built the package and from the other panel skeptics; it read the V3R1T4S kit rules and this claim package, worked only on a copy in a fresh temporary folder, and checked the object with its own code written from the definition.
verdict_utc: 2026-12-25T15:58:00Z

Claim audited: object/A307163_n18.txt is a diagonal Latin square of order 18 with 3 intercalates, so A307163(18) <= 3, which strictly improves the bound A307163(18) <= 6 posted in Eduard I. Vatutin's live proving list (updated Nov 14 2026); the live OEIS A307163 comment and its proving list a307163_4.txt still give the older bound <= 9.

Definition used (quoted from README.md of this package, and the same as the standard one): "A diagonal Latin square is a Latin square whose main diagonal and anti-diagonal are both transversals. An intercalate is a 2 x 2 Latin subsquare. OEIS A307163(n) is the minimum number of intercalates in a diagonal Latin square of order n." So the object must be an n x n array with symbols 0..n-1 in which every row, every column, the main diagonal and the anti-diagonal is a permutation of 0..n-1, and the number of pairs of distinct rows and pairs of distinct columns whose four entries form a Latin subsquare (each of the two rows and two columns of the block has two distinct symbols, and the block uses exactly two symbols) must be exactly 3.

## 1. Package check script on a clean copy

The package was copied with cp -a to a fresh temporary folder made with mktemp, and the script was run from that copy:

    bash verify-it-yourself/run_checks.sh

Result: exit code 0, last line PASS. Tools: gcc (Debian 14.2.0-19) 14.2.0, Python 3.13.5. The copy's file list and hashes were identical before and after the run. The output is identical, line for line, to verify-it-yourself/RECEIPTS.md (compared with diff). Summary of the output:

- "== 1. sha256sum -c SHA256SUMS": "SHA256SUMS: all OK".
- "== 2.": "gcc -O2 verify-it-yourself/verify_dls_intercalates.c: compiled".
- "== 3.": both verifiers print "ACCEPT: diagonal Latin square of order 18 with 3 intercalates == 3 and 3 < 6"; both report Vatutin's live baseline n = 18 square as a diagonal Latin square with 6 intercalates, and the intermediate square as a diagonal Latin square with 4 intercalates.
- "== 4.": every copy reports "copy OK (cmp identical, before mutations)" and "copy OK (cmp identical, after mutations)"; the mutation self-check line is printed; controls (a), (b), (c), (d), (e) for the baseline and for the intermediate square, (e2), (f1), (f2) were each rejected by both verifiers with exit 1 and the exact rejection line; usage errors exit 2.
- "== 5.": no stray artifacts, "SHA256SUMS: still all OK after the checks", then PASS.

## 2. Independent checker written from scratch

I wrote my own Python checker in the temporary folder, using only the standard library and none of the package's code. It:

- reads the bytes, requires exactly 18 non-empty lines of exactly 18 tokens each, requires every token to be an unsigned decimal integer, and requires every value to be in 0..17;
- checks that each of the 18 rows, each of the 18 columns, the main diagonal (i, i) and the anti-diagonal (i, 17 - i) is, when sorted, exactly [0, 1, ..., 17];
- counts intercalates by brute force over all C(18, 2) x C(18, 2) = 23,409 choices of two rows and two columns, testing the definition above directly;
- recounts by a second, independent method: for each row pair, the map sigma sending the symbol in the first row to the symbol in the same column of the second row, counting the 2-cycles of sigma (in a Latin square each 2-cycle corresponds to exactly one intercalate);
- computes SHA-256 of the object bytes.

Results:

| file | shape and symbols | rows | columns | main diagonal | anti-diagonal | intercalates (brute force) | intercalates (2-cycle method) |
|---|---|---|---|---|---|---|---|
| object/A307163_n18.txt | 18 x 18, 0..17 | all permutations | all permutations | permutation | permutation | 3 | 3 |
| how-we-built-it/controls/vatutin_proving_list_n18_6.txt | 18 x 18, 0..17 | all permutations | all permutations | permutation | permutation | 6 | 6 |
| how-we-built-it/controls/intermediate_n18_4_seed1809.txt | 18 x 18, 0..17 | all permutations | all permutations | permutation | permutation | 4 | 4 |

The brute-force intercalates of the object are at (rows, columns): (0, 10; 14, 17), (3, 16; 2, 16), (5, 17; 8, 14).

So the object is a diagonal Latin square of order 18 with exactly 3 intercalates, and 3 < 6: A307163(18) <= 3 is reproduced from the saved file. The packaged baseline square, described as Vatutin's live proving-list square for n = 18, is a diagonal Latin square with 6 intercalates, as the package says.

SHA-256 of object/A307163_n18.txt: d57c747b27ec8c20a1c1178a15cbb57ef032dd569e716bbb61e15460a4e72a79. It begins with the folder suffix d57c747b, equals the SHA256SUMS entry for the object, and equals the sha256 column of INDEX.csv and the hash quoted in README.md. SHA256SUMS lists every one of the 20 files in the package (before the panel files were added) and every listed hash matches; there are no extra entries.

## 3. Negative controls in run_checks.sh are genuine

I read verify-it-yourself/run_checks.sh and then rebuilt each mutation myself from the object, outside the script, and checked with my own code which cells changed and which properties broke. I then ran both package verifiers (the C verifier compiled fresh with gcc -O2) on my own copies of the mutations.

| control | cells changed (my check) | property broken (my check) | C verifier | Python verifier |
|---|---|---|---|---|
| (a) row violation | (1,0), (2,0) | rows 1 and 2 not permutations; columns and both diagonals intact | exit 1, "REJECT: row 1 is not a permutation of 0..17 (repeats symbol 10)" | exit 1, "REJECT: row 1 is not a permutation of 0..17" |
| (b) column violation | (0,1), (0,2) | columns 1 and 2 not permutations; rows and both diagonals intact | exit 1, "REJECT: column 1 is not a permutation of 0..17 (repeats symbol 16)" | exit 1, "REJECT: column 1 is not a permutation of 0..17" |
| (c) main-diagonal violation | (3,2), (3,16), (16,2), (16,16) | still Latin, anti-diagonal intact, main diagonal not a permutation | exit 1, "REJECT: main diagonal is not a permutation of 0..17 (repeats symbol 3)" | exit 1, "REJECT: main diagonal is not a permutation of 0..17" |
| (d) anti-diagonal violation | (0,14), (0,17), (10,14), (10,17) | still Latin, main diagonal intact, anti-diagonal not a permutation | exit 1, "REJECT: anti-diagonal is not a permutation of 0..17 (repeats symbol 17)" | exit 1, "REJECT: anti-diagonal is not a permutation of 0..17" |
| (e) baseline square vs --expect 3 | none (valid DLS, 6 intercalates) | intercalate count 6 differs from 3 | exit 1, "REJECT: intercalate count 6 does not equal expected 3" | same, exit 1 |
| (e) intermediate square vs --expect 3 | none (valid DLS, 4 intercalates) | intercalate count 4 differs from 3 | exit 1, "REJECT: intercalate count 4 does not equal expected 3" | same, exit 1 |
| (e2) object vs --bar 3 | none | 3 is not strictly less than 3 | exit 1, "REJECT: intercalate count 3 is not strictly less than 3" | same, exit 1 |
| (f1) out-of-range symbol | (4,9) set to 18 | entry outside 0..17 | exit 1, "REJECT: entry out of range at (4,9): 18 is not in 0..17" | same, exit 1 |
| (f2) wrong dimension | last line removed (17 lines) | 17 rows instead of 18 | exit 1, "REJECT: expected 18 rows, got 17" | same, exit 1 |

Every mutation breaks exactly the property its label names, and each rejection is exit status 1 with the mathematical reason for that property. The object with --bar 6 is accepted by both verifiers, as it should be. Usage errors (no arguments) exit 2 in both verifiers, distinct from a rejection.

The cmp checks are real: the script's copy helper copies each file and then requires cmp -s between source and copy, and after the mutations it runs cmp -s again on each untouched copy (the object, the baseline square, the intermediate square, and both verifier sources); a failed copy or a difference calls the failure routine, which makes the script print FAIL and exit 1. The mutation self-check is a Python block whose assertions check the changed cells and the broken properties, and a failed assertion is likewise recorded as a failure.

Extra faults of my own, not in the script, were also rejected by both verifiers with exit 1: an entry -1 at (4,9), the last column removed from every row, one extra row appended, and a non-integer token "3x". The transpose of the object is itself a diagonal Latin square with 3 intercalates, and both verifiers accept it, which is consistent.

## 4. Provenance audit: README.md, how-we-built-it/BUILD.md, INDEX.csv

README.md, BUILD.md and HOW_WE_FOUND_IT.md agree with each other and with the logs. The recorded log (logs/recorded_log_18.txt) shows seed 1809 with start 8 and best 4, seed 1816 with start 9 and best 4, and seed 1823 with start 4 and best 3 at iteration 4309873, as described. The package openly discloses a provenance gap: the starting square of the recorded seed-1809 run (reported start count 8) was not kept, and rerunning seed 1809 from the OEIS n = 18 square starts at 9 and gives a different 4-intercalate square. It also discloses that a rerun of seed 1809 from Vatutin's live n = 18 square reached a different 3-intercalate square, which is not claimed. The step that produces the object, seed 1823 from the saved intermediate square, is documented with 12-second and 45-second reruns reported identical to the object and a 3-second rerun reported to return the 4-intercalate start. The README correctly separates Vatutin's live bound (<= 6) from the older OEIS bound (<= 9). I found no false statement about the object, its count, the baseline count or the comparison 3 < 6.

INDEX.csv has one data row: target diagonal-latin-square-spectra-vatutin, cell A307163(18), value 3, table_value 6, fetched 2026-12-25T15:47:10Z, file object/A307163_n18.txt, and the object's full sha256. All of these agree with the object and with README.md.

I rebuilt how-we-built-it/ls_dls_search.c myself with gcc -O2 in the temporary folder and reran the documented command: ls_dls_search 18 1823 12 0 how-we-built-it/controls/intermediate_n18_4_seed1809.txt, which gave "RESULT n=18 seed=1823 start=4 best=3" with "new best 3 at iter 4309873". The output was byte-identical to object/A307163_n18.txt (cmp), and the improvement iterations matched the recorded log. This supports the provenance statements; the claim itself rests on the object file, which is checked directly above.

Nits, none affecting the claim: in README.md, "Check it yourself", the phrase "(e) Vatutin's live baseline square (6 intercalates), the intermediate square (4) against --expect 3 checked against --expect 3" is garbled by a duplicated "against --expect 3"; the controls themselves are correct. The README status line still says the panel has not been run, which was true when it was written; and SHA256SUMS will need to list the panel files once the panel is complete.

## Conclusion

The object reproduces. The check script passes on a clean copy (exit 0, PASS). My own checker, written from the definition with two counting methods, finds object/A307163_n18.txt a valid diagonal Latin square of order 18 with exactly 3 intercalates, the packaged baseline a valid diagonal Latin square with 6 intercalates, and the intermediate square a valid diagonal Latin square with 4 intercalates. The object's SHA-256 matches the folder suffix and SHA256SUMS. The negative controls are genuine, and the provenance text is honest, including the disclosed gap in the seed-1809 start square. 3 < 6, so A307163(18) <= 3 is reproduced. Label: NUMERICAL.

pass: true
