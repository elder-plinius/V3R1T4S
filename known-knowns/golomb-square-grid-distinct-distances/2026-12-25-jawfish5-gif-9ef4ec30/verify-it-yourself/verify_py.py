#!/usr/bin/env python3
"""Exact integer verifier for golomb-square-grid-distinct-distances (OEIS A193838).

Usage: python3 verify_py.py FILE N K U [--geometry-only]

FILE holds one point per line, two decimal integers x y separated by whitespace.
Checks, with exact integers only (no floating point anywhere):
  * the file parses as integer pairs;
  * exactly N points are listed;
  * the points are pairwise distinct;
  * the points are in canonical position: min x = 0 and min y = 0;
  * every coordinate lies in {0, ..., K-1};
  * the translated bounding box satisfies max(x)-min(x)+1 <= K and max(y)-min(y)+1 <= K;
  * all C(N,2) squared Euclidean distances are pairwise distinct;
  * K is strictly less than U, the live best known upper bound for A193838(N)
    (skipped only with --geometry-only, which is used for calibration baselines).
Exit status: 0 = accepted, 1 = mathematical rejection, 2 = usage or input error.
"""
import sys


def reject(msg):
    print("REJECT: " + msg)
    sys.exit(1)


def usage(msg):
    print("ERROR: " + msg)
    print("usage: python3 verify_py.py FILE N K U [--geometry-only]")
    sys.exit(2)


def main(argv):
    args = argv[1:]
    geometry_only = False
    if args and args[-1] == "--geometry-only":
        geometry_only = True
        args = args[:-1]
    if len(args) != 4:
        usage("expected 4 positional arguments")
    path = args[0]
    try:
        n, k, u = int(args[1]), int(args[2]), int(args[3])
    except ValueError:
        usage("N, K and U must be integers")
    if n < 2 or k < 1 or u < 1:
        usage("need N >= 2, K >= 1, U >= 1")
    try:
        with open(path, "r", encoding="ascii") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        usage("cannot read %s: %s" % (path, exc))

    pts = []
    for lineno, line in enumerate(text.split("\n"), 1):
        if line.strip() == "":
            continue
        parts = line.split()
        if len(parts) != 2:
            usage("line %d does not contain exactly two integers" % lineno)
        vals = []
        for tok in parts:
            body = tok[1:] if tok[:1] in "+-" else tok
            if body == "" or not all("0" <= ch <= "9" for ch in body):
                usage("line %d: '%s' is not a decimal integer" % (lineno, tok))
            vals.append(int(tok))
        pts.append((vals[0], vals[1]))

    m = len(pts)
    if m != n:
        reject("wrong point count: file lists %d points, expected n = %d" % (m, n))

    seen = {}
    for i, p in enumerate(pts):
        if p in seen:
            reject("duplicate point: (%d, %d) appears on point %d and point %d" % (p[0], p[1], seen[p] + 1, i + 1))
        seen[p] = i

    minx = min(p[0] for p in pts)
    miny = min(p[1] for p in pts)
    maxx = max(p[0] for p in pts)
    maxy = max(p[1] for p in pts)
    if minx != 0 or miny != 0:
        reject("not canonical: min x = %d, min y = %d, expected min x = 0 and min y = 0" % (minx, miny))
    for i, (x, y) in enumerate(pts):
        if not (0 <= x <= k - 1 and 0 <= y <= k - 1):
            reject("out-of-bounds coordinate: point %d (%d, %d) is outside {0, ..., %d}^2 for k = %d" % (i + 1, x, y, k - 1, k))
    bx = maxx - minx + 1
    by = maxy - miny + 1
    if bx > k or by > k:
        reject("bounding box %d x %d does not fit in a %d x %d grid" % (bx, by, k, k))

    first = {}
    pairs = 0
    for i in range(m):
        for j in range(i + 1, m):
            dx = pts[i][0] - pts[j][0]
            dy = pts[i][1] - pts[j][1]
            d = dx * dx + dy * dy
            pairs += 1
            if d in first:
                a, b = first[d]
                reject("duplicate squared distance: d^2 = %d occurs for points %d and %d and for points %d and %d"
                       % (d, a + 1, b + 1, i + 1, j + 1))
            first[d] = (i, j)
    if pairs != n * (n - 1) // 2:
        reject("pair count %d differs from C(n,2) = %d" % (pairs, n * (n - 1) // 2))

    if geometry_only:
        print("ACCEPT (geometry only): %d distinct integer points in canonical position, bounding box %d x %d fits in a %d x %d grid, all %d squared distances pairwise distinct; bound comparison skipped"
              % (m, bx, by, k, k, pairs))
        return 0
    if not (k < u):
        reject("k = %d is not strictly less than the live upper bound U = %d" % (k, u))
    print("ACCEPT: A193838(%d) <= %d: %d distinct integer points in canonical position, bounding box %d x %d fits in a %d x %d grid, all %d squared distances pairwise distinct, and k = %d < live upper bound U = %d"
          % (n, k, m, bx, by, k, k, pairs, k, u))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
