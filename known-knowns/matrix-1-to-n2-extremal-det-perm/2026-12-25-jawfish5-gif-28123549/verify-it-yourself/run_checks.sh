#!/bin/sh
# Run from the package folder:  bash verify-it-yourself/run_checks.sh   (or: sh verify-it-yourself/run_checks.sh)
# Checks object/A350859_7_matrix.txt: a 7 x 7 matrix whose entries are exactly the first 49 primes, whose
# exact permanent is strictly larger than the p1 reference permanent 706643486981929248 (partial win p1, cell A350859(7)).
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_glynn.c fresh with gcc -std=c11 -O2 -Wall -Wextra into a temporary
#      folder made by mktemp -d (removed again by a trap on exit);
#   3. positive checks: the C verifier (Glynn's formula) and the independent pure-Python verifier (Ryser's
#      formula) both accept the witness;
#   4. tightened negative controls on BOTH verifiers: every copy into the temporary folder is checked with cmp
#      before the mutations and again after them, every mutation is checked to change only the intended
#      line(s), and every rejection must exit with status exactly 1 AND print the exact mathematical
#      rejection line:
#        (a) wrong multiset: one prime replaced by another prime already present,
#        (b) non-prime entry: 227 replaced by 228,
#        (c) wrong dimensions: the last row dropped,
#        (d) a valid 49-prime matrix that only ties the reference: the p1 reference matrix itself;
#   5. no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file is left in the package.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
OBJ="object/A350859_7_matrix.txt"
CSRC="verify-it-yourself/verify_glynn.c"
PYV="verify-it-yourself/verify_ryser.py"
CBIN="$T/verify_glynn"
ACCEPT_C='ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Glynn permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)'
ACCEPT_PY='ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Ryser permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)'

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra) into a temporary folder"
if command -v gcc >/dev/null 2>&1; then
  if gcc -std=c11 -O2 -Wall -Wextra "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then
    echo "gcc -std=c11 -O2 -Wall -Wextra $CSRC: compiled"
    if [ -s "$T/gcc.err" ]; then echo "compiler warnings:"; cat "$T/gcc.err"; ok=0; else echo "no compiler warnings"; fi
  else echo "gcc failed on $CSRC"; cat "$T/gcc.err"; ok=0; fi
else
  echo "gcc not found: the C verifier cannot be built"; ok=0
fi

run_checker() {
  kind=$1; file=$2; out=$3
  if [ "$kind" = C ]; then "$CBIN" "$file" > "$out" 2>&1; rc=$?
  else python3 "$PYV" "$file" > "$out" 2>&1; rc=$?; fi
}

echo "== 3. positive checks (both verifiers)"
for kind in C PY; do
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then echo "C verifier binary missing; positive check skipped"; ok=0; continue; fi
  if [ "$kind" = C ]; then want=$ACCEPT_C; else want=$ACCEPT_PY; fi
  run_checker $kind "$OBJ" "$T/pos_$kind.out"
  if [ $rc -eq 0 ] && grep -qxF "$want" "$T/pos_$kind.out"; then
    echo "$kind verifier accepts the witness:"; sed 's/^/    /' "$T/pos_$kind.out"
  else
    echo "$kind verifier did not accept the witness (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
  fi
done

echo "== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

copyck() {
  if cp "$1" "$2"; then :; else nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK (cmp identical, $4): $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source ($4)"; return 1
}

expect_reject() {
  kind=$1; file=$2; label=$3; msg=$4
  if [ ! -f "$file" ]; then nfail "$label: input file is missing"; return; fi
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then nfail "$label: C verifier binary is missing"; return; fi
  run_checker "$kind" "$file" "$T/neg.out"
  if [ $rc -eq 0 ]; then nfail "$label: $kind verifier ACCEPTED it"; cat "$T/neg.out"
  elif [ $rc -ne 1 ]; then nfail "$label: $kind verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"; fi
  if [ $rc -eq 1 ]; then
    if grep -qxF "$msg" "$T/neg.out"; then echo "rejected (exit 1) by $kind verifier, $label: $msg"
    else nfail "$label: $kind verifier exited 1 without the expected line '$msg'"; cat "$T/neg.out"; fi
  fi
}

