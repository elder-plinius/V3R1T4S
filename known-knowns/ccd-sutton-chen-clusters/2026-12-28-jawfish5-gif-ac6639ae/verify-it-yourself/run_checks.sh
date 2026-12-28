#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Needs POSIX sh, coreutils, curl, gcc (or cc), and python3 (standard library only).
# CCD files are downloaded to V3R_CACHE (default $HOME/.cache/v3r1t4s-sc-p2), outside the package.
# Last output line: PASS (exit 0) or FAIL (exit 1).
# Internal negative controls use --content-only BINARY REGENERATED_CSV [VARIANT N].
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
case "${V3R_CACHE:-}" in
  ""|/*) ;;
  *) V3R_CACHE="$PWD/$V3R_CACHE"; export V3R_CACHE ;;
esac
SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || { echo FAIL; exit 1; }
cd "$SELF_DIR/.." || { echo FAIL; exit 1; }
OBJ=object/sc_p2_audit.csv

INNER=0
case "$#" in
  0) ;;
  3|5) if [ "$1" = "--content-only" ]; then INNER=1; else echo "unknown arguments"; echo FAIL; exit 1; fi ;;
  *) echo "unknown arguments"; echo FAIL; exit 1 ;;
esac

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
finish() {
  FINISHED=1
  if [ "$FAILED" -eq 0 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
}
run() {
  if command -v timeout >/dev/null 2>&1; then timeout -k 5 180 "$@"; else "$@"; fi
}
refresh_sums() {
  ( cd "$1" && find . -type f ! -path ./SHA256SUMS | sed 's|^\./||' | LC_ALL=C sort | xargs sha256sum > SHA256SUMS )
}

integrity() {
  echo "== 1. Integrity: SHA256SUMS and pinned object, preregistration, baselines and checkers"
  if [ -f SHA256SUMS ] && sha256sum -c --quiet SHA256SUMS >"$WORK/sums.log" 2>&1; then
    echo "sha256sum -c SHA256SUMS: all $(wc -l < SHA256SUMS | tr -d ' ') listed files OK"
  else
    cat "$WORK/sums.log" 2>/dev/null; bad "SHA256SUMS"
  fi
  run python3 - <<'PY'
import hashlib, os, sys
failed = False
def bad(msg):
    global failed
    print("CHECK FAILED: " + msg)
    failed = True
def sha(p):
    try:
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return "unreadable"

for label, p, want in [
    ("object", "object/sc_p2_audit.csv", "ac6639ae715043fe89bfcf3e7483a2262fc1553799db93e73ae3c3e8ce53ee85"),
    ("preregistration", "how-we-built-it/PREREG.md", "6e80bce561ca263d7bed5143978f67d8ff2bbe856e7b216db9a2668abf319854"),
    ("C verifier", "verify-it-yourself/sc_p2_verify.c", "952a47e2be54c271227d0fe483b32ace9cff93e70a1c00c217605b934f0b7c01"),
    ("Python checker", "verify-it-yourself/crosscheck_py.py", "c719964cfb8a1f04e83175b298d0efa2bc0e74a5d5cb2b32696159272b80bbdc"),
]:
    got = sha(p)
    if got == want:
        print("%s sha256 %s (matches pinned)" % (p, got))
    else:
        bad("pinned %s: %s sha256 %s differs from %s" % (label, p, got, want))

files = []
for d, dirs, fs in os.walk("."):
    for name in sorted(dirs + fs):
        p = os.path.normpath(os.path.join(d, name))
        if name.startswith(".") or name == "__pycache__" or name.endswith((".pyc", ".pyo", ".o")) or os.path.islink(p):
            bad("package hygiene: hidden file, cache or symlink: " + p)
    for name in fs:
        p = os.path.normpath(os.path.join(d, name))
        if os.path.isfile(p) and not os.path.islink(p):
            files.append(p)
            with open(p, "rb") as f:
                if b"\x00" in f.read():
                    bad("binary content: " + p)

allowed = {"baselines/SOURCES.md", "baselines/fetch_baselines.sh"}
for p in files:
    if p.startswith("baselines/") and p not in allowed:
        bad("package must not contain baseline data: " + p)

listed = []
try:
    with open("SHA256SUMS", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if len(line) < 67 or line[64:66] != "  ":
                bad("SHA256SUMS: malformed line")
            else:
                listed.append(line[66:])
except OSError:
    bad("SHA256SUMS cannot be read")
if len(listed) == len(set(listed)) and set(listed) == set(files) - {"SHA256SUMS"}:
    print("SHA256SUMS lists every package file exactly once")
else:
    bad("SHA256SUMS coverage differs from package files")
sys.exit(1 if failed else 0)
PY
  [ "$?" -eq 0 ] || FAILED=1
}

baseline_integrity() {
  run python3 - "$CACHE" "$BASE" <<'PY'
import hashlib, os, sys
cache, base = sys.argv[1:]
failed = False
def bad(msg):
    global failed
    print("CHECK FAILED: " + msg)
    failed = True
def sha(p):
    try:
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return "unreadable"

downloads = [
    ("table.12-6.html", "d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f"),
    ("all_12-6.tar", "c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630"),
    ("table.9-6.html", "4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138"),
    ("all_9-6.tar", "dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3"),
    ("table.10-8.html", "d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952"),
    ("all_10-8.tar", "4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c"),
]
for name, want in downloads:
    got = sha(os.path.join(cache, name))
    if got != want:
        bad("pinned baseline data: downloaded %s sha256 %s differs from %s" % (name, got, want))

base_files = []
for d, dirs, fs in os.walk(base):
    for name in fs:
        p = os.path.join(d, name)
        base_files.append("baselines/" + os.path.relpath(p, base).replace(os.sep, "/"))
    for name in dirs:
        if os.path.islink(os.path.join(d, name)):
            bad("pinned baseline data: symlink in cached data")
base_files.sort(key=lambda p: p.encode())
got = hashlib.sha256("".join("%s  %s\n" % (sha(os.path.join(base, p[len("baselines/"):])), p)
                             for p in base_files).encode()).hexdigest()
points = sum(p.startswith("baselines/points/") for p in base_files)
if got == "befda073463ab72a4de06631b9137e6c1b8f7443fe4acda4c9fe5553821c31d4" and points == 234:
    if not failed:
        print("baseline data: 6 downloaded CCD files, 234 posted point files and 3 tables match pinned sha256 " + got)
else:
    bad("pinned baseline data: digest %s differs or files are missing/extra (%d point files)" % (got, points))
sys.exit(1 if failed else 0)
PY
  [ "$?" -eq 0 ] || FAILED=1
}

if [ "$INNER" -eq 1 ]; then
  VERIFY=$2; REGEN=$3
  CACHE=${V3R_CONTROL_CACHE:-}
  BASE=${V3R_CONTROL_BASE:-}
  if [ -z "$CACHE" ] || [ -z "$BASE" ]; then
    bad "inner check has no cached baseline"; finish
  fi
  integrity
  baseline_integrity
  echo "== Inner content-only check"
  run "$VERIFY" --compare "$REGEN" "$OBJ" || bad "C content check rejected the object"
  if [ "$#" -eq 5 ]; then
    run "$VERIFY" "$BASE" --only "$4" "$5" --check "$OBJ" || bad "C content check rejected baseline row $4,$5"
  fi
  if run python3 verify-it-yourself/crosscheck_py.py "$BASE" "$OBJ" >"$WORK/py.log" 2>&1; then
    tail -n 1 "$WORK/py.log"
  else
    cat "$WORK/py.log"; bad "Python cross-check failed"
  fi
  finish
fi

if [ -z "$CC" ]; then CC=gcc; fi
command -v "$CC" >/dev/null 2>&1 || CC=cc
integrity
if [ "$FAILED" -ne 0 ]; then
  echo "Integrity failed; skipping further checks."
  finish
fi

echo "== Baseline data: external cache, downloaded from CCD if absent"
if ! CACHE=$(run sh baselines/fetch_baselines.sh --cache-dir); then
  bad "baseline cache location"; finish
fi
V3R_CACHE=$CACHE
export V3R_CACHE
if ! run sh baselines/fetch_baselines.sh; then
  bad "CCD baseline download or verification failed"; finish
fi
BASE="$CACHE/data"
baseline_integrity
if [ "$FAILED" -ne 0 ]; then
  echo "Baseline integrity failed; skipping further checks."
  finish
fi

echo "== 2. Regenerate the audit table from the cached baselines with the C verifier and compare byte for byte"
if ! run "$CC" -O2 -std=c99 -o "$WORK/verify" verify-it-yourself/sc_p2_verify.c -lm 2>"$WORK/cc.log"; then
  cat "$WORK/cc.log"; bad "compiling sc_p2_verify.c"; finish
fi
echo "compiled verify-it-yourself/sc_p2_verify.c with $CC"
run "$WORK/verify" "$BASE" --out "$WORK/regen.csv" --check "$OBJ" >"$WORK/c.log" 2>&1 || bad "C verifier rejected the package"
cat "$WORK/c.log"

echo "== 3. Independent pure-stdlib Python cross-check of block-1 energies and flags"
run python3 verify-it-yourself/crosscheck_py.py "$BASE" "$OBJ" >"$WORK/py.log" 2>&1 || bad "Python cross-check failed"
cat "$WORK/py.log"
if [ "$FAILED" -ne 0 ]; then
  echo "Main verification failed; skipping negative controls."
  finish
fi

echo "== 4. Negative controls (each must be REJECTED)"
COPY="$WORK/copy"
mkdir -p "$COPY"
cp -R . "$COPY" || { bad "copying package for negative controls"; finish; }
CTRL="$WORK/control-cache"
mkdir -p "$CTRL" || { bad "creating control cache"; finish; }
cp -R "$BASE" "$CTRL/data" || { bad "copying cached baseline for negative controls"; finish; }
for v in 12-6 9-6 10-8; do
  cp "$CACHE/table.$v.html" "$CACHE/all_$v.tar" "$CTRL/" || { bad "copying cached downloads"; finish; }
done
V3R_CONTROL_CACHE=$CTRL
V3R_CONTROL_BASE="$CTRL/data"
export V3R_CONTROL_CACHE V3R_CONTROL_BASE

( cd "$COPY" && run sh verify-it-yourself/run_checks.sh --content-only "$WORK/verify" "$WORK/regen.csv" 12-6 40 ) >"$WORK/positive.log" 2>&1
rc=$?
if [ "$rc" -eq 0 ] && [ "$(tail -n 1 "$WORK/positive.log")" = "PASS" ]; then
  echo "Positive control: unmodified copy passes the inner content-only check"
else
  cat "$WORK/positive.log"; bad "positive control: unmodified copy failed the inner content-only check"
fi

target_path() {
  case "$1" in
    cache/*) echo "$CTRL/${1#cache/}" ;;
    *) echo "$COPY/$1" ;;
  esac
}
restore() {
  cp "$WORK/original" "$(target_path "$1")" || bad "restoring $1"
  refresh_sums "$COPY" || bad "refreshing SHA256SUMS after restoring $1"
}

# control ID DESCRIPTION FILE MUTATION C_DIAGNOSTIC PIN_DIAGNOSTIC PY_DIAGNOSTIC [VARIANT N]
control() {
  id=$1; desc=$2; file=$3; mutation=$4; cdiag=$5; pin=$6; pydiag=$7
  shift 7
  cp "$(target_path "$file")" "$WORK/original" || { bad "$id: cannot save $file"; return; }
  if ! run python3 - "$(target_path "$file")" "$mutation" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1]); kind = sys.argv[2]
original = data = p.read_bytes()
if kind in ("nc1", "nc4", "nc7"):
    key = {"nc1": b"9-6,23,", "nc4": b"10-8,21,", "nc7": b"10-8,12,"}[kind]
    lines = data.splitlines(keepends=True)
    hits = [i for i, l in enumerate(lines) if l.startswith(key)]
    if len(hits) != 1: raise SystemExit("row not found")
    i = hits[0]; f = lines[i].split(b",")
    if kind == "nc7":
        f[7] = f[7].replace(b"format defect only", b"single block")
    else:
        if f[5] != b"no": raise SystemExit("row is not a failing file")
        f[5] = b"yes"
    lines[i] = b",".join(f)
    data = b"".join(lines)
elif kind == "point":
    lines = data.split(b"\n")
    f = lines[1].split()
    f[0] = repr(float(f[0]) + 1e-3).encode()
    lines[1] = b"  " + b"  ".join(f)
    data = b"\n".join(lines)
elif kind == "table":
    if data.count(b"-11920.7434") != 1: raise SystemExit("table value not found uniquely")
    data = data.replace(b"-11920.7434", b"-11919.7434")
elif kind == "c":
    data += b"\n/* mutated checker source */\n"
