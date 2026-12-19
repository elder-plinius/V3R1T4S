# Recorded search

The recorded command was:

```sh
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=20 OMP_NUM_THREADS=20 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/batch-20261218-queued-a7vPIk/26-6-12/start.txt work/hq-batch/batch-20261218-queued-a7vPIk/26-6-12/run-50-best.txt 7101 20 21600
```

HyperQueue job 50 used 20 CPU workers and a 208 GiB memory reservation. Search budget: 21,600 seconds; actual elapsed time including post-search repair: 22,261.452 seconds. It continued worker snapshots from job 46. `search.log` and `run.json` record iterations, seeds, timing and verification. The worker snapshots from job 46 are not bundled, so rerunning the command from the included seed is stochastic and will not necessarily reproduce this exact output. Native sources are included; `replay.sh` rebuilds the executables.
