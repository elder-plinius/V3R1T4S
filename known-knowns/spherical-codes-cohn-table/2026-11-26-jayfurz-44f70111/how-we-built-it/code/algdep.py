#!/usr/bin/env python3
"""algdep.py: search for an integer polynomial of degree <= D that is very small at a real number c, 0 < c < 1,
given as a decimal string.

Method: lattice reduction (LLL, python-flint fmpz_mat.lll) of the rows (e_i | A_i), i = 0..D, where A_i is
2^P x^i rounded down (computed with guard bits), x is c or a fixed rational function of c (--transform) and
P = floor(p1 * log2(10)). The binary digits of the last
column are fed in chunks of --chunk bits and the matrix is reduced after each chunk, so that the numbers handled
stay small. The first D+1 entries of the shortest row after the last chunk are the coefficients of the candidate
polynomial; with a transform it is converted back exactly to a polynomial in c. The candidate is factored over Z
(FLINT) and one prime factor (in Z[x]) is returned: the one whose value at c is smallest.

Two modes.
--strict: c is cut to its first --p1 decimals before anything else. The transform, the lattice search and the
  choice of the factor see nothing but these decimals; every chunk is fed (no early stop). The remaining decimals
  of the input are used only afterwards, to evaluate the returned polynomial (fields *_at_holdout).
default (exploration): the search may stop early. It stops once the median row is --gap bits longer than a
  shortest row that has kept its size (within 2 bits) for 3 chunks AND the polynomial of that row, evaluated at
  the number handed to the lattice search (c, or y with a transform) cut to 5 decimals fewer than it has, is at
  least 300 digits smaller than the decimals fed so far can explain. This test
  is made only if the number handed to the lattice search (c, or y with a transform) has at least p1 + 405
  decimals; with fewer there is no early stop and every chunk is fed. In this mode the transform uses all decimals
  of the input, and the choice of the factor all but the last 5.

Output (one JSON line; with --out the same plus "poly" in the notation of the table's /plain file):
  deg_bound, p1_digits, chunk, delta, transform, strict, control_seed: the arguments
  bits_used, digits_fed          bits of the last column fed, and the same in decimal digits (rounded down)
  first_bits, median_bits        half the bit length of the squared Euclidean norm of the shortest / median row
  stable, early_stop             chunks for which the shortest row kept its size; whether the search stopped early
  raw_log10_at_p1, raw_log10_at_holdout   log10 of an upper bound of |q(c_k)| for the unfactored candidate q, with
                                 c_k = c cut to k decimals, k = p1_digits and k = holdout_digits
  holdout_digits                 decimals of the input minus 5
  factor_degrees                 [degree, multiplicity] of the prime factors of positive degree (in Z[x]) of the
                                 candidate; its integer content is not listed
  degree, height_digits          of the returned factor (height = largest absolute coefficient)
  log10_at_holdout               log10 of an upper bound of |p(c_k)| for the returned factor p, k = holdout_digits
  info_digits                    (degree + 1) * log10(2 * height + 1)
  lll_seconds                    wall-clock seconds from the start of the transform to the end of the lattice search

Usage: algdep.py refine.json --deg 120 --p1 4000 [--strict] [--transform eq] [--chunk 400] [--out result.json]
       (refine.json holds "c": the decimal string, written by refine.py)
"""
import sys, json, argparse, time, re, math
from flint import fmpz, fmpz_mat, fmpz_poly, arb, ctx


def parse_plain_poly(p):
    """Polynomial in the /plain notation, e.g. 3*x^3-9*x^2-3*x+1 -> list of int coefficients, low degree first."""
    p = p.replace(' ', '')
    coefs = {}
    for t in re.findall(r'[+-]?[^+-]+', p):
        m = re.fullmatch(r'([+-]?)(\d*)\*?(x(?:\^(\d+))?)?', t)
        if not m:
            raise ValueError(t)
        k = int(m.group(2)) if m.group(2) else 1
        if m.group(1) == '-':
            k = -k
        e = 0
        if m.group(3):
            e = int(m.group(4)) if m.group(4) else 1
        coefs[e] = coefs.get(e, 0) + k
    D = max(coefs)
    return [coefs.get(i, 0) for i in range(D + 1)]


def poly_to_plain(co):
    """Inverse of parse_plain_poly (same notation as /plain)."""
    out = ''
    for e in range(len(co) - 1, -1, -1):
        k = co[e]
        if k == 0:
            continue
        sign = '-' if k < 0 else '+'
        a = abs(k)
        if e == 0:
            term = str(a)
        else:
            xp = 'x' if e == 1 else 'x^%d' % e
            term = xp if a == 1 else '%d*%s' % (a, xp)
        out += (sign if (sign == '-' or out) else '') + term
    return out


