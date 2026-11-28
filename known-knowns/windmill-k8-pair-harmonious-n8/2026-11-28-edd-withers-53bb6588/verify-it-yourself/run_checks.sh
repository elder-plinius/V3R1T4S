#!/bin/sh
# run_checks.sh — package self-check for the windmill K8 pair exclusion draft.
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
#
# Reads only: no writes inside the package. python3 -B everywhere, so no
# bytecode caches are created. No network access. Standard library only.
# Terminal line: PASS (exit 0) on success; FAIL (exit 1) on any error.
#
# Two independent rejection layers:
#   [1/3] the packaged object's sha256 is checked against SHA256SUMS;
#   [3/3] the result is recomputed from the definition and compared field by
#         field, so a corrupted object is rejected even if someone refreshes
#         SHA256SUMS to match the corrupted bytes.

set -u

here=$(cd "$(dirname "$0")" && pwd) || { echo FAIL; exit 1; }
pkg=$(cd "$here/.." && pwd) || { echo FAIL; exit 1; }
cd "$pkg" || { echo FAIL; exit 1; }

say() { printf '%s\n' "$1"; }
die() { say "$1"; say "FAIL"; exit 1; }
need_file() { [ -f "$1" ] || die "missing file: $1"; }
sha256_of() {
    python3 -B -c 'import hashlib, sys
print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())' "$1" \
        || die "could not hash $1"
}

say "run_checks.sh — windmill K8 pair exclusion draft"
need_file object/results.json
need_file SHA256SUMS
need_file verify-it-yourself/checker.py
need_file verify-it-yourself/strict_verify.py

# [1/3] object hash against the package manifest (sha256sum format).
listed=$(awk '$2 == "object/results.json" { print $1 }' SHA256SUMS)
[ -n "$listed" ] || die "object/results.json is not listed in SHA256SUMS"
actual=$(sha256_of object/results.json)
[ "$actual" = "$listed" ] || die "object/results.json sha256 mismatch: got $actual, SHA256SUMS lists $listed"
say "[1/3] object/results.json sha256 $actual matches SHA256SUMS"

# [2/3] checker integrity against the same manifest.
for f in verify-it-yourself/checker.py verify-it-yourself/strict_verify.py; do
    l=$(awk -v p="$f" '$2 == p { print $1 }' SHA256SUMS)
    [ -n "$l" ] || die "$f is not listed in SHA256SUMS"
    a=$(sha256_of "$f")
    [ "$a" = "$l" ] || die "$f sha256 mismatch: got $a, SHA256SUMS lists $l"
done
say "[2/3] verify-it-yourself/checker.py and strict_verify.py sha256 match SHA256SUMS"

# [3/3] semantic recomputation from the definition.
say "[3/3] recomputing the result from the definition (n=4,5,6,8; about 15 s on a 2026 laptop)"
say "python3 -B verify-it-yourself/strict_verify.py object/results.json"
python3 -B verify-it-yourself/strict_verify.py object/results.json \
    || die "strict_verify.py rejected the packaged object (value or schema mismatch)"
say "PASS"
