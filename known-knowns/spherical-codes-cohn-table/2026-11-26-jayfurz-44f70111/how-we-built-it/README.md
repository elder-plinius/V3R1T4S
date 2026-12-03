# How the object was built

Code: code/ (the tools exactly as the panel saw them). Outputs of the run: out/. The three documents of the claim
folder that the panel read, its fetch record and its record of the earlier public work it credits:
claim_documents/. The plan frozen before the claim folder was built: PREREG.md.
Versions: Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0, numpy 2.5.4.

The claim folder also held the table's files as fetched (data/plain.txt, data/index.html), the posted coordinates
of rows (3,98), (3,19), (3,25), (3,26) and copies of two census files of another public repository. They are
third-party files and are not copied here; claim_documents/fetch_record.txt and
claim_documents/prior_work_record.txt give their URLs or API paths, read times and sha256,
claim_documents/how_fetched.txt the commands.

To rebuild: make a folder with code/ and a data/ folder that holds the table's /plain file as plain.txt, its
index page as index.html and the posted coordinates of row (3,98) as coordinates_3_98.txt (fetch them from the
URLs in claim_documents/fetch_record.txt), then, from that folder:

    sh code/build_claim.sh . 3 98 160 5000 6500 eq

It refines the posted coordinates to 6500 decimals (refine.py; "seconds": 189.1 in the run), runs the lattice
search in strict mode on the first 5000 decimals (algdep.py; "lll_seconds": 432.5 in out/search_3_98.json)
and checks the result (check_p3.py). code/run_checks.sh, code/calibrate.sh and code/flint_check.py are the further
checks described in claim_documents/REPRODUCE.md and claim_documents/CLAIM.md (they expect the layout of the
claim folder: code/, data/, result/, out/; the calibration also needs the posted coordinates of rows (3,19),
(3,25), (3,26)).
No null test was required by PREREG.md (see its "Null design"); two control runs are in out/control_1.json and
out/control_2.json.
