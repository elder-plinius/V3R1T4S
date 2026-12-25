# Reproduce skeptic report: latin-max-intercalates, partial win p1 (A307164 n=22, diagonal Latin squares)

context: fresh subagent
role: REPRODUCE
claim folder: claims/2026-12-25-jawfish5-gif-40f5d883/ (paths below are relative to it)
date: 2026-12-25 05:42 MST (2026-12-25T12:42:31Z)
verdict: PASS

## Mandate

kit/RUN.md Step 6, REPRODUCE: "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

Procedure: I read README.md, RUN_IT_YOURSELF.md and INDEX.csv, then wrote and ran my own checker in a scratch folder outside the claim folder, before opening verify-it-yourself/. Only afterwards did I run the author's checks and audit verify-it-yourself/run_checks.sh. Tools: gcc (Debian 14.2.0-19) 14.2.0, Python 3.13.5.

## Definition (quoted)

README.md: "An intercalate is a 2 x 2 Latin subsquare. OEIS A307164(n) is the maximum number of intercalates in a diagonal Latin square of order n, that is, a Latin square whose main diagonal and antidiagonal each contain n distinct symbols."

Working definition used for my checker: a Latin square of order 22 is a 22 x 22 array with entries in {0, ..., 21} in which every row and every column is a permutation of 0..21. It is diagonal when the main diagonal L[i][i] and the antidiagonal L[i][21-i], i = 0..21, each contain 22 distinct symbols. An intercalate is a pair of rows r1 < r2 and a pair of columns c1 < c2 with L[r1][c1] == L[r2][c2] and L[r1][c2] == L[r2][c1].

Claimed scope (README.md): "object/square_n22_diag_1069.txt is a diagonal Latin square of order 22 (both the main diagonal and the antidiagonal are transversals) with 1,069 intercalates, which is strictly greater than 887, the lower bound for n = 22 listed in OEIS A307164 ...".

## My independent checker

Pure Python standard library, written from the definition above, sharing no code with the package. It:
- parses the file strictly: exactly 22 non-empty rows, exactly 22 integer tokens per row, every token in 0..21;
- checks that every row and every column is a permutation of 0..21;
- checks that the main diagonal and the antidiagonal are each transversals (22 distinct symbols);
- counts intercalates by direct enumeration of all C(22,2) x C(22,2) = 53,361 row-pair/column-pair combinations, with no sampling;
- recounts by a second method: for each row pair, the permutation sigma sending column c to the column of row r2 holding L[r1][c]; each 2-cycle of sigma is one intercalate.

## Results of my checker

object/square_n22_diag_1069.txt
- sha256 40f5d883243d27ecee46943f1ebb793969a07c0b2cf8f23dd1899b77b44ca847 (matches README.md and INDEX.csv)
- format problems: 0
- rows not permutations: none; columns not permutations: none; latin=yes
- main diagonal transversal=yes (22 distinct); antidiagonal transversal=yes (22 distinct)
- intercalates, direct enumeration: 1069
- intercalates, 2-cycle method: 1069; methods agree: True
- 1069 > 887

how-we-built-it/controls/baseline_a307164_n22_887.txt (standing baseline)
- sha256 5845905d771e5aa15bfd5b357d9c47db80a3e8bea4cb5c5d183f45f13b317e24
- format problems: 0; latin=yes; main diagonal transversal=yes (22 distinct); antidiagonal transversal=yes (22 distinct)
- intercalates: 887 by direct enumeration, 887 by the 2-cycle method
- the 22 rows are identical to the square printed under "n=22, a(22)>=887" in the saved copy of the OEIS proving list a307164_5.txt (packages refetch folder, compared by me)

## Author's checks

