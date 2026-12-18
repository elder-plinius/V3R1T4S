"""Independent GO Competition Challenge 1 reader and evaluator, written from
Challenge_1_Problem_Formulation.pdf (sections 3, C, D, E, F). Not derived from
GOCompetition/Evaluation code (that code was not run in this session).

Model units: per unit on SBASE, radians.
"""
import math, re
import numpy as np

PEN_MAX = [2.0, 50.0]            # MW / MVar / MVA, table 50
PEN_COEF = [1e3, 5e3, 1e6]       # USD per MW-h etc.
DELTA = 0.5                      # eqn (181)
HARD_TOL = 1e-4                  # section F


def _fields(line):
    out, cur, q = [], '', False
    for ch in line:
        if ch == "'":
            q = not q
            cur += ch
        elif ch == ',' and not q:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    # strip trailing comment after '/'
    return out


def _unq(s):
    return s.strip().strip("'").strip()


def read_raw(path):
    lines = open(path).read().splitlines()
    head = _fields(lines[0])
    sbase = float(head[1])
    secs, cur = [], []
    i = 3
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if s.startswith('Q'):
            break
        if s == '0' or s.startswith('0 /') or s.startswith('0/'):
            secs.append(cur); cur = []; i += 1; continue
        cur.append(l); i += 1
    if cur:
        secs.append(cur)
    bus_l, load_l, fsh_l, gen_l, br_l, tr_l = secs[0], secs[1], secs[2], secs[3], secs[4], secs[5]
    # switched shunt section: it is the 17th section (index 16) in RAW v33 order
    ssh_l = secs[16] if len(secs) > 16 else []
    D = {'sbase': sbase}
    buses = [_fields(l) for l in bus_l]
    D['bus_id'] = np.array([int(b[0]) for b in buses])
    D['bus_area'] = np.array([int(b[4]) for b in buses])
    D['vm0'] = np.array([float(b[7]) for b in buses])
    D['va0'] = np.array([float(b[8]) for b in buses]) * math.pi / 180
    D['vmax'] = np.array([float(b[9]) for b in buses])
    D['vmin'] = np.array([float(b[10]) for b in buses])
    D['evmax'] = np.array([float(b[11]) for b in buses])
    D['evmin'] = np.array([float(b[12]) for b in buses])
    idx = {b: k for k, b in enumerate(D['bus_id'])}
    D['bidx'] = idx
    nb = len(buses)
    pl = np.zeros(nb); ql = np.zeros(nb)
    for l in load_l:
        f = _fields(l)
        if int(f[2]) == 1:
            k = idx[int(f[0])]
            pl[k] += float(f[5]) / sbase; ql[k] += float(f[6]) / sbase
    D['pl'], D['ql'] = pl, ql
    gfs = np.zeros(nb); bfs = np.zeros(nb)
    for l in fsh_l:
        f = _fields(l)
        if int(f[2]) == 1:
            k = idx[int(f[0])]
            gfs[k] += float(f[3]) / sbase; bfs[k] += float(f[4]) / sbase
    D['gfs'], D['bfs'] = gfs, bfs
    g = [_fields(l) for l in gen_l]
    D['gen_bus'] = np.array([idx[int(x[0])] for x in g])
    D['gen_busnum'] = np.array([int(x[0]) for x in g])
    D['gen_id'] = [_unq(x[1]) for x in g]
    D['pg0'] = np.array([float(x[2]) for x in g]) / sbase
    D['qg0'] = np.array([float(x[3]) for x in g]) / sbase
    D['qmax'] = np.array([float(x[4]) for x in g]) / sbase
    D['qmin'] = np.array([float(x[5]) for x in g]) / sbase
    D['gen_stat'] = np.array([int(x[14]) for x in g])
    D['pmax'] = np.array([float(x[16]) for x in g]) / sbase
    D['pmin'] = np.array([float(x[17]) for x in g]) / sbase
    D['gkey'] = {(int(x[0]), _unq(x[1])): k for k, x in enumerate(g)}
    # lines
    br = [_fields(l) for l in br_l]
    L = {}
    L['i'] = np.array([idx[int(x[0])] for x in br]); L['j'] = np.array([idx[int(x[1])] for x in br])
    L['ckt'] = [_unq(x[2]) for x in br]
    R = np.array([float(x[3]) for x in br]); X = np.array([float(x[4]) for x in br])
    L['g'] = R / (R**2 + X**2); L['b'] = -X / (R**2 + X**2)
    L['bch'] = np.array([float(x[5]) for x in br])
    L['rate'] = np.array([float(x[6]) for x in br]) / sbase
    L['ratec'] = np.array([float(x[8]) for x in br]) / sbase
    L['st'] = np.array([int(x[13]) for x in br])
    L['key'] = {(int(x[0]), int(x[1]), _unq(x[2])): k for k, x in enumerate(br)}
    D['L'] = L
    # transformers: 4 lines per record (2-winding)
    T = {k: [] for k in ['i', 'j', 'ckt', 'gm', 'bm', 'g', 'b', 'tau', 'th', 'rate', 'ratec', 'st']}
    T['key'] = {}
    for r in range(0, len(tr_l), 4):
        a = _fields(tr_l[r]); b = _fields(tr_l[r + 1]); c = _fields(tr_l[r + 2]); d = _fields(tr_l[r + 3])
        if int(a[2]) != 0:
            raise ValueError('3-winding transformer not supported')
        T['key'][(int(a[0]), int(a[1]), _unq(a[3]))] = len(T['i'])
        T['i'].append(idx[int(a[0])]); T['j'].append(idx[int(a[1])]); T['ckt'].append(_unq(a[3]))
        for code, pos in (('CW', 4), ('CZ', 5), ('CM', 6)):
            if int(a[pos]) != 1:
                raise ValueError('unsupported %s=%s' % (code, a[pos]))
        T['gm'].append(float(a[7])); T['bm'].append(float(a[8])); T['st'].append(int(a[11]))
        r12, x12 = float(b[0]), float(b[1])
        T['g'].append(r12 / (r12**2 + x12**2)); T['b'].append(-x12 / (r12**2 + x12**2))
        T['tau'].append(float(c[0]) / float(d[0])); T['th'].append(float(c[2]) * math.pi / 180)
        T['rate'].append(float(c[3]) / sbase); T['ratec'].append(float(c[5]) / sbase)
    for k in T:
        if k not in ('ckt', 'key'):
            T[k] = np.array(T[k])
    D['T'] = T
    bcs_max = np.zeros(nb); bcs_min = np.zeros(nb); bcs0 = np.zeros(nb)
    for l in ssh_l:
        f = _fields(l)
        if int(f[3]) != 1:
            continue
        k = idx[int(f[0])]
        bcs0[k] = float(f[9]) / sbase
        BL = []
        for m in range(8):
            n_ = int(float(f[10 + 2 * m])); bb = float(f[11 + 2 * m])
            BL.append(n_ * bb / sbase)
        nbl = 0
        if BL[0] != 0:
            for m in range(8):
                if all(BL[mm] != 0 for mm in range(m + 1)):
                    nbl = m + 1
        bcs_max[k] += sum(max(0, BL[m]) for m in range(nbl))
        bcs_min[k] += sum(min(0, BL[m]) for m in range(nbl))
    D['bcs_max'], D['bcs_min'], D['bcs0'] = bcs_max, bcs_min, bcs0
    return D


