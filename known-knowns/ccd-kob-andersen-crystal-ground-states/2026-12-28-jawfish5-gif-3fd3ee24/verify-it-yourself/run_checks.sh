#!/bin/sh
# run_checks.sh - run from the package folder:  sh verify-it-yourself/run_checks.sh
# Needs only POSIX sh, sha256sum, gcc (or cc) and python3 (standard library only).
# The first run needs internet access to download the CCD baselines into ${XDG_CACHE_HOME:-$HOME/.cache}/v3r1t4s-kob-andersen/.
# Last output line is PASS (exit 0) only if every check passes and every negative control is rejected;
# otherwise the last line is FAIL (exit 1).
# RUN_CHECKS_INNER=1 skips the NC6 full-checker rerun (used only by that inner rerun, to avoid recursion).
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.." || { echo "FAIL"; exit 1; }
WITNESS=object/BLJ_720_p1_record.ascii
WITNESS_SHA=3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349
PREREG_SHA=67ea218acbc25b57da5dba6cee9492d23291f061cc13d885aa1c333cc718b326
WORK=$(mktemp -d) || { echo "FAIL"; exit 1; }
trap 'rm -rf "$WORK"' EXIT INT TERM
FAILED=0
bad() { echo "CHECK FAILED: $*"; FAILED=1; }
CC=${CC:-gcc}
command -v "$CC" >/dev/null 2>&1 || CC=cc

echo "== 1. Integrity: SHA256SUMS, pinned witness and preregistration hashes"
if [ -f SHA256SUMS ]; then
  if sha256sum -c --quiet SHA256SUMS >"$WORK/sums.log" 2>&1; then
    echo "sha256sum -c SHA256SUMS: all $(wc -l < SHA256SUMS) listed files OK"
  else
    cat "$WORK/sums.log"; bad "SHA256SUMS"
  fi
else
  bad "SHA256SUMS missing"
fi
got=$(sha256sum "$WITNESS" | cut -d' ' -f1)
[ "$got" = "$WITNESS_SHA" ] && echo "$WITNESS sha256 $got (matches pinned)" || bad "witness sha256 $got differs from pinned $WITNESS_SHA"
got=$(sha256sum how-we-built-it/PREREG.md | cut -d' ' -f1)
[ "$got" = "$PREREG_SHA" ] && echo "how-we-built-it/PREREG.md sha256 $got (matches frozen preregistration)" || bad "PREREG.md sha256 $got differs from frozen $PREREG_SHA"

echo "== CCD baselines: downloaded from the Cambridge Cluster Database into an external cache"
if ! python3 verify-it-yourself/fetch_baselines.py "$WORK/ccd_cache_path"; then
  bad "CCD baselines unavailable or failed pinned SHA-256 verification"
  echo FAIL; exit 1
fi
CCD_CACHE=$(cat "$WORK/ccd_cache_path")

echo "== 2. C float64 full-lattice-sum verifier (compiled into a temporary directory)"
if ! "$CC" -O2 -o "$WORK/verify_c" verify-it-yourself/verify_c.c -lm 2>"$WORK/cc.log"; then
  cat "$WORK/cc.log"; bad "compiling verify_c.c"; echo FAIL; exit 1
fi
echo "compiled verify-it-yourself/verify_c.c with $CC"
for spec in "BLJ_60_prim -7.490330" "BLJ_256_prim -7.428094" "BLJ_320_prim -7.501546"; do
  set -- $spec
  if "$WORK/verify_c" --calib "$CCD_CACHE/$1.ascii" "$2"; then :; else bad "C calibration CCD $1.ascii"; fi
done
if "$WORK/verify_c" --claim "$WITNESS" >"$WORK/c_claim.log" 2>&1; then
  cat "$WORK/c_claim.log"
else
  cat "$WORK/c_claim.log"; bad "C verifier did not ACCEPT $WITNESS"
fi
CEN=$(grep '^EN=' "$WORK/c_claim.log" | cut -d= -f2)

echo "== 3. Pure-stdlib Python verifier, with 30-digit decimal spot check, and C/Python agreement"
if python3 verify-it-yourself/verify_py.py --claim "$WITNESS" --decimal >"$WORK/py_claim.log" 2>&1; then
  cat "$WORK/py_claim.log"
else
  cat "$WORK/py_claim.log"; bad "Python verifier did not ACCEPT $WITNESS"
