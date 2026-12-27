# CRITERION check: Finnis-Sinclair iron Fe_74

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: criterion.py (kept outside the package). It reads the "What counts as a win" section of
known-unknowns/packings-physics/ccd-finnis-sinclair-mo-fe-clusters.md, runs the bundle's run_checks.sh on a clean copy
with the CCD FS_Fe points.tgz and the live table page (fetched 2026-12-19T16:36:11Z), checks each requirement against
that output and the live table, and runs a tamper test in which one digit of the object is changed and SHA256SUMS is
regenerated, so that only the physics checks can reject it.

```
spec win text (947 chars) sha256 cb2c06b128dcfe37
[ok] R1 coordinates for N atoms, N in 3..100, Fe: 74 coordinate rows
[ok] R2 calibration: 10 posted Fe point files reproduced to < 1e-7 eV: calibration: 10 posted Fe point files, largest |computed - table| = 5.26e-11 eV
[ok] R3 live table re-fetched: live FS_Fe page sha256 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6, Fe_74 row -266.6987191961 (Cs)
[ok] R4 strictly lower than live table by >= 1e-4 eV: live -266.6987191961 - object -266.726084348285669417 = 0.027365152185669417 eV
[ok] R5 polish in >= 30-digit arithmetic, gradient norm < 1e-10: bundle uses 40-digit Decimal; gradient 2-norm 4.043e-23
[ok] R6 3N x 3N Hessian double: exactly 6 near-zero modes, no negative eigenvalue: 222x222, near-zero 6, negative 0, eigs -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
[ok] R7 single connected cluster, no overlap: d_min 2.2644 A, connected yes
[ok] R8 polishing the posted structure gives an energy >= 1e-4 eV higher: bundled 40-digit polish -266.698719196108373197 (gradient 3.7e-23); polish from the live posted file -266.698719196108; higher by 0.027365152177296220 eV
[ok] R9 distinct basin: pair-distance spectrum difference 1.0831 A
[ok] R10 clean-copy run_checks.sh passes: exit 0, last line PASS
[ok] R11 tampered object (SHA256SUMS regenerated) is rejected on physics: exit 1, last line FAIL; reasons: FAIL reason: object sha256 differs from the claimed object; FAIL reason: object Fe_74 gradient norm too large; FAIL reason: object Fe_74 is not a certified local minimum; FAIL reason: energy does not match the claimed value
published-value requirement (lower than any published value for the same potential and N) is assessed by the novelty check.
CRITERION: CONFIRMED
```

Verdict: CONFIRMED for every requirement in the win statement that this script checks (R1-R11). The requirement that
the energy is also lower than any published value for the same potential and N is assessed by the novelty check.

pass: true
