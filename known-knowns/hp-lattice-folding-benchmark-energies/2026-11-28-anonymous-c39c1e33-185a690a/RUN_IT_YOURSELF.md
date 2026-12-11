# RUN_IT_YOURSELF — re-verify and re-derive the S1-6 2D-triangular -42 exhibit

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
    curl -s -o fefelova.pdf -w '%{http_code}\n' https://science.lpnu.ua/sites/default/files/journal-paper/2021/dec/26116/4027.pdf
    sha256sum fefelova.pdf     # b18550cd98d5cf666373121160e4a0e4846ec50f079006289e2b96f36f5fd057 at claim time
    pdftoppm -r 110 -png fefelova.pdf p   # Table 4 is on page 5 (printed p. 31): row 6, last column
    curl -s -o thukral.xml -w '%{http_code}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6031167/fullTextXML
    sha256sum thukral.xml      # 9ef2114be3a5de5b1196e6c2ca707c73083bc99a7568ad53449ec2d7b63378a9 at claim time (Table 5: an eight-move lattice, see cell.txt)
In thachuk.xml the Table 1 row is `S1-6 | 50 | -21 | H2(PH)3PH4PH(P3H)2P4H(P3H)2PH4(PH)4H`
(`<sub>` tags flattened); in bouroubi.html the results-table row S1-6 (length 50)
shows the E* (best-known) column of Bouroubi-Boumedine's Table 5 and the CLONALG+DE best of Fefelova et al. 2021, Table 4; GALSTS lists -40. A changed sha or a moved cell value means the comparison must be
re-done by hand.

## C. Re-derive the object by the original search (C compiler; stochastic)

The object was found by a seeded iterated-local-search run (hpfold_tri4:
hop -> full quench -> accept/reheat). From this package folder:

    mkdir -p re-run && cp how-we-built-it/hpfold_tri4.c re-run/ && gcc -O2 -o re-run/hpfold_tri4 re-run/hpfold_tri4.c -lm
    # sequence file (run-length expanded) from the exhibit itself:
    awk '/^seq/{print $2}' object/exhibit_s1_6_v4.txt > re-run/s1_6.txt

    # seed file for the original run (our own earlier conformation; any valid conformation of the same
    # sequence works to restart the search):
    #   HPINIT=<seed> nice -n 10 re-run/hpfold_tri4 re-run/s1_6.txt 1 2400 re-run/v4_s1_6_a
    # The original run: PID 151397, launched 2026-11-28T04:42:58Z; log lines with the energy events:
    #   HPINIT workspace-runs/2026-11-26-0531/attempts/extender/output/tri2_s1_6_a.best loaded: energy -35
    #   [    8s] improve energy -38
    #   [   14s] improve energy -39
    #   [   19s] improve energy -40
    #   [  295s] improve energy -41
    #   [  714s] improve energy -42
    #   FINAL hops=692 hopfail=339 kicks=0 accepted=22 rejected=331 reheats=64 qiter=14091212 qmoves=727729 sregs=2905738 pivots=120048 cranks=5763 best=-42


Stochastic search: the exact conformation is not guaranteed to reappear from a
different RNG stream; the exhibit's validity does not depend on it
(verification is deterministic, part A). The original run's log is
how-we-built-it/run_log_s1_6.txt.
