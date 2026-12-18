# Run it yourself
Verify (fresh shell, from this folder; Python 3 stdlib):
  sh verify-it-yourself/run_checks.sh          # last line PASS
  python3 verify-it-yourself/check_bcast.py object/bcast_n25_e39.json 39   # PASS edges=39 n=25 rounds=5
  python3 verify-it-yourself/check2.py object/bcast_n25_e39.json           # PASS2 n=25 edges=39 rounds=5 sources=25
Rebuild the object (optional; needs `pip install python-sat`; about 3 minutes, one core, deterministic seed):
  python3 how-we-built-it/ls.py 25 "4:3,3:22" 6 600
  It writes cert_ls_25_39_6.json in the current folder; its sha256 equals the object's (log: how-we-built-it/logs/rerun_seed6.jsonl).
