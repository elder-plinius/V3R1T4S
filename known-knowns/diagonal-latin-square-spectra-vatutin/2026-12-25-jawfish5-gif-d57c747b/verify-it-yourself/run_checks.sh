#!/bin/sh
# Run from the package folder:  bash verify-it-yourself/run_checks.sh   (or: sh verify-it-yourself/run_checks.sh)
# Checks object/A307163_n18.txt: a diagonal Latin square of order 18 with exactly 3 intercalates,
# strictly fewer than the live bound A307163(18) <= 6 posted by E. I. Vatutin (his proving list of
# Nov 14 2026; the OEIS entry still lists the older <= 9).
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_dls_intercalates.c fresh with gcc -O2 into a temporary folder;
#   3. positive checks: the C verifier and the independent pure-Python verifier both accept the object
#      (exact 18 x 18 grid, symbols 0..17, rows, columns, main diagonal and anti-diagonal permutations,
#      intercalates == 3, 3 < 6), and both confirm that Vatutin's live baseline square for n = 18 is a
#      diagonal Latin square with 6 intercalates, and that the intermediate square (start of the seed-1823 run) has 4;
#   4. tightened negative controls on BOTH verifiers: every copy into the temporary folder is checked with cmp
#      before the mutations and again after them, every mutation is checked to touch only the intended cells or
#      lines and to break exactly the intended property, and every rejection must exit with status exactly 1 AND
#      print that checker's exact mathematical rejection line:
#        (a) row Latin violation, (b) column Latin violation, (c) main-diagonal violation,
#        (d) anti-diagonal violation, (e) Vatutin's live baseline square (6 intercalates) against --expect 3,
#        (f) out-of-range symbol and wrong dimension;
#   5. no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file is left in the package.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
OBJ="object/A307163_n18.txt"
BASE="how-we-built-it/controls/vatutin_proving_list_n18_6.txt"
MID="how-we-built-it/controls/intermediate_n18_4_seed1809.txt"
CSRC="verify-it-yourself/verify_dls_intercalates.c"
PYV="verify-it-yourself/verify_dls_intercalates.py"
CBIN="$T/verify_dls_intercalates"

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -O2) into a temporary folder"
if command -v gcc >/dev/null 2>&1; then
  if gcc -O2 -Wall "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then echo "gcc -O2 $CSRC: compiled"; else echo "gcc failed on $CSRC"; cat "$T/gcc.err"; ok=0; fi
else
  echo "gcc not found: the C verifier cannot be built"; ok=0
fi

# run_checker KIND FILE OUTFILE [extra args...] -> sets rc
run_checker() {
  kind=$1; file=$2; out=$3; shift 3
  if [ "$kind" = C ]; then "$CBIN" "$file" "$@" > "$out" 2>&1; rc=$?
  else python3 "$PYV" "$file" "$@" > "$out" 2>&1; rc=$?; fi
}

echo "== 3. positive checks (both verifiers)"
if [ -x "$CBIN" ]; then
  for kind in C PY; do
    run_checker $kind "$OBJ" "$T/pos_$kind.out"
    if [ $rc -eq 0 ] && grep -qxF 'ACCEPT: diagonal Latin square of order 18 with 3 intercalates == 3 and 3 < 6' "$T/pos_$kind.out"; then
      echo "$kind verifier accepts the object:"; sed 's/^/    /' "$T/pos_$kind.out"
    else
      echo "$kind verifier did not accept the object (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
    fi
  done
else
  echo "C verifier binary missing; positive checks skipped"; ok=0
fi
for kind in C PY; do
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then ok=0; continue; fi
  run_checker $kind "$BASE" "$T/base_$kind.out" --dls-only
  if [ $rc -eq 0 ] && grep -qxF 'VALID DLS: intercalates=6' "$T/base_$kind.out"; then
    echo "$kind verifier: Vatutin's live baseline n=18 square (proving list of Nov 14 2026, a(18)<=6) is a diagonal Latin square with 6 intercalates"
  else
    echo "$kind verifier: Vatutin's live baseline n=18 square did not check as a diagonal Latin square with 6 intercalates (exit $rc):"; cat "$T/base_$kind.out"; ok=0
  fi
  run_checker $kind "$MID" "$T/mid_$kind.out" --dls-only
  if [ $rc -eq 0 ] && grep -qxF 'VALID DLS: intercalates=4' "$T/mid_$kind.out"; then
    echo "$kind verifier: intermediate square (start of the seed-1823 run) is a diagonal Latin square with 4 intercalates"
  else
    echo "$kind verifier: intermediate square did not check as a diagonal Latin square with 4 intercalates (exit $rc):"; cat "$T/mid_$kind.out"; ok=0
  fi
