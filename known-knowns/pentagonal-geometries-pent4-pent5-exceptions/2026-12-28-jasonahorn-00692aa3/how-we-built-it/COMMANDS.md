# Search replay

From the package root, `python3 -B how-we-built-it/rebuild.py from-seed` runs the following steps in an empty temporary directory. For a manual replay start in the package root and use a new subdirectory. The paths below are shell variables, not machine-specific paths.

    src="$PWD/how-we-built-it"
    obj="$PWD/object/lines.txt"
    mkdir replay && cd replay
    mkdir -p attempts/backwards
    python3 -B "$src/boundary.py"
    python3 -B "$src/core.py" attempts/backwards/core.json core.txt
    cmp core.txt "$src/core.txt"
    g++ -std=c++17 -O2 "$src/cover.cpp" -o cover
    ./cover 41233 41234 0 30000000 1000000 result core.txt
    cmp result.lines "$obj"

Both comparisons must exit zero, with no output. The fixed Python seed is 41233. In the C++ invocation the saved graph is loaded rather than generated: the first two arguments give a one-element half-open seed interval, the third is unused with a loaded graph, then come node and decomposition limits, the output prefix and the input graph. Expect `win 1` and `CANDIDATE result seed=41233`; timing varies. The search stopped at a complete candidate, not exhaustion. Its incidental graph and lift files are not part of the object. Run the two independent checks from the package root.
