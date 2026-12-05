# How the object was built

Code: code/ (the tools exactly as the panel saw them). Outputs of the run: out/. The three documents of the claim
folder that the panel read, and its fetch record: claim_documents/. The plan frozen before the search: PREREG.md.
Versions: Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0, numpy 2.5.4.

The claim folder also held the table's files as fetched (data/plain.txt, data/index.html) and the posted
coordinates of rows (3,36), (3,19), (3,25), (3,26). They are third-party files and are not copied here;
claim_documents/fetch_record.txt gives their URLs, fetch times and sha256, claim_documents/how_fetched.txt the
commands.

To rebuild: make a folder with code/ and a data/ folder that holds the table's /plain file as plain.txt, its
index page as index.html and the posted coordinates of row (3,36) as coordinates_3_36.txt (fetch them from the
URLs in claim_documents/fetch_record.txt), then, from that folder:

    sh code/build_claim.sh . 3 36 200 7500 17000 eq

It refines the posted coordinates to 17000 decimals (refine.py), runs the lattice search in strict mode on the
first 7500 decimals (algdep.py; "lll_seconds": 1403.1 in out/search_3_36.json) and checks the result
(check_p3.py). code/run_checks.sh, code/calibrate.sh, code/flint_check.py and code/krawczyk_sym.py are the further
checks described in claim_documents/REPRODUCE.md and claim_documents/CLAIM.md (they expect the layout of the
claim folder: code/, data/, result/, out/; the calibration also needs the posted coordinates of rows (3,19),
(3,25), (3,26)).
No null test was required by PREREG.md (see its "Null design"); two control runs are in out/control_1.json and
out/control_2.json.
