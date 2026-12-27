# Verify
From this folder: `sh verify-it-yourself/run_checks.sh` (last line PASS). It checks the frozen object hashes, downloads the release once (pinned sha256 c78c8f3c0543468a48c24d02a08a9a71f9b385389b1e82b6af6bd5bbfdd05e3a), reads the nodeset and stored route sets with sqlite3, and checks: total Euclidean length 377034.6925 m; every turbine connected exactly once (a forest rooted at the substations); every feeder subtree at most 8 turbines (branching allowed); feeders per substation not above the shortest stored set's; no proper crossings; every segment inside the closed border and outside every obstacle interior; strictly shorter (> 1e-6 relative) than every stored route set of the instance, of any topology.
Offline: put the release file in a folder and run `python3 verify-it-yourself/check_route.py --reference-dir <folder>`.
Official validator (optional, needs optiwindnet 0.3.2 and its dependencies; see how-we-built-it/requirements-optiwindnet-env.txt): rebuild the route-set graph from object/routeset-packed.json with optiwindnet's storage functions (as G_from_routeset does for database rows) and run optiwindnet.validating.validate_routeset(G); expect [].

# How the object was produced (provenance, not a replay guarantee)
how-we-built-it/lns_branched.py: starting from a stored route set, repeatedly pick a random turbine, keep a window of its 22-34 nearest turbines free, pin every other turbine's outgoing link, and re-solve with optiwindnet's OR-Tools CP-SAT model (branched, segmented feeders, feeder cap = the shortest stored set's, 30 s per window, warm start from the incumbent, 1 worker, seed 7); accept only shorter route sets that pass validate_routeset and how-we-built-it/checks.py (border and obstacles). Frozen plan: how-we-built-it/PREREG.md and PREREG.v2.md. Solver timing makes replays differ; the frozen object is authoritative.

how-we-built-it/lns_branched_original.py is the exact script that ran. lns_branched.py differs only in finding checks.py beside itself (added 2026-12-27 so it runs from this package); algorithm and parameters are unchanged.

# Rerun recipe (added 2026-12-27 at the reviewer's request)
From a fresh shell in this package folder, this reruns the one search run that produced the object (Linux or macOS, Python 3.11 or later, network for pip and the release download; one CPU core):
```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r how-we-built-it/requirements-optiwindnet-env.txt
sh verify-it-yourself/run_checks.sh
mkdir -p data replay
python3 - <<'PY'
import lzma, pathlib, tempfile
p = pathlib.Path(tempfile.gettempdir()) / 'own-routesets-cache' / 'c78c8f3c0543468a48c24d02a08a9a71f9b385389b1e82b6af6bd5bbfdd05e3a'
pathlib.Path('data/work.sqlite').write_bytes(lzma.decompress(p.read_bytes()))
PY
RUN_DEADLINE=$(python3 -c 'from datetime import datetime,timedelta,timezone; print((datetime.now(timezone.utc)+timedelta(minutes=83)).isoformat())')
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 timeout 5580 .venv/bin/python how-we-built-it/lns_branched.py --name 'Hornsea One.1_OSS' --cap 8 --seed 7 --k 28 --sub-time 30 --deadline "$RUN_DEADLINE" --out replay > replay/log.jsonl 2>&1
```
- run_checks.sh downloads the release once into the temporary folder; the second block unpacks that copy into data/work.sqlite, which lns_branched.py reads.
- Settings of the original run: instance 'Hornsea One.1_OSS', capacity 8, seed 7, window size drawn from 22 to 34 (`--k 28`; the script's default 14 gives 8 to 20), 30 s per window (`--sub-time 30`), no `--start-from-shortest` flag, so the search starts from the shortest stored branched set (381105.3514 m; the shortest stored set of any topology, 380296.0542 m, sets the length and feeder bars); the original run lasted 83 minutes (the deadline above).
- What to expect: the first line of replay/log.jsonl is `"event": "start"` with that start length, and the following lines are one per window (`"event": "iter"` with `k` between 22 and 34, or `"IMPROVED"`/`"RECORD"`). Improvements are written to replay/best.pickle and replay/best.json. Solver timing makes replays differ, so a rerun need not retrace the original run or reach the same final length; the frozen object is authoritative.
