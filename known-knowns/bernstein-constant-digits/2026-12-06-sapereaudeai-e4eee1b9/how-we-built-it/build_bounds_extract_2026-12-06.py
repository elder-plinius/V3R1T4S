"""Build the shippable bounds-only extract from a full certificate set.

    python -I -B build_bounds_extract_2026-12-06.py CERTS_IN EXTRACT_OUT

A full certificate carries the per-row polynomial, its alternation points and interval
enclosures of the roots of the derivative; that evidence is what makes the set 340 MB and far
too large for a claim package (1 MB per file, 50 MB per package). The extract keeps only the
seven fields a reader needs to reproduce the claimed decimals from the brackets themselves:

    n, dps, verdict, clears_1e-60, exact_recheck, L_man_exp, U_man_exp

`L_man_exp` and `U_man_exp` are `[mantissa_as_decimal_string, exponent]` denoting
`mantissa * 2^exponent` exactly, so nothing is rounded on the way out and the extract is a
lossless copy of the bounds.

`exact_recheck` is copied verbatim, whatever it says. For the dps = 600 generation it is `null`
on every row, because phase 2 of PREREG_precision_2026-12-05.md was not run; that must appear in
the shipped bytes rather than being quietly omitted, so a reader can see which rows carry a
second independent re-proof and which do not.

The output matches the formatting of the extract shipped in the 274-decimal package exactly -
`json.dumps(..., sort_keys=True)` with default separators, one object per line, ascending n - so
the two generations can be diffed against each other directly.
"""
import io
import json
import sys

sys.dont_write_bytecode = True

SRC, DST = sys.argv[1], sys.argv[2]
KEEP = ("L_man_exp", "U_man_exp", "clears_1e-60", "dps", "exact_recheck", "n", "verdict")

rows = {}
with io.open(SRC, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        n = int(r["n"])
        if n in rows:
            raise SystemExit("row n=%d appears twice" % n)
        missing = [k for k in KEEP if k not in r]
        if missing:
            raise SystemExit("row n=%d lacks %r" % (n, missing))
        rows[n] = {k: r[k] for k in KEEP}

ns = sorted(rows)
gaps = [n for n in range(ns[0], ns[-1] + 1) if n not in rows]
if gaps:
    raise SystemExit("gaps in the source set: %r" % gaps[:20])

with io.open(DST, "w", encoding="utf-8", newline="\n") as out:
    for n in ns:
        out.write(json.dumps(rows[n], sort_keys=True) + "\n")

size = sum(1 for _ in io.open(DST, encoding="utf-8"))
nbytes = io.open(DST, "rb").read().__len__()
verdicts = {}
rechecked = 0
for n in ns:
    verdicts[rows[n]["verdict"]] = verdicts.get(rows[n]["verdict"], 0) + 1
    if rows[n]["exact_recheck"] is not None:
        rechecked += 1

print("wrote %s" % DST)
print("  rows            : %d, n = %d..%d, no gaps" % (size, ns[0], ns[-1]))
print("  bytes           : %d" % nbytes)
print("  kit limit       : 1,000,000 per file - %s (%.1f%% of it)"
      % ("UNDER" if nbytes < 1000000 else "OVER", 100.0 * nbytes / 1000000))
print("  verdicts        : %r" % verdicts)
print("  clears_1e-60    : %d of %d true"
      % (sum(1 for n in ns if rows[n]["clears_1e-60"]), len(ns)))
print("  exact_recheck   : %d of %d non-null" % (rechecked, len(ns)))
print("  dps values seen : %r" % sorted({rows[n]["dps"] for n in ns}))
