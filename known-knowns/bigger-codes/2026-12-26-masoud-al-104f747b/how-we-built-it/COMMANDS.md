# Search replay

From a fresh package copy, use a Python environment with
`python3 -m pip install -r how-we-built-it/requirements.txt`, then run
`bash how-we-built-it/replay.sh`. This requires curl, GNU coreutils, GCC with OpenMP,
28 logical CPUs and about 200 GiB RAM. Allow six hours plus repair time.
Timing and parallel scheduling can change the outcome.

The script retrieves [Smith’s certificate](https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15754H), sorts and zero-pads its hex words,
and checks the normalized SHA-256 against baseline.json. The original run used this command:

```sh
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/serial-20261225/26-6-12/start.txt work/hq-batch/serial-20261225/26-6-12/run-76-best.txt 27001 28 21600
```

The original manifest retains historical paths and binary hashes. The workspace root is redacted.
Replay rebuilds binaries from the supplied sources. The output hash in run.json includes the
original header. INDEX.csv hashes the bare hex words.
