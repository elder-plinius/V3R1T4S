From this directory, use standard-library Python with assertions enabled:

    python3 run_checks.py

Expected last line: PASS. The command reconstructs all authored inputs in a fresh temporary directory, regenerates every H and L branch, reconstructs every CNF clause and checks LRAT. Inspect source before running; apply the workspace serial bounded runner, 512MiB and one CPU. The --temp-root argument can select a workspace temporary parent. A positive finite-state refutation must still satisfy the literal p2 criterion and current novelty.