done

echo "== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

# copyck SRC DST LABEL: the copy must succeed and be byte-identical to the source (cmp)
copyck() {
  if cp "$1" "$2"; then :; else nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK (cmp identical, before mutations): $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source"; return 1
}

# expect_reject KIND FILE LABEL MESSAGE [extra args...]
expect_reject() {
  kind=$1; file=$2; label=$3; msg=$4; shift 4
  if [ ! -f "$file" ]; then nfail "$label: input file is missing"; return; fi
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then nfail "$label: C verifier binary is missing"; return; fi
  run_checker "$kind" "$file" "$T/neg.out" "$@"
  if [ $rc -eq 0 ]; then nfail "$label: $kind verifier ACCEPTED it"; cat "$T/neg.out"
  elif [ $rc -ne 1 ]; then nfail "$label: $kind verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"
  elif grep -qxF "$msg" "$T/neg.out"; then echo "rejected (exit 1) by $kind verifier, $label: $msg"
  else nfail "$label: $kind verifier exited 1 without the expected line '$msg'"; cat "$T/neg.out"; fi
}

if ! mkdir -p "$N"; then nfail "could not create the temporary folder"; fi
if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N/witness.txt" "object"
  copyck "$BASE" "$N/vatutin_baseline.txt" "Vatutin live baseline n=18 square"
  copyck "$MID" "$N/intermediate4.txt" "intermediate square"
  copyck "$CSRC" "$N/verify_dls_intercalates.c" "C verifier source"
  copyck "$PYV" "$N/verify_dls_intercalates.py" "Python verifier"
fi

# Mutations are made from the checked copy of the object. Cell mutations are checked to change exactly the
# intended cells; the removed-row mutation is checked to remove exactly the intended line.
if [ $negfail -eq 0 ]; then
  if python3 - "$N" <<'PY'
import sys
N = sys.argv[1]
n = 18
raw = open(N + "/witness.txt").read().splitlines()
W = [[int(x) for x in l.split()] for l in raw if l.strip()]
assert len(W) == n and all(len(r) == n for r in W), "object is not %d x %d" % (n, n)

def save(name, M):
    open(N + "/" + name, "w").write("\n".join(" ".join(str(v) for v in r) for r in M) + "\n")

def diff(A, B):
    return [(i, j) for i in range(n) for j in range(n) if A[i][j] != B[i][j]]

def rows_bad(M):
    return [i for i in range(n) if sorted(M[i]) != list(range(n))]

def cols_bad(M):
    return [j for j in range(n) if sorted(M[i][j] for i in range(n)) != list(range(n))]

def latin(M):
    return not rows_bad(M) and not cols_bad(M)

def main_ok(M):
    return sorted(M[i][i] for i in range(n)) == list(range(n))

def anti_ok(M):
    return sorted(M[i][n - 1 - i] for i in range(n)) == list(range(n))

assert latin(W) and main_ok(W) and anti_ok(W)

def row_cycle_switch(a, b, cyc):
    M = [r[:] for r in W]
    for c in cyc:
        M[a][c], M[b][c] = M[b][c], M[a][c]
    return M

# (a) row Latin violation: exchange entries (1,0) and (2,0), two cells of column 0.
#     Column 0 keeps its symbols; rows 1 and 2 stop being permutations; both diagonals stay intact.
A = [r[:] for r in W]
assert A[1][0] != A[2][0]
A[1][0], A[2][0] = A[2][0], A[1][0]
save("mut_row.txt", A)
assert diff(W, A) == [(1, 0), (2, 0)], "row-violation mutation changed unintended cells"
assert rows_bad(A) == [1, 2] and cols_bad(A) == [] and main_ok(A) and anti_ok(A), "row-violation mutation does not break only rows"

# (b) column Latin violation: exchange entries (0,1) and (0,2), two cells of row 0.
#     Row 0 keeps its symbols; columns 1 and 2 stop being permutations; both diagonals stay intact.
B = [r[:] for r in W]
assert B[0][1] != B[0][2]
B[0][1], B[0][2] = B[0][2], B[0][1]
save("mut_col.txt", B)
assert diff(W, B) == [(0, 1), (0, 2)], "column-violation mutation changed unintended cells"
assert rows_bad(B) == [] and cols_bad(B) == [1, 2] and main_ok(B) and anti_ok(B), "column-violation mutation does not break only columns"