fi
PEN=$(grep '^EN=' "$WORK/py_claim.log" | cut -d= -f2)
for spec in "BLJ_60_prim -7.490330" "BLJ_256_prim -7.428094" "BLJ_320_prim -7.501546"; do
  set -- $spec
  if python3 verify-it-yourself/verify_py.py --calib "$CCD_CACHE/$1.ascii" "$2" >/dev/null 2>&1; then
    echo "Python calibration CCD $1.ascii: OK"
  else
    bad "Python calibration CCD $1.ascii"
  fi
done
if python3 -c "import sys; d=abs(float(sys.argv[1])-float(sys.argv[2])); print('C E/N=%s  Python E/N=%s  |C-Python|=%.3e (limit 1e-11)' % (sys.argv[1], sys.argv[2], d)); sys.exit(0 if d < 1e-11 else 1)" "$CEN" "$PEN"; then :; else bad "C/Python E/N disagreement"; fi

echo "== 4. Negative controls (each must be REJECTED by the p1 acceptance test)"
python3 verify-it-yourself/make_controls.py "$WORK" "$WITNESS" || bad "building negative controls"
nc() {
  if "$WORK/verify_c" --claim "$2" >"$WORK/nc.log" 2>&1; then
    cat "$WORK/nc.log"; bad "$1 was ACCEPTED but must be rejected"
  else
    grep -E '^(C claim|p1 checks)' "$WORK/nc.log"
    echo "$1: REJECTED by C verifier (as required)"
  fi
  if python3 verify-it-yourself/verify_py.py --claim "$2" >"$WORK/ncp.log" 2>&1; then
    bad "$1 was ACCEPTED by the Python verifier but must be rejected"
  else
    echo "$1: REJECTED by Python verifier (as required)"
  fi
}
nc "NC1 (atom 0 displaced by +0.2)" "$WORK/nc1_perturb.ascii"
nc "NC2 (wrong composition 575A+145B)" "$WORK/nc2_comp.ascii"
nc "NC3 (hosted baseline BLJ_320_prim.ascii, no improvement)" "$CCD_CACHE/BLJ_320_prim.ascii"
nc "NC4 (overlapping atoms, r=0.01)" "$WORK/nc4_overlap.ascii"
nc "NC5 (cell scaled by 1.02, non-zero stress)" "$WORK/nc5_stress.ascii"

if [ "${RUN_CHECKS_INNER:-0}" != "1" ]; then
echo "== 5. NC6: mutated witness with refreshed SHA256SUMS (the physics checker itself must reject)"
NC6="$WORK/nc6pkg"
mkdir -p "$NC6"
( tar cf - --exclude=./SHA256SUMS . ) | ( cd "$NC6" && tar xf - ) || bad "copying package for NC6"
cp "$WORK/nc1_perturb.ascii" "$NC6/$WITNESS" || bad "NC6 mutation"
( cd "$NC6" && find . -type f ! -name SHA256SUMS | sed 's|^\./||' | LC_ALL=C sort | xargs sha256sum > SHA256SUMS )
if ( cd "$NC6" && sha256sum -c --quiet SHA256SUMS ) >/dev/null 2>&1; then
  echo "NC6 temporary copy: sha256sum -c SHA256SUMS passes (checksums refreshed after mutation)"
else
  bad "NC6 temporary copy checksums not consistent"
fi
n6=$(sha256sum "$NC6/$WITNESS" | cut -d' ' -f1)
echo "NC6 mutated witness sha256 $n6"
[ "$n6" != "$WITNESS_SHA" ] || bad "NC6 mutation did not change the witness"
if "$WORK/verify_c" --claim "$NC6/$WITNESS" >"$WORK/nc6.log" 2>&1; then
  cat "$WORK/nc6.log"; bad "NC6 mutated witness was ACCEPTED by the C physics checker"
else
  grep -E '^(C claim|p1 checks)' "$WORK/nc6.log"; echo "NC6: REJECTED by C physics checker despite valid checksums (as required)"
fi
if python3 verify-it-yourself/verify_py.py --claim "$NC6/$WITNESS" >/dev/null 2>&1; then
  bad "NC6 mutated witness was ACCEPTED by the Python physics checker"
else
  echo "NC6: REJECTED by Python physics checker despite valid checksums (as required)"
fi
if ( cd "$NC6" && RUN_CHECKS_INNER=1 sh verify-it-yourself/run_checks.sh ) >"$WORK/nc6full.log" 2>&1; then
  bad "NC6 full run_checks.sh on the mutated copy exited 0"
else
  last=$(grep -v '^[[:space:]]*$' "$WORK/nc6full.log" | tail -n 1)
  [ "$last" = "FAIL" ] && echo "NC6: full run_checks.sh on the mutated copy ends with FAIL (as required)" || bad "NC6 full run_checks.sh last line is not FAIL"
fi
fi

if [ "$FAILED" -eq 0 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
