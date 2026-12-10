# Run it yourself

From this folder, in a fresh shell:

    sh verify-it-yourself/run_checks.sh
    # expected: "integrity: all files match SHA256SUMS", one "bar" line per table row and for the RNN value,
    # "margin check passed", a note that the state was not re-evaluated, and last line PASS

Full check (needs the 0.36 GB archive named in object/MANIFEST.txt and Python with block2 0.5.4, numpy, scipy):

    V3R1T4S_MPS_TAR=/path/to/CLEAN_M800.tar V3R1T4S_PYTHON=/path/to/python sh verify-it-yourself/run_checks.sh
    # expected: "archive sha256 matches", bond dim 800, E_A -298.56125011189005, E_C and E_D equal within 1e-8,
    # "CHECK: AGREE", "re-evaluated E = -298.56125011189005 matches the manifest", last line PASS

Rebuilding the object (how-we-built-it/, requirements.txt): ladder.py imports heis.py, lattice.py and order.py (copies
in verify-it-yourself/; put them in ../../../checker relative to ladder.py, or edit its sys.path line). run_screen.sh
runs the ordering screen (M 300:4, 500:6 on the col, snake and diag paths, 4 threads each); run_main.sh continues the
diag path from its clean M 500 copy: "700:5" with FPC=1e-12, then "800:4" with FPC=1e-10 from the clean M 700 copy
(LOADTAG), 12 threads. run_log.jsonl is the stage log (exact energies). Total about 50 min on 12 threads, peak about
8.5 GB RAM and 2.8 GB scratch. cap1.pl is the time cap; set V3R1T4S_WORKDIR to a folder with env/block2. DMRG with
threads is not bit-reproducible across machines; the archived state is the object.
