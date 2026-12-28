# Optional search replay

Use Linux, GCC and G++ with OpenMP, curl, Python 3.10+, 28 CPU threads and about 197 GiB RAM available. From the package root in a fresh virtual environment run

    pip install -r how-we-built-it/requirements.txt
    bash how-we-built-it/replay.sh

The script compiles the archived sources and normalizes the [seed](https://raw.githubusercontent.com/masoud-al/V3R1T4S/ac18dbad7a6da42f84163ca5df54eb7c24c2ee14/known-knowns/bigger-codes/2026-12-27-masoud-al-2703d801/object/code.txt) to uppercase hexadecimal with eight digits per line. SHA256 must match 2703d801133b44114c9c9f11153bf3b40ac41668c35ce6e4ef8ae9b3af1dc6cf. The timed search command was

    env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_packed24 CWC_REPAIR_WORKERS=28 OMP_NUM_THREADS=28 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=180 bash work/run-tools/snapshot_dense_session.sh 25 6 11 work/hq-batch/serial-20261227/25-6-11/start.txt work/hq-batch/serial-20261227/25-6-11/run-84-best.txt 28401 28 21600

Replay uses the full planned budget. Timing and worker scheduling can change the outcome. The paths in run.json describe the original workspace. Its output digest includes the $BASE=16 header. INDEX.csv hashes the submitted words alone.