elif kind == "py":
    data += b"\n# mutated checker source\n"
elif kind == "nul":
    data += b"\x00"
elif kind == "download":
    data = data[:-1] + bytes([data[-1] ^ 1])
else:
    raise SystemExit("unknown mutation")
if data == original: raise SystemExit("mutation changed nothing")
p.write_bytes(data)
PY
  then
    bad "$id: could not build mutation"
    restore "$file"; return
  fi
  if refresh_sums "$COPY" && (cd "$COPY" && sha256sum -c --quiet SHA256SUMS) >"$WORK/refresh.log" 2>&1; then
    echo "  $id copy: changed $file; SHA256SUMS refreshed and all checksums OK"
  else
    cat "$WORK/refresh.log"; bad "$id: could not refresh SHA256SUMS"
  fi
  ( cd "$COPY" && run sh verify-it-yourself/run_checks.sh --content-only "$WORK/verify" "$WORK/regen.csv" "$@" ) >"$WORK/control.log" 2>&1
  rc=$?
  ok=1
  [ "$rc" -eq 1 ] || ok=0
  [ "$(tail -n 1 "$WORK/control.log")" = "FAIL" ] || ok=0
  grep -Fq 'SHA256SUMS: all ' "$WORK/control.log" || ok=0
  for pattern in "$cdiag" "$pin" "$pydiag"; do
    if [ "$pattern" != "-" ] && ! grep -Fq -- "$pattern" "$WORK/control.log"; then ok=0; fi
  done
  if [ "$ok" -eq 1 ]; then
    echo "$id ($desc): REJECTED despite refreshed SHA256SUMS; inner run ended FAIL (as required)"
  else
    cat "$WORK/control.log"; bad "$id: mutation was not rejected as required"
  fi
  restore "$file"
}