# (c) main-diagonal violation that keeps the square Latin and the anti-diagonal intact: intercalate switch on rows 3, 16 and columns 2, 16
C = row_cycle_switch(3, 16, (2, 16))
main_cells = [(3, 2), (3, 16), (16, 2), (16, 16)]
assert W[3][2] == W[16][16] and W[3][16] == W[16][2]
save("mut_maindiag.txt", C)
assert diff(W, C) == sorted(main_cells), "main-diagonal mutation changed unintended cells"
assert latin(C) and not main_ok(C) and anti_ok(C), "main-diagonal mutation is not Latin with only the main diagonal broken"

# (d) anti-diagonal violation that keeps the square Latin and the main diagonal intact: intercalate switch on rows 0, 10 and columns 14, 17
D = row_cycle_switch(0, 10, (14, 17))
anti_cells = [(0, 14), (0, 17), (10, 14), (10, 17)]
assert W[0][14] == W[10][17] and W[0][17] == W[10][14]
save("mut_antidiag.txt", D)
assert diff(W, D) == sorted(anti_cells), "anti-diagonal mutation changed unintended cells"
assert latin(D) and main_ok(D) and not anti_ok(D), "anti-diagonal mutation is not Latin with only the anti-diagonal broken"

# (f1) out-of-range symbol: entry (4,9) replaced by 18
E = [r[:] for r in W]
E[4][9] = n
save("mut_range.txt", E)
assert diff(W, E) == [(4, 9)], "out-of-range mutation changed unintended cells"

# (f2) wrong dimension: delete the last line (row 17)
lines = [l for l in raw if l.strip()]
open(N + "/mut_rows.txt", "w").write("\n".join(lines[:-1]) + "\n")
after = open(N + "/mut_rows.txt").read().splitlines()
assert after == lines[:-1] and len(after) == n - 1, "removed-row mutation changed unintended lines"

print("mutations verified: (a) row violation swaps cells (1,0),(2,0): rows 1,2 broken, columns and both diagonals intact; "
      "(b) column violation swaps cells (0,1),(0,2): columns 1,2 broken, rows and both diagonals intact; "
      "(c) main-diagonal mutation changes only (3,2),(3,16),(16,2),(16,16): stays Latin, anti-diagonal intact, main diagonal broken; "
      "(d) anti-diagonal mutation changes only (0,14),(0,17),(10,14),(10,17): stays Latin, main diagonal intact, anti-diagonal broken; "
      "(f) out-of-range cell (4,9) only; last line removed only")
PY
  then :; else nfail "a mutation failed or did not change the object as intended"; fi
fi
if [ $negfail -eq 0 ]; then
  for f in mut_row.txt mut_col.txt mut_maindiag.txt mut_antidiag.txt mut_range.txt mut_rows.txt; do
    if [ -f "$N/$f" ]; then :; else nfail "mutated file $f is missing"; fi
  done
  # every untouched copy must still be byte-identical to its source after the mutations were made
  cmp -s "$OBJ" "$N/witness.txt" && echo "copy OK (cmp identical, after mutations): object" || nfail "checked object copy changed"
  cmp -s "$BASE" "$N/vatutin_baseline.txt" && echo "copy OK (cmp identical, after mutations): Vatutin live baseline n=18 square" || nfail "checked Vatutin baseline copy changed"
  cmp -s "$MID" "$N/intermediate4.txt" && echo "copy OK (cmp identical, after mutations): intermediate square" || nfail "checked intermediate-square copy changed"
  cmp -s "$CSRC" "$N/verify_dls_intercalates.c" && echo "copy OK (cmp identical, after mutations): C verifier source" || nfail "checked C verifier copy changed"
  cmp -s "$PYV" "$N/verify_dls_intercalates.py" && echo "copy OK (cmp identical, after mutations): Python verifier" || nfail "checked Python verifier copy changed"
fi

