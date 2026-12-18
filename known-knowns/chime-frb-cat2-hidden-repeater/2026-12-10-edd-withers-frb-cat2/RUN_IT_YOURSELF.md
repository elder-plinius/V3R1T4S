# Run It Yourself

1. Verify the packaged burst rows, criteria (1)–(3), and file checksums (offline, stdlib Python 3):
   ```bash
   bash verify-it-yourself/run_checks.sh
   ```
   Expected final line: `PASS`.

2. Reproduce the full-catalog pairwise search and 50,000-trial shuffled-sky Monte Carlo from the live public CHIME/FRB Catalog 2 CSV (`numpy` required):
   ```bash
   python3 how-we-built-it/scan_chime_cat2.py chimefrbcat2.csv
   ```