From the claim folder, `bash verify-it-yourself/run_checks.sh`: exit code 0, last line PASS. `sh verify-it-yourself/run_checks.sh` also exited 0. Full output:

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2)
gcc -O2 verify-it-yourself/verify_c.c: compiled
== 3. positive checks on the witness (both verifiers, strict > 887)
C verifier accepts the witness: C verifier: n=22 latin=yes diagonal=yes intercalates=1069 record=887 upper_bound=2541
PY verifier accepts the witness: Python verifier: n=22 latin=yes diagonal=yes intercalates=1069 record=887 upper_bound=2541
C verifier: standing baseline is a diagonal Latin square with 887 intercalates: C verifier: n=22 latin=yes diagonal=yes intercalates=887 record=0 upper_bound=2541
PY verifier: standing baseline is a diagonal Latin square with 887 intercalates: Python verifier: n=22 latin=yes diagonal=yes intercalates=887 record=0 upper_bound=2541
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the specific rejection message)
copy OK: witness
copy OK: standing baseline square
copy OK: C verifier source
copy OK: Python verifier
mutations verified: row swap, single-cell corruption, main-diagonal break, antidiagonal break
-- (a) non-Latin row swap (first two entries of row 0 exchanged)
rejected (exit 1) by C verifier, row swap: REJECT: column 0 repeats symbol 1
rejected (exit 1) by PY verifier, row swap: REJECT: column 0 is not a permutation of 0..21
-- (b) single-cell corruption (entry (5,7) changed from 18 to 0, which row 5 already holds)
rejected (exit 1) by C verifier, single-cell corruption: REJECT: row 5 repeats symbol 0
rejected (exit 1) by PY verifier, single-cell corruption: REJECT: row 5 is not a permutation of 0..21
-- (c) main-diagonal break (intercalate flip on rows 0,12 and columns 0,7; still Latin, antidiagonal intact)
rejected (exit 1) by C verifier, main-diagonal break: REJECT: main diagonal repeats symbol 14
rejected (exit 1) by PY verifier, main-diagonal break: REJECT: main diagonal is not a transversal
-- (d) antidiagonal break (intercalate flip on rows 0,12 and columns 9,19; still Latin, main diagonal intact)
rejected (exit 1) by C verifier, antidiagonal break: REJECT: antidiagonal repeats symbol 9
rejected (exit 1) by PY verifier, antidiagonal break: REJECT: antidiagonal is not a transversal
-- standing baseline square (887 intercalates) must fail the strict > 887 test
rejected (exit 1) by C verifier, standing baseline: REJECT: intercalate count 887 does not strictly exceed record 887
rejected (exit 1) by PY verifier, standing baseline: REJECT: intercalate count 887 does not strictly exceed record 887
-- witness tested against its own count 1069 must fail the strict > 1069 test
rejected (exit 1) by C verifier, witness vs own count: REJECT: intercalate count 1069 does not strictly exceed record 1069
rejected (exit 1) by PY verifier, witness vs own count: REJECT: intercalate count 1069 does not strictly exceed record 1069
-- witness copy with a missing record argument must not be mistaken for a rejection: usage errors exit 2
usage error exits 2 (distinct from a mathematical rejection, exit 1)
negative controls: every control rejected by both verifiers, each with exit 1 and its specific mathematical rejection
== 5. package left clean
no __pycache__, *.pyc or compiled binary in the package
SHA256SUMS: still all OK after the checks
PASS
```

This output is line for line the same as the block in verify-it-yourself/RECEIPTS.md.

`sha256sum -c SHA256SUMS`, run separately before and after: exit code 0, all 15 listed files OK. Every file in the claim folder is listed except SHA256SUMS itself (panel/ files are not listed).

Direct runs: `verify_c object/square_n22_diag_1069.txt 22 887 diagonal` and `verify_py.py object/square_n22_diag_1069.txt 22 887 diagonal` each printed "diagonal=yes intercalates=1069" and "ACCEPT: 1069 > 887", exit code 0. I read both verifier sources afterwards (they are byte-identical to those in the main-claim package): each checks entry count, range, rows and columns, and, with the argument `diagonal`, that neither diagonal repeats a symbol; each counts by exhaustive enumeration over r1 < r2, c1 < c2 of L[r1][c1]==L[r2][c2] and L[r1][c2]==L[r2][c1], then requires count > record. run_checks.sh passes `diagonal` on every call. That matches the definition.

## Audit of the tightened negative controls

Reading verify-it-yourself/run_checks.sh:
- Copies: copyck copies the witness, the baseline, the C source and the Python verifier into a temporary folder, and fails the step if cp fails or if the copy is missing or not byte-identical (cmp) to the source.
- Mutations: made from the checked witness copy, with assertions that the witness is 22 x 22 and that each mutation changes exactly the intended cells. (a) asserts row 0's first two entries differ and the changed cells are [(0,0),(0,1)]. (b) asserts (5,7) is 18 and (5,8) is 0, and the changed cell is [(5,7)]. (c) and (d) flip an intercalate and assert the result is still Latin, that the diagonal status is exactly (main broken, anti intact) for (c) and (main intact, anti broken) for (d), and that exactly the four intercalate cells changed. A failed assertion fails the step, and all four mutated files are then checked to exist.
- Rejections: expect_reject fails if the input file or the C binary is missing, fails if the verifier exits 0 (accepted), fails if it exits anything other than 1, and fails if exit 1 comes without the exact expected message as a whole line (grep -qxF). Any such failure makes the script print FAIL and exit 1.
- I rebuilt the four mutations myself and checked them with my own checker: (a) not Latin (columns 0 and 1 fail); (b) (5,7) changed from 18 to 0, not Latin (row 5 and column 7 fail); (c) Latin, main diagonal not a transversal, antidiagonal a transversal; (d) Latin, main diagonal a transversal, antidiagonal not a transversal. So each control is rejected for the real mathematical defect it names, and (c) and (d) isolate each diagonal.

Regression tests on scratch copies kept outside the claim folder. For each, I regenerated the scratch copy's SHA256SUMS after the change, so a failure comes from the check logic and not only from a hash mismatch:
- unperturbed copy: exit 0, PASS
- row-swap mutation turned into a no-op: exit 1, FAIL, "row swap: C verifier ACCEPTED it", "row swap: PY verifier ACCEPTED it"
- main-diagonal-break mutation replaced by an unchanged copy: exit 1, FAIL, "main-diagonal break: C verifier ACCEPTED it", "main-diagonal break: PY verifier ACCEPTED it"
- expected C message for the row swap altered: exit 1, FAIL, "C verifier exited 1 without the expected message"
- expected PY message for the single-cell corruption altered: exit 1, FAIL, "PY verifier exited 1 without the expected message"
- C verifier changed to exit 3 on rejection: exit 1, FAIL, "C verifier exited 3, not a mathematical rejection (exit 1)"
- Python verifier changed to ignore the record: exit 1, FAIL, "standing baseline: PY verifier ACCEPTED it", "witness vs own count: PY verifier ACCEPTED it"
- mutated row-swap file never written: exit 1, FAIL, "mutated file mut_rowswap.txt is missing"
- baseline replaced by the witness: exit 1, FAIL
- object replaced by the baseline: exit 1, FAIL (witness not accepted)
- object single-cell corruption, with and without regenerating SHA256SUMS: exit 1, FAIL, both verifiers "did not accept the witness"
- stray verify-it-yourself/__pycache__/*.pyc added: exit 1, FAIL, "stray artifacts"

So every copy, mutation, exit status 1 and specific rejection message is genuinely tested, and the script catches regressions in them.

Minor observations, none affecting the verdict:
- The usage-error probe (missing record argument) runs only the C verifier, and a status other than 2 is printed as a "note" without failing the script. I checked both verifiers myself: each exits 2 when the record argument is missing. Usage errors are not mathematical rejections, so this does not weaken the negative controls.
- Step 5 looks for __pycache__, *.pyc, files named verify_c and *.o. My own scan (find for __pycache__, *.pyc, *.pyo, *.o, *.so, executable files, and `file` on every file) found no bytecode, no compiled binary and no hidden files.

## Package left clean

After all runs, the claim folder holds no __pycache__, no *.pyc and no compiled binary, and `sha256sum -c SHA256SUMS` is still all OK. A hash listing of every file in the claim folder taken before my runs matches the listing afterwards, apart from panel/criterion.md, which another panelist added.

## Discrepancies

None in the object, the diagonal checks, the counts, the baseline, the receipts or the checksums.

## Verdict

PASS. object/square_n22_diag_1069.txt is a diagonal Latin square of order 22 (main diagonal and antidiagonal both transversals) with exactly 1,069 intercalates, counted exhaustively by my own checker in two ways, and 1,069 > 887. The standing baseline square is a diagonal Latin square with 887 intercalates. The author's checks reproduce this, and their negative controls are genuine. This report covers reproduction only; novelty and the criterion are for the other two skeptics.

pass: true
