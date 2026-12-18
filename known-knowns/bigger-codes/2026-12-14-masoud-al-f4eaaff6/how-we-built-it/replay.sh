#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
if [[ -e work/hq-batch/batch-20261213-YHyKb1/27-6-9/run-25-best.txt ]]; then
  printf '%s\n' 'Move the prior replay output before rerunning.' >&2
  exit 1
fi
cc -O3 -march=native -fopenmp -DCWC_NATIVE_RANKS work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_native32
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_native32 CWC_REPAIR_WORKERS=20 OMP_NUM_THREADS=20 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 27 6 9 work/hq-batch/batch-20261213-YHyKb1/27-6-9/start.txt work/hq-batch/batch-20261213-YHyKb1/27-6-9/run-25-best.txt 3131 20 21600
python3 verify.py work/hq-batch/batch-20261213-YHyKb1/27-6-9/run-25-best.txt 27 6 9
