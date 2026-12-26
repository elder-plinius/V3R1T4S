#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/serial-20261225/26-6-12
test ! -e work/hq-batch/serial-20261225/26-6-12/run-76-best.txt
curl -fsSL 'https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15754H' -o work/seed.raw
python3 - <<'END'
from pathlib import Path
words = sorted(int(line, 16) for line in Path('work/seed.raw').read_text().splitlines() if line and not line.startswith('$'))
Path('work/hq-batch/serial-20261225/26-6-12/start.txt').write_text(''.join('%08X\n' % x for x in words))
END
echo '15dc6fd2adb2644703372d0497954d74cde5602d77dba7ebba5cd9b9cd9e61db  work/hq-batch/serial-20261225/26-6-12/start.txt' | sha256sum --check
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/serial-20261225/26-6-12/start.txt work/hq-batch/serial-20261225/26-6-12/run-76-best.txt 27001 28 21600
if [[ -f work/hq-batch/serial-20261225/26-6-12/run-76-best.txt ]]; then
  python3 verify.py work/hq-batch/serial-20261225/26-6-12/run-76-best.txt 26 6 12
else
  echo 'Replay did not improve the seed.'
fi