def read_rop(path, D):
    lines = open(path).read().splitlines()
    secs, cur = [], []
    for l in lines:
        s = l.strip()
        if s.startswith('0 /') or s == '0':
            secs.append(cur); cur = []; continue
        cur.append(l)
    secs.append(cur)
    # section order: modification code(header lines?), bus voltage, adj bus shunt, bus load, adj load tables,
    # gen dispatch (index 5), active power dispatch tables (6), gen reserve, gen reactive cap,
    # adj branch reactance, PWL cost tables (10)
    disp = [_fields(l) for l in secs[5]]
    apd = {int(_fields(l)[0]): _fields(l) for l in secs[6]}
    pwl_lines = secs[10]
    pwl = {}
    i = 0
    while i < len(pwl_lines):
        f = _fields(pwl_lines[i])
        if len(f) < 3:
            i += 1; continue
        t = int(f[0]); n = int(f[2])
        pts = [tuple(float(z) for z in _fields(pwl_lines[i + 1 + m])[:2]) for m in range(n)]
        pwl[t] = pts; i += 1 + n
    ng = len(D['gen_id'])
    D['cost_x'] = [None] * ng; D['cost_y'] = [None] * ng
    for f in disp:
        g = D['gkey'][(int(f[0]), _unq(f[1]))]
        tbl = int(f[3]); ctbl = int(apd[tbl][6])
        pts = pwl[ctbl]
        D['cost_x'][g] = np.array([p[0] for p in pts]) / D['sbase']
        D['cost_y'][g] = np.array([p[1] for p in pts])


