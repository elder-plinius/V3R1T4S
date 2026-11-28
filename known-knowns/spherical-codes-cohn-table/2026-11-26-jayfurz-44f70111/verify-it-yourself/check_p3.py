#!/usr/bin/env python3
"""check_p3.py: independent check of an exact-angle certificate for one row of the spherical-codes table.

Written from the definition; uses only mpmath and the Python standard library (no python-flint) and imports
nothing from the search tools refine.py / algdep.py.

Definition: N unit vectors x_1..x_N in R^d. The cosine of the minimal angle is c = max_{i<j} <x_i, x_j>.
Contact pairs: the pairs {i,j} with <x_i,x_j> = c. Contact system in the unknowns (x_1..x_N, c):
<x_i,x_i> = 1 for all i in the system, <x_i,x_j> = c for all contact pairs. Points in no contact pair are
"rattlers"; they are not part of the system.

Package version: --plain, --index and --posted are optional; without them T1 and T2c are not checked and T3 uses
--table-value (the package does not carry the table's pages or the posted coordinates).

Inputs (file arguments, see --help): the saved table files, the posted coordinates, the refined configuration
(decimal strings), the contact pairs, the cosine c* (decimal string) and the polynomial (plain-table notation).

Checks (T1..T6):
 T1  table row: present in plain.txt, polynomial column empty; the index row has no star, shows no polynomial
     (neither a <math> formula nor the words "Minimal polynomial" in its reference cell), and its reference text
     does not contain "needs more optimization". (With --listed the row must instead list a
     polynomial identical to the one given: used for calibration rows.)
 T2  every equation of the contact system holds to 10^-(P2-10) at the saved configuration; the contact pairs
     given are exactly the pairs within 1e-8 of the maximum; every other pair is below c* - 1e-8; for every
     pair of points that are both in a contact pair, the inner product in the saved configuration equals the one in
     the posted coordinates (normalised) to 1e-9 (pairs with a rattler are not compared).
 T3  |t - c*| <= 1e-12 for the table's 12-decimal value t.
 T4  (numerical here, 30 digits; the ball-arithmetic determinant is in refine.py) the Jacobian of the contact system
     with respect to all coordinates of the points of the system and c (no gauge) has exactly
     N' d - d(d-1)/2 + 1 singular values above 1e-12 of the largest (N' = points of the system), so its kernel is
     no larger than the d(d-1)/2 rotations; the smallest of these singular values is reported with the largest.
     (The count shows this only when the points of the system span at least d - 1 dimensions. For d = 3 that
     holds whenever c* lies strictly between -1 and 1: the two points of a contact pair are then not parallel.)
 T5  the polynomial is primitive, has a positive leading coefficient, has no proper factor over Q (proved here by
     factor-degree patterns modulo primes: no proper subset sum of degrees is common to all primes tried), and
     delta = |p(c*)| / |p'(c*)| <= 10^-(P2-20).
 T6  E = (P2 - 20) - 12 - log10(2 D) - (D + 1) log10(2 H + 1) >= 1000.
P2 is the number of decimals of c* in cosine.txt (the configuration must have at least as many).
Exit status 0 and a last line "CHECK_P3: PASS" only if every check passes.
"""
import sys, os, re, html, argparse, math, itertools
from mpmath import mp, mpf, matrix, svd_r

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)      # Python >= 3.11 refuses long decimal strings otherwise


def parse_poly(p):
    """Coefficients (low degree first) of a polynomial written like 3*x^3-9*x^2-3*x+1. A character scanner:
    optional sign, optional digits, optional '*', optional 'x', optional '^' and digits; repeated to the end."""
    text = ''.join(p.split())
    coefs = {}
    i, n = 0, len(text)
    while i < n:
        sign = 1
        if text[i] in '+-':
            sign = -1 if text[i] == '-' else 1
            i += 1
        j = i
        while j < n and text[j].isdigit():
            j += 1
        had_digits = j > i
        number = int(text[i:j]) if had_digits else 1
        i = j
        if i < n and text[i] == '*':
            i += 1
        had_x = False
        power = 0
        if i < n and text[i] == 'x':
            had_x = True
            i += 1
            power = 1
            if i < n and text[i] == '^':
                i += 1
                j = i
                while j < n and text[j].isdigit():
                    j += 1
                if j == i:
                    raise ValueError('exponent missing at position %d' % i)
                power = int(text[i:j])
                i = j
        if not had_digits and not had_x:
            raise ValueError('empty term at position %d' % i)
        if i < n and text[i] not in '+-':
            raise ValueError('unexpected character %r at position %d' % (text[i], i))
        coefs[power] = coefs.get(power, 0) + sign * number
    degree = max(coefs)
    return [coefs.get(k, 0) for k in range(degree + 1)]


