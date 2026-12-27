#!/usr/bin/env bash
set -euo pipefail
n=$1 d=$2 w=$3 seedfile=$4 output=$5 first_seed=$6 workers=$7 seconds=$8
CWC_HUNT_BINARY="${CWC_SNAPSHOT_BINARY:-work/run-tools/hunt_ranked_snapshots}"     bash work/run-tools/shared_search.sh "$n" "$d" "$w" "$seedfile" "$output" "$seconds" "$first_seed" "$workers"
merge_seed="$seedfile"
if [[ -f "$output" ]]; then
    merge_seed="$output"
fi
merged="$output.merged"
PYTHONPATH=work/solver:work/run-tools python3 work/run-tools/merge_snapshots.py "$n" "$d" "$merge_seed" "$output" "$merged" --seconds "${CWC_SNAPSHOT_MERGE_SECONDS:-45}" --limit 3500 --seed "$((first_seed + workers))"
if [[ -f "$merged" ]]; then
    python3 verify.py "$merged" "$n" "$d" "$w"
    cp "$merged" "$output"
fi
