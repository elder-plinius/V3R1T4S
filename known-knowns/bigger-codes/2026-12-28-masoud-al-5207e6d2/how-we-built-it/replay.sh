#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_packed24
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
mkdir -p work/hq-batch/serial-20261227/25-6-11
test ! -e work/hq-batch/serial-20261227/25-6-11/run-84-best.txt
curl -fsSL 'https://raw.githubusercontent.com/masoud-al/V3R1T4S/ac18dbad7a6da42f84163ca5df54eb7c24c2ee14/known-knowns/bigger-codes/2026-12-27-masoud-al-2703d801/object/code.txt' -o work/seed.raw
python3 - <<'END'
from pathlib import Path
words = [int(line, 16) for line in Path('work/seed.raw').read_text().splitlines() if line and not line.startswith('#')]
Path('work/hq-batch/serial-20261227/25-6-11/start.txt').write_text(''.join('%08X\n' % x for x in words))
END
echo '2703d801133b44114c9c9f11153bf3b40ac41668c35ce6e4ef8ae9b3af1dc6cf  work/hq-batch/serial-20261227/25-6-11/start.txt' | sha256sum --check
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 25 6 11 work/hq-batch/serial-20261227/25-6-11/start.txt work/hq-batch/serial-20261227/25-6-11/run-84-best.txt 28401 28 21600
if [[ -f work/hq-batch/serial-20261227/25-6-11/run-84-best.txt ]]; then
  python3 verify.py work/hq-batch/serial-20261227/25-6-11/run-84-best.txt 25 6 11
fi
