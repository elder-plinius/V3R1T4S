#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh   (or: bash run_checks.sh)
# Checks object/square_n22_1551.txt: a Latin square of order 22 with 1551 intercalates, strictly more than
# the live OEIS A092237 bound 1497 for n = 22.
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_c.c fresh with gcc -O2 into a temporary folder;
#   3. positive checks: the C verifier and the independent Python verifier verify_py.py both accept
#      the witness and that the standing baseline square is Latin with 1497 intercalates;
#   4. tightened negative controls, each run on BOTH verifiers: every copy into the temporary folder is
#      checked, every mutation is checked to have changed exactly what it should, and each rejection must
#      exit with status exactly 1 AND print that checker's specific mathematical rejection message
#      (a crash, a missing file or any other exit status fails the step);
#   5. no __pycache__, *.pyc or compiled binary is left in the package.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
OBJ="object/square_n22_1551.txt"
BASE="how-we-built-it/controls/baseline_a092237_n22_1497.txt"
CSRC="verify-it-yourself/verify_c.c"
PYV="verify-it-yourself/verify_py.py"
CBIN="$T/verify_c"


echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -O2)"
if command -v gcc >/dev/null 2>&1; then
  if gcc -O2 "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then echo "gcc -O2 $CSRC: compiled"; else echo "gcc failed on $CSRC"; cat "$T/gcc.err"; ok=0; fi
else
  echo "gcc not found: the C verifier cannot be built"; ok=0
fi

# run_checker KIND FILE RECORD OUTFILE -> sets rc
run_checker() {
  if [ "$1" = C ]; then "$CBIN" "$2" 22 "$3"  > "$4" 2>&1; rc=$?
  else python3 "$PYV" "$2" 22 "$3"  > "$4" 2>&1; rc=$?; fi
}

echo "== 3. positive checks on the witness (both verifiers, strict > 1497)"
if [ -x "$CBIN" ]; then
  for kind in C PY; do
    run_checker $kind "$OBJ" 1497 "$T/pos_$kind.out"
    if [ $rc -eq 0 ] && grep -qF 'ACCEPT: 1551 > 1497' "$T/pos_$kind.out"; then
      echo "$kind verifier accepts the witness: $(grep -F 'intercalates=' "$T/pos_$kind.out" | head -1)"
    else
      echo "$kind verifier did not accept the witness (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
    fi
  done
else
  echo "C verifier binary missing; positive checks skipped"; ok=0
fi
for kind in C PY; do
  run_checker $kind "$BASE" 0 "$T/base_$kind.out"
  if [ $rc -eq 0 ] && grep -qF 'intercalates=1497 ' "$T/base_$kind.out"; then
    echo "$kind verifier: standing baseline is Latin with 1497 intercalates: $(grep -F 'intercalates=' "$T/base_$kind.out" | head -1)"
  else
    echo "$kind verifier: standing baseline did not check as a Latin square with 1497 intercalates (exit $rc):"; cat "$T/base_$kind.out"; ok=0
  fi
done

echo "== 4. tightened negative controls (both verifiers; exit status exactly 1 and the specific rejection message)"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

# copy SRC DST LABEL: the copy must succeed and the copy must be byte-identical to the source
copyck() {
  if cp "$1" "$2"; then :; else nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK: $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source"; return 1
}

# expect_reject KIND FILE RECORD LABEL MESSAGE
expect_reject() {
  if [ ! -f "$2" ]; then nfail "$4: input file is missing"; return; fi
  if [ "$1" = C ] && [ ! -x "$CBIN" ]; then nfail "$4: C verifier binary is missing"; return; fi
  run_checker "$1" "$2" "$3" "$T/neg.out"
  if [ $rc -eq 0 ]; then nfail "$4: $1 verifier ACCEPTED it"; cat "$T/neg.out"
  elif [ $rc -ne 1 ]; then nfail "$4: $1 verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"
  elif grep -qxF "$5" "$T/neg.out"; then echo "rejected (exit 1) by $1 verifier, $4: $5"
  else nfail "$4: $1 verifier exited 1 without the expected message '$5'"; cat "$T/neg.out"; fi
}

if ! mkdir -p "$N"; then nfail "could not create the temporary folder"; fi
if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N/witness.txt" "witness"
  copyck "$BASE" "$N/baseline.txt" "standing baseline square"
  copyck "$CSRC" "$N/verify_c.c" "C verifier source"
  copyck "$PYV" "$N/verify_py.py" "Python verifier"
