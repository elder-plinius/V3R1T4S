# CRITERION check: glue lead Pb_120 and glue aluminium Al_123, Al_104, Al_130

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: criterion.py (kept outside the package). It reads the "What counts as a win" section of
known-unknowns/packings-physics/ccd-glue-potential-al-pb-clusters.md, runs the bundle's run_checks.sh on a clean copy
with the CCD point directories and the table pages fetched 2026-12-19T18:15:51Z, checks each requirement for each of the
four cells, and runs a tamper test for each object in which one coordinate is moved by 1e-3 A and SHA256SUMS is
regenerated, so that only the physics checks can reject it.

Note: the first run of this script looked for the posted-file polish lines inside each cell's output block, but the
checker prints them after the calibration, so its R8 lines for three cells read n/a. After the lookup was corrected, the
rerun below found all four.

```
spec win text (961 chars) sha256 1e6fd1ab763875d4
[ok] R1 Cartesian coordinates for N atoms, Al N <= 190 / Pb N <= 160: Pb_120: 120 rows, Al_123: 123 rows, Al_104: 104 rows, Al_130: 130 rows
[ok] R2 calibration reproduces posted energies to 1e-6 eV: al 10 files, worst 4.50e-07; pb 10 files, worst 4.30e-07
[ok] R3 live tables re-fetched immediately before claiming: Al page (fetched 2026-12-19T18:15:51Z) sha256 50029efbfe52; Pb page sha256 dce45e7bfc9e; rows: Pb_120 -196.361528 C1, Al_123 -362.088084 C1, Al_104 -303.576439 C1, Al_130 -383.890586 C1
[ok] R4 Pb_120 strictly lower than live table by >= 1e-4 eV: margin 0.381386732 eV
[ok] R5 Pb_120 polished, 45-digit gradient norm < 1e-10: gradient 2-norm 3.021e-13
[ok] R6 Pb_120 Hessian: exactly 6 near-zero modes, no negative eigenvalue: 360x360, near-zero 6, negative 0
[ok] R7 Pb_120 single connected cluster, no overlap: d_min 3.0374 A, connected yes
[ok] R8 Pb_120 polishing the posted structure gives an energy >= 1e-4 eV higher: bundled polish higher by 0.381386925 eV; polish from the posted file higher by 0.381386925 eV
[ok] R9 Pb_120 distinct basin: pair-distance spectrum difference 0.9091 A
[ok] R4 Al_123 strictly lower than live table by >= 1e-4 eV: margin 0.056404731 eV
[ok] R5 Al_123 polished, 45-digit gradient norm < 1e-10: gradient 2-norm 2.627e-14
[ok] R6 Al_123 Hessian: exactly 6 near-zero modes, no negative eigenvalue: 369x369, near-zero 6, negative 0
[ok] R7 Al_123 single connected cluster, no overlap: d_min 2.5346 A, connected yes
[ok] R8 Al_123 polishing the posted structure gives an energy >= 1e-4 eV higher: bundled polish higher by 0.056404593 eV; polish from the posted file higher by 0.056404593 eV
[ok] R9 Al_123 distinct basin: pair-distance spectrum difference 1.0888 A
[ok] R4 Al_104 strictly lower than live table by >= 1e-4 eV: margin 0.034043196 eV
[ok] R5 Al_104 polished, 45-digit gradient norm < 1e-10: gradient 2-norm 2.294e-14
[ok] R6 Al_104 Hessian: exactly 6 near-zero modes, no negative eigenvalue: 312x312, near-zero 6, negative 0
[ok] R7 Al_104 single connected cluster, no overlap: d_min 2.5398 A, connected yes
[ok] R8 Al_104 polishing the posted structure gives an energy >= 1e-4 eV higher: bundled polish higher by 0.034043650 eV; polish from the posted file higher by 0.034043650 eV
[ok] R9 Al_104 distinct basin: pair-distance spectrum difference 0.5438 A
[ok] R4 Al_130 strictly lower than live table by >= 1e-4 eV: margin 0.030724945 eV
[ok] R5 Al_130 polished, 45-digit gradient norm < 1e-10: gradient 2-norm 1.294e-11
[ok] R6 Al_130 Hessian: exactly 6 near-zero modes, no negative eigenvalue: 390x390, near-zero 6, negative 0
[ok] R7 Al_130 single connected cluster, no overlap: d_min 2.5379 A, connected yes
[ok] R8 Al_130 polishing the posted structure gives an energy >= 1e-4 eV higher: bundled polish higher by 0.030724803 eV; polish from the posted file higher by 0.030724803 eV
[ok] R9 Al_130 distinct basin: pair-distance spectrum difference 1.0970 A
[ok] R10 clean-copy run_checks.sh (with points and tables) passes: exit 0, last line PASS
[ok] R10b clean-copy run_checks.sh (default, offline) passes: exit 0, last line PASS
[ok] R11 tampered Pb_120 (coordinate +1e-3 A, SHA256SUMS regenerated) is rejected on physics: exit 1, last line FAIL; reasons: object Pb_120 sha256 differs from the claimed object; object Pb_120 gradient norm too large; object Pb_120 energy does not match the claimed value
[ok] R11 tampered Al_123 (coordinate +1e-3 A, SHA256SUMS regenerated) is rejected on physics: exit 1, last line FAIL; reasons: object Al_123 sha256 differs from the claimed object; object Al_123 gradient norm too large; object Al_123 is not a certified local minimum (needs exactly 6 near-zero and 0 negative modes); object Al_123 energy does not match the claimed value
[ok] R11 tampered Al_104 (coordinate +1e-3 A, SHA256SUMS regenerated) is rejected on physics: exit 1, last line FAIL; reasons: object Al_104 sha256 differs from the claimed object; object Al_104 gradient norm too large; object Al_104 is not a certified local minimum (needs exactly 6 near-zero and 0 negative modes); object Al_104 energy does not match the claimed value
[ok] R11 tampered Al_130 (coordinate +1e-3 A, SHA256SUMS regenerated) is rejected on physics: exit 1, last line FAIL; reasons: object Al_130 sha256 differs from the claimed object; object Al_130 gradient norm too large; object Al_130 is not a certified local minimum (needs exactly 6 near-zero and 0 negative modes); object Al_130 energy does not match the claimed value
published-value requirement (lower than any published value for the same potential and N) is assessed by the novelty check.
CRITERION: CONFIRMED
```

Verdict: CONFIRMED for every requirement in the win statement that this script checks (R1-R11), for all four cells. The
requirement that the energy is also lower than any published value for the same potential and N is assessed by the
novelty check.

pass: true
