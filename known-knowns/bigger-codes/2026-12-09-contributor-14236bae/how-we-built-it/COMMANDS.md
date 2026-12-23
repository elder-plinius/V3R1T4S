# Build and replay

From the package directory:

```sh
cd how-we-built-it
cc -Wall -Wextra -O3 -march=native -o work/hunt_cached_buckets work/hunt_cached_buckets.c
work/hunt_cached_buckets 25 4 6 work/a25-4-6/start.txt work/a25-4-6/buckets-73.txt 150 73
python3 verify.py work/a25-4-6/buckets-73.txt 25 4 6
```

The search uses a wall-clock limit, so another run may produce a different valid code. The original run output and search log hashes are in RUN_EVIDENCE.md. The original environment and exact invocation are in the public source manifest at commit `b3c861a1f04c3c0658c7ed69bade7edf22793bf3`, path `reproduction/a25-4-6/run.json`. The original absolute workspace path is omitted here.