if ! mkdir -p "$N"; then nfail "could not create the temporary folder"; fi
if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N/witness.txt" "witness" "before mutations"
  copyck "$CSRC" "$N/verify_glynn.c" "C verifier source" "before mutations"
  copyck "$PYV" "$N/verify_ryser.py" "Python verifier" "before mutations"
fi

if [ $negfail -eq 0 ]; then
  if python3 - "$N" <<'PY'
import sys
N = sys.argv[1]
src = open(N + "/witness.txt").read()
lines = src.split("\n")
assert lines[-1] == "", "witness does not end with a newline"
lines = lines[:-1]
assert len(lines) == 7 and all(len(l.split()) == 7 for l in lines), "witness is not 7 rows of 7"
M = [[int(x) for x in l.split()] for l in lines]

def primes_upto_count(k):
    ps, c = [], 2
    while len(ps) < k:
        if all(c % p for p in ps if p * p <= c):
            ps.append(c)
        c += 1
    return ps
P = primes_upto_count(49)
assert sorted(v for r in M for v in r) == P, "witness entries are not the first 49 primes"

def save(name, rows):
    with open(N + "/" + name, "w") as f:
        for r in rows:
            f.write(" ".join(str(v) for v in r) + "\n")

def load(name):
    t = open(N + "/" + name).read().split("\n")
    assert t[-1] == ""
    return t[:-1]

def changed_lines(a, b):
    return [i for i in range(max(len(a), len(b))) if i >= len(a) or i >= len(b) or a[i] != b[i]]

# (a) wrong multiset: replace the entry at row 1, column 2 (17) by 193,
#     a prime that already occurs elsewhere in the matrix.
A = [r[:] for r in M]
assert A[1 - 1][2 - 1] == 17
assert 193 in P and 193 in [v for r in M for v in r] and 193 != 17
A[1 - 1][2 - 1] = 193
save("neg_dup.txt", A)
got = load("neg_dup.txt")
assert changed_lines(lines, got) == [1 - 1], "(a) changed unintended lines"
ta, tb = lines[1 - 1].split(), got[1 - 1].split()
assert [j for j in range(7) if ta[j] != tb[j]] == [2 - 1] and tb[2 - 1] == "193", "(a) changed unintended entries"

# (b) non-prime entry: replace 227 (row 7, column 7) by 228.
B = [r[:] for r in M]
assert B[6][6] == 227
B[6][6] = 228
save("neg_nonprime.txt", B)
got = load("neg_nonprime.txt")
assert changed_lines(lines, got) == [6], "(b) changed unintended lines"
ta, tb = lines[6].split(), got[6].split()
assert [j for j in range(7) if ta[j] != tb[j]] == [6] and tb[6] == "228", "(b) changed unintended entries"

# (c) wrong dimensions: drop the last row.
save("neg_dims.txt", M[:6])
got = load("neg_dims.txt")
assert got == lines[:6] and len(got) == 6, "(c) changed unintended lines"

# (d) valid 49-prime matrix that ties the reference: the p1 reference matrix itself, rebuilt from the
#     embedded A350566 rank pattern.
RANK = [
    [1, 4, 14, 25, 39, 42, 45],
    [5, 6, 16, 26, 38, 40, 43],
    [11, 12, 22, 29, 35, 36, 37],
    [17, 19, 23, 41, 30, 28, 27],
    [33, 34, 44, 24, 18, 15, 13],
    [48, 46, 32, 21, 10, 8, 3],
    [49, 47, 31, 20, 9, 7, 2],
]
assert sorted(v for r in RANK for v in r) == list(range(1, 50))
R = [[P[v - 1] for v in r] for r in RANK]
save("neg_reference.txt", R)
got = load("neg_reference.txt")
assert [[int(x) for x in l.split()] for l in got] == R, "(d) reference not written as intended"
assert sorted(v for r in R for v in r) == P

