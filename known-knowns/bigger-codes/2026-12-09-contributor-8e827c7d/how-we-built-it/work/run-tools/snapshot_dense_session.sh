#!/usr/bin/env bash
set -euo pipefail
n=$1 d=$2 w=$3 seedfile=$4 output=$5 first_seed=$6 workers=$7 seconds=$8
bash work/run-tools/snapshot_search.sh "$n" "$d" "$w" "$seedfile" "$output" "$first_seed" "$workers" "$seconds"
expanded="$output.expanded"
PYTHONPATH=work/solver:work/run-tools python3 work/run-tools/expand_plateau.py "$n" "$w" "$seedfile" "$output" "$expanded" --distance "$d" --dense-blockers --seed "$((first_seed + workers + 1))" --sizes 36 90 180 360 --candidate-limits 4000 8000 16000 24000 --seconds "${CWC_EXPANSION_SECONDS:-12}"
count() { awk '/^[[:xdigit:]]+$/ {n++} END {print n+0}' "$1"; }
if [[ -f "$expanded" ]]; then
    python3 verify.py "$expanded" "$n" "$d" "$w"
    if [[ ! -f "$output" ]] || (( $(count "$expanded") > $(count "$output") )); then
        cp "$expanded" "$output"
    fi
fi
