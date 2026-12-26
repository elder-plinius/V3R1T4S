# Verify the 20-team exclusion

From this directory, on a machine with a C++17 compiler and a POSIX shell, run

    sh verify-it-yourself/run_checks.sh

Expected last line is `PASS`. The proof is deterministic. There is no solver, network, model, or database dependency for this check.

## Rebuild the certificate

Number squares from 0 to 143 in row order. Take all quarter turns of three squares.

    python3 - <<'PY'
    from pathlib import Path
    marks=set()
    for x in (1,13,65):
        for _ in range(4):
            marks.add(x)
            x=12*(x%12)+11-x//12
    assert (' '.join(map(str,sorted(marks)))+'\n').encode()==Path('object/marks.txt').read_bytes()
    print('Certificate reproduced')
    PY

The verifier builds open neighbourhoods by walking the eight queen rays from every square. A queen cannot attack itself. Weight each marked square twice and every other square once. Check the existence of a total dominating team of cost at most seven. At every node pick the first unmet square. Every possible completion contains an attacker of it. Try each available attacker in turn, excluding earlier alternatives in later branches. A completion is retained in the branch of its first such attacker. Subtract the chosen attacker's cost and remove all squares it attacks from demand. With one unit left, intersect all remaining neighbourhoods with the available unit-cost squares. Empty demand at any depth succeeds. A success refutes this certificate. If every branch fails, each team costs at least eight and the maximum is at most floor(156/8) = 19.

## Optional replay of the two long SAT certificates

The short proof above stands on its own. The [file list](how-we-built-it/replay.csv) records the sizes and digests of the original local formulas and solver proofs. These are generated files. This compact copy includes the generating code and check summaries. The raw checker logs, live page downloads, supporting reviewer files and multi-gigabyte solver outputs remain in the local review. There is no public URL for those archives.

For a full replay, work in a disposable copy with ample space and memory. Use Python 3, clang++, clang and ar. The original source inputs were the [CaDiCaL release 2.1.3 archive](https://github.com/arminbiere/cadical/archive/refs/tags/rel-2.1.3.tar.gz) as cadical.tar.gz and [DRAT-trim C source](https://github.com/elder-plinius/V3R1T4S/blob/f3b19b475065f35d0a7f93e8a6078c9b2f12566e/known-knowns/sunflower-free-capacity-lower-bound/2026-10-15-anonymous-c6d1e0ab-b07e14e5/verify-it-yourself/drat-trim.c) as drat-trim.c. Place those two files in how-we-built-it/2026-12-19-q12-adjudication/tools/ and check their SHA-256 values against replay.csv before building. The paths in the raw receipts describe the original workspace.

    cd how-we-built-it
    tools=2026-12-19-q12-adjudication/tools
    tar -xzf "$tools/cadical.tar.gz" -C "$tools"
    python3 -B dedicated/build.py
    clang++ -O3 -std=c++17 -I"$tools/cadical-rel-2.1.3/src" dedicated/guide.cpp dedicated/libcadical.a -o guide
    clang -O3 -DNDEBUG "$tools/drat-trim.c" -o drat-trim
    for k in 19 20; do
        python3 -B proof/A/run.py "$k" || exit 1
        python3 -B proof/B/dimacs.py "$k" || exit 1
    done
    for x in B A; do
        f=proof/$x/$x
        ./guide control "${f}19.cnf" "$x-control.drat" "${f}19.model" > "$x-control.log"
        test "$?" = 10 || exit 1
        sed -n 's/^v //p' "$x-control.log" > "$x-returned.model"
        python3 -B proof/validate_model.py "${f}19.cnf" "$x-returned.model" || exit 1
        ./guide "$x" "${f}20.cnf" "$x-new.drat" > "$x-new.log"
        test "$?" = 20 || exit 1
        grep -Fx 's UNSATISFIABLE' "$x-new.log" || exit 1
        ./drat-trim "${f}20.cnf" "$x-new.drat" -i -b -t 2592000 > "$x-check.log" || exit 1
        grep 's VERIFIED' "$x-check.log" || exit 1
    done

Expect SAT on both guided positive controls and UNSAT with VERIFIED on each new proof. Compare the CNFs with replay.csv. Solver builds can affect search order. Always verify the proof corresponding to each new run directly. The recorded session used about 13.5 hours of awake time. The quick checker does not depend on that runtime or on bitwise reproduction of solver behaviour.
