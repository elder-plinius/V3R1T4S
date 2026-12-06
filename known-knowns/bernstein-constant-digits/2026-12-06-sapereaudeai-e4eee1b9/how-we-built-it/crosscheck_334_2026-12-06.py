"""Cross-check the new 334-decimal determination against everything already on record.

    python -I -B crosscheck_334.py RUNDIR OUTBOXDIR

Three checks, each of which could invalidate the new result:

  1. The 274 decimals already filed in pull request #1354 must be an exact prefix of the new
     value. They were produced at dps 450 from a ladder capped at n = 400 by a different design;
     if the two disagree anywhere, one of them is wrong and nothing should be claimed.
  2. The dps = 450 known-answer test run earlier today produced 296 decimals under the same rule.
     Its digits must agree with the new ones as far as the shorter of the two.
  3. The first 50 decimals of both must match the published b-file.

Nothing here is a new claim; it is the consistency the new claim has to survive.
"""
import io
import os
import re
import sys

sys.dont_write_bytecode = True

RUN, OUTBOX = sys.argv[1], sys.argv[2]


def value_from(path):
    for line in io.open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"^0\.([0-9]+)\s*$", line.strip())
        if m:
            return m.group(1)
    raise SystemExit("no value line in %s" % path)


new = value_from(os.path.join(RUN, "logs", "RESULT_precision_derivation_2026-12-06.log"))
old450 = value_from(os.path.join(RUN, "logs", "KNOWNANSWERTEST_dps450_2026-12-06.log"))

filed_path = os.path.join(OUTBOX, "object", "beta_decimals_274.txt")
filed = io.open(filed_path, encoding="utf-8").read().strip()
if filed.startswith("0."):
    filed = filed[2:]

bpath = os.path.join(RUN, "data", "fetch_2026-12-06", "b073001.txt")
pub = []
for line in io.open(bpath, encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    i, d = line.split()
    pub.append((int(i), d))
if [i for i, _ in pub] != list(range(len(pub))):
    raise SystemExit("b-file indices are not 0,1,2,...")
pub = "".join(d for _, d in pub)


def agree(a, b):
    lim = min(len(a), len(b))
    for i in range(lim):
        if a[i] != b[i]:
            return i, i + 1
    return lim, None


print("lengths: new dps600 %d, dps450 test %d, filed claim %d, b-file %d"
      % (len(new), len(old450), len(filed), len(pub)))

fails = 0

n, where = agree(new, filed)
ok = (n == len(filed))
print()
print("CHECK 1  the 274 filed decimals are a prefix of the new value")
print("  agree on %d of %d: %s%s"
      % (n, len(filed), "PASS" if ok else "FAIL",
         "" if where is None else "  first difference at decimal %d" % where))
fails += 0 if ok else 1

n, where = agree(new, old450)
ok = (n == min(len(new), len(old450)))
print()
print("CHECK 2  the dps450 known-answer test agrees as far as the shorter of the two")
print("  agree on %d of %d: %s%s"
      % (n, min(len(new), len(old450)), "PASS" if ok else "FAIL",
         "" if where is None else "  first difference at decimal %d" % where))
fails += 0 if ok else 1

print()
print("CHECK 3  the first 50 decimals match the published b-file")
for label, s in (("new dps600", new), ("dps450 test", old450), ("filed 274", filed)):
    ok = s[:50] == pub[:50]
    print("  %-12s %s" % (label, "PASS" if ok else "FAIL"))
    fails += 0 if ok else 1

print()
print("ALL CHECKS PASS" if fails == 0 else "%d CHECK(S) FAILED" % fails)
sys.exit(0 if fails == 0 else 1)
