# RUN_IT_YOURSELF — re-verify and re-derive the S1-10 2D-triangular -96 exhibit

## A. Intrinsic verification (seconds, stdlib Python only)

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS (see verify-it-yourself/RECEIPTS.md for the real
output). This needs no network and no inputs beyond this package: the
published sequence is re-expanded inside the checker from the row recorded in
the-record-we-beat/cell.txt, and the bar is read from the same record.

## B. Verify against the live sources (one honest GET each)

    curl -s -o thachuk.xml -w '%{http_code}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML
    sha256sum thachuk.xml        # 52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015 at claim time
    curl -s -o bouroubi.html -w '%{http_code}\n' https://ar5iv.labs.arxiv.org/html/1907.04190
    sha256sum bouroubi.html      # 3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3 at claim time

In thachuk.xml the Table 1 row is `S1-10 | 100 | -50 | P3H2P2H4P2H3(PH2)2PH4P8H6P2H6P9HPH2PH11P2H3PH2PHP2HPH3P6H3`
(`<sub>` tags flattened); in bouroubi.html the results-table row S1-10 (length 100)
shows GALSTS -87 (every other column NA). A changed sha or a moved cell value means the comparison must be
re-done by hand.

## C. Re-derive the object by the original search (C compiler; stochastic)

The object was found by a seeded iterated-local-search run (hpfold_tri5:
hop -> full quench -> accept/reheat; stall rule on accepted moves; short-arm
pivot kicks). From this package folder:

    mkdir -p re-run && cp how-we-built-it/hpfold_tri5.c re-run/ && gcc -O2 -o re-run/hpfold_tri5 re-run/hpfold_tri5.c -lm
    # sequence file (run-length expanded) from the exhibit itself:
    awk '/^seq/{print $2}' object/exhibit_s1_10_v5.txt > re-run/s1_10.txt
    # seeded from a conformation of your own (format: "i x y z" lines) or from a random start:
    HOPKICK=30 timeout 18000 ./re-run/hpfold_tri5 re-run/s1_10.txt 102 18000 re-run/v5_s1_10_b
    python3 how-we-built-it/check_from_def.py re-run/v5_s1_10_b.best re-run/s1_10.txt

Stochastic search: the exact conformation is not guaranteed to reappear from a
different RNG stream; the exhibit's validity does not depend on it
(verification is deterministic, part A). The original run's log is
how-we-built-it/run_log_s1_10.txt.
