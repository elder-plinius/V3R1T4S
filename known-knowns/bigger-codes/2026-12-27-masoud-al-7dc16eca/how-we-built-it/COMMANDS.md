# Optional search replay

Use Linux, GCC and G++ with OpenMP, curl, Python 3.10+, 28 CPU threads and about 197 GiB RAM available. From the package root in a fresh virtual environment run

    pip install -r how-we-built-it/requirements.txt
    bash how-we-built-it/replay.sh

The script compiles the archived sources and normalizes the [seed](https://raw.githubusercontent.com/masoud-al/V3R1T4S/2684a0ae2340b4514e969b4d06854c2ace4c69f8/known-knowns/bigger-codes/2026-12-26-masoud-al-104f747b/object/code.txt) to uppercase hexadecimal with eight digits per line. SHA256 must match 104f747b8ff2f001fb33437cfb3db8b5d7386512b5bbb13f1132c5f3b4d391b9. The timed search command was

    env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 12 work/hq-batch/serial-20261226/26-6-12/start.txt work/hq-batch/serial-20261226/26-6-12/run-80-best.txt 28001 28 21600

Replay uses the full planned budget. Timing and worker scheduling can change the outcome. The paths in run.json describe the original workspace. Its output digest includes the $BASE=16 header. INDEX.csv hashes the submitted words alone.
