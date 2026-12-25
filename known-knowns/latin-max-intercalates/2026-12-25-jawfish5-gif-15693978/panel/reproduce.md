# Reproduce skeptic report: latin-max-intercalates, main claim (A092237 n=22)

context: fresh subagent
role: REPRODUCE
claim folder: claims/2026-12-25-jawfish5-gif-15693978/ (paths below are relative to it)
date: 2026-12-25 05:42 MST (2026-12-25T12:42:31Z)
verdict: PASS

## Mandate

kit/RUN.md Step 6, REPRODUCE: "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

Procedure: I read README.md, RUN_IT_YOURSELF.md and INDEX.csv, then wrote and ran my own checker in a scratch folder outside the claim folder, before opening verify-it-yourself/. Only afterwards did I run the author's checks and audit verify-it-yourself/run_checks.sh. Tools: gcc (Debian 14.2.0-19) 14.2.0, Python 3.13.5.

## Definition (quoted)

README.md: "An intercalate is a 2 x 2 Latin subsquare. OEIS A092237(n) is the maximum number of intercalates in a Latin square of order n."

Working definition used for my checker: a Latin square of order 22 is a 22 x 22 array with entries in {0, ..., 21} in which every row and every column is a permutation of 0..21. An intercalate is a pair of rows r1 < r2 and a pair of columns c1 < c2 with L[r1][c1] == L[r2][c2] and L[r1][c2] == L[r2][c1]. In a Latin square the two symbols of such a 2 x 2 subarray are automatically distinct, so this is exactly a 2 x 2 Latin subsquare.

Claimed scope (README.md): "object/square_n22_1551.txt is a Latin square of order 22 with 1,551 intercalates, which is strictly greater than 1,497, the largest lower bound for n = 22 listed in OEIS A092237 ... and OEIS A307164 ...".

## My independent checker

Pure Python standard library, written from the definition above, sharing no code with the package. It:
- parses the file strictly: exactly 22 non-empty rows, exactly 22 integer tokens per row, every token in 0..21;
- checks that every row and every column is a permutation of 0..21 (sorted comparison);
- counts intercalates by direct enumeration of all C(22,2) x C(22,2) = 231 x 231 = 53,361 row-pair/column-pair combinations, with no sampling;
- recounts by a second, different method: for each row pair, the permutation sigma that sends each column c to the column of row r2 holding L[r1][c]; each 2-cycle of sigma is one intercalate;
- also reports the diagonals, for information only (not required by this claim).

## Results of my checker

object/square_n22_1551.txt
- sha256 15693978a2ede572a9c6adcc7767facf5268fbab76c08d7a61753862020e9d4b (matches README.md and INDEX.csv)
- format problems: 0
- rows not permutations: none; columns not permutations: none; latin=yes
- intercalates, direct enumeration: 1551
- intercalates, 2-cycle method: 1551; methods agree: True
- (main diagonal 10 distinct, antidiagonal 13 distinct: not diagonal, which this claim does not require)
- 1551 > 1497

how-we-built-it/controls/baseline_a092237_n22_1497.txt (standing baseline)
- sha256 b39ad7e694da58140ebdef1436fe4153e7311402c1c034b7f17a75f1402e1089
- format problems: 0; latin=yes
- intercalates: 1497 by direct enumeration, 1497 by the 2-cycle method
- the 22 rows are identical to the square printed under "n=22, a(22)>=1497" in the saved copies of the OEIS proving lists a092237_3.txt and a092237_2.txt (packages refetch folder, compared by me)

how-we-built-it/controls/start_n22_1515_from_a3_n23.txt (starting square)
- sha256 b6b1c94cbe3db75229ec49ea5597db39c1114d261d87e3a2fc741e994864ee65
- latin=yes; intercalates 1515 by both methods
- rebuild: I ran how-we-built-it/code/reduce_prolongation.py on the saved a092237_3.txt (sha256 012160866db1a08a0f4f404e12b37638accf897e57137b5c3fa51e29d70122c5, the hash BUILD.md gives) with arguments 23 8, writing to my scratch folder. Output began "source: order 23, listed a(23) >= 2002, intercalates = 2002" and "symbol 8, deleted row 21, column 14: order 22 Latin, intercalates = 1515"; the rebuilt square is byte-identical to the control file, as BUILD.md says.

