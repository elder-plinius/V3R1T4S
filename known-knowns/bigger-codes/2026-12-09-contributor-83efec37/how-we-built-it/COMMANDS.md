# Build and replay

From the package directory:

```sh
cd how-we-built-it
cc -O3 -march=native -fopenmp -Wall -Wextra work/run-tools/hunt_shared.c -o work/run-tools/hunt_shared
bash work/run-tools/shared_search.sh 24 4 5 work/a24-4-5/start.txt work/a24-4-5/shared-best.txt 145 367 12
python3 verify.py work/a24-4-5/shared-best.txt 24 4 5
```

The search uses a wall-clock limit, so another run may produce a different valid code. The original run output and search log hashes are in RUN_EVIDENCE.md. The original environment and exact invocation are in the public source manifest at commit `b3c861a1f04c3c0658c7ed69bade7edf22793bf3`, path `reproduction/a24-4-5/run.json`. The original absolute workspace path is omitted here.
