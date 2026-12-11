"""Write a package's SHA256SUMS in the exact format the kit's checker and ours both parse.

    python -I -B make_sha256sums_2026-12-06.py PKGDIR

Two spaces between digest and path, forward slashes, LF line endings, sorted by path, and
SHA256SUMS itself excluded. That last point is not pedantry: a manifest cannot list its own
digest, because writing the digest changes the file.

Why this is a script and not a shell one-liner: on Windows, Git Bash's `sha256sum` defaults to
BINARY mode and emits `<digest> *<path>` with an asterisk. Both this package's checker and
kit/check_run.py split the line and take the remainder as a path, so the asterisk becomes part
of the filename, every file is reported missing, and the package fails for a reason that has
nothing to do with its contents.

It also verifies what it wrote before returning, so a manifest is never left unchecked.
"""
import hashlib
import io
import os
import sys

sys.dont_write_bytecode = True

PKG = os.path.abspath(sys.argv[1])
NAME = "SHA256SUMS"


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


files = []
for root, dirs, names in os.walk(PKG):
    dirs.sort()
    for nm in sorted(names):
        p = os.path.join(root, nm)
        rel = os.path.relpath(p, PKG).replace(os.sep, "/")
        if rel == NAME:
            continue
        files.append((rel, p))
files.sort()

out = io.StringIO()
for rel, p in files:
    out.write("%s  %s\n" % (digest(p), rel))
io.open(os.path.join(PKG, NAME), "w", encoding="utf-8", newline="\n").write(out.getvalue())

# verify what was just written, rather than trusting it
listed = {}
for line in io.open(os.path.join(PKG, NAME), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line:
        continue
    d, rel = line.split("  ", 1)
    listed[rel] = d
bad = [rel for rel, d in listed.items() if digest(os.path.join(PKG, rel)) != d]
missing = [rel for rel in listed if not os.path.isfile(os.path.join(PKG, rel))]
present = {rel for rel, _ in files}
unlisted = sorted(present - set(listed))

print("wrote %s" % os.path.join(PKG, NAME).replace(os.sep, "/"))
print("  entries            : %d" % len(listed))
print("  digest mismatches  : %d" % len(bad))
print("  listed but missing : %d" % len(missing))
print("  present but unlisted: %d%s"
      % (len(unlisted), "" if not unlisted else " -> %r" % unlisted[:5]))
total = sum(os.path.getsize(p) for _, p in files) + os.path.getsize(os.path.join(PKG, NAME))
big = [(rel, os.path.getsize(p)) for rel, p in files if os.path.getsize(p) > 1000000]
print("  package bytes      : %d (kit limit 50,000,000)" % total)
print("  files over 1 MB    : %d%s" % (len(big), "" if not big else " -> %r" % big))
ok = not bad and not missing and not unlisted and total <= 50000000 and not big
print("  SELF-CHECK: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