def read_inl(path, D):
    ng = len(D['gen_id'])
    D['alpha'] = np.zeros(ng)
    for l in open(path).read().splitlines():
        s = l.strip()
        if not s or s.startswith('0'):
            continue
        f = _fields(l)
        g = D['gkey'][(int(f[0]), _unq(f[1]))]
        D['alpha'][g] = float(f[5])


def read_con(path, D):
    K = []
    lab = None
    for l in open(path).read().splitlines():
        s = l.split()
        if not s:
            continue
        if s[0] == 'CONTINGENCY':
            lab = s[1]
        elif s[0] == 'REMOVE':      # REMOVE UNIT id FROM BUS i
            K.append((lab, 'G', D['gkey'][(int(s[5]), s[2])]))
        elif s[0] == 'OPEN':        # OPEN BRANCH FROM BUS i TO BUS j CIRCUIT c
            key = (int(s[4]), int(s[7]), s[9])
            if key in D['L']['key']:
                K.append((lab, 'L', D['L']['key'][key]))
            elif key in D['T']['key']:
                K.append((lab, 'T', D['T']['key'][key]))
            else:
                raise KeyError(key)
    D['K'] = K


def read_case(d):
    D = read_raw(d + '/case.raw'); read_rop(d + '/case.rop', D); read_inl(d + '/case.inl', D); read_con(d + '/case.con', D)
    return D


def pen(x):
    """piecewise-linear penalty on violation x (array, data units MW/MVar/MVA), USD/h."""
    x = np.maximum(x, 0)
    a = np.minimum(x, PEN_MAX[0])
    b = np.minimum(np.maximum(x - PEN_MAX[0], 0), PEN_MAX[1])
    c = np.maximum(x - PEN_MAX[0] - PEN_MAX[1], 0)
    return PEN_COEF[0] * a + PEN_COEF[1] * b + PEN_COEF[2] * c


def flows(D, v, th, lon, ton):
    L, T = D['L'], D['T']
    i, j = L['i'], L['j']
    dt = th[i] - th[j]
    vi, vj = v[i], v[j]
    po = L['g'] * vi**2 + (-L['g'] * np.cos(dt) - L['b'] * np.sin(dt)) * vi * vj
    qo = -(L['b'] + L['bch'] / 2) * vi**2 + (L['b'] * np.cos(dt) - L['g'] * np.sin(dt)) * vi * vj
    pd = L['g'] * vj**2 + (-L['g'] * np.cos(-dt) - L['b'] * np.sin(-dt)) * vi * vj
    qd = -(L['b'] + L['bch'] / 2) * vj**2 + (L['b'] * np.cos(-dt) - L['g'] * np.sin(-dt)) * vi * vj
    po, qo, pd, qd = po * lon, qo * lon, pd * lon, qd * lon
    i2, j2 = T['i'], T['j']
    a = th[i2] - th[j2] - T['th']
    t = T['tau']
    vi2, vj2 = v[i2], v[j2]
    tpo = (T['g'] / t**2 + T['gm']) * vi2**2 + (-T['g'] / t * np.cos(a) - T['b'] / t * np.sin(a)) * vi2 * vj2
    tqo = -(T['b'] / t**2 + T['bm']) * vi2**2 + (T['b'] / t * np.cos(a) - T['g'] / t * np.sin(a)) * vi2 * vj2
    tpd = T['g'] * vj2**2 + (-T['g'] / t * np.cos(-a) - T['b'] / t * np.sin(-a)) * vi2 * vj2
    tqd = -T['b'] * vj2**2 + (T['b'] / t * np.cos(-a) - T['g'] / t * np.sin(-a)) * vi2 * vj2
    tpo, tqo, tpd, tqd = tpo * ton, tqo * ton, tpd * ton, tqd * ton
    return po, qo, pd, qd, tpo, tqo, tpd, tqd


def case_penalty(D, v, th, bcs, pg, qg, lon, ton, rateL, rateT):
    """returns penalty (USD/h, unweighted), and details."""
    s = D['sbase']
    nb = len(v)
    po, qo, pd, qd, tpo, tqo, tpd, tqd = flows(D, v, th, lon, ton)
    L, T = D['L'], D['T']
    P = np.zeros(nb); Q = np.zeros(nb)
    np.add.at(P, D['gen_bus'], pg); np.add.at(Q, D['gen_bus'], qg)
    P -= D['pl'] + D['gfs'] * v**2
    Q -= D['ql'] - (D['bfs'] + bcs) * v**2
    np.add.at(P, L['i'], -po); np.add.at(P, L['j'], -pd); np.add.at(P, T['i'], -tpo); np.add.at(P, T['j'], -tpd)
    np.add.at(Q, L['i'], -qo); np.add.at(Q, L['j'], -qd); np.add.at(Q, T['i'], -tqo); np.add.at(Q, T['j'], -tqd)
    sL = np.maximum(np.maximum(np.hypot(po, qo) - rateL * v[L['i']], np.hypot(pd, qd) - rateL * v[L['j']]), 0) * lon
    sT = np.maximum(np.maximum(np.hypot(tpo, tqo) - rateT, np.hypot(tpd, tqd) - rateT), 0) * ton
    parts = dict(p=pen(np.abs(P) * s).sum(), q=pen(np.abs(Q) * s).sum(), sl=pen(sL * s).sum(), st=pen(sT * s).sum())
    return sum(parts.values()), parts, P, Q


