# Commands (run layout: <RUN>/baseline/fp_slp/n18.slp holds the converted seed; code in <RUN>/attempts/L1-xor-resynth/code/)

    curl -sS -A "V3R1T4S-run (research; honest client)" -o BinPolMult.tar.gz https://www.cs.yale.edu/homes/peralta/CircuitStuff/BinPolMult.tar.gz
    # sha256 b2b6047cc6e191eac58be51284a1dd8b1954a277d4d76884925f89e3c5f3cf1c (fetched 2026-11-29T10:39:13Z)
    tar -xzf BinPolMult.tar.gz        # BinPolMult/s_18_m_1.opt.rem, sha256 8f71948e988fd58ee8d4d24994371a50673bf310f260c410018a6aa3103957f0
    python3 rem2slp.py BinPolMult/s_18_m_1.opt.rem > <RUN>/baseline/fp_slp/n18.slp
    gcc -O2 -o rpaar rpaar.c          # placed next to rebuild.py and extract.py
    cd <RUN>/attempts/L1-xor-resynth && python3 code/rebuild.py 18 1 200
    # printed: n=18 FP=438 bottom FP=204 new=199 -> out/n18_433.slp | n=18 AND=162 XOR=271 gates=433 OK

rebuild.py arguments: n seed restarts [slack] [outdir]. The object adds a 6-line header (comments, Inputs:, Outputs:) to out/n18_433.slp.
PREREG.md is the run's pre-registration, frozen before any attack output was scored.
