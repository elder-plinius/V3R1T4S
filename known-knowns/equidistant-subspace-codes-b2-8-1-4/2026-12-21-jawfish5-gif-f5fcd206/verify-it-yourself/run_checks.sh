#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Checks object/p1_record_76.json (partial win p1: B_2(10,1;5) >= 76):
#   1. SHA256SUMS over the whole package;
#   2. verify_code.py (bit-packed GF(2) elimination + span intersection) on the object;
#   3. independent_check.py (explicit 0/1 matrix elimination + vector-set intersection) on the object,
#      including the non-sunflower check and the recorded sha256;
#   4. negative control: a corrupted copy of the object must be rejected by both checkers;
#   5. rebuild of the search program (needs gcc): hunt_p1_c15 reproduces the 76-member code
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
if python3 verify-it-yourself/verify_code.py object/p1_record_76.json 10 5 1; then :; else echo "verify_code.py rejected object/p1_record_76.json"; ok=0; fi

echo "== 3. independent_check.py"
python3 verify-it-yourself/independent_check.py || ok=0

echo "== 4. negative control (a corrupted copy must be rejected)"
neg=0
cp object/p1_record_76.json "$T/p1_record_76.json"
python3 - "$T/p1_record_76.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
# flip one entry of the first row of the second codeword
row = d["codewords"][1][0]
row[-1] ^= 1
json.dump(d, open(p, "w"))
PY
if python3 verify-it-yourself/verify_code.py "$T/p1_record_76.json" 10 5 1 >/dev/null 2>&1; then echo "verify_code.py ACCEPTED corrupted p1_record_76"; neg=1; fi
cp -R object how-we-built-it verify-it-yourself "$T/" 2>/dev/null
cp "$T/p1_record_76.json" "$T/object/p1_record_76.json"
if (cd "$T" && python3 verify-it-yourself/independent_check.py >/dev/null 2>&1); then echo "independent_check.py ACCEPTED corrupted object"; neg=1; fi
if [ $neg -eq 0 ]; then echo "negative control: corrupted copy rejected by both checkers"; else ok=0; fi

echo "== 5. rebuild the search program and reproduce the object"
if command -v gcc >/dev/null 2>&1; then
  mkdir -p "$T/out"
  gcc -O2 how-we-built-it/code/hunt_p1_c15.c -o "$T/hunt_p1_c15" 2>"$T/gcc1.err" || { echo "gcc failed on hunt_p1_c15.c"; ok=0; }
  if [ -x "$T/hunt_p1_c15" ]; then (cd "$T" && ./hunt_p1_c15 > p1.log 2>&1) || ok=0; fi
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
p = os.path.join(sys.argv[1], "p1_record_76.json")
if not os.path.isfile(p):
    print("rebuild did not write p1_record_76.json"); sys.exit(1)
same = load(p) == load("object/p1_record_76.json")
print("rebuilt p1_record_76.json equals object/p1_record_76.json as a set of subspaces:", same)
sys.exit(0 if same else 1)
PY
else
  echo "gcc not found: rebuild step skipped (the object checks above do not depend on it)"
fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
