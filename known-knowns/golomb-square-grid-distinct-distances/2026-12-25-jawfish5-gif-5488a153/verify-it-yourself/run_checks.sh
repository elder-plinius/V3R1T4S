#!/bin/sh
# Run from the package folder:  bash verify-it-yourself/run_checks.sh
# Checks the single cell A193838(20) <= 32 of golomb-square-grid-distinct-distances:
#   object/A193838_20_k32.txt holds 20 distinct integer points in canonical position (min x = min y = 0)
#   inside a 32 x 32 grid, with all 190 squared distances pairwise distinct, and 32 < 33.
# Steps:
#   1. sha256sum -c SHA256SUMS over the whole package, and the witness sha256 equals 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5.
#   2. compile verify-it-yourself/verify_c.c fresh (gcc -std=c11 -O2 -Wall -Wextra) into a temporary
#      folder made by mktemp -d (removed by a trap on exit), so no binary is left here.
#   3. positive checks: both verifiers accept the witness (exit 0 and the exact ACCEPT line).
#   4. calibration baselines (known valid configurations at the previously known sizes), embedded below:
#      the exact value a(14) = 18 configuration, and the previously known 20-point configuration in the
#      33 x 33 grid. Both are accepted in --geometry-only mode; the 20-point baseline, checked
#      against U = 33 without --geometry-only, is rejected with exit 1 because k = 33 is not < U = 33.
#   5. tightened negative controls on BOTH verifiers: every temporary copy is checked with cmp before the
#      mutation and again after all mutations; every mutation is checked to change only the intended line;
#      every rejection must exit with status exactly 1 AND print the exact mathematical rejection line:
#        (a) duplicate point, (b) duplicate squared distance,
#        (c) out-of-bounds coordinate k (the (k+1)-th row/column), (d) wrong point count.
#   6. usage errors exit 2, distinct from a mathematical rejection.
#   7. no __pycache__, *.pyc, compiled binary or hidden file is left in the package, and SHA256SUMS still OK.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N_DIR="$T/neg"
OBJ="object/A193838_20_k32.txt"
CSRC="verify-it-yourself/verify_c.c"
PYV="verify-it-yourself/verify_py.py"
CBIN="$T/verify_c"
NN=20
KK=32
UU=33
WIT_SHA=5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5
ACCEPT="ACCEPT: A193838(20) <= 32: 20 distinct integer points in canonical position, bounding box 32 x 32 fits in a 32 x 32 grid, all 190 squared distances pairwise distinct, and k = 32 < live upper bound U = 33"
CAL14_ACCEPT="ACCEPT (geometry only): 14 distinct integer points in canonical position, bounding box 18 x 18 fits in a 18 x 18 grid, all 91 squared distances pairwise distinct; bound comparison skipped"
CALN_ACCEPT="ACCEPT (geometry only): 20 distinct integer points in canonical position, bounding box 30 x 33 fits in a 33 x 33 grid, all 190 squared distances pairwise distinct; bound comparison skipped"
CALN_REJECT="REJECT: k = 33 is not strictly less than the live upper bound U = 33"

echo "== 1. sha256sum -c SHA256SUMS and witness hash"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi
got=$(sha256sum "$OBJ" | cut -d' ' -f1)
if [ "$got" = "$WIT_SHA" ]; then echo "$OBJ sha256 $got matches"; else echo "$OBJ sha256 $got differs from $WIT_SHA"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra) into $T"
if command -v gcc >/dev/null 2>&1; then
  if gcc -std=c11 -O2 -Wall -Wextra "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then
    echo "gcc -std=c11 -O2 -Wall -Wextra $CSRC: compiled"
    if [ -s "$T/gcc.err" ]; then echo "compiler warnings:"; cat "$T/gcc.err"; ok=0; else echo "no compiler warnings"; fi
  else echo "gcc failed on $CSRC"; cat "$T/gcc.err"; ok=0; fi
else
  echo "gcc not found: the C verifier cannot be built"; ok=0
fi

run_checker() {
  # kind file out args...
  kind=$1; file=$2; out=$3; shift 3
  if [ "$kind" = C ]; then "$CBIN" "$file" "$@" > "$out" 2>&1; rc=$?
  else python3 "$PYV" "$file" "$@" > "$out" 2>&1; rc=$?; fi
}

