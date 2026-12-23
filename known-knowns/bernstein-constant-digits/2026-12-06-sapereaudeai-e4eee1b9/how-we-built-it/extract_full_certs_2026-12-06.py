"""Copy whole certificate rows out of the full set into one file each, byte for byte.

    python -I -B extract_full_certs_2026-12-06.py FULLSET OUTDIR n [n ...]

The rows are copied as raw lines, not parsed and re-serialised. That matters: `json.dumps`
would reorder or respace the fields, so the shipped file would no longer be the bytes the
certifier wrote, and a reader comparing a shipped certificate against the archived full set
would see a difference that is real but meaningless.

The program re-extracts any row that already exists in OUTDIR and compares, so a faithful copy
is demonstrated rather than assumed. A mismatch is a failure, not a warning.

It also refuses to write a row at or over the kit's 1,000,000-byte per-file limit, since such a
file would fail `check_run.py` after the package looked finished.
"""
import io
import os
import sys

sys.dont_write_bytecode = True

FULL, OUTDIR = sys.argv[1], sys.argv[2]
WANT = sorted(int(a) for a in sys.argv[3:])
LIMIT = 1000000

pending = set(WANT)
written, confirmed, failed, refused = [], [], [], []

with io.open(FULL, "r", encoding="utf-8", newline="") as fh:
    for line in fh:
        if not line.strip():
            continue
        # cheap pre-filter so 340 MB is not JSON-parsed row by row
        n = None
        key = '"n": '
        at = line.find(key)
        if at >= 0:
            j = at + len(key)
            end = j
            while end < len(line) and line[end].isdigit():
                end += 1
            if end > j:
                n = int(line[j:end])
        if n is None or n not in pending:
            continue
        pending.discard(n)
        path = os.path.join(OUTDIR, "cert_n%03d.json" % n)
        data = line if line.endswith("\n") else line + "\n"
        size = len(data.encode("utf-8"))
        if size >= LIMIT:
            refused.append((n, size))
        elif os.path.exists(path):
            old = io.open(path, "r", encoding="utf-8", newline="").read()
            if old == data:
                confirmed.append((n, size))
            else:
                failed.append((n, size))
        else:
            io.open(path, "w", encoding="utf-8", newline="").write(data)
            written.append((n, size))
        if not pending:
            break

print("requested %d row(s) from %s" % (len(WANT), os.path.basename(FULL)))
for n, s in written:
    print("  written   n=%-4d %9d B" % (n, s))
for n, s in confirmed:
    print("  CONTROL   n=%-4d %9d B  already present and byte-identical" % (n, s))
for n, s in failed:
    print("  MISMATCH  n=%-4d %9d B  existing file differs from the full set" % (n, s))
for n, s in refused:
    print("  refused   n=%-4d %9d B  at or over the %d-byte limit" % (n, s, LIMIT))
if pending:
    print("  NOT FOUND in the full set: %s" % sorted(pending))

ok = not failed and not pending and not refused
print("VERDICT: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
