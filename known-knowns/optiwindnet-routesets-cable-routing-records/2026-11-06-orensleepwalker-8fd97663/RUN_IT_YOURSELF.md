# Verify
From this folder: `sh verify-it-yourself/run_checks.sh` (last line PASS). It checks the frozen object hash, downloads the release once (pinned sha256 c78c8f3c0543468a48c24d02a08a9a71f9b385389b1e82b6af6bd5bbfdd05e3a), reads the nodeset and stored route sets with sqlite3, and checks: total Euclidean length 360354.0746 m; every turbine connected; radial strings of at most 7 turbines; feeders as in the panel reports; no proper crossings; every segment inside the closed border and outside every obstacle interior; strictly shorter than the stored radial best (and reports the stored overall best).
Offline: put the release file in a folder and run `python3 verify-it-yourself/check_route.py --reference-dir <folder>`.
Official validator (optional, needs optiwindnet 0.3.2 and its dependencies; see how-we-built-it/requirements-optiwindnet-env.txt): rebuild the route-set graph from object/routeset-packed.json with optiwindnet's storage functions (as G_from_routeset does for database rows) and run optiwindnet.validating.validate_routeset(G); expect [].

# How the object was produced (provenance, not a replay guarantee)
how-we-built-it/hgs_p2.py ran optiwindnet's HGSRouter on the instance (radial, segmented feeders, max substation feeders = the stored radial best's, time limit 240 s, seed 103) in a batch over candidate instances; how-we-built-it/checks.py are the criterion checks it applied. HGS-CVRP is time-limited, so replays may differ; the frozen object is authoritative.

how-we-built-it/hgs_p2_original.py is the exact script that ran. hgs_p2.py differs only in finding checks.py beside itself (added 2026-12-27 so it runs from this package); algorithm and parameters are unchanged.

Correction (2026-12-27): the text above said seed 101. The batch ran three worklists in parallel with seeds 101, 102 and 103 (the frozen plan in how-we-built-it/PREREG.md said seeds 1-3); this object came from the seed 103 worker. The object, its checks and the reviews are unchanged.

# Rerun recipe (added 2026-12-27 at the reviewer's request)
From a fresh shell in this package folder, this reruns the one search that produced the object (Linux or macOS, Python 3.11 or later, network for pip and the release download; one CPU core):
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
printf '%s\n' '49929af19965c266014436e2f06a7a55a130b207829421dd89896717d24ccc3f 7 T=210' > replay/worklist.txt
RUN_DEADLINE=$(python3 -c 'from datetime import datetime,timedelta,timezone; print((datetime.now(timezone.utc)+timedelta(minutes=15)).isoformat())')
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 timeout 3600 .venv/bin/python how-we-built-it/hgs_p2.py --worklist replay/worklist.txt --time 240 --seeds 103 --deadline "$RUN_DEADLINE" --out replay > replay/log.jsonl 2>&1
```
- run_checks.sh downloads the release once into the temporary folder; the second block unpacks that copy into data/work.sqlite, which hgs_p2.py reads.
- The worklist row is this instance in the original batch: nodeset digest 49929af19965c266014436e2f06a7a55a130b207829421dd89896717d24ccc3f ('Cazzaro-2022G-210.solid.1_OSS', T = 210), capacity 7. `--seeds 103` is the seed of the run that produced the object (the script's default is 1,2,3).
- Run time: HGS does not stop exactly at its 240 s limit. The original batch runs took 261 to 530 s each, including model setup (the run that produced this object: 530 s), and reruns on a busy machine take longer; `timeout 3600` is only a safety stop.
- What to expect: hgs_p2.py selects that nodeset and the stored radial best at capacity 7, runs optiwindnet's HGSRouter for 240 s and prints one line, `"event": "HIT"` (a valid route set shorter than the stored radial best, saved as replay/HIT-*.pickle) or `"event": "run"` (not shorter). HGS timing makes reruns differ, so no deterministic finish is expected; the frozen object is authoritative.
