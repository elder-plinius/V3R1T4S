# How to check this claim

Run everything from this folder. Step A needs python3 with mpmath (its steps 2 and 3), with numpy and python-flint
(its steps 4 and 6) and with python-flint (its step 5). Step B needs all three packages, step C python-flint.
Versions used here (out/versions.txt): Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0, numpy 2.5.4.
If `python3` lacks the packages, put the interpreter that has them in the variable PYTHON.

A. Quick checks: `sh code/run_checks.sh`
   Expected: 6 lines starting with "ok" and a last line `RUN_CHECKS: PASS`. Output of this command here:
   out/run_checks_default.txt; per-step outputs in out/run_checks/. The steps are listed at the top of the script.

B. Rebuild from the posted coordinates (one refinement, "seconds": 4.3 in out/refine_3_33.json, and one lattice search with degree bound 104, "lll_seconds": 41.2 in out/search_3_33.json):
   `sh code/build_claim.sh . 3 33 104 2800 7000 eq`
   It rewrites result/config.txt, contacts.txt, cosine.txt, polynomial.txt and, in out/, step1_refine.txt,
   step2_search.txt, step3_check_p3.txt, refine_3_33.json, refine_3_33.cfg.txt and search_3_33.json. Afterwards
   `sha256sum -c result/SHA256SUMS` tells whether the rebuilt files equal the ones listed there.
   Here all of these files come from one run of this command, started from the folder above as
   `sh claim/code/build_claim.sh claim 3 33 104 2800 7000 eq`; result/SHA256SUMS was written after it.

C. Controls (one lattice search each):
   `python3 code/algdep.py out/refine_3_33.json --deg 104 --p1 2800 --transform eq --strict --quiet --control 1 --out out/control_1.json`
   and the same with `--control 2 --out out/control_2.json`. Expected: "log10_at_holdout" near -2800, far from -7000.

D. Table row: `python3 code/table_record.py 3 33` prints what data/plain.txt and data/index.html say about the row
   (output here: out/table_record.txt).

The object is result/polynomial.txt (the polynomial, in the notation of the table's /plain file) together with
result/cosine.txt, result/config.txt and result/contacts.txt.