control NC1 "9-6 N=23 row flipped to reproduced" "$OBJ" nc1 \
  "regenerated table with $OBJ: DIFFERENT" "CHECK FAILED: pinned object" "PY: reproduced flag mismatch"
control NC2 "12-6/points/40, first atom x moved by 1e-3" cache/data/points/12-6/40 point \
  "regenerated row 12-6,40 with $OBJ: DIFFERENT" "CHECK FAILED: pinned baseline data" "PY: parsed_E mismatch" 12-6 40

for spec in "9-6 39.0" "10-8 34.408001" "12-6 39.432"; do
  set -- $spec
  run "$WORK/verify" "$BASE" --override "$1" "$2" --calib-only >"$WORK/nc3.log" 2>&1
  rc=$?
  if [ "$rc" -eq 1 ] && grep -Fq "calibration FAILED" "$WORK/nc3.log"; then
    grep -E "^  $1 " "$WORK/nc3.log" | sed 's/^/  /'
    echo "NC3 (wrong c=$2 for variant $1): calibration FAILED, REJECTED (as required)"
  else
    cat "$WORK/nc3.log"; bad "NC3: wrong c=$2 for $1 was not rejected by calibration (exit $rc)"
  fi
done

control NC4 "10-8 N=21 row flipped to reproduced" "$OBJ" nc4 \
  "regenerated table with $OBJ: DIFFERENT" "CHECK FAILED: pinned object" "PY: reproduced flag mismatch"
