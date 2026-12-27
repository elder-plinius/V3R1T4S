# Optional search replay

Use Linux, GCC and G++ with OpenMP, curl, Python 3.10+, 28 CPU threads and about 197 GiB RAM available. From the package root in a fresh virtual environment run

    pip install -r how-we-built-it/requirements.txt
    bash how-we-built-it/replay.sh

The script compiles the archived sources and normalizes the [seed](https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/703cd6cc7b074162782403f05e0f7bced8afde36/known-knowns/bigger-codes/2026-12-23-benjamin-meadows-85a0b8e3/object/A-26-6-11-13926words.txt) to uppercase hexadecimal with eight digits per line. SHA256 must match 95fb7672e63be4e3a2c2655e29ba70c84e222adac8f454ba878bb24cee03a569. The timed search command was

    env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 26 6 11 work/hq-batch/serial-20261226/26-6-11/start.txt work/hq-batch/serial-20261226/26-6-11/run-81-best.txt 28101 28 21600

Replay uses the full planned budget. Timing and worker scheduling can change the outcome. The paths in run.json describe the original workspace. Its output digest includes the $BASE=16 header. INDEX.csv hashes the submitted words alone.
