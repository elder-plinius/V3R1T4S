"""Certified beta from the certified E_n brackets, in exact rational arithmetic.

This is a NEW file, not an edit of extrapolate.py. The pre-registered extrapolation
gate ran on 60 rows; this analysis was written after the n = 0..200 certificates
existed, so PREREG requires it be reported as its own timestamped checker rather
than as a correction to the pre-registered one. extrapolate.py is left untouched.

Model (the pre-registered one, unchanged)
-----------------------------------------
    f(n) = 2n E_n(sqrt t) = 2n E_2n(|x|) = beta + sum_{k=1..m} c_k / n^{2k}

With m+1 nodes the system is square, and in the variable x = 1/n^2 it is exactly
polynomial interpolation: f = beta + c_1 x + ... + c_m x^m, so

    beta = P(0),   P the degree-m polynomial through the points (x_i, f_i).

Hence beta = sum_i w_i f_i with the Lagrange weights at x = 0,

    w_i = prod_{j != i} (-x_j) / (x_i - x_j),

which are EXACT RATIONALS, computed here with fractions.Fraction. No linear
solve, no floating point, no closed form that has to be trusted.

Why this is a certificate and not a fit
---------------------------------------
Each f(n_i) is an interval [2n_i L_i, 2n_i U_i] read from the certificate's exact
(mantissa, exponent) bounds, so

    beta in [ sum_i min(w_i f_lo_i, w_i f_hi_i),
              sum_i max(w_i f_lo_i, w_i f_hi_i) ]

is a rigorous enclosure of the MODEL's beta, given only that the brackets hold.
sum_i |w_i| is the amplification: it is what turns 111 certified digits of each
E_n into however many digits of beta survive, and it is reported for every fit.

Two things this does NOT prove, stated here so the write-up cannot overclaim:
  1. It assumes the asymptotic model f(n) = beta + sum_{k<=m} c_k n^{-2k} is exact
     with m terms. It is not; the truncation error is real and is NOT in the
     enclosure. The enclosure bounds arithmetic amplification only.
  2. Therefore the honest claimable digit count is the one condition (a) gives --
     the agreement of two DISJOINT node ranges, which does probe truncation --
     and not the width of a single enclosure.

The published value is never an input. It is read only after every enclosure has
been computed, and only to count how many digits were already right.

    python -I -u extrapolate_v2_certified.py [CERTS] [LADDER_TSV]

    CERTS       certificates json-lines from certify_ladder_v2.py
                (default logs/certs_0-200_dps120.jsonl)
    LADDER_TSV  optional higher-precision ladder for the non-rigorous
                cross-check of the same model (default: skipped)
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_certs(path):
    """n -> (f_lo, f_hi) as exact Fractions, where f = 2n E_n."""
    out = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if d.get("verdict") != "PASS":
                continue
            n = int(d["n"])
            if n < 1:
                continue                      # f(0) = 0 carries no information
            lm, le = d["L_man_exp"]
            um, ue = d["U_man_exp"]
            L = Fraction(int(lm)) * Fraction(2) ** int(le)
            U = Fraction(int(um)) * Fraction(2) ** int(ue)
            if L > U:
                raise SystemExit(f"cert n={n}: L > U")
            out[n] = (2 * n * L, 2 * n * U)
    return out


def weights(ns):
    """Exact Lagrange weights at x = 0 for x_i = 1/n_i^2."""
    xs = [Fraction(1, n * n) for n in ns]
    w = []
    for i, xi in enumerate(xs):
        num = Fraction(1)
        for j, xj in enumerate(xs):
            if i != j:
                num *= (-xj) / (xi - xj)
        w.append(num)
    return w


def enclose(f, ns):
    """Rigorous enclosure of the model's beta from the certified brackets."""
    w = weights(ns)
    lo = Fraction(0)
    hi = Fraction(0)
    amp = Fraction(0)
    for wi, n in zip(w, ns):
        a, b = f[n]
        p, q = wi * a, wi * b
        lo += min(p, q)
        hi += max(p, q)
        amp += abs(wi)
    return lo, hi, amp


def pinned(lo, hi, cap=400):
    """Decimals of a value in (0,1) that the interval [lo, hi] determines."""
    if lo > hi:
        return 0, ""
    best = 0
    for d in range(1, cap + 1):
        p = 10 ** d
        if (lo * p).__floor__() != (hi * p).__floor__():
            break
        best = d
    if best == 0:
        return 0, ""
    return best, str((lo * 10 ** best).__floor__()).rjust(best, "0")


def common_prefix(a, b):
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return k


def published_digits():
    """The 50 decimals of A073001 from the stored b-file. Read AFTER the fits."""
    path = os.path.join(RUN, "data", "b073001.txt")
    ds = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            i, v = line.split()
            ds[int(i)] = v
    # index 0 is the leading digit 2 of 0.2801..., so index i is decimal i+1
    return "".join(ds[i] for i in sorted(ds))