control NC5 "9-6 table energy for N=50 increased by 1" cache/data/table.9-6.html table \
  "regenerated row 9-6,50 with $OBJ: DIFFERENT" "CHECK FAILED: pinned baseline data" "PY: table_E mismatch" 9-6 50
control NC6a "C verifier source changed" verify-it-yourself/sc_p2_verify.c c \
  - "CHECK FAILED: pinned C verifier" -
control NC6b "Python checker source changed" verify-it-yourself/crosscheck_py.py py \
  - "CHECK FAILED: pinned Python checker" -
control NC7 "10-8 N=12 format-defect note removed" "$OBJ" nc7 \
  "regenerated table with $OBJ: DIFFERENT" "CHECK FAILED: pinned object" "PY: expected 10-8/12"
control NC8 "object with an appended NUL byte" "$OBJ" nul \
  "regenerated table with $OBJ: DIFFERENT" "CHECK FAILED: pinned object" -

control NC9 "downloaded 12-6 archive changed" cache/all_12-6.tar download \
  - "CHECK FAILED: pinned baseline data: downloaded all_12-6.tar" -

baseline_integrity >"$WORK/final-baseline.log" 2>&1
if [ "$FAILED" -ne 0 ]; then cat "$WORK/final-baseline.log"; fi

echo "== 5. Result"
finish
