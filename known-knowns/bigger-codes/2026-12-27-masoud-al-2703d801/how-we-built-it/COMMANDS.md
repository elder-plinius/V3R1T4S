# Optional search replay

Use Linux, GCC and G++ with OpenMP, curl, Python 3.10+, 28 CPU threads and about 197 GiB RAM available. From the package root in a fresh virtual environment run

    pip install -r how-we-built-it/requirements.txt
    bash how-we-built-it/replay.sh

The script compiles the archived sources and normalizes the [seed](https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/ec6b568a97d9c4ca45948fa0e401f2dfeb05a5c1/known-knowns/constant-weight-codes/2026-12-24-benjamin-meadows-a63cb391/object/A-25-6-11-8867words.txt) to uppercase hexadecimal with eight digits per line. SHA256 must match c3f3c83077d11d017aa45ad6ad4fab82a065ca4e491ca587acc70e4d3d15c803. The timed search command was

    env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 25 6 11 work/hq-batch/serial-20261226/25-6-11/start.txt work/hq-batch/serial-20261226/25-6-11/run-82-best.txt 28201 28 21600

Replay uses the full planned budget. Timing and worker scheduling can change the outcome. The paths in run.json describe the original workspace. Its output digest includes the $BASE=16 header. INDEX.csv hashes the submitted words alone.
