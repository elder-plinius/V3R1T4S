# Build and replay

From the package directory:

```sh
cd how-we-built-it
cc -O3 -march=native -fopenmp work/run-tools/hunt_snapshots_shared_slot.c -o work/run-tools/hunt_snapshots_shared_slot
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_shared_slot CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=90 bash work/run-tools/snapshot_dense_session.sh 26 6 11 work/a26-6-11/start.txt work/a26-6-11/extended-best.txt 1811 12 7200
python3 verify.py work/a26-6-11/extended-best.txt 26 6 11
```

The search uses a wall-clock limit, so another run may produce a different valid code. The original run output and search log hashes are in RUN_EVIDENCE.md. The original environment and exact invocation are in the public source manifest at commit `b3c861a1f04c3c0658c7ed69bade7edf22793bf3`, path `reproduction/a26-6-11/run.json`. The original absolute workspace path is omitted here. A(26,6,11) replay needs about 171 GiB of RAM, NumPy, and OR-Tools.
