#!/bin/sh
# run from the package folder: sh verify-it-yourself/run_checks.sh
# Needs clang++ (macOS) or g++ (Linux) and python-flint==0.9.0 (or system FLINT/MPFR/GMP); set V3R1T4S_PYTHON to it.
# About 30-50 minutes on 8 threads (~6.5 CPU-hours), ~5.4 GB RAM. NT sets thread count (default 8).
PY=${V3R1T4S_PYTHON:-python3}
W=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$W"' EXIT
cat object/basis.part1.txt object/basis.part2.txt object/basis.part3.txt > "$W/basis.txt" || { echo FAIL; exit 1; }
cat object/vector_second.part1.txt object/vector_second.part2.txt > "$W/vector_second.txt" || { echo FAIL; exit 1; }
cp object/vector_first.txt "$W/vector_first.txt" || { echo FAIL; exit 1; }
$PY - "$W" <<'PYEOF' || { echo FAIL; exit 1; }
import hashlib, sys
want = {
    'basis.txt': 'a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9',
    'vector_second.txt': '99300a45a16ed447ea9811b0f098f7c1802fbe88f351479ed3eb18b648a2a8c1',
    'vector_first.txt': 'c1be0082a4b0d4a15abe0bed5b44a25fb7488910717e82a46c03c99aaed128f8',
}
for f, h in want.items():
    got = hashlib.sha256(open(sys.argv[1] + '/' + f, 'rb').read()).hexdigest()
    if got != h:
        print('sha256 mismatch for', f, got)
        sys.exit(1)
print('object sha256 OK')
PYEOF
cp verify-it-yourself/cert.cpp verify-it-yourself/elems_L1.h verify-it-yourself/build.sh "$W/" || { echo FAIL; exit 1; }
PY=$PY sh "$W/build.sh" || { echo FAIL; exit 1; }
"$W/cert" "$W/basis.txt" "$W/vector_second.txt" "$W/vector_first.txt" \
    -0.4819915265298649455 -1e-19 768 512 ${NT:-8} -0.4820 > "$W/out.txt" 2>&1
rc=$?
grep -v '^cholesky column' "$W/out.txt" | sed "s#$W/##g"
[ $rc -eq 0 ] && grep -q '^CERTIFIED: tau <= second root <= U <= BAR + TOL  (BAR -0.4819915265298649455, TOL -1e-19)$' "$W/out.txt" || { echo FAIL; exit 1; }
echo PASS