def eval_log10(co, cstr, digits):
    """(log10 of an upper bound of |p(c_k)|, whether the ball for p(c_k) excludes 0), where c_k is the decimal string
    cut to k = `digits` decimals and p has the integer coefficients co (low degree first); ball arithmetic."""
    ctx.prec = int(digits * 3.3219280948873626) + 64
    x = arb(cstr[:digits + 2])
    s = arb(0)
    for k in reversed(co):
        s = s * x + int(k)
    if s.contains(0) and s.abs_upper() == 0:
        return float('-inf'), False
    up = s.abs_upper()
    return float(up.log() / arb(10).log()), bool(s.abs_lower() > 0)


def scaled_powers(cstr, p1_digits, D):
    """A_i = 2^P x^i rounded down, for i = 0..D, with x the decimal string cut to p1_digits decimals and
    P = floor(p1_digits * log2(10)); returns (list of A_i, P). Each power is computed from the previous one with
    guard bits and cut, so the last bit of A_i may differ from the exact floor."""
    P = int(p1_digits * 3.3219280948873626)
    guard = 64 + 2 * D.bit_length()
    ctx.prec = P + guard + 64
    x = arb(cstr[:p1_digits + 2])                       # "0." + p1 digits
    xi = int((x * (fmpz(1) << (P + guard))).floor().unique_fmpz())
    A = [1 << (P + guard)]
    for i in range(D):
        A.append((A[-1] * xi) >> (P + guard))
    return [a >> guard for a in A], P


