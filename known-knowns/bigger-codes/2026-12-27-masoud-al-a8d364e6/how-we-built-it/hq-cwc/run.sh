#!/usr/bin/env bash
set -euo pipefail

lane=$1 n=$2 d=$3 w=$4 first_seed=$5 repair_seed=${6:-0}
cell="$n-$d-$w"
job="${CWC_BATCH_ROOT:-work/hq-batch}/$cell"
seed="$job/start.txt"
run="$job/run-${HQ_JOB_ID:?Run this launcher through HyperQueue}"
output="$run-best.txt"
duration=${CWC_SEARCH_SECONDS:-21600}
previous=${CWC_PREVIOUS_PREFIX:-}
if [[ -n "$previous" && $lane == cpu ]]; then
    shopt -s nullglob
    snapshots=("$previous".worker.*.snapshot.*)
    (( ${#snapshots[@]} > 0 ))
    for snapshot in "${snapshots[@]}"; do
        [[ $snapshot != *.tmp ]] || continue
        suffix=${snapshot#"$previous".worker.}
        ln -- "$snapshot" "$output.worker.previous.$suffix"
    done
fi

common=(--run-dir "$run" --cell "$n" "$d" "$w" --input "$seed" --output "$output"
    --extra-input "$job/baseline.json" --parameter "hyperqueue_job=$HQ_JOB_ID"
    --parameter "first_seed=$first_seed" --parameter "search_seconds=$duration"
    --timeout 27000 --source hq-cwc/run.sh --source work/run-tools/log_search.py
    --source work/run-tools/repair_d4_regions.py)
if [[ -n "$previous" ]]; then common+=(--parameter "previous_prefix=$previous"); fi
case "$lane" in
    cpu)
        workers=${CWC_CPU_WORKERS:-8}
        test "$(nproc)" -eq "$workers"
        cpu_binary=${CWC_CPU_BINARY:-hunt_snapshots_native32}
        common+=(--method "Shared conflict cache ($cpu_binary) with expanded CP-SAT repair"
            --parameter "workers=$workers" --parameter merge_seconds=120 --parameter expansion_seconds=180
            --env "CWC_SNAPSHOT_BINARY=work/run-tools/$cpu_binary"
            --env "CWC_REPAIR_WORKERS=$workers" --env "OMP_NUM_THREADS=$workers"
            --env CWC_SNAPSHOT_MERGE_SECONDS=120 --env CWC_EXPANSION_SECONDS=180)
        for f in hunt_snapshots_rank24.c "$cpu_binary" shared_search.sh snapshot_search.sh \
                 snapshot_dense_session.sh merge_snapshots.py expand_plateau.py dense_blockers.cpp dense_blockers.py libdense_blockers.so; do
            common+=(--source "work/run-tools/$f")
        done
        command=(bash work/run-tools/snapshot_dense_session.sh "$n" "$d" "$w" "$seed" "$output" "$first_seed" "$workers" "$duration")
        ;;
    gpu)
        workers=${CWC_GPU_WORKERS:-4}
        test "$(nproc)" -eq "$workers"
        test -n "${CUDA_VISIBLE_DEVICES:-}"
        common+=(--method 'Batched distance-eight CUDA scoring with local and CP-SAT repair'
            --parameter "repair_seed=$repair_seed" --parameter batches=3 --parameter vram_percent=90
            --parameter "workers=$workers" --parameter exact_jobs=2 --parameter exact_seconds=60
            --parameter joint_seconds=360 --parameter joint_candidates=9000
            --env CWC_GPU_DISTANCE=8 --env CWC_GPU_BINARY=work/cuda/d8_streamed_repair
            --env CWC_CUDA_BATCHES=3 --env "CWC_GPU_WORKERS=$workers" --env CWC_EXACT_JOBS=2
            --env CWC_EXACT_SECONDS=60 --env CWC_JOINT_SECONDS=360 --env CWC_JOINT_CANDIDATES=9000)
        for f in d8_streamed_repair.cu d8_streamed_repair campaign_mixed.sh search_d6_mixed.sh \
                 solve_pools.py solve_pools_exact.py merge_pools.py; do
            common+=(--source "work/cuda/$f")
        done
        if [[ ${CWC_LOCAL_REPAIR:-cpu} == gpu ]]; then
            common+=(--method 'CUDA scoring and local repair with periodic CPU CP-SAT'
                --parameter local_seconds=4 --parameter exact_every=4
                --env CWC_LOCAL_REPAIR=gpu --env CWC_LOCAL_SECONDS=4 --env CWC_EXACT_EVERY=4
                --source work/cuda/local_repair.cu --source work/cuda/local_repair
                --source work/cuda/solve_pools_gpu.py)
        fi
        command=(bash work/cuda/campaign_mixed.sh "$n" "$w" "$seed" "$output" "$run-rounds" "$duration" "$first_seed" "$repair_seed")
        ;;
    *) exit 2 ;;
esac
python3 verify.py "$seed" "$n" "$d" "$w"
exec python3 work/run-tools/log_search.py "${common[@]}" -- "${command[@]}"