def gen_cost(D, pg, active):
    c = 0.0; bad = 0.0
    for g in range(len(pg)):
        if not active[g]:
            continue
        x, y = D['cost_x'][g], D['cost_y'][g]
        p = pg[g]
        if p < x[0] - 1e-12 or p > x[-1] + 1e-12:
            bad = max(bad, max(x[0] - p, p - x[-1]))
        c += np.interp(p, x, y)
    return c, bad


def evaluate(D, base, ctgs, verbose=False):
    """base: dict v, th(rad), bcs(pu), pg, qg (pu).  ctgs: list aligned with D['K'] of dicts v, th, bcs, pg, qg, delta.
    Returns dict with obj, cost, base penalty, ctg penalties, max hard-constraint violation."""
    s = D['sbase']
    act = D['gen_stat'] == 1
    L, T = D['L'], D['T']
    viol = {}
    v, th, bcs, pg, qg = base['v'], base['th'], base['bcs'], base['pg'], base['qg']
    def bnd(name, x, lo, hi):
        viol[name] = max(viol.get(name, 0.0), float(np.max(np.maximum(lo - x, 0), initial=0)), float(np.max(np.maximum(x - hi, 0), initial=0)))
    bnd('v', v, D['vmin'], D['vmax'])
    bnd('pg', pg, np.where(act, D['pmin'], 0), np.where(act, D['pmax'], 0))
    bnd('qg', qg, np.where(act, D['qmin'], 0), np.where(act, D['qmax'], 0))
    bnd('bcs', bcs, D['bcs_min'], D['bcs_max'])
    cost, cbad = gen_cost(D, pg, act)
    viol['cost_domain'] = cbad
    lon = (L['st'] == 1).astype(float); ton = (T['st'] == 1).astype(float)
    pb, parts_b, _, _ = case_penalty(D, v, th, bcs, pg, qg, lon, ton, L['rate'], T['rate'])
    pk_list = []
    qviol = 0.0
    for (lab, typ, el), c in zip(D['K'], ctgs):
        actk = act.copy(); lk = lon.copy(); tk = ton.copy()
        if typ == 'G': actk[el] = False
        elif typ == 'L': lk[el] = 0
        else: tk[el] = 0
        vk, thk, bk, qk, dk = c['v'], c['th'], c['bcs'], c['qg'], c['delta']
        bnd('vk', vk, D['evmin'], D['evmax'])
        bnd('qgk', qk, np.where(actk, D['qmin'], 0), np.where(actk, D['qmax'], 0))
        bnd('bcsk', bk, D['bcs_min'], D['bcs_max'])
        # projection response (single area: all active gens with alpha participate; areas handled generally)
        if typ == 'G':
            areas = {D['bus_area'][D['gen_bus'][el]]}
        elif typ == 'L':
            areas = {D['bus_area'][L['i'][el]], D['bus_area'][L['j'][el]]}
        else:
            areas = {D['bus_area'][T['i'][el]], D['bus_area'][T['j'][el]]}
        part = actk & np.isin(D['bus_area'][D['gen_bus']], list(areas))
        pgk = np.where(actk, pg, 0.0)
        pgk = np.where(part, np.clip(pg + D['alpha'] * dk, D['pmin'], D['pmax']), pgk)
        pk, parts_k, _, _ = case_penalty(D, vk, thk, bk, pgk, qk, lk, tk, L['ratec'], T['ratec'])
        pk_list.append(pk)
        # reactive response check (94), (95)
        gb = D['gen_bus']
        a1 = np.minimum(np.maximum(0, v[gb] - vk[gb]), np.maximum(0, D['qmax'] - qk))
        a2 = np.minimum(np.maximum(0, vk[gb] - v[gb]), np.maximum(0, qk - D['qmin']))
        qviol = max(qviol, float(np.max(np.where(actk, np.maximum(a1, a2), 0), initial=0)))
    viol['qresp'] = qviol
    nk = len(D['K'])
    obj = cost + DELTA * pb + (1 - DELTA) / nk * sum(pk_list)
    maxviol = max(viol.values())
    return dict(obj=obj, cost=cost, pen_base=pb, parts_base=parts_b, pen_ctg=np.array(pk_list),
                viol=viol, feasible=maxviol <= HARD_TOL)