if [ $negfail -eq 0 ]; then
  echo "-- (a) row Latin violation (entries (1,0) and (2,0) of column 0 exchanged; rows 1 and 2 broken, columns and both diagonals intact)"
  expect_reject C "$N/mut_row.txt" "row Latin violation" "REJECT: row 1 is not a permutation of 0..17 (repeats symbol 10)"
  expect_reject PY "$N/mut_row.txt" "row Latin violation" "REJECT: row 1 is not a permutation of 0..17"

  echo "-- (b) column Latin violation (entries (0,1) and (0,2) of row 0 exchanged; columns 1 and 2 broken, rows and both diagonals intact)"
  expect_reject C "$N/mut_col.txt" "column Latin violation" "REJECT: column 1 is not a permutation of 0..17 (repeats symbol 16)"
  expect_reject PY "$N/mut_col.txt" "column Latin violation" "REJECT: column 1 is not a permutation of 0..17"

  echo "-- (c) main-diagonal violation, square still Latin and anti-diagonal still intact (intercalate switch on rows 3, 16 and columns 2, 16)"
  expect_reject C "$N/mut_maindiag.txt" "main-diagonal violation" "REJECT: main diagonal is not a permutation of 0..17 (repeats symbol 3)"
  expect_reject PY "$N/mut_maindiag.txt" "main-diagonal violation" "REJECT: main diagonal is not a permutation of 0..17"

  echo "-- (d) anti-diagonal violation, square still Latin and main diagonal still intact (intercalate switch on rows 0, 10 and columns 14, 17)"
  expect_reject C "$N/mut_antidiag.txt" "anti-diagonal violation" "REJECT: anti-diagonal is not a permutation of 0..17 (repeats symbol 17)"
  expect_reject PY "$N/mut_antidiag.txt" "anti-diagonal violation" "REJECT: anti-diagonal is not a permutation of 0..17"

  echo "-- (e) Vatutin's live baseline square for n = 18 (6 intercalates), a valid diagonal Latin square, checked against --expect 3"
  expect_reject C "$N/vatutin_baseline.txt" "Vatutin live n=18 baseline (6 intercalates) vs --expect 3" "REJECT: intercalate count 6 does not equal expected 3" --expect 3
  expect_reject PY "$N/vatutin_baseline.txt" "Vatutin live n=18 baseline (6 intercalates) vs --expect 3" "REJECT: intercalate count 6 does not equal expected 3" --expect 3
  expect_reject C "$N/intermediate4.txt" "intermediate square (4 intercalates) vs --expect 3" "REJECT: intercalate count 4 does not equal expected 3" --expect 3
  expect_reject PY "$N/intermediate4.txt" "intermediate square (4 intercalates) vs --expect 3" "REJECT: intercalate count 4 does not equal expected 3" --expect 3
  echo "-- (e2) the object itself must fail a strict bound it does not beat: --bar 3"
  expect_reject C "$N/witness.txt" "object vs bar 3" "REJECT: intercalate count 3 is not strictly less than 3" --bar 3
  expect_reject PY "$N/witness.txt" "object vs bar 3" "REJECT: intercalate count 3 is not strictly less than 3" --bar 3

  echo "-- (f1) out-of-range symbol (entry (4,9) replaced by 18)"
  expect_reject C "$N/mut_range.txt" "out-of-range symbol" "REJECT: entry out of range at (4,9): 18 is not in 0..17"
  expect_reject PY "$N/mut_range.txt" "out-of-range symbol" "REJECT: entry out of range at (4,9): 18 is not in 0..17"

  echo "-- (f2) wrong dimension (last row removed, 17 rows)"
  expect_reject C "$N/mut_rows.txt" "wrong dimension" "REJECT: expected 18 rows, got 17"
  expect_reject PY "$N/mut_rows.txt" "wrong dimension" "REJECT: expected 18 rows, got 17"

  echo "-- usage errors exit 2, distinct from a mathematical rejection (exit 1)"
  "$CBIN" > "$T/usage.out" 2>&1; urc=$?
  python3 "$PYV" > "$T/usage_py.out" 2>&1; urc2=$?
  if [ $urc -eq 2 ] && [ $urc2 -eq 2 ]; then echo "usage error exits 2 in both verifiers"; else nfail "usage exit statuses $urc and $urc2, expected 2"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: every control rejected by both verifiers, each with exit 1 and its exact mathematical rejection line"
else
  echo "negative controls FAILED:$negwhy"
  ok=0
fi

echo "== 5. package left clean"
left=$(find . \( -name '__pycache__' -o -name '*.pyc' -o -name '*.o' -o -name '.DS_Store' -o -name '.*' ! -name '.' -o -type f -perm -u+x ! -name '*.sh' \) | head -5)
if [ -z "$left" ]; then echo "no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package"; else echo "stray artifacts: $left"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
