#!/usr/bin/env python3
"""Standard-library (decimal) check of a quartic (z = 4) Feigenbaum-Cvitanovic fixed point and its
unstable eigenfunction, from Chebyshev coefficients, at about 1300 digits.

Definitions (written from the standard setting; g is the fixed point with g(0) = 1 and a quartic maximum):
  g(x) = phi(x^4),  phi(u) = 1 + u * S(u),  S(u) = sum_k c_k T_k(2u - 1)      [c = c_coeffs]
  fixed-point equation   g(x) = alpha * g( g(x / alpha) ),  alpha = 1 / g(1) = 1 / phi(1)
  in the variable u = x^4, with p1 = phi(1), w = p1^4 * u, y = phi(w), v = y^4:
        phi(u) * p1 = phi(v)
  linearised operator   delta * h(x) = alpha * [ g'(g(x/alpha)) h(x/alpha) + h(g(x/alpha)) ],  h(x) = psi(x^4),
  psi(u) = sum_k b_k T_k(2u - 1)                                              [b = b_coeffs]
  in u:   delta * psi(u) = (1 / p1) * [ psi(v) + 4 * phi'(v) * y^3 * psi(w) ]
All arithmetic is decimal.Decimal with 1300 significant digits (the printed residuals are far above
the rounding level 1e-1290, so they are the equation residuals, not arithmetic noise).

Agreement of the two resolutions (N1 = 1070 and N2 = 1100 coefficients) is reported under two named metrics, for
alpha_4 and for delta_4, both for the two values stored in the object (alpha_4_N1, alpha_4_N2, delta_4_N1,
delta_4_N2) and for the two values recomputed here from the coefficients:
  shared_prefix_decimals  the number of leading decimal places (after the decimal point) that are digit for digit
                          the same in the two values; the first differing decimal place is this number plus one
  gap_decimals            floor(-log10 |value_N1 - value_N2|); this is the size of the gap, not a count of shared
                          digits
and one further fact, rounded_equal_places: the two values are equal when rounded to k decimal places for every
k up to this number, and differ when rounded to one place more.
The measured counts are tested against EXPECTED below (the counts of the supplied object); any other count is a
FAIL.  With a fourth argument, the leading terms of an extract of the OEIS A195102 table that equal |alpha_4| are
counted and tested against EXPECTED_TABLE_TERMS in the same way.

usage: z4_check.py OBJECT_JSON [THURLBY_EXCERPT OEIS_DATA_FILE [OEIS_TABLE_EXTRACT]]
"""
import sys, json, time, re
from decimal import Decimal, getcontext, ROUND_DOWN, ROUND_HALF_EVEN

getcontext().prec = 1300
D = Decimal

# The counts of the supplied object (whole-file sha256 2fd7595e...0ecd1ca6).  They are the same for the two stored
# values and for the two values recomputed from the coefficients.  A measured count that differs from these makes
# the checker fail.
EXPECTED = {
    'alpha_4': {'shared_prefix_decimals': 1085, 'gap_decimals': 1085, 'rounded_equal_places': 1085},
    'delta_4': {'shared_prefix_decimals': 1082, 'gap_decimals': 1084, 'rounded_equal_places': 1084},
}
# Leading terms of the OEIS A195102 table (a(1) is the integer part of |alpha_4|) that equal |alpha_4| of this
# object.  'stored': the strings alpha_4_N1 and alpha_4_N2 (1101 digits each, so 1101 means every stored digit);
# 'recomputed': 1 / phi(1) from the coefficients, compared on as many digits as the extract has terms.
EXPECTED_TABLE_TERMS = {'stored': {'N1': 1086, 'N2': 1101}, 'recomputed': {'N1': 1086, 'N2': 1100}}
CMP_DECIMALS = 1250   # decimals of a recomputed value used in digit comparisons (the arithmetic carries 1300 digits)


def cheb_eval(coef, s):
    """sum_k coef[k] T_k(s) by Clenshaw's recurrence"""
    b1 = D(0)
    b2 = D(0)
    two_s = 2 * s
    for k in range(len(coef) - 1, 0, -1):
        b1, b2 = coef[k] + two_s * b1 - b2, b1
    return coef[0] + s * b1 - b2


def cheb_deriv_coeffs(coef):
    """coefficients of d/ds sum coef[k] T_k(s) in the basis T_j (j = 0 .. n-2)"""
    n = len(coef)
    d = [D(0)] * (n + 1)
    for k in range(n - 1, 0, -1):
        d[k - 1] = d[k + 1] + 2 * k * coef[k]
    d[0] = d[0] / 2
    return d[:n - 1]