print("mutations verified: (a) row 1, column 2 changed from 17 to 193 only; "
      "(b) row 7, column 7 changed from 227 to 228 only; (c) only the last row removed; "
      "(d) reference matrix written from the A350566 rank pattern")
PY
  then :; else nfail "a mutation failed or did not change the witness as intended"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "-- (a) wrong multiset (row 1, column 2: 17 replaced by 193, which already occurs)"
  expect_reject C "$N/neg_dup.txt" "wrong multiset" 'REJECT: entries are not exactly the first 49 primes: prime 17 occurs 0 times'
  expect_reject PY "$N/neg_dup.txt" "wrong multiset" 'REJECT: entries are not exactly the first 49 primes: prime 17 occurs 0 times'

  echo "-- (b) non-prime entry (row 7, column 7: 227 replaced by 228)"
  expect_reject C "$N/neg_nonprime.txt" "non-prime entry" 'REJECT: entry 228 at row 7, column 7 is not one of the first 49 primes'
  expect_reject PY "$N/neg_nonprime.txt" "non-prime entry" 'REJECT: entry 228 at row 7, column 7 is not one of the first 49 primes'

  echo "-- (c) wrong dimensions (last row dropped)"
  expect_reject C "$N/neg_dims.txt" "wrong dimensions" 'REJECT: wrong dimensions: expected 7 rows of 7 entries, found 6 rows'
  expect_reject PY "$N/neg_dims.txt" "wrong dimensions" 'REJECT: wrong dimensions: expected 7 rows of 7 entries, found 6 rows'

  echo "-- (d) valid 49-prime matrix that only ties the reference (the p1 reference matrix itself)"
  expect_reject C "$N/neg_reference.txt" "reference tie" 'REJECT: witness permanent 706643486981929248 is not strictly larger than the p1 reference permanent 706643486981929248 (reference: primes in the rank pattern of the A350566(7) record matrix)'
  expect_reject PY "$N/neg_reference.txt" "reference tie" 'REJECT: witness permanent 706643486981929248 is not strictly larger than the p1 reference permanent 706643486981929248 (reference: primes in the rank pattern of the A350566(7) record matrix)'

  echo "-- usage errors exit 2, distinct from a mathematical rejection (exit 1)"
  if [ -x "$CBIN" ]; then "$CBIN" > "$T/usage.out" 2>&1; urc=$?; else urc=missing; fi
  python3 "$PYV" > "$T/usage_py.out" 2>&1; urc2=$?
  if [ "$urc" = 2 ] && [ $urc2 -eq 2 ]; then echo "usage error exits 2 in both verifiers"; else nfail "usage exit statuses $urc and $urc2, expected 2"; fi
fi

if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N/witness.txt" "witness" "after mutations"
  copyck "$CSRC" "$N/verify_glynn.c" "C verifier source" "after mutations"
  copyck "$PYV" "$N/verify_ryser.py" "Python verifier" "after mutations"
  cmp -s "$OBJ" "$N/witness.txt" || nfail "witness changed during the checks"
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: every control rejected by both verifiers, each with exit 1 and its exact mathematical rejection line"
else
  echo "negative controls FAILED:$negwhy"; ok=0
fi

echo "== 5. package left clean"
stray=$(find . \( -name '__pycache__' -o -name '*.pyc' -o -name '.DS_Store' -o -name '.*' ! -name '.' \) -print)
bins=""
for f in $(find . -type f); do
  if [ "$(head -c 4 "$f" | od -An -tx1 | tr -d ' \n')" = "7f454c46" ]; then bins="$bins $f"; fi
done
if [ -z "$stray" ] && [ -z "$bins" ]; then echo "no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package"
else echo "stray files found: $stray $bins"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
