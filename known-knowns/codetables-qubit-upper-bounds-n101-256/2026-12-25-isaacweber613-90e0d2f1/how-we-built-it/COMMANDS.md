# Commands used (run workspace with python-flint 0.9.0 in a venv)

- Start from the verified certificate at d=69 and descend:
  `venv/bin/python descent.py output/cell_206_1 206 1 69 40 start_certs/START_CERT.json`
- Independent checks: `python3 -I code/check_cert.py CERT.json` and `python3 -I code/check2_recurrence.py CERT.json`
- Closure audit including accepted and Hexagon updates: `python3 audit_hex.py parsed_table.json accepted_overrides.json hexagon_grassl_updates_v2.csv`
- Package checkers: `sh verify-it-yourself/run_checks.sh`