def main(argv):
    certs = argv[0] if argv else os.path.join(RUN, "logs", "certs_0-200_dps120.jsonl")
    f = load_certs(certs)
    nmax = max(f)
    print(f"certificates: {len(f)} rows with a PASS bracket, n = {min(f)}..{nmax}")
    print(f"source: {os.path.basename(certs)}")
    print()
    print("Each row's E_n is an exact rational interval from the certificate.")
    print("beta is extrapolated by exact Lagrange weights at 1/n^2 = 0.")
    print("The enclosure bounds ARITHMETIC AMPLIFICATION ONLY, not model truncation.")
    print()

    # The sweep is driven by condition (a), NOT by the enclosure width.
    #
    # A single enclosure's "decimals pinned" is a rigorous statement about the
    # m-term MODEL's beta, and says nothing about beta itself: at m = 2 the
    # enclosure is tightest (amplification is smallest) and the value is wrong
    # from decimal 15 on, because the truncation error is not in the interval.
    # Truncation falls with m while amplification rises with it, and the only
    # quantity that sees both is the agreement of two disjoint node ranges.
    # So: sweep m, and at each m compare two disjoint blocks of m+1 nodes.
    print(f"=== sweep over m: two DISJOINT blocks of m+1 nodes, n_max = {nmax} ===")
    print("  'pinned' is the enclosure of that block's own m-term model and is")
    print("  NOT accuracy; 'agree' is what condition (a) makes claimable.")
    print()
    print(f"  {'m':>3} {'low block':<12} {'high block':<12} {'pinned lo':>9}"
          f" {'pinned hi':>9} {'agree':>6} {'sum|w| high':>12}")
    sweep = []
    m = 2
    while True:
        hi_ns = list(range(nmax - m, nmax + 1))
        lo_ns = list(range(nmax - 2 * m - 1, nmax - m))
        if min(lo_ns) < 2:
            break
        l1, h1, a1 = enclose(f, lo_ns)
        l2, h2, a2 = enclose(f, hi_ns)
        d1, g1 = pinned(l1, h1)
        d2, g2 = pinned(l2, h2)
        agree = common_prefix(g1, g2)
        sweep.append((agree, m, lo_ns, hi_ns, d1, d2, g1, g2, a2))
        if m <= 6 or m % 5 == 0:
            print(f"  {m:>3} {f'{min(lo_ns)}..{max(lo_ns)}':<12}"
                  f" {f'{min(hi_ns)}..{max(hi_ns)}':<12} {d1:>9} {d2:>9}"
                  f" {agree:>6} {float(a2):>12.2e}")
        m += 1
    if not sweep:
        print("  not enough certified rows for two disjoint blocks")
        return 0

    agree, m, lo_ns, hi_ns, d1, d2, g1, g2, a2 = max(sweep, key=lambda r: r[0])
    print()
    print(f"=== condition (a): best agreement at m = {m} ===")
    print(f"  low  block n = {min(lo_ns)}..{max(lo_ns)}: {d1} decimals pinned")
    print(f"  high block n = {min(hi_ns)}..{max(hi_ns)}: {d2} decimals pinned")
    print(f"  the two blocks AGREE on {agree} decimals")
    print(f"  0.{g1[:agree]}")
    print(f"  amplification of the high block: {float(a2):.3e}")
    print("  This is the number condition (a) makes claimable: it probes the")
    print("  model's truncation error, which no single enclosure can.")
    print()

    print("=== condition (c): largest n increased by >= 20% ===")
    small = int(nmax / 1.2)
    ns_s = list(range(small - m, small + 1))
    ls, hs, _ = enclose(f, ns_s)
    ds, gs = pinned(ls, hs)
    stable = common_prefix(gs, g2)
    print(f"  block ending at n = {small} (that is {nmax} / 1.2): {ds} decimals pinned")
    print(f"  block ending at n = {nmax}: {d2} decimals pinned")
    print(f"  they agree on {stable} decimals, so raising n_max from {small} to"
          f" {nmax} (+{100*(nmax-small)/small:.1f}%) moves nothing in the first {stable}")
    print()

    print("=== condition (b): first 50 decimals vs A073001 (read only now) ===")
    pub = published_digits()
    claim = g1[:agree]
    k = common_prefix(claim, pub)
    print(f"  A073001 b-file digits available: {len(pub)}")
    print(f"  our claimable prefix matches the published value on {k} of {len(pub)}")
    if k < len(pub):
        print(f"  FIRST DISAGREEMENT at decimal {k+1}: ours {claim[k:k+6]!r}"
              f" vs published {pub[k:k+6]!r}")
    print()
    print("=== bank criterion, as measured ===")
    print(f"  D (claimable, condition (a) agreement) = {agree}")
    print(f"  D >= 60 required                        : "
          f"{'MET' if agree >= 60 else 'NOT MET'}")
    print(f"  D > 50 published decimals               : "
          f"{'MET' if agree > len(pub) else 'NOT MET'}")
    print(f"  (b) first {len(pub)} match                       : "
          f"{'MET' if k >= len(pub) else 'NOT MET'}")
    print(f"  (c) stable under +20% n_max             : "
          f"{'MET' if stable >= agree else f'only {stable} of {agree}'}")
    print()
    print("  Every E_n used carries a de la Vallee Poussin bracket certified in")
    print("  exact integer arithmetic; worst relative width over the rows used:")
    worst = max(float((f[n][1] - f[n][0]) / f[n][0]) for n in lo_ns + hi_ns)
    print(f"  {worst:.3e}")
    return 0


if __name__ == "__main__":
    sys.exit(main([a for a in sys.argv[1:] if not a.startswith("--")]))
