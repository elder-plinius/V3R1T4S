#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/serial-20261226/26-6-12
test ! -e work/hq-batch/serial-20261226/26-6-12/run-80-best.txt
curl -fsSL 'https://raw.githubusercontent.com/masoud-al/V3R1T4S/2684a0ae2340b4514e969b4d06854c2ace4c69f8/known-knowns/bigger-codes/2026-12-26-masoud-al-104f747b/object/code.txt' -o work/seed.raw
python3 - <<'END'
from pathlib import Path
words = [int(line, 16) for line in Path('work/seed.raw').read_text().splitlines() if line and not line.startswith('#')]
Path('work/hq-batch/serial-20261226/26-6-12/start.txt').write_text(''.join('%08X\n' % x for x in words))
END
echo '104f747b8ff2f001fb33437cfb3db8b5d7386512b5bbb13f1132c5f3b4d391b9  work/hq-batch/serial-20261226/26-6-12/start.txt' | sha256sum --check
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/serial-20261226/26-6-12/start.txt work/hq-batch/serial-20261226/26-6-12/run-80-best.txt 28001 28 21600
if [[ -f work/hq-batch/serial-20261226/26-6-12/run-80-best.txt ]]; then
  python3 verify.py work/hq-batch/serial-20261226/26-6-12/run-80-best.txt 26 6 12
fi