def slack_solution(D):
    """Construction D.3: midpoints, bcs=0, contingencies copy base, delta=0."""
    act = D['gen_stat'] == 1
    v = 0.5 * (D['vmin'] + D['vmax']); th = np.zeros_like(v); bcs = np.zeros_like(v)
    pg = np.where(act, 0.5 * (D['pmin'] + D['pmax']), 0); qg = np.where(act, 0.5 * (D['qmin'] + D['qmax']), 0)
    base = dict(v=v, th=th, bcs=bcs, pg=pg, qg=qg)
    ctgs = []
    for (lab, typ, el) in D['K']:
        qk = qg.copy()
        if typ == 'G': qk[el] = 0.0
        ctgs.append(dict(v=v.copy(), th=th.copy(), bcs=bcs.copy(), qg=qk, delta=0.0))
    return base, ctgs


def write_solution(D, base, ctgs, f1, f2):
    s = D['sbase']
    with open(f1, 'w') as f:
        f.write('--bus section\ni, v(p.u.), theta(deg), bcs(MVAR at v = 1 p.u.)\n')
        for k, b in enumerate(D['bus_id']):
            f.write('%d, %.12f, %.12f, %.12f\n' % (b, base['v'][k], base['th'][k] * 180 / math.pi, base['bcs'][k] * s))
        f.write('--generator section\ni, id, p(MW), q(MVAR)\n')
        for g in range(len(D['gen_id'])):
            f.write("%d, '%s', %.12f, %.12f\n" % (D['gen_busnum'][g], D['gen_id'][g], base['pg'][g] * s, base['qg'][g] * s))
    with open(f2, 'w') as f:
        for (lab, typ, el), c in zip(D['K'], ctgs):
            f.write("--contingency\nlabel\n'%s'\n" % lab)
            f.write('--bus section\ni, v(p.u.), theta(deg), bcs(MVAR at v = 1 p.u.)\n')
            for k, b in enumerate(D['bus_id']):
                f.write('%d, %.12f, %.12f, %.12f\n' % (b, c['v'][k], c['th'][k] * 180 / math.pi, c['bcs'][k] * s))
            f.write('--generator section\ni, id, p(MW), q(MVAR)\n')
            for g in range(len(D['gen_id'])):
                f.write("%d, '%s', %.12f, %.12f\n" % (D['gen_busnum'][g], D['gen_id'][g], c['pg'][g] * s, c['qg'][g] * s))
            f.write('--delta section\ndelta(MW)\n%.12f\n' % (c['delta'] * s))


def read_solution(D, f1, f2):
    s = D['sbase']; nb = len(D['bus_id']); ng = len(D['gen_id'])
    def parse_block(lines, i):
        # returns bus arrays and gen arrays starting at line i ('--bus section')
        v = np.zeros(nb); th = np.zeros(nb); b = np.zeros(nb); seen = 0
        i += 2
        while not lines[i].startswith('--'):
            f = _fields(lines[i]); k = D['bidx'][int(f[0])]
            v[k] = float(f[1]); th[k] = float(f[2]) * math.pi / 180; b[k] = float(f[3]) / s; seen += 1; i += 1
        assert seen == nb
        i += 2
        pg = np.zeros(ng); qg = np.zeros(ng); seen = 0
        while i < len(lines) and not lines[i].startswith('--'):
            if lines[i].strip():
                f = _fields(lines[i]); g = D['gkey'][(int(f[0]), _unq(f[1]))]
                pg[g] = float(f[2]) / s; qg[g] = float(f[3]) / s; seen += 1
            i += 1
        assert seen == ng
        return dict(v=v, th=th, bcs=b, pg=pg, qg=qg), i
    l1 = open(f1).read().splitlines()
    base, _ = parse_block(l1, 0)
    ctgs = {}
    if f2:
        l2 = open(f2).read().splitlines(); i = 0
        while i < len(l2):
            if l2[i].startswith('--contingency'):
                lab = _unq(l2[i + 2]); c, i = parse_block(l2, i + 3)
                assert l2[i].startswith('--delta')
                c['delta'] = float(l2[i + 2]) / s; i += 3; ctgs[lab] = c
            else:
                i += 1
    return base, [ctgs[lab] for (lab, _, _) in D['K']] if f2 else None
