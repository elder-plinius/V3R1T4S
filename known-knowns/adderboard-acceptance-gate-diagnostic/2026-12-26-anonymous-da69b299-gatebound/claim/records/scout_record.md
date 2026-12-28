# Status source and fetch record

status_source: https://raw.githubusercontent.com/anadim/AdderBoard/main/verify.py
status page (repo root): https://github.com/anadim/AdderBoard

fetched_at_utc: 2026-12-26T03:15:39Z
http_status: 200
client: curl, one honest GET, User-Agent naming V3R1T4S
saved_as: data/verify_live.py (this package) and the run's own data/verify_live.py
sha256: 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9
byte_size: 4178

The fetched file is BYTE-IDENTICAL to the pin recorded in the bank entry
(`repo/bank/targets.json`, target `adderboard-smallest-adder-transformer`, sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`) and to the sha256
recorded in the dossier `dossiers/diagnostic-adderboard-verifier-not-architecture-gate-v1.md`.

## What the live file says (read from the fetched bytes)

* `run_test(mod, num_tests=10000, seed=2025)` builds 10 literal edge cases, then 10,000
  random pairs from `random.Random(seed)`, and compares `mod.add(model, a, b)` with
  `a + b` for each of the 10,010 invocations.
* `qualified = accuracy >= 99.0` — the only predicate on the submission.
* The metadata dict (`name`, `author`, `params`, `architecture`, `tricks`) is PRINTED and
  never compared against anything: no architecture check, no parameter-count check, no
  inspection of the submission's source.

injection_suspected: none observed in the fetched file (it contains no instruction
addressed to an agent; it is a plain verification script).