My checker gave identical output on a repeat run (deterministic).

## Author's checks

From the claim folder, `bash verify-it-yourself/run_checks.sh`: exit code 0, last line PASS. `sh verify-it-yourself/run_checks.sh` also exited 0. Full output:

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2)
gcc -O2 verify-it-yourself/verify_c.c: compiled
== 3. positive checks on the witness (both verifiers, strict > 1497)
C verifier accepts the witness: C verifier: n=22 latin=yes intercalates=1551 record=1497 upper_bound=2541
PY verifier accepts the witness: Python verifier: n=22 latin=yes intercalates=1551 record=1497 upper_bound=2541
C verifier: standing baseline is Latin with 1497 intercalates: C verifier: n=22 latin=yes intercalates=1497 record=0 upper_bound=2541
PY verifier: standing baseline is Latin with 1497 intercalates: Python verifier: n=22 latin=yes intercalates=1497 record=0 upper_bound=2541
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the specific rejection message)
copy OK: witness
copy OK: standing baseline square
copy OK: C verifier source
copy OK: Python verifier
mutations verified: row swap, single-cell corruption
-- (a) non-Latin row swap (first two entries of row 0 exchanged)
rejected (exit 1) by C verifier, row swap: REJECT: column 0 repeats symbol 1
rejected (exit 1) by PY verifier, row swap: REJECT: column 0 is not a permutation of 0..21
-- (b) single-cell corruption (entry (5,7) changed from 11 to 12, which row 5 already holds)
rejected (exit 1) by C verifier, single-cell corruption: REJECT: row 5 repeats symbol 12
rejected (exit 1) by PY verifier, single-cell corruption: REJECT: row 5 is not a permutation of 0..21
-- standing baseline square (1497 intercalates) must fail the strict > 1497 test
rejected (exit 1) by C verifier, standing baseline: REJECT: intercalate count 1497 does not strictly exceed record 1497
rejected (exit 1) by PY verifier, standing baseline: REJECT: intercalate count 1497 does not strictly exceed record 1497
-- witness tested against its own count 1551 must fail the strict > 1551 test
rejected (exit 1) by C verifier, witness vs own count: REJECT: intercalate count 1551 does not strictly exceed record 1551
rejected (exit 1) by PY verifier, witness vs own count: REJECT: intercalate count 1551 does not strictly exceed record 1551
-- witness copy with a missing record argument must not be mistaken for a rejection: usage errors exit 2
usage error exits 2 (distinct from a mathematical rejection, exit 1)
negative controls: every control rejected by both verifiers, each with exit 1 and its specific mathematical rejection
== 5. package left clean
no __pycache__, *.pyc or compiled binary in the package
SHA256SUMS: still all OK after the checks
PASS
```

This output is line for line the same as the block in verify-it-yourself/RECEIPTS.md.

`sha256sum -c SHA256SUMS`, run separately before and after: exit code 0, all 16 listed files OK. Every file in the claim folder is listed except SHA256SUMS itself (panel/ files are not listed).

Direct runs: `verify_c object/square_n22_1551.txt 22 1497` and `verify_py.py object/square_n22_1551.txt 22 1497` each printed "intercalates=1551" and "ACCEPT: 1551 > 1497", exit code 0. I read both verifier sources afterwards: each checks the entry count, the range, and that every row and column has no repeat (or is a permutation), and counts by exhaustive enumeration over r1 < r2, c1 < c2 of the condition L[r1][c1]==L[r2][c2] and L[r1][c2]==L[r2][c1], then requires count > record. That matches the definition.

## Audit of the tightened negative controls

Reading verify-it-yourself/run_checks.sh:
- Copies: copyck copies the witness, the baseline, the C source and the Python verifier into a temporary folder, and fails the step if cp fails or if the copy is missing or not byte-identical (cmp) to the source.
- Mutations: made from the checked witness copy; the script asserts the witness is 22 x 22, that row 0's first two entries differ, that (5,7) is 11 and row 5 holds 12, and that the changed cells are exactly [(0,0),(0,1)] and [(5,7)]. A failed assertion fails the step. Both mutated files are then checked to exist.
- Rejections: expect_reject fails if the input file or the C binary is missing, fails if the verifier exits 0 (accepted), fails if it exits anything other than 1, and fails if exit 1 comes without the exact expected message as a whole line (grep -qxF). Any such failure sets the overall result to FAIL with exit 1.
- I checked the mutations myself: the row-swap copy is not Latin (columns 0 and 1 fail); the single-cell copy has (5,7) changed from 11 to 12 and is not Latin (row 5 and column 7 fail). Both rejection reasons are the real mathematical defects.

Regression tests on scratch copies kept outside the claim folder. For each, I regenerated the scratch copy's SHA256SUMS after the change, so a failure comes from the check logic and not only from a hash mismatch:
- unperturbed copy: exit 0, PASS
- row-swap mutation turned into a no-op: exit 1, FAIL, "row swap: C verifier ACCEPTED it", "row swap: PY verifier ACCEPTED it"
- expected C message for the row swap altered: exit 1, FAIL, "C verifier exited 1 without the expected message"
- expected PY message for the single-cell corruption altered: exit 1, FAIL, "PY verifier exited 1 without the expected message"
- C verifier changed to exit 3 on rejection: exit 1, FAIL, "C verifier exited 3, not a mathematical rejection (exit 1)" for all four controls
- Python verifier changed to ignore the record: exit 1, FAIL, "standing baseline: PY verifier ACCEPTED it", "witness vs own count: PY verifier ACCEPTED it"
- mutated row-swap file never written: exit 1, FAIL, "mutated file mut_rowswap.txt is missing"
- baseline replaced by the witness: exit 1, FAIL (baseline count check and baseline rejection both fail)
- object replaced by the baseline: exit 1, FAIL (witness not accepted; mutation assertions fail)
- object single-cell corruption, with and without regenerating SHA256SUMS: exit 1, FAIL, both verifiers "did not accept the witness"
- stray verify-it-yourself/__pycache__/*.pyc added: exit 1, FAIL, "stray artifacts"

So every copy, mutation, exit status 1 and specific rejection message is genuinely tested, and the script catches regressions in them.

Minor observations, none affecting the verdict:
- The usage-error probe (missing record argument) runs only the C verifier, and a status other than 2 is printed as a "note" without failing the script. I checked both verifiers myself: each exits 2 when the record argument is missing. Usage errors are not mathematical rejections, so this does not weaken the negative controls.
- Step 5 looks for __pycache__, *.pyc, files named verify_c and *.o. My own scan (find for __pycache__, *.pyc, *.pyo, *.o, *.so, executable files, and `file` on every file) found no bytecode, no compiled binary and no hidden files.

## Package left clean

After all runs, the claim folder holds no __pycache__, no *.pyc and no compiled binary, and `sha256sum -c SHA256SUMS` is still all OK. A hash listing of every file in the claim folder taken before my runs matches the listing afterwards, apart from panel/criterion.md, which another panelist added.

## Discrepancies

None in the object, the counts, the baseline, the receipts or the checksums.

## Verdict

PASS. object/square_n22_1551.txt is a Latin square of order 22 with exactly 1,551 intercalates, counted exhaustively by my own checker in two ways, and 1,551 > 1,497. The standing baseline square is Latin with 1,497 intercalates. The author's checks reproduce this, and their negative controls are genuine. This report covers reproduction only; novelty and the criterion are for the other two skeptics.

pass: true
