#!/usr/bin/env python3
"""flint_check.py: second look at the polynomial with FLINT (python-flint). It imports nothing from the other
scripts; its parser uses the same two regular expressions as the parser in algdep.py.

Reads result/polynomial.txt (a polynomial p in the notation of the table's /plain file, variable x = c) and
result/cosine.txt (c* as a decimal string with P2 decimals). Prints:
  - degree D and number of decimal digits of the height H (largest absolute coefficient);
  - the exact factorisation pattern over Z (FLINT): p is primitive and has no proper factor over Q iff there is one
    factor of degree D with multiplicity 1 and content 1;
  - log10 of upper bounds of |p(c*)| and of delta = |p(c*)| / |p'(c*)| in ball arithmetic, with c* read as the
    exact decimal number in cosine.txt (delta is the size of one Newton step from that decimal number);
  - E = (P2 - 20) - 12 - log10(2 D) - (D + 1) log10(2 H + 1);
  - degree and height digits of the same polynomial rewritten in y = 2c/(1+c), that is of the primitive part of
    (2 - y)^D p(y / (2 - y)).
Last line "FLINT_CHECK: PASS" iff p is primitive and has no proper factor over Q, delta <= 10^-(P2-20) and E >= 1000.
Usage: flint_check.py polynomial.txt cosine.txt
"""
import sys, re, math
from flint import fmpz_poly, arb, ctx


def parse(p):
    p = p.strip().replace(' ', '')
    co = {}
    for t in re.findall(r'[+-]?[^+-]+', p):
        m = re.fullmatch(r'([+-]?)(\d*)\*?(x(?:\^(\d+))?)?', t)
        k = int(m.group(2)) if m.group(2) else 1
        if m.group(1) == '-':
            k = -k
        e = (int(m.group(4)) if m.group(4) else 1) if m.group(3) else 0
        co[e] = co.get(e, 0) + k
    return [co.get(i, 0) for i in range(max(co) + 1)]


co = parse(open(sys.argv[1]).read())
cstr = open(sys.argv[2]).read().strip()
P2 = len(cstr.split('.')[1])
D = len(co) - 1
H = max(abs(k) for k in co)
print('degree %d, height has %d decimal digits, c* has %d decimals' % (D, len(str(H)), P2))
f = fmpz_poly(co)
content, facs = f.factor()
pattern = [(g.degree(), e) for g, e in facs]
no_proper_factor = (abs(int(content)) == 1 and pattern == [(D, 1)])
print('FLINT factorisation over Z: content %s, (degree, multiplicity) of the factors %s; primitive and no proper factor over Q: %s'
      % (content, pattern, no_proper_factor))
ctx.prec = int((P2 + 60) * 3.3219280948873626)
c = arb(cstr)
val = arb(0); der = arb(0)
for k in reversed(co):
    der = der * c + val
    val = val * c + k
def l10(x):
    """log10 of an upper bound of |x|, rounded UP to one decimal (so that "<= value" stays true)."""
    u = x.abs_upper()
    return float('-inf') if u == 0 else math.ceil(float((u.log() / arb(10).log()).upper().str(15, radius=False)) * 10) / 10
lv = l10(val)
ld = l10(val / der) if der.abs_lower() > 0 else float('inf')
print('log10 |p(c*)| <= %.1f; log10 |p\'(c*)| <= %.1f; log10 delta <= %.1f (needed: <= -%d)' % (lv, l10(der), ld, P2 - 20))
E = (P2 - 20) - 12 - math.log10(2 * D) - (D + 1) * math.log10(2 * H + 1)
print('E = %.1f (needed: >= 1000)' % E)
num = fmpz_poly([0, 1]); den = fmpz_poly([2, -1])
q = fmpz_poly([0])
for k, ck in enumerate(co):
    q += int(ck) * num ** k * den ** (D - k)
qc = [int(q[i]) for i in range(q.degree() + 1)]
g = 0
for k in qc:
    g = math.gcd(g, abs(k))
print('in y = 2c/(1+c): degree %d, height has %d decimal digits' % (len(qc) - 1, len(str(max(abs(k) for k in qc) // g))))
ok = no_proper_factor and ld <= -(P2 - 20) and E >= 1000
print('FLINT_CHECK: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
