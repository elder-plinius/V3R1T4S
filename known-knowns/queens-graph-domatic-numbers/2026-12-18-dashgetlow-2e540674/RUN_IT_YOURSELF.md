# Reproduction

From this directory, use Python 3 with no extra packages.

    sh verify-it-yourself/run_checks.sh

Expect zero missing pairs and final PASS. Rebuild from the six starting teams and compare the complete byte sequence with the object.

    python3 verify-it-yourself/rebuild.py > rebuilt.txt
    cmp rebuilt.txt object/board.txt

To repeat the original search, use a disposable copy with a C++17 clang++ compiler. The seven- and eight-square catalogues must exist before running the later programs. The final search also explores 20 classes. Only the 19-class output is relevant here.

    cd how-we-built-it
    sh compile structure enum
    ./enum 12 7 attempts/structure/seven
    sh compile structure anchored
    ./anchored 12 8 attempts/structure/anchored8 0 21
    python3 attempts/structure/code/expand.py
    sh compile local defects
    ./defects 12 7 attempts/local/d5n7 0 21 5
    sh compile local expand
    ./expand 7 attempts/local/d5n7 attempts/local/wide
    sh compile rotation quarter
    ./quarter attempts/rotation/q 4
    cmp attempts/rotation/q19.txt ../object/board.txt

Panel reports are preserved as written. Paths to their private review inputs refer to the original frozen review directory. The public verification commands above use only the files included here.
