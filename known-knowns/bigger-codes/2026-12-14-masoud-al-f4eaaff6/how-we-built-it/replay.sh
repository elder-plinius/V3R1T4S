#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
seed_url="https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/08fc7632992ce07ef95f626687fabdbe1cb0e73a/codes/d6/a27.6.9.8326.txt"
seed_sha="8e827c7d9deafb0c9e90e5227ca654a0a2c5373c3d803a858a1d9a8a96631b5e"
seed=work/hq-batch/replay/27-6-9/start.txt
mkdir -p "$(dirname "$seed")"
curl -fLsS "$seed_url" -o "$seed"
printf '%s  %s\n' "$seed_sha" "$seed" | sha256sum --check
if [[ -e work/hq-batch/replay/27-6-9/run-best.txt ]]; then
  printf '%s\n' 'Move the prior replay output before rerunning.' >&2
  exit 1
fi
cc -O3 -march=native -fopenmp -DCWC_NATIVE_RANKS work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_native32
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_native32 CWC_REPAIR_WORKERS=20 OMP_NUM_THREADS=20 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 27 6 9 "$seed" work/hq-batch/replay/27-6-9/run-best.txt 3131 20 21600
python3 verify.py work/hq-batch/replay/27-6-9/run-best.txt 27 6 9
