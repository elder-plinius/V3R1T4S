#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/replay/26-6-12
cp work/hq-batch/batch-20261218-queued-a7vPIk/26-6-12/start.txt work/hq-batch/replay/26-6-12/start.txt
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=20 OMP_NUM_THREADS=20 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/replay/26-6-12/start.txt work/hq-batch/replay/26-6-12/replay-best.txt 7101 20 21600
python3 verify.py work/hq-batch/replay/26-6-12/replay-best.txt 26 6 12
