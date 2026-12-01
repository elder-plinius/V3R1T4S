# RECEIPTS.md — real output of one checker run (frozen copy, read-only)

PASS structure: both files cover exactly n = 0..75 with no gaps
PASS p(n) equals the pentagonal-recurrence partition number for every n (both files) | first bad: []
PASS p(75) = 8,118,264 (bank-quoted anchor) | computed 8118264
PASS solvers A and B agree on all 16 statistic fields + rank_hist at every n | first bad: []
PASS zero violations: odd_rank_P (C1), viol_a/viol_b (C9), meld2_bad (C7), stack_bad (C8), oae_in_N (Thm 1), eao_bad (Thm 2) at every n | first bad: []
PASS n = 0 convention: rank_hist absent (A) / empty (B), P(0) = 1, hash(0) = FNV basis
PASS rank_hist: width n+1 (Dyson ranks 0..n), all odd-rank entries zero, sums to P | first bad: []
PASS n <= 65 baseline vs prior independent run (2026-11-16): partitions 14,320,697; P 4,035,765 (incl. []); psc 15,587 (incl. []); psc_N 136; melds 7,709; stacks 2,074,930 | first bad: []
PASS n <= 75 claimed totals reproduce: 61,537,395 partitions; P 17,320,629; psc 36,597; psc_N 216; melds 23,617; stacks 8,885,042 (+1,369 degenerate); OAE 18,551 | first bad: []
PASS recorded stats file A carries the printed-Grundy calibration receipts, Prop10/Thm11 checks
PASS recorded stats file B carries the printed-Grundy calibration receipts, Prop10/Thm11 checks
PASS PS_6/PS_7 printed-value anchors for solver A (object/calib_extra_a.txt)
ALL CHECKS PASS

---
Command: python3 verify-it-yourself/check_object.py (run from the package folder)
Date: 2026-12-01 (final package). Exit code: 0. Last line: ALL CHECKS PASS.
Also verified manually (not part of the default path):
- corruption tests: (a) one digit altered in object/results_b_2_75.jsonl (meld2 at n=40) -> exit 1, content checks pinpoint it; (b) one digit altered in object/calib_extra_a.txt (the first text file of object/, the gate's corruption target) -> run_checks.sh FAILS at the manifest step; (c) after every corruption the package was restored byte-exact per SHA256SUMS. On any failure the checker's last output line is exactly FAIL (kit gate contract); on success exactly ALL CHECKS PASS.
- FULL=1 sh verify-it-yourself/run_checks.sh on THIS package: rebuilds both C solvers (into a temp dir), reruns both sweeps over all 61,537,395 partitions, prints "PASS fresh sweep from solver_a.c reproduces the object on all fields" and the solver_b equivalent, then ALL CHECKS PASS, exit 0, package left byte-stable.
- sh verify-it-yourself/run_checks.sh verifies SHA256SUMS first (PASS SHA256SUMS line), then the object checks; it writes no files on the default path.
