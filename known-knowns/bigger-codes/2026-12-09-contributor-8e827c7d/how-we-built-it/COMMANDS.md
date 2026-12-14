# Build and replay

From this package directory:

```sh
cd how-we-built-it
cc -O3 -march=native -fopenmp -DCWC_NATIVE_RANKS work/run-tools/hunt_snapshots_rank24.c -o work/run-tools/hunt_snapshots_native32
c++ -O3 -march=native -fopenmp -shared -fPIC work/run-tools/dense_blockers.cpp -o work/run-tools/libdense_blockers.so
env CWC_SNAPSHOT_BINARY=work/run-tools/hunt_snapshots_native32 CWC_SNAPSHOT_MERGE_SECONDS=120 CWC_EXPANSION_SECONDS=90 bash work/run-tools/snapshot_dense_session.sh 27 6 9 work/a27-6-9/start.txt work/a27-6-9/best.txt 2161 12 7200
python3 verify.py work/a27-6-9/best.txt 27 6 9
```

The original search used NumPy and OR-Tools and consumed roughly 100 GiB RAM. Its two-hour time limit means a new run may produce another code. The original command and environment are recorded in the contributor fork's public `reproduction/a27-6-9/run.json` at commit `9eb36984e7826764e6522aaa8b2a3cf0e8de0317`. The original absolute workspace path is omitted here.