def make(c):
    dc = cheb_deriv_coeffs(c)

    def S(u):
        return cheb_eval(c, 2 * u - 1)

    def dS(u):
        return 2 * cheb_eval(dc, 2 * u - 1)

    def phi(u):
        return 1 + u * S(u)

    def dphi(u):
        return S(u) + u * dS(u)

    return S, phi, dphi


def gap_decimals(a, b):
    """floor(-log10 |a - b|): the size of the gap between a and b.  It is not a count of shared leading digits."""
    d = abs(a - b)
    if d == 0:
        return 99999
    return int((-d.log10()).to_integral_value(rounding='ROUND_FLOOR'))


def decimal_string(x, places):
    """|x| written with exactly `places` decimals, truncated (never rounded)"""
    return format(abs(x).quantize(D(1).scaleb(-places), rounding=ROUND_DOWN), 'f')


def shared_prefix_decimals(sa, sb):
    """sa, sb: decimal strings 'i.ddd'.  Returns (k, n): the first k decimal places (after the decimal point) are
    digit for digit the same, out of the n decimal places that both strings have; k is 0 if the integer parts differ."""
    ia, fa = sa.split('.')
    ib, fb = sb.split('.')
    n = min(len(fa), len(fb))
    k = 0
    while ia == ib and k < n and fa[k] == fb[k]:
        k += 1
    return k, n


def rounded_equal_places(a, b, upto):
    """the largest K <= upto such that a and b are equal when rounded (half to even) to k decimal places for every
    k = 1 .. K"""
    k = 0
    while k < upto:
        q = D(1).scaleb(-(k + 1))
        if a.quantize(q, rounding=ROUND_HALF_EVEN) != b.quantize(q, rounding=ROUND_HALF_EVEN):
            break
        k += 1
    return k


def agreement(name, source, sa, sb, a, b, upto):
    """both metrics and the rounding fact for one pair of values a, b (sa, sb: their truncated decimal strings);
    prints one line and returns the three counts"""
    pre, n = shared_prefix_decimals(sa, sb)
    gap = gap_decimals(a, b)
    rnd = rounded_equal_places(a, b, upto)
    first = ('first differing decimal: %d' % (pre + 1)) if pre < n else ('no difference in the %d decimals compared' % n)
    size = ('|N1 - N2| ~ 1e%d' % exp10(a - b)) if a != b else '|N1 - N2| = 0'
    print("%s, values %s: shared_prefix_decimals %d (%s); gap_decimals %d (%s); rounded_equal_places %d"
          % (name, source, pre, first, gap, size, rnd))
    return {'shared_prefix_decimals': pre, 'gap_decimals': gap, 'rounded_equal_places': rnd}


def leading_equal(s, t):
    """number of leading characters that are the same in s and t"""
    k = 0
    while k < len(s) and k < len(t) and s[k] == t[k]:
        k += 1
    return k


def read_table_extract(path):
    """the digits of an OEIS b-file extract as one string: lines 'n a(n)' with n = 1, 2, 3, ... and one digit each;
    empty lines and lines that start with # are skipped.  Any other line raises ValueError."""
    digs = []
    for ln, line in enumerate(open(path, encoding='ascii').read().split('\n'), 1):
        if not line.strip() or line.startswith('#'):
            continue
        parts = line.split()
        if len(parts) != 2 or parts[0] != str(len(digs) + 1) or len(parts[1]) != 1 or parts[1] not in '0123456789':
            raise ValueError('line %d is not "n a(n)" with n = %d and one digit' % (ln, len(digs) + 1))
        digs.append(parts[1])
    if len(digs) < 2:
        raise ValueError('fewer than 2 terms')
    return ''.join(digs)


def exp10(x):
    """floor of log10 |x| as an integer (x != 0)"""
    return int(abs(x).log10().to_integral_value(rounding='ROUND_FLOOR'))