expect_accept() {
  kind=$1; file=$2; label=$3; want=$4; shift 4
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then echo "$label: C verifier binary missing"; ok=0; return; fi
  run_checker "$kind" "$file" "$T/pos.out" "$@"
  if [ $rc -eq 0 ] && grep -qxF "$want" "$T/pos.out"; then
    echo "$kind verifier accepts $label (exit 0): $want"
  else
    echo "$kind verifier did not accept $label (exit $rc):"; cat "$T/pos.out"; ok=0
  fi
}

echo "== 3. positive checks on the witness (both verifiers)"
for kind in C PY; do
  expect_accept $kind "$OBJ" "the witness $OBJ" "$ACCEPT" $NN $KK $UU
done

negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

copyck() {
  if ! cp "$1" "$2"; then nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK (cmp identical, $4): $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source ($4)"; return 1
}

expect_reject() {
  kind=$1; file=$2; label=$3; msg=$4; shift 4
  if [ ! -f "$file" ]; then nfail "$label: input file is missing"; return; fi
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then nfail "$label: C verifier binary is missing"; return; fi
  run_checker "$kind" "$file" "$T/neg.out" "$@"
  if [ $rc -eq 0 ]; then nfail "$label: $kind verifier ACCEPTED it"; cat "$T/neg.out"; return; fi
  if [ $rc -ne 1 ]; then nfail "$label: $kind verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"; return; fi
  if grep -qxF "$msg" "$T/neg.out"; then echo "rejected (exit 1) by $kind verifier, $label: $msg"
  else nfail "$label: $kind verifier exited 1 without the expected line '$msg'"; cat "$T/neg.out"; fi
}

echo "== 4. calibration baselines"
mkdir -p "$N_DIR" || { echo "cannot create temporary folder"; ok=0; }
cat > "$T/seed_n14.src" <<'SEED14'
0 3
0 12
1 1
2 7
2 15
4 17
8 1
10 12
13 0
14 1
14 3
17 6
17 7
17 10
SEED14
cat > "$T/seed_nN.src" <<'SEEDN'
0 8
0 21
5 23
5 28
6 3
8 13
8 31
11 2
11 31
11 32
12 30
15 0
15 2
22 3
23 30
25 15
27 6
27 12
27 26
29 20
SEEDN
copyck "$T/seed_n14.src" "$N_DIR/seed_n14.txt" "calibration baseline a(14) = 18" "before checks" || ok=0
copyck "$T/seed_nN.src" "$N_DIR/seed_nN.txt" "calibration baseline 20 points in the 33 x 33 grid" "before checks" || ok=0
for kind in C PY; do
  expect_accept $kind "$N_DIR/seed_n14.txt" "calibration baseline (14 points, 18 x 18, exact a(14) = 18)" "$CAL14_ACCEPT" 14 18 18 --geometry-only
  expect_accept $kind "$N_DIR/seed_nN.txt" "calibration baseline (20 points, 33 x 33, previously known size)" "$CALN_ACCEPT" $NN $UU $UU --geometry-only
done
for kind in C PY; do
  before=$negfail
  expect_reject $kind "$N_DIR/seed_nN.txt" "calibration: previously known 20-point 33 x 33 baseline is not an improvement" "$CALN_REJECT" $NN $UU $UU
  [ $negfail -eq 0 ] || ok=0
  negfail=$before
done
copyck "$T/seed_n14.src" "$N_DIR/seed_n14.txt" "calibration baseline a(14) = 18" "after checks" || ok=0
copyck "$T/seed_nN.src" "$N_DIR/seed_nN.txt" "calibration baseline 20 points in the 33 x 33 grid" "after checks" || ok=0

echo "== 5. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)"
if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N_DIR/witness.txt" "witness" "before mutations"
  copyck "$CSRC" "$N_DIR/verify_c.c" "C verifier source" "before mutations"
  copyck "$PYV" "$N_DIR/verify_py.py" "Python verifier" "before mutations"
fi

if [ $negfail -eq 0 ]; then
  if python3 - "$N_DIR" $NN $KK <<'PY'
import sys
D = sys.argv[1]
n = int(sys.argv[2])
k = int(sys.argv[3])
src = open(D + "/witness.txt").read()
assert src.endswith("\n"), "witness does not end with a newline"
lines = src.split("\n")[:-1]
assert len(lines) == n, "witness does not have n lines"
P = [tuple(int(v) for v in l.split()) for l in lines]
assert all(len(l.split()) == 2 for l in lines)

def save(name, ls):
    with open(D + "/" + name, "w") as f:
        f.write("".join(l + "\n" for l in ls))

