#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Needs POSIX sh, coreutils, python3 (standard library only) and g++ (or c++).
# Last output line: PASS (exit 0) or FAIL (exit 1).
# The full run takes about 10 to 11 minutes (one full n = 7 recomputation with method 1, about 10 minutes).
# If an integrity or content check fails, the script prints FAIL and exits before any long computation.
# Internal use: --content-only runs sections 1-4 only (used by the negative controls).
export PYTHONDONTWRITEBYTECODE=1
THREADS=3
SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || { echo FAIL; exit 1; }
cd "$SELF_DIR/.." || { echo FAIL; exit 1; }

INNER=0
if [ "$#" -eq 1 ] && [ "$1" = "--content-only" ]; then INNER=1
elif [ "$#" -ne 0 ]; then echo "unknown arguments"; echo FAIL; exit 1; fi

WORK=$(mktemp -d) || { echo FAIL; exit 1; }
WORK=$(CDPATH= cd -- "$WORK" && pwd) || { echo FAIL; exit 1; }
case "$WORK/" in
  "$(pwd -P)/"*) rmdir "$WORK"; echo "CHECK FAILED: temporary directory is inside the package"; echo FAIL; exit 1 ;;
esac
FINISHED=0
cleanup() {
  rm -rf "$WORK"
  if [ "$FINISHED" -ne 1 ]; then echo FAIL; exit 1; fi
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
FAILED=0
bad() { echo "CHECK FAILED: $*"; FAILED=1; }
run() {  # run SECONDS cmd...  : low priority, hard time cap
  secs=$1; shift
  if command -v timeout >/dev/null 2>&1; then timeout -k 5 "$secs" nice -n 10 "$@"; else nice -n 10 "$@"; fi
}
early_fail() {
  if [ "$FAILED" -ne 0 ]; then
    FINISHED=1
    if [ "$INNER" -eq 1 ]; then echo "CONTENT: FAIL"; else echo "stopping before the long computations"; fi
    echo FAIL
    exit 1
  fi
}
refresh_sums() {
  ( cd "$1" && find . -type f ! -path ./SHA256SUMS | sed 's|^\./||' | LC_ALL=C sort | xargs sha256sum > SHA256SUMS )
}

echo "== 1. Integrity: SHA256SUMS and pinned files"
if [ -f SHA256SUMS ] && sha256sum -c --quiet SHA256SUMS >"$WORK/sums.log" 2>&1; then
  echo "sha256sum -c SHA256SUMS: all $(wc -l < SHA256SUMS | tr -d ' ') listed files OK"
else
  cat "$WORK/sums.log" 2>/dev/null; bad "SHA256SUMS"
fi
python3 - <<'PY' >"$WORK/pins.log" 2>&1
import hashlib, os
pins = {
 "object/witness.json": "9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c",
 "code/ashm_m1.cpp": "ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617",
 "code/ashm_m2.cpp": "57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c",
 "how-we-built-it/PREREG.md": "67650dce16f51ebd64db302ffe414e6d1e54e97a84879588e2d047932a29b63f",
}
bad = 0
for p, want in pins.items():
    got = hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else "missing"
    if got == want:
        print("pinned %s sha256 %s OK" % (p, got))
    else:
        print("CHECK FAILED: pinned %s sha256 %s differs from %s" % (p, got, want)); bad = 1
raise SystemExit(bad)
PY
rc=$?
cat "$WORK/pins.log"
[ "$rc" -eq 0 ] || bad "pinned file hash"

echo "== 2. Content of the object object/witness.json"
python3 verify-it-yourself/check_witness.py object/witness.json >"$WORK/wit.log" 2>&1
rc=$?
cat "$WORK/wit.log"
if [ "$rc" -ne 0 ] || [ "$(tail -n 1 "$WORK/wit.log")" != "WITNESS: OK" ]; then bad "witness check"; fi
early_fail

echo "== 3. Compile both counting programs and the independent brute-force checker"
CXX=$(command -v g++ || command -v c++)
if [ -z "$CXX" ]; then bad "no C++ compiler"; fi
if [ -n "$CXX" ]; then
  "$CXX" -O3 -march=native -std=c++20 -pthread code/ashm_m1.cpp -o "$WORK/m1" >"$WORK/cc1.log" 2>&1 || { cat "$WORK/cc1.log"; bad "compile code/ashm_m1.cpp"; }
  "$CXX" -O3 -march=native -std=c++20 -pthread code/ashm_m2.cpp -o "$WORK/m2" >"$WORK/cc2.log" 2>&1 || { cat "$WORK/cc2.log"; bad "compile code/ashm_m2.cpp"; }
  "$CXX" -O2 -std=c++20 verify-it-yourself/brute_ashm.cpp -o "$WORK/brute" >"$WORK/cc3.log" 2>&1 || { cat "$WORK/cc3.log"; bad "compile verify-it-yourself/brute_ashm.cpp"; }
fi
early_fail

echo "== 4. Calibration: a(0)..a(6) by both methods, and an independent brute force for n <= 5"
check_terms() {  # log file, label, highest n
  python3 - "$1" "$2" "$3" object/witness.json <<'PY'
import json, re, sys
log, label, top, wit = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
known = {0: "1", 1: "1", 2: "2", 3: "14", 4: "924", 5: "852960", 6: "27729279360", 7: "57106401448859236"}
text = open(log, encoding="utf-8", errors="replace").read()
got = {}
for m in re.finditer(r"^A144017\((\d+)\) = (\d+)\s*$", text, re.M):
    got[int(m.group(1))] = m.group(2)
w = json.load(open(wit, encoding="utf-8"))
ok = True
for n in range(0, top + 1):
    want = known[n]
    if n <= 6 and str(w["calibration"].get(str(n))) != want:
        print("CHECK FAILED: witness calibration a(%d) differs from OEIS" % n); ok = False
    if n == 7 and str(w.get("value")) != want:
        print("CHECK FAILED: witness value differs from the claimed value"); ok = False
    g = got.get(n)
    print("%s A144017(%d) = %s (expected %s) %s" % (label, n, g, want, "OK" if g == want else "MISMATCH"))
    if g != want:
        ok = False
print("TERMS: OK" if ok else "TERMS: FAIL")
PY
}
for m in m1 m2; do
  run 300 "$WORK/$m" 6 "$THREADS" >"$WORK/$m""_6.log" 2>&1
  rc=$?
  check_terms "$WORK/$m""_6.log" "$m" 6 >"$WORK/$m""_6.chk" 2>&1
  rc2=$?
  cat "$WORK/$m""_6.log" "$WORK/$m""_6.chk"
  if [ "$rc" -ne 0 ] || [ "$rc2" -ne 0 ] || [ "$(tail -n 1 "$WORK/$m""_6.chk")" != "TERMS: OK" ]; then bad "$m calibration n <= 6"; fi
done
run 300 "$WORK/brute" 5 >"$WORK/brute.log" 2>&1
rc=$?
cat "$WORK/brute.log"
if [ "$rc" -ne 0 ] || [ "$(tail -n 1 "$WORK/brute.log")" != "BRUTE: OK" ]; then bad "independent brute force n <= 5"; fi
early_fail

if [ "$INNER" -eq 1 ]; then
  FINISHED=1
  echo "CONTENT: OK"
  exit 0
fi

echo "== 5. Negative controls (sections 1-4 on mutated copies)"
nc_copy() {
  rm -rf "$WORK/$1"
  mkdir -p "$WORK/$1"
  cp -R . "$WORK/$1/pkg"
}
reject_content() {
  ( cd "$WORK/$1/pkg" && sh verify-it-yourself/run_checks.sh --content-only ) >"$WORK/$1.log" 2>&1
  rc=$?
  last=$(tail -n 1 "$WORK/$1.log")
  grep "CHECK FAILED" "$WORK/$1.log" | head -n 4
  if [ "$rc" -ne 0 ] && [ "$last" = "FAIL" ]; then echo "$1: REJECTED (as required)"
  else bad "$1 was not rejected (exit $rc, last line '$last')"; fi
}
# NC1: one digit of the claimed value in object/witness.json changed, SHA256SUMS refreshed
nc_copy nc1
sed -i 's/"value": "57106401448859236"/"value": "57106401448859237"/' "$WORK/nc1/pkg/object/witness.json"
refresh_sums "$WORK/nc1/pkg"; reject_content nc1
# NC2: method 2's recorded n = 7 result in object/witness.json changed, SHA256SUMS refreshed
nc_copy nc2
python3 - "$WORK/nc2/pkg/object/witness.json" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
key = '"result_n7": "57106401448859236"'
i = t.rindex(key)
t = t[:i] + '"result_n7": "57106401448859235"' + t[i + len(key):]
open(p, "w").write(t)
PY
refresh_sums "$WORK/nc2/pkg"; reject_content nc2
# NC3: a byte appended to code/ashm_m2.cpp, SHA256SUMS refreshed
nc_copy nc3
printf '\n// changed\n' >> "$WORK/nc3/pkg/code/ashm_m2.cpp"
refresh_sums "$WORK/nc3/pkg"; reject_content nc3
# NC4: a byte appended to object/witness.json, SHA256SUMS not refreshed
nc_copy nc4
printf ' ' >> "$WORK/nc4/pkg/object/witness.json"
reject_content nc4
# NC5: semantic control: the term checker must reject a log whose a(6) is wrong
sed 's/^A144017(6) = 27729279360$/A144017(6) = 27729279361/' "$WORK/m1_6.log" > "$WORK/nc5.log"
check_terms "$WORK/nc5.log" "NC5 (m1 log with a(6) changed)" 6 > "$WORK/nc5.chk" 2>&1
grep -E "A144017\(6\)|TERMS" "$WORK/nc5.chk"
if [ "$(tail -n 1 "$WORK/nc5.chk")" = "TERMS: FAIL" ]; then echo "NC5: REJECTED (as required)"
else bad "NC5: wrong a(6) not detected"; fi
early_fail

echo "== 6. Full recomputation of A144017(7) with method 1 (code/ashm_m1.cpp, $THREADS threads)"
run 1500 "$WORK/m1" 7 "$THREADS" >"$WORK/m1_7.log" 2>&1
rc=$?
check_terms "$WORK/m1_7.log" "m1" 7 >"$WORK/m1_7.chk" 2>&1
rc2=$?
cat "$WORK/m1_7.log" "$WORK/m1_7.chk"
if [ "$rc" -ne 0 ] || [ "$rc2" -ne 0 ] || [ "$(tail -n 1 "$WORK/m1_7.chk")" != "TERMS: OK" ]; then bad "m1 n = 7 recomputation"; fi
python3 - "$WORK/m1_7.log" object/witness.json <<'PY'
import json, re, sys
text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
w = json.load(open(sys.argv[2], encoding="utf-8"))["n7_layer_invariants"]
ok = True
m = re.search(r"n=7 L3: orbits=(\d+)[^\n]*\n\s*n=7 L3 total_states=(\d+) max_F=(\d+)", text)
if not m:
    print("CHECK FAILED: n=7 L3 invariant line not found in the method 1 output"); ok = False
else:
    o, s, f = map(int, m.groups())
    for name, got, want in (("L3 orbits", o, w["L3_d4_orbits"]), ("L3 states", s, w["L3_states"]), ("max_F3", f, w["max_F3_single_state"])):
        print("m1 n=7 %s = %d (witness %d) %s" % (name, got, want, "OK" if got == want else "MISMATCH"))
        ok = ok and got == want
print("INVARIANTS: OK" if ok else "INVARIANTS: FAIL")
sys.exit(0 if ok else 1)
PY
[ $? -eq 0 ] || bad "n = 7 layer invariants"

echo "== 7. Consistency of the recorded second-method result (method 2, code/ashm_m2.cpp)"
python3 - object/witness.json <<'PY'
import json, sys
w = json.load(open(sys.argv[1], encoding="utf-8"))
runs = {r["source"]: r for r in w["independent_runs"]}
v = w["value"]
ok = runs["ashm_m1.cpp"]["result_n7"] == v == runs["ashm_m2.cpp"]["result_n7"]
print("witness: method 1 result_n7 = %s, method 2 result_n7 = %s, value = %s" % (runs["ashm_m1.cpp"]["result_n7"], runs["ashm_m2.cpp"]["result_n7"], v))
res = runs["ashm_m2.cpp"]["crt_residues"]
ok = ok and res == [v, v]
print("witness: method 2 CRT residues = %s" % res)
print("RECORDED METHOD 2: OK" if ok else "RECORDED METHOD 2: FAIL")
sys.exit(0 if ok else 1)
PY
[ $? -eq 0 ] || bad "recorded method 2 result"
echo "Method 2 is not rerun at n = 7 here (about 10 more minutes). The reproduce skeptic reran it at n = 7 and obtained 57106401448859236 (panel/reproduce.md)."

echo "== 8. Result"
FINISHED=1
if [ "$FAILED" -eq 0 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
