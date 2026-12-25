#!/usr/bin/env python3
"""Independent exact integer checker for a Farkas infeasibility certificate of the
quantum weight-enumerator LP (quaternary MacWilliams identity + Rains shadow rows).

Written from the LP definition in the target criterion:
  Variables A_0..A_n >= 0 (stabilizer weight enumerator), S = 2^(n-k).
  K_j(i) = coefficient of z^j in (1+3z)^(n-i) (1-z)^i.
  Rows:
    E0: A_0 = 1
    E1: sum_i A_i = S
    Q_j: sum_i K_j(i) A_i - S A_j = 0        1 <= j < d
    G_j: sum_i K_j(i) A_i - S A_j >= 0       d <= j <= n
    H_j: sum_i (-1)^i K_j(i) A_i >= 0        0 <= j <= n  (shadow)
A certificate gives free integers u_E0, u_E1, u_Q[j], nonnegative integers v_G[j], v_H[j].
For every column i the combined coefficient must be <= 0:
  c_i = u_E0*[i=0] + u_E1
        + sum_j u_Q[j]*(K_j(i) - S*[i=j])
        + sum_j v_G[j]*(K_j(i) - S*[i=j])
        + sum_j v_H[j]*(-1)^i*K_j(i)
and value = u_E0 + u_E1*S must be > 0. Then any feasible A >= 0 gives
  value = sum_i c_i A_i - sum v_G G_j(A) - sum v_H H_j(A) <= 0, a contradiction.

Usage: qubit_check.py CERT.json  -> prints VERIFIED ... or FAILED: ...; exit 0 only if VERIFIED.
"""
import json
import sys


def krawtchouk_rows(n):
    """K[j][i] via exact polynomial expansion of (1+3z)^(n-i) (1-z)^i."""
    rows = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        poly = [1]
        for _ in range(n - i):  # multiply by (1 + 3z)
            nxt = [0] * (len(poly) + 1)
            for t, a in enumerate(poly):
                nxt[t] += a
                nxt[t + 1] += 3 * a
            poly = nxt
        for _ in range(i):  # multiply by (1 - z)
            nxt = [0] * (len(poly) + 1)
            for t, a in enumerate(poly):
                nxt[t] += a
                nxt[t + 1] -= a
            poly = nxt
        for j, a in enumerate(poly):
            rows[j][i] = a
    return rows


def check(cert):
    try:
        n = int(cert["n"]); k = int(cert["k"]); d = int(cert["d"])
    except Exception:
        return False, "missing or non-integer n/k/d"
    if not (1 <= k <= n and 1 <= d <= n + 1):
        return False, "parameters outside range"
    shadow = bool(cert.get("shadow", False))
    try:
        u0 = int(cert["u_E0"]); u1 = int(cert["u_E1"])
        uQ = {int(j): int(v) for j, v in cert.get("u_Q", {}).items()}
        vG = {int(j): int(v) for j, v in cert.get("v_G", {}).items()}
        vH = {int(j): int(v) for j, v in cert.get("v_H", {}).items()}
    except Exception as ex:
        return False, "bad multiplier field: %r" % (ex,)
    if any(not (1 <= j <= d - 1) for j in uQ):
        return False, "u_Q index outside 1..d-1"
    if any(not (d <= j <= n) for j in vG):
        return False, "v_G index outside d..n"
    if any(not (0 <= j <= n) for j in vH):
        return False, "v_H index outside 0..n"
    if any(v < 0 for v in vG.values()):
        return False, "negative v_G multiplier"
    if any(v < 0 for v in vH.values()):
        return False, "negative v_H multiplier"
    if vH and not shadow:
        return False, "shadow multipliers present while shadow is false"
    S = 1 << (n - k)
    value = u0 + u1 * S
    if value <= 0:
        return False, "certificate value u_E0 + u_E1*S is not positive"
    K = krawtchouk_rows(n)
    worst = None
    for i in range(n + 1):
        c = u1
        if i == 0:
            c += u0
        for j, v in uQ.items():
            c += v * (K[j][i] - (S if i == j else 0))
        for j, v in vG.items():
            c += v * (K[j][i] - (S if i == j else 0))
        sign = -1 if i & 1 else 1
        for j, v in vH.items():
            c += v * sign * K[j][i]
        if c > 0:
            return False, "column %d has positive coefficient (%d digits)" % (i, len(str(c)))
        if worst is None or c > worst:
            worst = c
    mult = len(uQ) + len(vG) + len(vH) + 2
    return True, "VERIFIED [[%d,%d,%d]] shadow=%s value_positive=%s max_col=%s multipliers=%d" % (
        n, k, d, shadow, True, "<=0", mult)


def main():
    if len(sys.argv) != 2:
        print("FAILED: usage: qubit_check.py CERT.json")
        return 1
    try:
        cert = json.load(open(sys.argv[1], encoding="utf-8"))
    except Exception as ex:
        print("FAILED: cannot parse certificate: %r" % (ex,))
        return 1
    ok, msg = check(cert)
    print(("VERIFIED " + msg[len("VERIFIED "):]) if ok else ("FAILED: " + msg))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