def load(name):
    t = open(D + "/" + name).read()
    assert t.endswith("\n")
    return t.split("\n")[:-1]

def diff_idx(a, b):
    return [i for i in range(max(len(a), len(b))) if i >= len(a) or i >= len(b) or a[i] != b[i]]

# (a) duplicate point: line 2 is replaced by a copy of line 1.
A = list(lines)
assert A[0] != A[1]
A[1] = A[0]
save("neg_dup_point.txt", A)
assert diff_idx(lines, load("neg_dup_point.txt")) == [1], "(a) changed unintended lines"

# (b) duplicate squared distance: line 1 "0 4" becomes "0 0" (checked by the verifiers).
B = list(lines)
assert B[0] == "0 4", "(b) unexpected first line"
B[0] = "0 0"
save("neg_dup_dist.txt", B)
assert diff_idx(lines, load("neg_dup_dist.txt")) == [0], "(b) changed unintended lines"

# (c) out-of-bounds: the last point (k-1, k-1) becomes (k, k), the (k+1)-th row and column.
C = list(lines)
assert C[-1] == "%d %d" % (k - 1, k - 1), "(c) unexpected last line"
C[-1] = "%d %d" % (k, k)
save("neg_oob.txt", C)
assert diff_idx(lines, load("neg_oob.txt")) == [n - 1], "(c) changed unintended lines"

# (d) wrong point count: the last line is deleted.
Dd = list(lines)[:-1]
save("neg_count.txt", Dd)
got = load("neg_count.txt")
assert got == lines[:-1] and len(got) == n - 1, "(d) changed unintended lines"
print("mutations built: (a) line 2, (b) line 1, (c) line %d, (d) line %d deleted; each changes only the intended line" % (n, n))
PY
  then echo "mutation builder: OK"
  else nfail "mutation builder failed"; fi
fi

if [ $negfail -eq 0 ]; then
  for kind in C PY; do
    expect_reject $kind "$N_DIR/neg_dup_point.txt" "(a) duplicate point" "REJECT: duplicate point: (0, 4) appears on point 1 and point 2" $NN $KK $UU
    expect_reject $kind "$N_DIR/neg_dup_dist.txt" "(b) duplicate squared distance" "REJECT: duplicate squared distance: d^2 = 905 occurs for points 1 and 10 and for points 3 and 18" $NN $KK $UU
    expect_reject $kind "$N_DIR/neg_oob.txt" "(c) out-of-bounds coordinate k = $KK" "REJECT: out-of-bounds coordinate: point 20 (32, 32) is outside {0, ..., 31}^2 for k = 32" $NN $KK $UU
    expect_reject $kind "$N_DIR/neg_count.txt" "(d) wrong point count" "REJECT: wrong point count: file lists 19 points, expected n = 20" $NN $KK $UU
  done
fi

if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N_DIR/witness.txt" "witness" "after mutations"
  copyck "$CSRC" "$N_DIR/verify_c.c" "C verifier source" "after mutations"
  copyck "$PYV" "$N_DIR/verify_py.py" "Python verifier" "after mutations"
  cmp -s "$OBJ" "$N_DIR/witness.txt" || nfail "witness changed during the checks"
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: all four controls rejected by both verifiers, each with exit 1 and its exact mathematical rejection line"
else
  echo "negative controls FAILED:$negwhy"; ok=0
fi

echo "== 6. usage errors exit 2"
if [ -x "$CBIN" ]; then "$CBIN" > "$T/usage_c.out" 2>&1; urc=$?; else urc=missing; fi
python3 "$PYV" > "$T/usage_py.out" 2>&1; urc2=$?
if [ "$urc" = 2 ] && [ "$urc2" = 2 ]; then echo "usage error exits 2 in both verifiers"
else echo "usage exit statuses $urc and $urc2, expected 2"; ok=0; fi

echo "== 7. package left clean"
stray=$(find . -mindepth 1 \( -name '__pycache__' -o -name '*.pyc' -o -name '.*' \) -print)
bins=""
for f in $(find . -type f); do
  if [ "$(head -c 4 "$f" | od -An -tx1 | tr -d ' \n')" = "7f454c46" ]; then bins="$bins $f"; fi
done
if [ -z "$stray" ] && [ -z "$bins" ]; then echo "no __pycache__, *.pyc, compiled binary or hidden file in the package"
else echo "stray files found: $stray $bins"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
