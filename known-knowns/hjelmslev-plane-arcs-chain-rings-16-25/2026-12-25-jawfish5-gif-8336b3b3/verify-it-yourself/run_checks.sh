#!/bin/sh
# Run from the package folder:  bash verify-it-yourself/run_checks.sh   (or: sh verify-it-yourself/run_checks.sh)
# Checks object/Z25_n23_k567_coords.txt: a (567,23)-arc of the projective Hjelmslev plane PHG(2,Z25),
# strictly larger than the live lower bound m_23(Z25) >= 565 in arXiv:2409.02099 Table 6.
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_arc.c fresh with gcc -O2 -Wall -Wextra into a temporary folder;
#   3. positive checks: the C verifier and the independent pure-Python verifier both accept the object
#      (ring axioms, canonical points and lines, distinct canonical input points, exact size k=567,
#      max_on_line <= 23 over all 775 lines, k=567 > 565);
#   4. tightened negative controls on BOTH verifiers: every copy into the temporary folder is checked with cmp
#      before the mutations and again after them, every mutation is checked to change only the intended lines,
#      and every rejection must exit with status exactly 1 AND print the exact mathematical rejection line:
#        (a) duplicate point, (b) non-canonical point and non-free point, (c) added point making a line
#        exceed n, (d) arc truncated to k=565 (fails k > 565), (e) out-of-range ring element and malformed line;
#   5. no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file is left in the package.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
OBJ="object/Z25_n23_k567_coords.txt"
CSRC="verify-it-yourself/verify_arc.c"
PYV="verify-it-yourself/verify_arc.py"
CBIN="$T/verify_arc"
ACCEPT='ACCEPT: (567,23)-arc of PHG(2,Z25): 567 distinct canonical points, max_on_line=23 <= 23 over all 775 lines, and k=567 > 565 (live lower bound, arXiv:2409.02099 Table 6)'

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -O2 -Wall -Wextra) into a temporary folder"
if command -v gcc >/dev/null 2>&1; then
  if gcc -O2 -Wall -Wextra "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then
    echo "gcc -O2 -Wall -Wextra $CSRC: compiled"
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
  run_checker $kind "$OBJ" "$T/pos_$kind.out"
  if [ $rc -eq 0 ] && grep -qxF "$ACCEPT" "$T/pos_$kind.out"; then
    echo "$kind verifier accepts the object:"; sed 's/^/    /' "$T/pos_$kind.out"
  else
    echo "$kind verifier did not accept the object (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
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
  copyck "$OBJ" "$N/witness.txt" "object" "before mutations"
  copyck "$CSRC" "$N/verify_arc.c" "C verifier source" "before mutations"
  copyck "$PYV" "$N/verify_arc.py" "Python verifier" "before mutations"
fi

if [ $negfail -eq 0 ]; then
  if python3 - "$N" <<'PY'
import sys
N = sys.argv[1]
RING, NLIM, K, LB, RS = "Z25", 23, 567, 565, 25
ADDPT = (0, 1, 0)
NONCANON = (0, 0, 2)
raw = open(N + "/witness.txt").read().split("\n")
if raw[-1] == "":
    raw.pop()
hdr, body = raw[0], raw[1:]
rows = [tuple(int(v) for v in l.split()) for l in body]
assert len(rows) == K and len(set(rows)) == K, "object does not list K distinct points"
ht = hdr.split()
assert ht[:3] == ["#", "ring=" + RING, "n=%d" % NLIM] and ht[3] == "k=%d" % K, "unexpected header"

def sethdr(k):
    t = list(ht); t[3] = "k=%d" % k; return " ".join(t)

def save(name, h, lines):
    with open(N + "/" + name, "w") as f:
        f.write(h + "\n")
        for l in lines:
            f.write(l + "\n")

def fmt(p):
    return "%d %d %d" % tuple(p)

# (a) duplicate point: append a copy of the first point (file line 2); header k becomes K+1
save("neg_dup.txt", sethdr(K + 1), body + [body[0]])
got = open(N + "/neg_dup.txt").read().split("\n")[:-1]
assert got[1:-1] == body and got[-1] == body[0] and got[0] == sethdr(K + 1), "(a) changed unintended lines"

# (b) non-canonical point: replace the first point by a right multiple whose leftmost unit coordinate is not 1
assert rows[0] != NONCANON
save("neg_noncanon.txt", hdr, [fmt(NONCANON)] + body[1:])
got = open(N + "/neg_noncanon.txt").read().split("\n")[:-1]
assert got[0] == hdr and got[2:] == body[1:] and got[1] == fmt(NONCANON), "(b) changed unintended lines"

# (b2) non-free point: replace the first point by (0 0 0), whose coordinates are all non-units
save("neg_nonfree.txt", hdr, ["0 0 0"] + body[1:])
got = open(N + "/neg_nonfree.txt").read().split("\n")[:-1]
assert got[0] == hdr and got[2:] == body[1:] and got[1] == "0 0 0", "(b2) changed unintended lines"

# (c) added point: append one canonical point outside the arc; header k becomes K+1
assert ADDPT not in set(rows)
save("neg_add.txt", sethdr(K + 1), body + [fmt(ADDPT)])
got = open(N + "/neg_add.txt").read().split("\n")[:-1]
assert got[1:-1] == body and got[-1] == fmt(ADDPT) and got[0] == sethdr(K + 1), "(c) changed unintended lines"

