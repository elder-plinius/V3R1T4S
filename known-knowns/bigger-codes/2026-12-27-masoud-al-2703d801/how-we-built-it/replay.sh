#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/serial-20261226/25-6-11
test ! -e work/hq-batch/serial-20261226/25-6-11/run-82-best.txt
curl -fsSL 'https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/ec6b568a97d9c4ca45948fa0e401f2dfeb05a5c1/known-knowns/constant-weight-codes/2026-12-24-benjamin-meadows-a63cb391/object/A-25-6-11-8867words.txt' -o work/seed.raw
python3 - <<'END'
from pathlib import Path
words = [int(line, 2) for line in Path('work/seed.raw').read_text().splitlines() if line and not line.startswith('#')]
Path('work/hq-batch/serial-20261226/25-6-11/start.txt').write_text(''.join('%08X\n' % x for x in words))
END
echo 'c3f3c83077d11d017aa45ad6ad4fab82a065ca4e491ca587acc70e4d3d15c803  work/hq-batch/serial-20261226/25-6-11/start.txt' | sha256sum --check
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 25 6 11 work/hq-batch/serial-20261226/25-6-11/start.txt work/hq-batch/serial-20261226/25-6-11/run-82-best.txt 28201 28 21600
if [[ -f work/hq-batch/serial-20261226/25-6-11/run-82-best.txt ]]; then
  python3 verify.py work/hq-batch/serial-20261226/25-6-11/run-82-best.txt 25 6 11
fi
