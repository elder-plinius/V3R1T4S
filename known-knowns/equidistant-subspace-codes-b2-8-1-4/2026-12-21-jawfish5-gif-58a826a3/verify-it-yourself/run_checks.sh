#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Checks object/best_record_57.json (B_2(8,1;4) >= 57):
#   1. SHA256SUMS over the whole package;
#   2. verify_code.py (bit-packed GF(2) elimination + span intersection) on the object and two positive controls;
#   3. independent_check.py (explicit 0/1 matrix elimination + vector-set intersection) on the same three files,
#      plus the recorded sha256 of the object;
#   4. maximality of the 57-member code over all 200787 4-subspaces of F_2^8;
#   5. negative control: a corrupted copy of the object must be rejected by both checkers;
#   6. rebuild of the search program (needs gcc): hunt_orbits_full reproduces the 57-member code
#      (compared as a set of subspaces with the recorded file).
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. verify_code.py"
for spec in "object/best_record_57.json 8 4 1" \
            "how-we-built-it/controls/best_code_40.json 8 4 1" "how-we-built-it/controls/kurz_lifted_32.json 8 4 1"; do
  set -- $spec
  if python3 verify-it-yourself/verify_code.py "$1" "$2" "$3" "$4"; then :; else echo "verify_code.py rejected $1"; ok=0; fi
done

echo "== 3. independent_check.py"
python3 verify-it-yourself/independent_check.py || ok=0

echo "== 4. maximality of the 57-member code"
python3 verify-it-yourself/check_maximality.py || ok=0

echo "== 5. negative control (a corrupted copy must be rejected by both checkers for a mathematical reason)"
# Tightened after review: every copy and the mutation are checked, the temporary checkers and the
# corrupted object must exist, and each checker must exit 1 AND print its specific mathematical
# rejection of the broken equidistant condition. A failed copy, a missing temporary checker, a failed
# mutation, or any other non-zero exit (for example Python exit 2 for a missing file) fails this step.
N="$T/neg"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

if ! mkdir -p "$N"; then nfail "could not create the temporary folder"; fi
if [ $negfail -eq 0 ]; then
  if cp -R object how-we-built-it verify-it-yourself "$N/"; then :; else nfail "recursive copy into the temporary folder failed"; fi
  for f in "object/best_record_57.json" "verify-it-yourself/verify_code.py" "verify-it-yourself/independent_check.py"; do
    if [ -f "$N/$f" ]; then :; else nfail "copied file $f is missing from the temporary folder"; fi
  done
fi

if [ $negfail -eq 0 ]; then
  if cp "$N/object/best_record_57.json" "$N/best_record_57.before.json"; then :; else nfail "could not save the object before the mutation"; fi
fi
if [ $negfail -eq 0 ]; then
  if python3 - "$N/object/best_record_57.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
# flip one entry of the first row of the second codeword
row = d["codewords"][1][0]
row[-1] ^= 1
json.dump(d, open(p, "w"))
PY
  then :; else nfail "the bit-flip mutation failed"; fi
fi
if [ $negfail -eq 0 ]; then
  if [ -f "$N/object/best_record_57.json" ]; then :; else nfail "the corrupted object is missing"; fi
  if python3 - "$N/best_record_57.before.json" "$N/object/best_record_57.json" <<'PY'
import json, sys
before = json.load(open(sys.argv[1])); after = json.load(open(sys.argv[2]))
b = before["codewords"][1][0][-1]; a = after["codewords"][1][0][-1]
if a != 1 - b:
    sys.exit("the target entry was not flipped")
before["codewords"][1][0][-1] = a
if before != after:
    sys.exit("the mutation changed more than the target entry")
PY
  then echo "mutation: bit flip applied to codeword 2, row 1, last entry (and nothing else)"; else nfail "the bit-flip mutation did not change the object as intended"; fi
fi

if [ $negfail -eq 0 ]; then
  if [ -f "$N/verify-it-yourself/verify_code.py" ]; then
    (cd "$N" && python3 verify-it-yourself/verify_code.py object/best_record_57.json 8 4 1) > "$N/v.out" 2>&1
    vrc=$?
    if [ $vrc -eq 0 ]; then nfail "verify_code.py ACCEPTED the corrupted object"
    elif [ $vrc -ne 1 ]; then nfail "verify_code.py exited $vrc, not a mathematical rejection (exit 1)"; cat "$N/v.out"
    elif grep -qF 'Pair (1, 4) has dim(U∩V) = 2, expected 1' "$N/v.out"; then echo "verify_code.py rejected the corrupted object (exit 1): $(grep -F 'Pair (1, 4) has dim(U∩V) = 2, expected 1' "$N/v.out" | head -1)"
    else nfail "verify_code.py exited 1 without its mathematical rejection message"; cat "$N/v.out"; fi
  else nfail "temporary verify_code.py is missing"; fi

  if [ -f "$N/verify-it-yourself/independent_check.py" ]; then
    (cd "$N" && python3 verify-it-yourself/independent_check.py) > "$N/i.out" 2>&1
    irc=$?
    if [ $irc -eq 0 ]; then nfail "independent_check.py ACCEPTED the corrupted object"
    elif [ $irc -ne 1 ]; then nfail "independent_check.py exited $irc, not a mathematical rejection (exit 1)"; cat "$N/i.out"
    elif grep -q '^AssertionError: ' "$N/i.out" && grep -qF 'AssertionError: pair (1,4) union rank 6 != 7' "$N/i.out"; then echo "independent_check.py rejected the corrupted object (exit 1): $(grep -F 'AssertionError: pair (1,4) union rank 6 != 7' "$N/i.out" | head -1)"
    else nfail "independent_check.py exited 1 without its mathematical rejection message"; cat "$N/i.out"; fi
  else nfail "temporary independent_check.py is missing"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "negative control: corrupted copy rejected by both checkers, each with its mathematical rejection"
else
  echo "negative control FAILED:$negwhy"
  ok=0
fi

echo "== 6. rebuild the search program and reproduce the object"
if command -v gcc >/dev/null 2>&1; then
  mkdir -p "$T/out"
  gcc -O2 how-we-built-it/code/hunt_orbits_full.c -o "$T/hunt_orbits_full" 2>"$T/gcc1.err" || { echo "gcc failed on hunt_orbits_full.c"; ok=0; }
  if [ -x "$T/hunt_orbits_full" ]; then (cd "$T" && ./hunt_orbits_full > orbits.log 2>&1) || ok=0; fi
  python3 - "$T/out" <<'PY' || ok=0
import json, sys, os
def rref(rows):
    rows = list(rows); r = 0; n = len(rows[0]) if rows else 0
    for col in range(n - 1, -1, -1):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[r])]
        r += 1
    return tuple(tuple(x) for x in rows[:r])
def load(p):
    return frozenset(rref(cw) for cw in json.load(open(p))["codewords"])
p = os.path.join(sys.argv[1], "best_record_57.json")
if not os.path.isfile(p):
    print("rebuild did not write best_record_57.json"); sys.exit(1)
same = load(p) == load("object/best_record_57.json")
print("rebuilt best_record_57.json equals object/best_record_57.json as a set of subspaces:", same)
sys.exit(0 if same else 1)
PY
else
  echo "gcc not found: rebuild step skipped (the object checks above do not depend on it)"
fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