def lll_gradual(A, P, chunk, log=None, stop_gap_bits=200, min_stable=3, delta=0.99, verify=None):
    """Feed the P bits of the numbers A_i in chunks to the rows (U | w), w = U . (top bits of A), applying LLL
    after every chunk. Returns (first D+1 entries of the shortest row, info). Early stop only if `verify` is given
    and accepts the shortest row (see the module text)."""
    n = len(A)
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    w = [0] * n
    told = [0] * n
    done = 0
    stable = 0
    last_first = None
    last_b0 = None
    t0 = time.time()
    while done < P:
        s = min(chunk, P - done)
        done += s
        tnew = [a >> (P - done) for a in A]
        dlt = [tn - (to << s) for tn, to in zip(tnew, told)]
        told = tnew
        w = [(w[i] << s) + sum(U[i][j] * dlt[j] for j in range(n)) for i in range(n)]
        M = fmpz_mat(n, n + 1, [x for i in range(n) for x in (U[i] + [w[i]])])
        M = M.lll(delta=(delta if done < P else 0.99))   # the last chunk is always reduced with delta 0.99
        rows = M.tolist()
        U = [[int(x) for x in r[:n]] for r in rows]
        w = [int(r[n]) for r in rows]
        norms = sorted((sum(x * x for x in U[i]) + w[i] * w[i], i) for i in range(n))
        b0 = norms[0][0].bit_length() / 2.0
        # median row size
        bmed = norms[n // 2][0].bit_length() / 2.0
        first = U[norms[0][1]]
        # "stable": the shortest row has kept its size (within 2 bits) since the previous chunk
        if last_b0 is not None and abs(b0 - last_b0) <= 2.0:
            stable += 1
        else:
            stable = 0
        last_b0 = b0
        last_first = first
        if log:
            log('bits %d/%d  first row %.1f bits  median row %.1f bits  stable %d  %.1fs'
                % (done, P, b0, bmed, stable, time.time() - t0))
        if stable >= min_stable and bmed - b0 > stop_gap_bits:
            # early stop only if the candidate also vanishes on the digits the search has not seen (verify)
            if verify is not None and verify(first, done):
                return first, dict(bits_used=done, first_bits=b0, median_bits=bmed, stable=stable, early_stop=True)
    return last_first, dict(bits_used=done, first_bits=b0, median_bits=bmed, stable=stable, early_stop=False)


def best_factor(co, cstr, digits):
    """Factor over Z (FLINT). Returns ((log10 bound, coefficients) of the prime factor of positive degree whose
    value at c cut to `digits` decimals is smallest, list of (degree, multiplicity) of all factors of positive
    degree; the integer content is not in the list)."""
    f = fmpz_poly([int(k) for k in co])
    content, facs = f.factor()
    best = None
    degs = []
    for g, e in facs:
        gc = [int(g[i]) for i in range(g.degree() + 1)]
        degs.append((g.degree(), e))
        if g.degree() == 0:
            continue
        lv, _ = eval_log10(gc, cstr, digits)
        if best is None or lv < best[0]:
            best = (lv, gc)
    return best, degs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('refine_json')
    ap.add_argument('--deg', type=int, required=True)
    ap.add_argument('--p1', type=int, required=True, help='the number handed to the lattice search (c, or y with a transform) is cut to this many decimals')
    ap.add_argument('--chunk', type=int, default=400, help='bits fed per LLL call')
    ap.add_argument('--out', help='write the result, with the polynomial, to this JSON file')
    ap.add_argument('--strict', action='store_true',
                    help='the search sees nothing but the first --p1 decimals of c: c is cut to --p1 decimals before '
                         'anything else (also before a transform), no early stop, all digits are fed; the digits '
                         'beyond --p1 are used only afterwards, to evaluate the result')
    ap.add_argument('--quiet', action='store_true', help='do not print one line per chunk')
    ap.add_argument('--transform', default='none',
                    help='none, tan2, eq, or four integers a,b,e,f: search for the polynomial of '
                         'y = (a c + b)/(e c + f) and convert it back exactly to a polynomial in c. '
                         'tan2 = -1,1,1,1 (y = (1-c)/(1+c)); eq = 2,0,1,1 (y = 2c/(1+c)). '
                         'y must lie strictly between 0 and 1.')
    ap.add_argument('--delta', type=float, default=0.99, help='LLL parameter delta for all chunks but the last')
    ap.add_argument('--gap', type=float, default=200.0, help='early stop: median row minus shortest row, in bits')
    ap.add_argument('--control', type=int, default=None,
                    help='control run: keep the first 13 decimals of c and replace all later decimals by '
                         'pseudo-random digits (Python random.Random with this seed)')
    a = ap.parse_args()
    J = json.load(open(a.refine_json))
    cstr = J['c']
    if a.control is not None:
        import random
        rnd = random.Random(a.control)
        cstr = cstr[:15] + ''.join(rnd.choice('0123456789') for _ in range(len(cstr) - 15))
    avail = len(cstr) - 2
    assert a.p1 <= avail, 'not enough digits'
    t0 = time.time()
    c_original = cstr
    mob = {'none': None, 'tan2': (-1, 1, 1, 1), 'eq': (2, 0, 1, 1)}.get(a.transform, a.transform)
    if isinstance(mob, str):
        mob = tuple(int(t) for t in mob.split(','))
        assert len(mob) == 4
    if a.strict:
        cstr = cstr[:2 + a.p1]            # "0." and p1 decimals: all the search will ever see
    if mob is not None:
        nd = len(cstr) - 2
        ctx.prec = int(nd * 3.3219280948873626) + 64
        cc = arb(cstr)
        # y computed from the decimals of c in hand (in strict mode only the first p1) and printed with 8 more digits
        ystr = ((mob[0] * cc + mob[1]) / (mob[2] * cc + mob[3])).str(nd + 8, radius=False)
        assert ystr.startswith('0.') and 'e' not in ystr
        cstr = ystr
        avail = len(cstr) - 2
    if a.strict:
        avail = len(cstr) - 2
    A, P = scaled_powers(cstr, min(a.p1, len(cstr) - 2), a.deg)
    log = (lambda s: None) if a.quiet else (lambda s: print(s, flush=True))
    def verify(first, bits_done):
        # holdout test for the early stop: the candidate must be at least 300 digits smaller at the full number
        # than the digits used so far can explain
        used_digits = int(bits_done / 3.3219280948873626)
        lv, _ = eval_log10(first, cstr, avail - 5)
        return lv < -(used_digits + 300)
    first, info = lll_gradual(A, P, a.chunk, log=log, delta=a.delta, stop_gap_bits=a.gap,
                              verify=verify if (avail - 5 >= a.p1 + 400 and not a.strict) else None)
    t1 = time.time()
    if a.strict or mob is not None:
        cstr = c_original
        avail = len(cstr) - 2
    if mob is not None:
        # q(y) with y = (a c + b)/(e c + f)  ->  p(c) = (e c + f)^D q((a c + b)/(e c + f)), exactly
        Dq = len(first) - 1
        num = fmpz_poly([mob[1], mob[0]]); den = fmpz_poly([mob[3], mob[2]])
        pc = fmpz_poly([0])
        for k, qk in enumerate(first):
            pc += int(qk) * num ** k * den ** (Dq - k)
        first = [int(pc[i]) for i in range(pc.degree() + 1)]
        cstr = c_original
        avail = len(cstr) - 2
    res = dict(deg_bound=a.deg, p1_digits=a.p1, digits_fed=int(info['bits_used'] / 3.3219280948873626),
               transform=a.transform, strict=a.strict,
               chunk=a.chunk, delta=a.delta, control_seed=a.control,
               lll_seconds=round(t1 - t0, 1), **info)
    hold = avail - 5
    lv_p1, _ = eval_log10(first, cstr, a.p1)
    lv_all, _ = eval_log10(first, cstr, hold)
    res.update(raw_log10_at_p1=lv_p1, raw_log10_at_holdout=lv_all, holdout_digits=hold)
    # choice of the factor: in strict mode from the first p1 decimals only
    best, degs = best_factor(first, cstr, a.p1 if a.strict else hold)
    res['factor_degrees'] = degs
    if best is not None:
        lv, gc = best
        lv, _ = eval_log10(gc, cstr, hold)
        if gc[-1] < 0:
            gc = [-k for k in gc]
        H = max(abs(k) for k in gc)
        res.update(poly=poly_to_plain(gc), degree=len(gc) - 1, height_digits=len(str(H)),
                   log10_at_holdout=lv,
                   info_digits=round((len(gc)) * math.log10(2 * H + 1), 1))
    print(json.dumps({k: v for k, v in res.items() if k != 'poly'}))
    if a.out:
        json.dump(res, open(a.out, 'w'), indent=1)


if __name__ == '__main__':
    main()
