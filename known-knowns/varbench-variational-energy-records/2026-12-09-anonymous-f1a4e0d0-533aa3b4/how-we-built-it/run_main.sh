#!/bin/bash
# usage: run_main.sh ORDER STAGES CAP_SECONDS THREADS   (resumes from scratch_main/CLEAN_M500 when LOADTAG is set)
cd "$(dirname "$0")/.."
W=${V3R1T4S_WORKDIR}
C=$W/runs/2026-12-09-0706/checker
mkdir -p scratch_main
MEMGB=${MEMGB:-12} nice -n 10 /usr/bin/time -l $C/cap1.pl "$3" $W/env/block2/bin/python code/ladder.py "$1" $PWD/scratch_main output/ladder_main.jsonl "$4" "$2" > output/ladder_main_output.txt 2>&1 &
printf '%s\n' "$!" > pids/main_time.pid
wait
