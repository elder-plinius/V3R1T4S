#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/serial-20261226/26-6-11
test ! -e work/hq-batch/serial-20261226/26-6-11/run-81-best.txt
curl -fsSL 'https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/703cd6cc7b074162782403f05e0f7bced8afde36/known-knowns/bigger-codes/2026-12-23-benjamin-meadows-85a0b8e3/object/A-26-6-11-13926words.txt' -o work/seed.raw
python3 - <<'END'
from pathlib import Path
words = [int(line, 2) for line in Path('work/seed.raw').read_text().splitlines() if line and not line.startswith('#')]
Path('work/hq-batch/serial-20261226/26-6-11/start.txt').write_text(''.join('%08X\n' % x for x in words))
END
echo '95fb7672e63be4e3a2c2655e29ba70c84e222adac8f454ba878bb24cee03a569  work/hq-batch/serial-20261226/26-6-11/start.txt' | sha256sum --check
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 11 work/hq-batch/serial-20261226/26-6-11/start.txt work/hq-batch/serial-20261226/26-6-11/run-81-best.txt 28101 28 21600
if [[ -f work/hq-batch/serial-20261226/26-6-11/run-81-best.txt ]]; then
  python3 verify.py work/hq-batch/serial-20261226/26-6-11/run-81-best.txt 26 6 11
fi