# ---------- polynomial arithmetic modulo a prime (coefficient lists, low degree first)
def ptrim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return ptrim(r)


def pmod(a, m, p):
    a = a[:]
    inv = pow(m[-1], p - 2, p)
    dm = len(m) - 1
    while len(a) - 1 >= dm and a:
        q = a[-1] * inv % p
        sh = len(a) - 1 - dm
        if q:
            for i, y in enumerate(m):
                a[sh + i] = (a[sh + i] - q * y) % p
        ptrim(a)
    return a


def pgcd(a, b, p):
    a, b = a[:], b[:]
    while b:
        a, b = b, pmod(a, b, p)
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [x * inv % p for x in a]
    return a


def pdivexact(a, b, p):
    a = a[:]
    inv = pow(b[-1], p - 2, p)
    q = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        k = a[-1] * inv % p
        sh = len(a) - len(b)
        q[sh] = k
        for i, y in enumerate(b):
            a[sh + i] = (a[sh + i] - k * y) % p
        ptrim(a)
    assert not a
    return ptrim(q)


def ppowmod(base, e, m, p):
    r = [1]
    b = pmod(base, m, p)
    while e:
        if e & 1:
            r = pmod(pmul(r, b, p), m, p)
        b = pmod(pmul(b, b, p), m, p)
        e >>= 1
    return r


def factor_degrees_mod(co, p):
    """Degrees of the prime factors of the polynomial modulo p (None if p divides the leading coefficient or
    the reduction is not squarefree). Distinct-degree factorisation."""
    f = ptrim([c % p for c in co])
    if len(f) - 1 != len(co) - 1:
        return None
    df = ptrim([(i * c) % p for i, c in enumerate(f)][1:])
    if len(pgcd(f, df, p)) != 1:
        return None
    degs = []
    x = [0, 1]
    h = x[:]
    k = 0
    while len(f) - 1 >= 2 * (k + 1):
        k += 1
        h = ppowmod(h, p, f, p)
        hx = h[:] + [0] * max(0, 2 - len(h))
        hx[1] = (hx[1] - 1) % p
        g = pgcd(f, ptrim(hx), p)
        if len(g) > 1:
            degs += [k] * ((len(g) - 1) // k)
            f = pdivexact(f, g, p)
            h = pmod(h, f, p)
    if len(f) > 1:
        degs.append(len(f) - 1)
    return sorted(degs)


def subset_sums(degs):
    s = 1
    for d in degs:
        s |= s << d
    return s


def no_proper_factor_by_mod_patterns(co, max_primes=60):
    """True if the factor-degree patterns modulo primes leave no possible degree for a proper factor over Q."""
    D = len(co) - 1
    common = (1 << (D + 1)) - 1
    used = []
    p = 2
    tried = 0
    while tried < max_primes:
        p += 1
        while any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)):
            p += 1
        if p < 50:
            continue
        degs = factor_degrees_mod(co, p)
        if degs is None:
            continue
        tried += 1
        common &= subset_sums(degs)
        used.append((p, degs))
        if common == (1 | (1 << D)):
            return True, used
    return False, used