def main():
    t0 = time.time()
    obj = json.load(open(sys.argv[1]))
    U = [D(k) / 31 for k in range(1, 31)] + [D(1) / 1000003]   # 31 test points in (0, 1)
    res = {}
    for tag in ('N1', 'N2'):
        c = [D(s) for s in obj['c_coeffs_' + tag]]
        b = [D(s) for s in obj['b_coeffs_' + tag]]
        _, phi, dphi = make(c)
        psi = lambda u, b=b: cheb_eval(b, 2 * u - 1)
        p1 = phi(D(1))
        alpha = 1 / p1
        r_fp = []
        for u in U:
            w = p1 ** 4 * u
            y = phi(w)
            v = y ** 4
            r_fp.append(phi(u) * p1 - phi(v))
        nums = []
        for u in U:
            w = p1 ** 4 * u
            y = phi(w)
            v = y ** 4
            nums.append(((psi(v) + 4 * dphi(v) * y ** 3 * psi(w)) / p1, psi(u)))
        i0 = 9    # u = 10/31, where psi is far from zero
        d0 = nums[i0][0] / nums[i0][1]
        deltas = [d0]
        r_eig = [nm - d0 * pu for nm, pu in nums]
        res[tag] = dict(n=len(c), alpha=alpha, r_fp=r_fp, deltas=deltas, r_eig=r_eig, psi0=psi(D(0)))
        print("== resolution %s: %d Chebyshev coefficients for phi, %d for psi" % (tag, len(c), len(b)))
        print("alpha = 1/phi(1) = %s" % format(alpha, '.70f'))
        print("fixed-point residuals phi(u)*phi(1) - phi(v) at %d points: largest in absolute value %s" % (len(U), format(max(r_fp, key=abs), '.3e')))
        print("delta from the eigen-equation at u = 10/31: %s" % format(d0, '.60f'))
        print("eigen-equation residuals (L psi)(u) - delta psi(u) at the same %d points: largest in absolute value %s" % (len(U), format(max(r_eig, key=abs), '.3e')))
        print("  psi(0) = %s ; largest |psi(u)| at the test points %s" % (format(res[tag]['psi0'], '.20f'), format(max(abs(pu) for _, pu in nums), '.3f')))
        res[tag]['spread'] = max(abs(r) for r in r_eig)
    a1, a2 = res['N1']['alpha'], res['N2']['alpha']
    d1, d2 = res['N1']['deltas'][0], res['N2']['deltas'][0]
    dec_a = gap_decimals(a1, a2)
    dec_d = gap_decimals(d1, d2)
    print("== the two resolutions (%d and %d coefficients; the larger is %.2f %% bigger): agreement under two named metrics" % (res['N1']['n'], res['N2']['n'], 100.0 * (res['N2']['n'] - res['N1']['n']) / res['N1']['n']))
    print("metric shared_prefix_decimals: the number of leading decimal places (after the decimal point) that are digit for digit the same in the two values")
    print("metric gap_decimals: floor(-log10 |value_N1 - value_N2|)")
    print("fact rounded_equal_places: the two values are equal when rounded to k decimal places for every k up to this number, and differ when rounded to one place more")
    measured = {}
    for name, x1, x2 in (('alpha_4', a1, a2), ('delta_4', d1, d2)):
        s1, s2 = obj[name + '_N1'], obj[name + '_N2']
        stored_places = min(len(s1.split('.')[1]), len(s2.split('.')[1]))
        measured[(name, 'stored')] = agreement(name, 'stored in the object', s1, s2, D(s1), D(s2), stored_places - 1)
        measured[(name, 'recomputed')] = agreement(name, 'recomputed from the coefficients', decimal_string(x1, CMP_DECIMALS), decimal_string(x2, CMP_DECIMALS), abs(x1), abs(x2), CMP_DECIMALS)
    claimed_a, claimed_d = obj['agreeing_decimals_alpha_4'], obj['agreeing_decimals_delta_4']
    for tag in ('N1', 'N2'):
        pa = D(obj['alpha_4_' + tag]); pd = D(obj['delta_4_' + tag])
        print("printed alpha_4_%s (%d decimals) vs computed |alpha|: agree to 1e%d; printed delta_4_%s vs computed delta: agree to 1e%d" % (tag, len(obj['alpha_4_' + tag].split('.')[1]), exp10(pa - abs(res[tag]['alpha'])), tag, exp10(pd - res[tag]['deltas'][0])))
    ok = True
    # conditions of the checker (thresholds are the contributor's stated decimal counts)
    worst_fp = max(exp10(r) for t in res for r in res[t]['r_fp'])
    worst_sp = max(exp10(res[t]['spread']) for t in res)
    print("worst fixed-point residual over both resolutions ~ 1e%d; worst eigen-equation residual ~ 1e%d" % (worst_fp, worst_sp))
    ok &= worst_fp < -(claimed_a + 5) and worst_sp < -(claimed_d + 5)
    ok &= (dec_a >= claimed_a) and (dec_d >= claimed_d)
    ok &= abs(res['N1']['psi0'] - 1) < D(10) ** -50
    ok &= res['N2']['n'] >= 1.02 * res['N1']['n']
    print("counts stated in the object (agreeing_decimals_alpha_4, agreeing_decimals_delta_4): %d, %d; recomputed values: gap_decimals %d, %d; shared_prefix_decimals %d, %d"
          % (claimed_a, claimed_d, dec_a, dec_d, measured[('alpha_4', 'recomputed')]['shared_prefix_decimals'], measured[('delta_4', 'recomputed')]['shared_prefix_decimals']))
    # both metrics (and the rounding fact) against the expected counts, for the stored and for the recomputed pair
    bad = []
    for name in ('alpha_4', 'delta_4'):
        for src in ('stored', 'recomputed'):
            for metric in ('shared_prefix_decimals', 'gap_decimals', 'rounded_equal_places'):
                if measured[(name, src)][metric] != EXPECTED[name][metric]:
                    bad.append('%s %s %s: measured %d, expected %d' % (name, src, metric, measured[(name, src)][metric], EXPECTED[name][metric]))
    ea, ed = EXPECTED['alpha_4'], EXPECTED['delta_4']
    print("expected counts (alpha_4: shared_prefix_decimals %d, gap_decimals %d, rounded_equal_places %d; delta_4: %d, %d, %d), tested on the stored and on the recomputed values: %s"
          % (ea['shared_prefix_decimals'], ea['gap_decimals'], ea['rounded_equal_places'], ed['shared_prefix_decimals'], ed['gap_decimals'], ed['rounded_equal_places'],
             'all 12 counts as expected' if not bad else 'MISMATCH: ' + '; '.join(bad)))
    ok &= not bad
    low = min(m[k] for m in measured.values() for k in ('shared_prefix_decimals', 'gap_decimals'))
    print("smallest count under either metric: %d (the p2 threshold is 1000 decimals)" % low)
    ok &= low >= 1000
    # comparison with published values (data files in table-record)
    if len(sys.argv) > 3:
        th = open(sys.argv[2]).read()
        for name, key, val in (('alpha_4', 'α4', abs(a1)), ('delta_4', 'δ4', d1)):
            m = re.search(key + r' = [+-]?(\d)\.(.*?)(?:\n\s*\n|\.\s*\.\s*\.)', th, re.S)
            digs = m.group(1) + '.' + re.sub(r'[^0-9]', '', m.group(2))
            pub = D(digs)
            n = len(digs) - 2
            ours = format(val, '.%df' % (n + 20))[:len(digs)]   # truncated, not rounded
            same = 0
            while same < len(digs) and digs[same] == ours[same]:
                same += 1
            print("Thurlby thesis table 4.6, %s: %d decimals transcribed; leading characters equal to this computation: %d of %d" % (name, n, same, len(digs)))
            ok &= (same == len(digs))
        oe = open(sys.argv[3]).read()
        m = re.search(r'data: ([0-9,]+)', oe)
        od = m.group(1).replace(',', '')
        ours = format(abs(a1), '.80f').replace('.', '')
        same = 0
        while same < len(od) and od[same] == ours[same]:
            same += 1
        print("OEIS A195102 data field as saved on 2026-10-19: %d digits, leading digits equal to |alpha_4| of this computation: %d" % (len(od), same))
        ok &= (same == len(od))
    # current comparison: leading terms of the OEIS A195102 table extract (fetched 2026-12-21) equal to |alpha_4|
    if len(sys.argv) > 4:
        try:
            tab = read_table_extract(sys.argv[4])
        except (ValueError, OSError) as e:
            print("OEIS A195102 table extract: cannot be read (%s)" % e)
            tab = None
            ok = False
        if tab is not None:
            print("OEIS A195102 table extract as fetched on 2026-12-21: %d terms read; a(1) is the integer part of |alpha_4|" % len(tab))
            got = {'stored': {}, 'recomputed': {}}
            for tag in ('N1', 'N2'):
                for src, what, digs in (
                        ('stored', 'stored alpha_4_%s' % tag, obj['alpha_4_' + tag].replace('.', '')),
                        ('recomputed', '|alpha| recomputed from the %s coefficients' % tag,
                         decimal_string(res[tag]['alpha'], min(len(tab) - 1, CMP_DECIMALS)).replace('.', ''))):
                    m = leading_equal(digs, tab)
                    got[src][tag] = m
                    if m < len(digs) and m < len(tab):
                        tail = 'first mismatch at term %d: %s here, %s in the table' % (m + 1, digs[m], tab[m])
                    elif m == len(digs):
                        tail = 'every stored digit' if src == 'stored' else 'every digit compared'
                    else:
                        tail = 'every term of the extract'
                    print("  %s (%d digits compared, counting the integer part): leading table terms equal: %d (%s)" % (what, len(digs), m, tail))
            et = EXPECTED_TABLE_TERMS
            print("expected matched terms (stored N1 %d, N2 %d; recomputed N1 %d, N2 %d): %s"
                  % (et['stored']['N1'], et['stored']['N2'], et['recomputed']['N1'], et['recomputed']['N2'],
                     'as expected' if got == et else 'MISMATCH'))
            ok &= (got == et)
    print("alpha_4 = -%s..." % format(abs(a1), '.60f'))
    print("delta_4 = +%s..." % format(d1, '.60f'))
    print("elapsed %.1f s" % (time.time() - t0))
    print("RESULT %s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
