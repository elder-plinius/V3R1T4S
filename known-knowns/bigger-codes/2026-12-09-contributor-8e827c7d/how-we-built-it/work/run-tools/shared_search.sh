#!/usr/bin/env bash
set -euo pipefail
n=$1 d=$2 w=$3 seedfile=$4 output=$5 seconds=$6 seed=$7 workers=$8
"${CWC_HUNT_BINARY:-work/run-tools/hunt_shared}" "$n" "$d" "$w" "$seedfile" "$output.worker" "$seconds" "$seed" "$workers"
best=$(wc -l < "$seedfile")
for candidate in "$output".worker.*; do
    [[ -f "$candidate" && "$candidate" != *.snapshot.* ]] || continue
    count=$(awk '/^[[:xdigit:]]+$/ {n++} END {print n+0}' "$candidate")
    if (( count > best )); then
        python3 verify.py "$candidate" "$n" "$d" "$w"
        cp "$candidate" "$output"
        best=$count
    fi
done
