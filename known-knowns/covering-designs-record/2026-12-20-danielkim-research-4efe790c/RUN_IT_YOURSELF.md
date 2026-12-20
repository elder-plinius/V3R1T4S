# Verify or regenerate

Run from the package root in a fresh POSIX shell with Python 3.10+, GCC and standard utilities.

```sh
sha256sum -c SHA256SUMS
sh verify-it-yourself/run_checks.sh
```

Expected final line: `PASS`. The full expected output is in verify-it-yourself/RECEIPTS.md. The compiled checker uses assertions, enabled explicitly. The verifier partitions each seven-set by its three largest elements and indexes the next three. Bits encode all possible minima.

The plain [source file](https://github.com/danielkim-research/covering-designs/blob/aaf4eb2ac0c9bfdeb30e6822c14be82d294f8ef3/blocks.txt) has 2,518,635 bytes and SHA-256 `1abd99bdfc3c65986366b839e2564b7af8bfddb130aac1efd3a8eba1c36ad045`. To keep the complete object under the per-file limit, object/blocks.txt contains one 20-digit hexadecimal mask per line, with bit i−1 denoting point i. Decoding reproduces the published bytes exactly. No downloads are needed.

To rebuild in a fresh copy, run

```sh
cd how-we-built-it
python3 design.py
python3 ../verify-it-yourself/compact.py encode blocks.txt > rebuilt.txt
cmp rebuilt.txt ../object/blocks.txt
```

A successful comparison exits silently with status 0.
