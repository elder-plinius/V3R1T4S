# Exact Commands Executed

```bash
# 1. Fetch upstream SRBench/PMLB artifacts (SHA-256 verified) and rebuild/verify the 90 p2_size20 split models
python3 how-we-built-it/verify_srbench_win.py

# 2. Run the standalone pure-stdlib package verifier
sh verify-it-yourself/run_checks.sh
```
