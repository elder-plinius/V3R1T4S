# v3 exact executable reproduction

Executed 2026-11-28T12:02:17Z. Executable sources unchanged from v2; v2 adversarial controls retained in audit record.

```text
run_checks.sh — windmill K8 pair exclusion draft
[1/3] object/results.json sha256 53bb658881857462cd04ab5c0932029d0d994b92306257d6df09bd31c233a345 matches SHA256SUMS
[2/3] verify-it-yourself/checker.py and strict_verify.py sha256 match SHA256SUMS
[3/3] recomputing the result from the definition (n=4,5,6,8; about 15 s on a 2026 laptop)
python3 -B verify-it-yourself/strict_verify.py object/results.json
SCHEMA OK object/results.json
value mismatches: []
STRICT OVERALL PASS
PASS
```
Exit 0.