def read_matrix(path):
    rows = []
    for line in open(path):
        line = line.strip()
        if line:
            rows.append(line.replace(',', ' ').split())
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--d', type=int, required=True)
    ap.add_argument('--N', type=int, required=True)
    ap.add_argument('--plain', help='saved /plain file (optional in the package version)')
    ap.add_argument('--index', help='saved index page (optional in the package version)')
    ap.add_argument('--posted', help='posted coordinates of the row (optional in the package version)')
    ap.add_argument('--table-value', help='the 12-decimal table value, used for T3 when --plain is not given')
    ap.add_argument('--config', required=True, help='refined configuration, decimal strings')
    ap.add_argument('--contacts', required=True, help='contact pairs "i j" (0-based, i<j), one per line')
    ap.add_argument('--cosine', required=True, help='c* as a decimal string')
    ap.add_argument('--poly', required=True, help='polynomial in the notation of /plain')
    ap.add_argument('--listed', action='store_true', help='calibration: the row must list this very polynomial')
    a = ap.parse_args()
    ok = True

    def report(name, passed, text):
        nonlocal ok
        ok = ok and passed
        print('%s %s: %s' % ('ok  ' if passed else 'FAIL', name, text), flush=True)

    d, N = a.d, a.N
    # ---- T1 table row
    prow = None
    for line in (open(a.plain, encoding='utf-8') if a.plain else []):
        q = line.strip().split(',', 3)
        if len(q) >= 3 and int(q[0]) == d and int(q[1]) == N:
            prow = q
    polytxt = open(a.poly).read().strip()
    co = parse_poly(polytxt)
    if a.plain is None:
        print('--   T1: not checked here (the table files are not part of the package; see the-record-we-beat/)')
        t_str = a.table_value
    elif prow is None:
        report('T1', False, 'row (%d,%d) not in the saved /plain' % (d, N))
        t_str = None
    else:
        t_str = prow[2]
        listed = prow[3] if len(prow) > 3 else ''
        src = open(a.index, encoding='utf-8').read()
        m = re.search(r'<tr id="%d-%d">(.*?)</tr>' % (d, N), src, flags=re.S)
        if not m:
            report('T1', False, 'row not on the saved index page')
        else:
            tr = m.group(1)
            tds = re.findall(r'<td>(.*?)</td>', tr, flags=re.S)
            star = '&ast;' in tds[1]
            has_math = ('<math' in tds[3]) or ('Minimal polynomial' in tds[3])
            reftxt = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<math>.*?</math>', ' ', tds[3], flags=re.S)))
            label = 'needs more optimization' in reftxt
            cos_index = re.sub(r'<[^>]+>', '', tds[2]).strip()
            if a.listed:
                report('T1(listed)', listed != '' and parse_poly(listed) == co,
                       'the row lists a polynomial identical to the one given: %s' % (listed != '' and parse_poly(listed) == co))
            else:
                report('T1', listed == '' and not star and not has_math and not label and cos_index == t_str,
                       'plain polynomial column empty: %s; star: %s; polynomial on index: %s; label "needs more '
                       'optimization": %s; index cosine %s, plain cosine %s' % (listed == '', star, has_math, label,
                                                                                 cos_index, t_str))
    # ---- load numbers
    cstr = open(a.cosine).read().strip()
    P2 = len(cstr.split('.')[1])
    mp.dps = P2 + 40
    cstar = mpf(cstr)
    X = [[mpf(t) for t in row] for row in read_matrix(a.config)]
    # decimals per coordinate; coordinates written as exactly 0 (the gauge) are exact and not counted
    digs = min(len(t.split('.')[1]) if '.' in t else 0 for row in read_matrix(a.config) for t in row
               if t.strip('-0.') != '')
    report('files', len(X) == N and all(len(r) == d for r in X) and digs >= P2,
           'configuration has %d points in dimension %d, at least %d decimals per coordinate (%d coordinates are written '
           'as exactly 0 and not counted); c* has %d decimals (P2)'
           % (len(X), len(X[0]), digs, sum(1 for row in read_matrix(a.config) for t in row if t.strip('-0.') == ''), P2))
    pairs = [tuple(int(t) for t in line.split()) for line in open(a.contacts) if line.strip()]
    pset = set(pairs)
    # ---- T2 contact system
    tol = mpf(10) ** (-(P2 - 10))
    worst_norm = max(abs(sum(x * x for x in X[i]) - 1) for i in range(N))
    indeg = [0] * N
    for i, j in pairs:
        indeg[i] += 1
        indeg[j] += 1
    rattlers = [i for i in range(N) if indeg[i] == 0]
    worst_contact = mpf(0)
    max_noncontact = mpf(-2)
    near = 0
    for i in range(N):
        for j in range(i + 1, N):
            g = sum(X[i][k] * X[j][k] for k in range(d))
            if (i, j) in pset:
                worst_contact = max(worst_contact, abs(g - cstar))
            else:
                max_noncontact = max(max_noncontact, g)
                if g > cstar - mpf('1e-8'):
                    near += 1
    report('T2a', worst_norm < tol and worst_contact < tol,
           'largest | |x_i|^2 - 1 | = 10^%.1f, largest | <x_i,x_j> - c* | over %d contact pairs = 10^%.1f, tolerance 10^-%d'
           % (float(mp.log10(worst_norm)) if worst_norm else -1e9,
              len(pairs), float(mp.log10(worst_contact)) if worst_contact else -1e9, P2 - 10))
    report('T2b', near == 0 and max_noncontact < cstar - mpf('1e-8'),
           'non-contact pairs: largest inner product is c* - %s (must be more than 1e-8 below c*); rattlers: %s'
           % (mp.nstr(cstar - max_noncontact, 8), rattlers))
    posted = [[mpf(t) for t in row] for row in read_matrix(a.posted)] if a.posted else None
    if posted is None:
        print('--   T2c: not checked here (the posted coordinates are not part of the package)')
    else:
      posted = [[x / mp.sqrt(sum(y * y for y in r)) for x in r] for r in posted]
      gd = mpf(0)
      for i in range(N):
        if i in rattlers:
            continue
        for j in range(i + 1, N):
            if j in rattlers:
                continue
            g1 = sum(X[i][k] * X[j][k] for k in range(d))
            g2 = sum(posted[i][k] * posted[j][k] for k in range(d))
            gd = max(gd, abs(g1 - g2))
      report('T2c', gd < mpf('1e-9'), 'largest difference of Gram entries, saved configuration against posted '
                                      'coordinates (non-rattlers): %s' % mp.nstr(gd, 5))
    # ---- T3 table match
    if t_str is not None:
        t = mpf(t_str)
        report('T3', abs(t - cstar) <= mpf('1e-12'), 'table %s, c* = %s, t - c* = %s'
               % (t_str, mp.nstr(cstar, 25), mp.nstr(t - cstar, 5)))
    # ---- T4 rank (numerical)
    sysp = [i for i in range(N) if i not in rattlers]
    pos = {p_: k for k, p_ in enumerate(sysp)}
    Ns = len(sysp)
    mp.dps = 30
    cols = Ns * d + 1
    rows_ = Ns + len(pairs)
    J = matrix(rows_, cols)
    for i in sysp:
        for k in range(d):
            J[pos[i], pos[i] * d + k] = 2 * X[i][k]
    for r, (i, j) in enumerate(pairs):
        for k in range(d):
            J[Ns + r, pos[i] * d + k] = X[j][k]
            J[Ns + r, pos[j] * d + k] = X[i][k]
        J[Ns + r, cols - 1] = -1
    S = svd_r(J, compute_uv=False)
    sv = sorted([S[i] for i in range(len(S))], reverse=True)
    n_free = Ns * d - d * (d - 1) // 2 + 1
    # rotations give exactly d(d-1)/2 zero singular values when the points span at least d - 1 dimensions;
    # rigid means no further ones
    need = n_free
    big = [s for s in sv if s > mpf('1e-12') * sv[0]]
    report('T4', len(big) == need and rows_ >= need,
           'Jacobian %d x %d: %d singular values above 1e-12 of the largest (needed for rigidity: %d = %d*%d - %d + 1); '
           'smallest of them %s, largest %s; next one %s'
           % (rows_, cols, len(big), need, Ns, d, d * (d - 1) // 2, mp.nstr(big[-1], 5), mp.nstr(sv[0], 5),
              mp.nstr(sv[len(big)], 5) if len(sv) > len(big) else 'none'))
    # ---- T5 polynomial
    mp.dps = P2 + 40
    D = len(co) - 1
    H = max(abs(k) for k in co)
    g = 0
    for k in co:
        g = math.gcd(g, abs(k))
    irr, used = no_proper_factor_by_mod_patterns(co)
    report('T5a', g == 1 and co[-1] > 0 and irr,
           'degree %d, height has %d digits, content %d, leading coefficient positive: %s, no proper factor over Q by '
           'factor degrees modulo %d primes (last prime %d): %s'
           % (D, len(str(H)), g, co[-1] > 0, len(used), used[-1][0] if used else 0, irr))
    val = mpf(0)
    der = mpf(0)
    for k in reversed(co):
        der = der * cstar + val
        val = val * cstar + k
    delta = abs(val) / abs(der) if der != 0 else mpf('inf')
    lg = float(mp.log10(delta)) if delta != 0 else -1e9
    report('T5b', lg <= -(P2 - 20), '|p(c*)| = 10^%.1f, |p\'(c*)| = 10^%.1f, delta = 10^%.1f (must be at most 10^-%d)'
           % (float(mp.log10(abs(val))) if val != 0 else -1e9, float(mp.log10(abs(der))), lg, P2 - 20))
    # ---- T6 excess
    E = (P2 - 20) - 12 - math.log10(2 * D) - (D + 1) * math.log10(2 * H + 1)
    report('T6', E >= 1000, 'E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = %.1f with P2 = %d, D = %d' % (E, P2, D))
    print('CHECK_P3: %s' % ('PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
