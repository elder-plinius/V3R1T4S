#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Needs POSIX sh, coreutils, python3 (standard library only) and g++ (or c++).
# Last output line: PASS (exit 0) or FAIL (exit 1).
# The full run takes about 7 minutes on a laptop (the two exhaustive k = 8 searches).
# Internal use: --content-only runs sections 1-3 only (used by the negative controls).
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
run() {
  if command -v timeout >/dev/null 2>&1; then timeout -k 5 1800 nice -n 10 "$@"; else nice -n 10 "$@"; fi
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
import hashlib
pins = {
 "object/p30.g6": "d89350fea6ea2b2c33ac5afd617e77fd028ee8adb38acccbdc2d09acb31c9ee2",
 "object/witness.json": "e8f08c25b9512dd42d720a89f98277df7961390571f26778e9bb3a22acd28d6a",
 "code/cert_bouchet_mt.cpp": "45493375460e43edfb598bfa7dd2f6e45138f6c99c5eb19644bb761b28e82295",
 "code/cert_subspace_mt.cpp": "f59bb4a165bc5135d7224307b9aa817439e5e58dec26d7c4bdd848180e6d8a0e",
 "how-we-built-it/PREREG.md": "b6713c8e78defadc6f95be92dd769ea208ed0aab89f1123bc503b86be4da7a16",
}
bad = 0
for p, want in pins.items():
    try:
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    except OSError:
        got = "unreadable"
    if got == want:
        print("pinned %s sha256 %s OK" % (p, got))
    else:
        print("CHECK FAILED: pinned %s sha256 %s differs from %s" % (p, got, want)); bad = 1
raise SystemExit(bad)
PY
rc=$?
cat "$WORK/pins.log"
[ "$rc" -eq 0 ] || bad "pinned file hash"

echo "== 2. Structure of the object and the E_7 witness (beta >= 7)"
python3 verify-it-yourself/check_witness.py object/p30.g6 object/witness.json >"$WORK/wit.log" 2>&1
rc=$?
cat "$WORK/wit.log"
if [ "$rc" -ne 0 ] || [ "$(tail -n 1 "$WORK/wit.log")" != "WITNESS: OK" ]; then bad "witness check"; fi

echo "== 3. Compile the two checkers and calibrate them"
CXX=$(command -v g++ || command -v c++)
if [ -z "$CXX" ]; then bad "no C++ compiler"; fi
"$CXX" -O3 -pthread code/cert_bouchet_mt.cpp -o "$WORK/m1" >"$WORK/cc1.log" 2>&1 || { cat "$WORK/cc1.log"; bad "compile code/cert_bouchet_mt.cpp"; }
"$CXX" -O3 -pthread code/cert_subspace_mt.cpp -o "$WORK/m2" >"$WORK/cc2.log" 2>&1 || { cat "$WORK/cc2.log"; bad "compile code/cert_subspace_mt.cpp"; }
if [ -x "$WORK/m1" ] && [ -x "$WORK/m2" ]; then
  run python3 verify-it-yourself/calibrate.py "$WORK/m1" "$WORK/m2" >"$WORK/cal.log" 2>&1
  rc=$?
  cat "$WORK/cal.log"
  if [ "$rc" -ne 0 ] || [ "$(tail -n 1 "$WORK/cal.log")" != "CALIBRATION: OK" ]; then bad "calibration"; fi
fi

if [ "$INNER" -eq 1 ]; then
  FINISHED=1
  if [ "$FAILED" -eq 0 ]; then echo "CONTENT: OK"; exit 0; else echo "CONTENT: FAIL"; exit 1; fi
fi

echo "== 4. Exhaustive certification of beta(G) = 7 on object/p30.g6 ($THREADS threads)"
G6=$(tr -d '\n' < object/p30.g6)
expect() {  # label binary k want_has_Ek
  run "$2" "$3" "$G6" "$THREADS" >"$WORK/run.log" 2>&1
  rc=$?
  cat "$WORK/run.log"
  got=$(tr ' ' '\n' < "$WORK/run.log" | sed -n 's/^has_Ek=//p' | head -n 1)
  if [ "$rc" -eq 0 ] && [ "$got" = "$4" ]; then
    echo "$1: has_Ek=$got at k=$3 (expected $4) OK"
  else
    bad "$1: k=$3 gave has_Ek='$got' (exit $rc), expected $4"
  fi
}
if [ -x "$WORK/m1" ] && [ -x "$WORK/m2" ]; then
  expect "Method 1 Bouchet (code/cert_bouchet_mt.cpp)" "$WORK/m1" 7 1
  expect "Method 2 subspace (code/cert_subspace_mt.cpp)" "$WORK/m2" 7 1
  expect "Method 1 Bouchet (code/cert_bouchet_mt.cpp)" "$WORK/m1" 8 0
  expect "Method 2 subspace (code/cert_subspace_mt.cpp)" "$WORK/m2" 8 0
else
  bad "checkers not compiled"
fi

echo "== 5. Negative controls (each must be rejected)"
PKG=$(pwd -P)
nc_copy() {  # name ; leaves mutated copy in $WORK/$1
  rm -rf "$WORK/$1"; mkdir "$WORK/$1"; cp -R "$PKG/." "$WORK/$1/"
}
reject_content() {  # name
  ( cd "$WORK/$1" && sh verify-it-yourself/run_checks.sh --content-only ) >"$WORK/$1.log" 2>&1
  rc=$?
  if [ "$rc" -ne 0 ] && [ "$(tail -n 1 "$WORK/$1.log")" = "CONTENT: FAIL" ]; then
    grep "CHECK FAILED" "$WORK/$1.log" | sed 's/^/    /'
    echo "$1: REJECTED (as required)"
  else
    cat "$WORK/$1.log"; bad "$1 was not rejected (exit $rc)"
  fi
}
# NC1: one character of object/p30.g6 changed, SHA256SUMS refreshed
nc_copy nc1
python3 - "$WORK/nc1/object/p30.g6" <<'PY'
import sys
p = sys.argv[1]; b = bytearray(open(p, "rb").read()); b[10] = b[10] ^ 1 if b[10] != 0x7e else b[10] - 1
open(p, "wb").write(bytes(b))
PY
refresh_sums "$WORK/nc1"; reject_content nc1
# NC2: witness edge list changed (one edge removed), SHA256SUMS refreshed
nc_copy nc2
python3 - "$WORK/nc2/object/witness.json" <<'PY'
import json, sys
p = sys.argv[1]; w = json.load(open(p)); w["edges"] = w["edges"][1:]
json.dump(w, open(p, "w"), indent=1)
PY
refresh_sums "$WORK/nc2"; reject_content nc2
# NC3: E_7 witness independent set altered, SHA256SUMS refreshed
nc_copy nc3
python3 - "$WORK/nc3/object/witness.json" <<'PY'
import json, sys
p = sys.argv[1]; w = json.load(open(p)); w["explicit_E7_witness"]["independent_set"][0] = 0
json.dump(w, open(p, "w"), indent=1)
PY
refresh_sums "$WORK/nc3"; reject_content nc3
# NC4: a checker source changed, SHA256SUMS refreshed
nc_copy nc4
printf '\n// changed\n' >> "$WORK/nc4/code/cert_subspace_mt.cpp"
refresh_sums "$WORK/nc4"; reject_content nc4
# NC5: object/p30.g6 with SHA256SUMS NOT refreshed (plain corruption)
nc_copy nc5
printf 'x' >> "$WORK/nc5/object/p30.g6"
reject_content nc5
# NC6: semantic negative control: isolate vertex 0 of the graph (delete its 15 edges); both checkers must find E_8
if [ -x "$WORK/m1" ] && [ -x "$WORK/m2" ]; then
  MG6=$(python3 - object/p30.g6 <<'PY'
import sys
s = open(sys.argv[1]).read().strip(); n = ord(s[0]) - 63
bits = []
for ch in s[1:]:
    v = ord(ch) - 63; bits += [(v >> b) & 1 for b in range(5, -1, -1)]
k = 0
for j in range(1, n):
    for i in range(j):
        if i == 0: bits[k] = 0
        k += 1
out = [s[0]]
for q in range(0, len(bits), 6):
    v = 0
    for b in bits[q:q+6]: v = (v << 1) | b
    out.append(chr(v + 63))
print("".join(out))
PY
)
  echo "NC6 mutated graph6: $MG6"
  for m in m1 m2; do
    run "$WORK/$m" 8 "$MG6" "$THREADS" >"$WORK/nc6_$m.log" 2>&1
    got=$(tr ' ' '\n' < "$WORK/nc6_$m.log" | sed -n 's/^has_Ek=//p' | head -n 1)
    cat "$WORK/nc6_$m.log"
    if [ "$got" = "1" ]; then echo "NC6 ($m, vertex 0 isolated): has_Ek=1, REJECTED (as required)"
    else bad "NC6 ($m): isolated-vertex mutation not detected (has_Ek='$got')"; fi
  done
fi

echo "== 6. Result"
FINISHED=1
if [ "$FAILED" -eq 0 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
