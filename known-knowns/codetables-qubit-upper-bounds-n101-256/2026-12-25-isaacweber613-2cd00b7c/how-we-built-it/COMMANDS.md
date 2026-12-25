# Commands used (from a run workspace with python-flint 0.9.0 in a venv)

- Solve and descend the primary cell (writes output/results.jsonl and output/certs/):
  `venv/bin/python run_primary.py output 188 1 63 37`
- Check a certificate independently (standard library):
  `python3 -I code/check_cert.py output/certs/cert_188_1_62_sh.json`
  `python3 -I code/check2_recurrence.py output/certs/cert_188_1_62_sh.json`
- Parse the full table and check propagation closure:
  `python3 parse_table.py qubit_table_full_n1-256.html parsed.json`
  `python3 propagate.py parsed.json closure_live.json`
  `python3 propagate.py parsed.json closure_accepted.json accepted_overrides.json`
- verify-it-yourself in the package:
  `sh verify-it-yourself/run_checks.sh`