fi

# mutations are made from the checked copy of the witness and verified to change exactly the intended cells
if [ $negfail -eq 0 ]; then
  if python3 - "$N" <<'PY'
import sys
N = sys.argv[1]
W = [l.split() for l in open(N + "/witness.txt") if l.strip()]
n = len(W)
assert n == 22 and all(len(r) == 22 for r in W), "witness is not 22 x 22"

def save(name, M):
    open(N + "/" + name, "w").write("\n".join(" ".join(r) for r in M) + "\n")

def diff(A, B):
    return [(i, j) for i in range(n) for j in range(n) if A[i][j] != B[i][j]]

# (a) non-Latin "row swap": exchange the first two entries of row 0 (both rows stay permutations only if
#     the entries differ; columns 0 and 1 then repeat a symbol)
A = [r[:] for r in W]
assert A[0][0] != A[0][1]
A[0][0], A[0][1] = A[0][1], A[0][0]
save("mut_rowswap.txt", A)
assert diff(W, A) == [(0, 0), (0, 1)], "row-swap mutation changed unexpected cells"

# (b) single-cell corruption: entry (5,7) changed from 11 to 12, which row 5 already holds
B = [r[:] for r in W]
assert B[5][7] == "11" and "12" in B[5]
B[5][7] = "12"
save("mut_single.txt", B)
assert diff(W, B) == [(5, 7)], "single-cell mutation changed unexpected cells"

print("mutations verified: " + ", ".join(["row swap", "single-cell corruption"]))
PY
  then :; else nfail "a mutation failed or did not change the witness as intended"; fi
fi
if [ $negfail -eq 0 ]; then
  for f in mut_rowswap.txt mut_single.txt; do
    if [ -f "$N/$f" ]; then :; else nfail "mutated file $f is missing"; fi
  done
fi

if [ $negfail -eq 0 ]; then
  echo "-- (a) non-Latin row swap (first two entries of row 0 exchanged)"
  expect_reject C "$N/mut_rowswap.txt" 1497 "row swap" "REJECT: column 0 repeats symbol 1"
  expect_reject PY "$N/mut_rowswap.txt" 1497 "row swap" "REJECT: column 0 is not a permutation of 0..21"
  echo "-- (b) single-cell corruption (entry (5,7) changed from 11 to 12, which row 5 already holds)"
  expect_reject C "$N/mut_single.txt" 1497 "single-cell corruption" "REJECT: row 5 repeats symbol 12"
  expect_reject PY "$N/mut_single.txt" 1497 "single-cell corruption" "REJECT: row 5 is not a permutation of 0..21"

  echo "-- standing baseline square (1497 intercalates) must fail the strict > 1497 test"
  expect_reject C "$N/baseline.txt" 1497 "standing baseline" "REJECT: intercalate count 1497 does not strictly exceed record 1497"
  expect_reject PY "$N/baseline.txt" 1497 "standing baseline" "REJECT: intercalate count 1497 does not strictly exceed record 1497"
  echo "-- witness tested against its own count 1551 must fail the strict > 1551 test"
  expect_reject C "$N/witness.txt" 1551 "witness vs own count" "REJECT: intercalate count 1551 does not strictly exceed record 1551"
  expect_reject PY "$N/witness.txt" 1551 "witness vs own count" "REJECT: intercalate count 1551 does not strictly exceed record 1551"
  echo "-- witness copy with a missing record argument must not be mistaken for a rejection: usage errors exit 2"
  "$CBIN" "$N/witness.txt" > "$T/usage.out" 2>&1; urc=$?
  if [ $urc -eq 2 ]; then echo "usage error exits 2 (distinct from a mathematical rejection, exit 1)"; else echo "note: usage exit status $urc"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: every control rejected by both verifiers, each with exit 1 and its specific mathematical rejection"
else
  echo "negative controls FAILED:$negwhy"
  ok=0
fi

echo "== 5. package left clean"
left=$(find . \( -name '__pycache__' -o -name '*.pyc' -o -name 'verify_c' -o -name '*.o' \) | head -5)
if [ -z "$left" ]; then echo "no __pycache__, *.pyc or compiled binary in the package"; else echo "stray artifacts: $left"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
