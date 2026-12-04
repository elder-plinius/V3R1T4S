#!/usr/bin/env python3
"""Self-contained stdlib verification for the W(n, 2), n = 20 (mod 32) note."""

import itertools
import math


def check_n4_witness() -> None:
    q = 12
    x_verts = [0, 2, 3, 4]
    y_verts = [0, 1, 9, 11]
    all_verts = x_verts + y_verts[1:]
    assert len(set(all_verts)) == 7, "n=4 witness vertex labels not distinct"

    edge_sums = []
    for blade in (x_verts, y_verts):
        for u, v in itertools.combinations(blade, 2):
            edge_sums.append((u + v) % q)
    assert len(edge_sums) == q and set(edge_sums) == set(range(q)), "n=4 edge sums not bijective"

    def chars(blade):
        z = sum((1j) ** v for v in blade)
        t = sum((-1) ** v for v in blade)
        return z, t

    zx, tx = chars(x_verts)
    zy, ty = chars(y_verts)
    assert zx * zx + zy * zy == tx + ty, "n=4 fails (C1)"
    assert tx * tx + ty * ty == 2 * 4, "n=4 fails (C2)"


def check_lemma_and_refinement() -> None:
    odd16 = range(1, 16, 2)
    for a, b, c, d in itertools.product(odd16, repeat=4):
        if (a * b + c * d) % 8 == 0:
            diff_sum = ((a * a - b * b) + (c * c - d * d)) % 16
            assert diff_sum == 0, f"Lemma failed on {(a, b, c, d)}"

    for u, v in itertools.product(range(16), repeat=2):
        if (u * u + v * v) % 16 == 10:
            assert u % 2 == 1 and v % 2 == 1, f"u,v not both odd: {(u, v)}"
            if (u + v) % 4 == 0:
                assert (u + v) % 8 == 4, f"u+v == 0 mod 8 occurred: {(u, v)}"


def coupled_solutions(n: int) -> int:
    # WLOG fix hub == 0 (mod 4): shifting all vertex labels by c (mod 4) sends
    # Z -> i^c Z and T -> (-1)^c T, leaving (C1) and (C2) invariant.
    k = n - 1
    blades = []
    for a0 in range(k + 1):
        for a1 in range(k + 1 - a0):
            for a2 in range(k + 1 - a0 - a1):
                a3 = k - a0 - a1 - a2
                x = 1 + a0 - a2
                y = a1 - a3
                t = 1 + a0 - a1 + a2 - a3
                blades.append((x, y, t))
    by_t = {}
    for b in blades:
        by_t.setdefault(b[2], []).append(b)
    count = 0
    for x1, y1, t1 in blades:
        rem = 2 * n - t1 * t1
        if rem < 0:
            continue
        s = math.isqrt(rem)
        if s * s != rem:
            continue
        for t2 in ({s, -s}):
            for x2, y2, _ in by_t.get(t2, ()):
                if (x1 * x1 - y1 * y1) + (x2 * x2 - y2 * y2) == t1 + t2 and (x1 * y1 + x2 * y2) == 0:
                    count += 1
    return count


def main() -> None:
    check_n4_witness()
    check_lemma_and_refinement()
    for n in (20, 52, 84):
        assert coupled_solutions(n) == 0, f"Unexpected solution at n={n}"
    for n in (4, 36, 68):
        assert coupled_solutions(n) > 0, f"Expected control solution at n={n}"
    print("VERIFY_NOTE: PASS")


if __name__ == "__main__":
    main()