# (d) truncated arc: keep the first LB points; header k becomes LB
save("neg_trunc.txt", sethdr(LB), body[:LB])
got = open(N + "/neg_trunc.txt").read().split("\n")[:-1]
assert got[1:] == body[:LB] and len(got) == LB + 1 and got[0] == sethdr(LB), "(d) changed unintended lines"

# (e1) out-of-range ring element: second coordinate of file line 3 replaced by the ring size
t = body[1].split(); t[1] = str(RS)
save("neg_range.txt", hdr, [body[0], " ".join(t)] + body[2:])
got = open(N + "/neg_range.txt").read().split("\n")[:-1]
assert got[0] == hdr and got[1] == body[0] and got[3:] == body[2:] and got[2] == " ".join(t), "(e1) changed unintended lines"

# (e2) malformed line: third coordinate removed from file line 3
t2 = " ".join(body[1].split()[:2])
save("neg_malformed.txt", hdr, [body[0], t2] + body[2:])
got = open(N + "/neg_malformed.txt").read().split("\n")[:-1]
assert got[0] == hdr and got[1] == body[0] and got[3:] == body[2:] and got[2] == t2, "(e2) changed unintended lines"

print("mutations verified: (a) appended a copy of file line 2 only; (b) replaced file line 2 by %s only; "
      "(b2) replaced file line 2 by 0 0 0 only; (c) appended %s only; (d) kept header and the first %d points only; "
      "(e1) changed one coordinate of file line 3 to %d only; (e2) removed one coordinate of file line 3 only"
      % (fmt(NONCANON), fmt(ADDPT), LB, RS))
PY
  then :; else nfail "a mutation failed or did not change the object as intended"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "-- (a) duplicate point (copy of file line 2 appended)"
  expect_reject C "$N/neg_dup.txt" "duplicate point" 'REJECT: duplicate point at line 569: (0 0 1) already appears at line 2'
  expect_reject PY "$N/neg_dup.txt" "duplicate point" 'REJECT: duplicate point at line 569: (0 0 1) already appears at line 2'

  echo "-- (b) non-canonical point coordinate (file line 2 replaced by a right multiple whose leftmost unit coordinate is not 1)"
  expect_reject C "$N/neg_noncanon.txt" "non-canonical point" 'REJECT: point at line 2 is not canonical: (0 0 2), leftmost unit coordinate is 2, not 1'
  expect_reject PY "$N/neg_noncanon.txt" "non-canonical point" 'REJECT: point at line 2 is not canonical: (0 0 2), leftmost unit coordinate is 2, not 1'

  echo "-- (b2) non-free point (file line 2 replaced by 0 0 0, no unit coordinate)"
  expect_reject C "$N/neg_nonfree.txt" "non-free point" 'REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate'
  expect_reject PY "$N/neg_nonfree.txt" "non-free point" 'REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate'

  echo "-- (c) added point causing a line to exceed n incidences"
  expect_reject C "$N/neg_add.txt" "added point, max_on_line > n" 'REJECT: max_on_line 24 exceeds n=23 (line (0 0 1) contains 24 arc points)'
  expect_reject PY "$N/neg_add.txt" "added point, max_on_line > n" 'REJECT: max_on_line 24 exceeds n=23 (line (0 0 1) contains 24 arc points)'

  echo "-- (d) arc truncated to k=565 points, failing k > 565"
  expect_reject C "$N/neg_trunc.txt" "truncated arc" 'REJECT: arc size k=565 is not strictly greater than the live lower bound 565'
  expect_reject PY "$N/neg_trunc.txt" "truncated arc" 'REJECT: arc size k=565 is not strictly greater than the live lower bound 565'

  echo "-- (e1) out-of-range ring element (one coordinate of file line 3 replaced by 25)"
  expect_reject C "$N/neg_range.txt" "out-of-range ring element" 'REJECT: ring element out of range at line 3: 25 is not in 0..24'
  expect_reject PY "$N/neg_range.txt" "out-of-range ring element" 'REJECT: ring element out of range at line 3: 25 is not in 0..24'

  echo "-- (e2) malformed line (third coordinate removed from file line 3)"
  expect_reject C "$N/neg_malformed.txt" "malformed line" 'REJECT: malformed line 3: expected three non-negative integers'
  expect_reject PY "$N/neg_malformed.txt" "malformed line" 'REJECT: malformed line 3: expected three non-negative integers'

  echo "-- usage errors exit 2, distinct from a mathematical rejection (exit 1)"
  if [ -x "$CBIN" ]; then "$CBIN" > "$T/usage.out" 2>&1; urc=$?; else urc=missing; fi
  python3 "$PYV" > "$T/usage_py.out" 2>&1; urc2=$?
  if [ "$urc" = 2 ] && [ $urc2 -eq 2 ]; then echo "usage error exits 2 in both verifiers"; else nfail "usage exit statuses $urc and $urc2, expected 2"; fi
fi

if [ $negfail -eq 0 ]; then
  copyck "$OBJ" "$N/witness.txt" "object" "after mutations"
  copyck "$CSRC" "$N/verify_arc.c" "C verifier source" "after mutations"
  copyck "$PYV" "$N/verify_arc.py" "Python verifier" "after mutations"
  cmp -s "$OBJ" "$N/witness.txt" || nfail "object copy differs after mutations"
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
