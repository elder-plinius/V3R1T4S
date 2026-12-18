#!/bin/bash
# Ordering screen: M 300 (4 sweeps) then M 500 (6 sweeps) per ordering, 4 threads each, nice 10, hard cap 2400 s.
cd "$(dirname "$0")/.."
W=${V3R1T4S_WORKDIR}
for o in col snake diag; do
  mkdir -p scratch_$o
  MEMGB=4 nice -n 10 $(dirname "$0")/cap1.pl 2400 $W/env/block2/bin/python code/ladder.py $o $PWD/scratch_$o output/screen_$o.jsonl 4 "300:4,500:6" > output/screen_${o}_output.txt 2>&1 &
  printf '%s\n' "$!" > pids/screen_$o.pid
done
wait
