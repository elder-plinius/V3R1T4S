#!/usr/bin/env python3
# Glue-potential core for the Cambridge Cluster Database glue Al (Ercolessi-Adams 1994) and glue Pb
# (Lim-Ong-Ercolessi 1992) tables. Python 3 standard library + numpy.
#
#   E = sum_{i<j} phi(r_ij) + sum_i U(rho_i),   rho_i = sum_{j!=i} rho(r_ij)
#
# The constants below are copied digit for digit from the Wales GMIN sources Alglue.f (cubic-spline
# knots and coefficients of alv2, alrh, aluu) and Pbglue.f (BLOCK DATA PB). Distances in Angstrom,
# energies in eV.
import numpy as np
from decimal import Decimal, getcontext

# ---------------- constants (from Alglue.f and Pbglue.f) ----------------
XV2 = [
    '0.202111069753385E+01',
    '0.227374953472558E+01',
    '0.252638837191732E+01',
    '0.277902720910905E+01',
    '0.303166604630078E+01',
    '0.328430488349251E+01',
    '0.353694372068424E+01',
    '0.378958255787597E+01',
    '0.404222139506771E+01',
    '0.429486023225944E+01',
    '0.454749906945117E+01',
    '0.480013790664290E+01',
    '0.505277674383463E+01',
    '0.530541558102636E+01',
    '0.555805441821810E+01',
    '0.555807968210182E+01',
    '0.555810494598553E+01',
]
YV2 = [
    '0.196016472197158E+01',
    '0.682724240745344E+00',
    '0.147370824539188E+00',
    '-0.188188235860390E-01',
    '-0.576011902692490E-01',
    '-0.519846499644276E-01',
    '-0.376352484845919E-01',
    '-0.373737879689433E-01',
    '-0.531351030124350E-01',
    '-0.632864983555742E-01',
    '-0.548103623840369E-01',
    '-0.372889232343935E-01',
    '-0.188876517630154E-01',
    '-0.585239362533525E-02',
    '0.000000000000000E+00',
    '0.000000000000000E+00',
    '0.000000000000000E+00',
]
BV2 = [
    '-0.702739315585347E+01',
    '-0.333140549270729E+01',
    '-0.117329394261502E+01',
    '-0.306003283486901E+00',
    '-0.366656699104026E-01',
    '0.588330899204400E-01',
    '0.384220572312032E-01',
    '-0.390223173707191E-01',
    '-0.663882722510521E-01',
    '-0.312918894386669E-02',
    '0.590118945294245E-01',
    '0.757939459148246E-01',
    '0.643822548468606E-01',
    '0.399750987463792E-01',
    '0.177103852679117E-05',
    '-0.590423369301474E-06',
    '0.590654950414731E-06',
]
CV2 = [
    '0.877545959718548E+01',
    '0.585407125495837E+01',
    '0.268820820643116E+01',
    '0.744718689404422E+00',
    '0.321378734769888E+00',
    '0.566263292669091E-01',
    '-0.137417679148505E+00',
    '-0.169124163201523E+00',
    '0.608037039066423E-01',
    '0.189589640245655E+00',
    '0.563784150384640E-01',
    '0.100486298765028E-01',
    '-0.552186092621482E-01',
    '-0.413902746758285E-01',
    '-0.116832934994489E+00',
    '0.233610871054729E-01',
    '0.233885865725971E-01',
]
DV2 = [
    '-0.385449887634130E+01',
    '-0.417706040200591E+01',
    '-0.256425277368288E+01',
    '-0.558557503589276E+00',
    '-0.349316054551627E+00',
    '-0.256022933201611E+00',
    '-0.418337423301704E-01',
    '0.303368330939646E+00',
    '0.169921006301015E+00',
    '-0.175759761362548E+00',
    '-0.611278214082881E-01',
    '-0.861140219824535E-01',
    '0.182451950513387E-01',
    '-0.995395392057973E-01',
    '0.184972909229936E+04',
    '0.362829766922787E+00',
    '0.362829766922787E+00',
]
XRH = [
    '0.202111069753385E+01',
    '0.227374953472558E+01',
    '0.252638837191732E+01',
    '0.277902720910905E+01',
    '0.303166604630078E+01',
    '0.328430488349251E+01',
    '0.353694372068424E+01',
    '0.378958255787597E+01',
    '0.404222139506771E+01',
    '0.429486023225944E+01',
    '0.454749906945117E+01',
    '0.480013790664290E+01',
    '0.505277674383463E+01',
    '0.530541558102636E+01',
    '0.555805441821810E+01',
    '0.555807968210182E+01',
    '0.555810494598553E+01',
]
YRH = [
    '0.865674623712589E-01',
    '0.925214702944478E-01',
    '0.862003123832002E-01',
    '0.762736292751052E-01',
    '0.606481841271735E-01',
    '0.466030959588197E-01',
    '0.338740138848363E-01',
    '0.232572661705343E-01',
    '0.109046405489829E-01',
    '0.524910605677597E-02',
    '0.391702419142291E-02',
    '0.308277776293383E-02',
    '0.250214745349505E-02',
    '0.147220513798186E-02',
    '0.000000000000000E+00',
    '0.000000000000000E+00',
    '0.000000000000000E+00',
]
BRH = [
    '0.608555214104682E-01',
    '-0.800158928716306E-02',
    '-0.332089451111092E-01',
    '-0.521001991705069E-01',
    '-0.618130637429111E-01',
    '-0.529750064268036E-01',
    '-0.442210477548108E-01',
    '-0.473645664984640E-01',
    '-0.390741582571631E-01',
    '-0.101795580610560E-01',
    '-0.318316981110289E-02',
    '-0.281217210746153E-02',
    '-0.236932031483360E-02',
    '-0.683554708271547E-02',
    '-0.638718204858808E-06',
    '0.212925486831149E-06',
    '-0.212983742465787E-06',
]
CRH = [
    '-0.170233687052940E+00',
    '-0.102317878901959E+00',
    '0.254162872544396E-02',
    '-0.773173610292656E-01',
    '0.388717099948882E-01',
    '-0.388873819867093E-02',
    '0.385388290924526E-01',
    '-0.509815666327127E-01',
    '0.837968231208082E-01',
    '0.305743500420042E-01',
    '-0.288110886134041E-02',
    '0.434959924771674E-02',
    '-0.259669459714693E-02',
    '-0.150816117849093E-01',
    '0.421356801161513E-01',
    '-0.842575249165724E-02',
    '-0.843267014952237E-02',
]
DRH = [
    '0.896085612514625E-01',
    '0.138352319847830E+00',
    '-0.105366473134009E+00',
    '0.153300619856764E+00',
    '-0.564184148788224E-01',
    '0.559792096400504E-01',
    '-0.118113795329664E+00',
    '0.177827488509794E+00',
    '-0.702220789044304E-01',
    '-0.441413511810337E-01',
    '0.954024354744484E-02',
    '-0.916498550800407E-02',
    '-0.164726813535368E-01',
    '0.754928689733184E-01',
    '-0.667110847110954E+03',
    '-0.912720300911022E-01',
    '-0.912720300911022E-01',
]
XUU = [
    '0.000000000000000E+00',
    '0.100000000000000E+00',
    '0.200000000000000E+00',
    '0.300000000000000E+00',
    '0.400000000000000E+00',
    '0.500000000000000E+00',
    '0.600000000000000E+00',
    '0.700000000000000E+00',
    '0.800000000000000E+00',
    '0.900000000000000E+00',
    '0.100000000000000E+01',
    '0.110000000000000E+01',
    '0.120000000000000E+01',
]
YUU = [
    '0.000000000000000E+00',
    '-0.113953324143752E+01',
    '-0.145709859805864E+01',
    '-0.174913308002738E+01',
    '-0.202960322136630E+01',
    '-0.225202324967546E+01',
    '-0.242723053979436E+01',
    '-0.255171976467357E+01',
    '-0.260521638832322E+01',
    '-0.264397894381693E+01',
    '-0.265707884842034E+01',
    '-0.264564149400021E+01',
    '-0.260870604452106E+01',
]
BUU = [
    '-0.183757286015853E+02',
    '-0.574233124410516E+01',
    '-0.236790436375322E+01',
    '-0.307404645857774E+01',
    '-0.251104850116555E+01',
    '-0.196846462620234E+01',
    '-0.154391254686695E+01',
    '-0.846780636273251E+00',
    '-0.408540363905760E+00',
    '-0.286833282404628E+00',
    '-0.309389414590161E-06',
    '0.236958014464143E+00',
    '0.503352368511243E+00',
]
CUU = [
    '0.830779120415016E+02',
    '0.432560615333001E+02',
    '-0.951179272978074E+01',
    '0.245037178153561E+01',
    '0.317960779258630E+01',
    '0.224623095704576E+01',
    '0.199928983630817E+01',
    '0.497202926962879E+01',
    '-0.589626545953876E+00',
    '0.180669736096520E+01',
    '0.106163236918694E+01',
    '0.130795086934864E+01',
    '0.135599267112235E+01',
]
DUU = [
    '-0.132739501694005E+03',
    '-0.175892847543603E+03',
    '0.398738817043878E+02',
    '0.243078670350231E+01',
    '-0.311125611846847E+01',
    '-0.823137069125319E+00',
    '0.990913144440207E+01',
    '-0.185388527186089E+02',
    '0.798774635639692E+01',
    '-0.248354997259420E+01',
    '0.821061667205675E+00',
    '0.160139339245701E+00',
    '0.160139339245701E+00',
]
AL_ARGMAX = '5.55805441821810'
PB_RRD = '0.3471540742235355E+01'
PB_RRB = '0.4909500000000000E+01'
PB_RRC = '0.5503000000000000E+01'
PB_RHOD = '0.8500000000000000E+00'
PB_RHOA = '0.3000000000000000E+00'
PB_R1I = '-0.3800000000000000E+00'
PB_R2I = '0.2450000000000000E+00'
PB_R3I = '-0.5166666666666667E+00'
PB_R1II = '-0.3800000000000000E+00'
PB_R2II = '0.2450000000000000E+00'
PB_R3II = '-0.1715828759323021E+00'
PB_R2III = '0.1308624193974091E+01'
PB_R3III = '0.7699032959082642E+00'
PB_DB = '0.1200000000000000E+02'
PB_UB = '-0.1850000000000000E+01'
PB_DSW = '0.9081433382788202E+01'
PB_B0I = '-0.1536837858573856E+01'
PB_B1I = '-0.1850000000000000E+00'
PB_B2I = '-0.1515954156009047E-01'
PB_B3I = '-0.1478056600250295E-02'
PB_B4I = '0.0000000000000000E+00'
PB_B2II = '0.1526631307568407E-01'
PB_B3II = '-0.1820707358322264E-01'
PB_B4II = '-0.3714503267605675E-02'
PB_B2III = '0.1526631307568407E-01'
PB_B3III = '0.3239697893498678E-01'
PB_D = '0.3471540742235355E+01'
PB_A = '0.4909500000000000E+01'
PB_RC = '0.4230000000000000E+01'
PB_PHI1 = '-0.3000000000000000E-01'
PB_PHI2 = '0.0000000000000000E+00'
PB_A0I = '-0.3000000000000000E-01'
PB_A1I = '0.0000000000000000E+00'
PB_A2I = '0.1102661976296813E+00'
PB_A3I = '-0.8166666666666667E+00'
PB_A4I = '0.4072201316247714E-01'
PB_A0II = '-0.3000000000000000E-01'
PB_A1II = '0.0000000000000000E+00'
PB_A2II = '0.1102661976296813E+00'
PB_A3II = '-0.8166666666666667E+00'
PB_A4II = '0.3439976422630956E+01'
PB_A5II = '-0.5105760527431719E+01'
PB_A6II = '0.2448028237231130E+01'
PB_A3III = '0.0000000000000000E+00'
PB_A4III = '0.0000000000000000E+00'
PB_A5III = '0.0000000000000000E+00'
# -----------------------------------------------------------------------

def load(path):
    rows = []
    for line in open(path):
        p = line.split()
        if len(p) == 4 and not _isnum(p[0]):
            p = p[1:]
        if len(p) >= 3 and _isnum(p[0]):
            rows.append([p[0], p[1], p[2]])
    return rows

def _isnum(s):
    try:
        float(s); return True
    except ValueError:
        return False

def arr(rows):
    return np.array([[float(v) for v in r] for r in rows], dtype=float)

# ======================= double precision (numpy) =======================
class _D:
    def __init__(self, fam):
        self.fam = fam
        f = float
        if fam == 'al':
            self.cut = f(AL_ARGMAX)
            self.sp = {}
            for nm in ('v2', 'rh', 'uu'):
                self.sp[nm] = [np.array([f(v) for v in globals()[('%s%s' % (p, nm)).upper()]]) for p in 'xybcd']
        else:
            self.cut = f(PB_RRC)
            self.P = {k[3:]: f(v) for k, v in globals().items() if k.startswith('PB_')}

    def _seval(self, nm, u):
        x, y, b, c, d = self.sp[nm]
        n = len(x)
        i = np.searchsorted(x, u, side='right') - 1
        i = np.clip(i, 0, n - 1)
        dx = u - x[i]
        return (y[i] + dx * (b[i] + dx * (c[i] + dx * d[i])),
                b[i] + dx * (2.0 * c[i] + 3.0 * dx * d[i]),
                2.0 * c[i] + 6.0 * dx * d[i])

    def pair(self, r):
        z = np.zeros_like(r)
        if self.fam == 'al':
            v, dv, d2v = self._seval('v2', r)
            h, dh, d2h = self._seval('rh', r)
            return v, dv, d2v, h, dh, d2h
        P = self.P
        v = z.copy(); dv = z.copy(); d2v = z.copy()
        # Pb pair potential v2(): zero for r >= RC; RC (4.23) < A (4.9095), so region III is never used
        m2 = (r >= P['D']) & (r < P['RC'])
        t = r - P['D']
        v = np.where(m2, P['A0II'] + t * (P['A1II'] + t * (P['A2II'] + t * (P['A3II'] + t * (P['A4II'] + t * (P['A5II'] + t * P['A6II']))))), v)
        dv = np.where(m2, P['A1II'] + t * (2 * P['A2II'] + t * (3 * P['A3II'] + t * (4 * P['A4II'] + t * (5 * P['A5II'] + t * 6 * P['A6II'])))), dv)
        d2v = np.where(m2, 2 * P['A2II'] + t * (6 * P['A3II'] + t * (12 * P['A4II'] + t * (20 * P['A5II'] + t * 30 * P['A6II']))), d2v)
        m1 = r < P['D']
        v = np.where(m1, P['A0I'] + t * (P['A1I'] + t * (P['A2I'] + t * (P['A3I'] + t * P['A4I']))), v)
        dv = np.where(m1, P['A1I'] + t * (2 * P['A2I'] + t * (3 * P['A3I'] + t * 4 * P['A4I'])), dv)
        d2v = np.where(m1, 2 * P['A2I'] + t * (6 * P['A3I'] + t * 12 * P['A4I']), d2v)
        h = z.copy(); dh = z.copy(); d2h = z.copy()
        m3 = (r >= P['RRB']) & (r < P['RRC'])
        t = r - P['RRC']
        h = np.where(m3, t**2 * (P['R2III'] + t * P['R3III']), h)
        dh = np.where(m3, t * (2 * P['R2III'] + 3 * t * P['R3III']), dh)
        d2h = np.where(m3, 2 * P['R2III'] + 6 * t * P['R3III'], d2h)
        m2 = (r >= P['RRD']) & (r < P['RRB'])
        t = r - P['RRD']
        h = np.where(m2, P['RHOD'] + t * (P['R1II'] + t * (P['R2II'] + t * P['R3II'])), h)
        dh = np.where(m2, P['R1II'] + t * (2 * P['R2II'] + 3 * t * P['R3II']), dh)
        d2h = np.where(m2, 2 * P['R2II'] + 6 * t * P['R3II'], d2h)
        m1 = r < P['RRD']
        t = r - P['RRD']
        h = np.where(m1, P['RHOD'] + t * (P['R1I'] + t * (P['R2I'] + t * P['R3I'])), h)
        dh = np.where(m1, P['R1I'] + t * (2 * P['R2I'] + 3 * t * P['R3I']), dh)
        d2h = np.where(m1, 2 * P['R2I'] + 6 * t * P['R3I'], d2h)
        return v, dv, d2v, h, dh, d2h

    def embed(self, rho):
        if self.fam == 'al':
            u, du, d2u = self._seval('uu', rho)
            m = rho <= 0.0
            return np.where(m, 0.0, u), np.where(m, 0.0, du), np.where(m, 0.0, d2u)
        P = self.P
        u = np.zeros_like(rho); du = np.zeros_like(rho); d2u = np.zeros_like(rho)
        m3 = rho > P['DB']
        t = rho - P['DB']
        u = np.where(m3, P['UB'] + t**2 * (P['B2III'] + t * P['B3III']), u)
        du = np.where(m3, t * (2 * P['B2III'] + 3 * t * P['B3III']), du)
        d2u = np.where(m3, 2 * P['B2III'] + 6 * t * P['B3III'], d2u)
        m2 = (rho > P['DSW']) & ~m3
        u = np.where(m2, P['UB'] + t**2 * (P['B2II'] + t * (P['B3II'] + t * P['B4II'])), u)
        du = np.where(m2, t * (2 * P['B2II'] + t * (3 * P['B3II'] + 4 * t * P['B4II'])), du)
        d2u = np.where(m2, 2 * P['B2II'] + t * (6 * P['B3II'] + 12 * t * P['B4II']), d2u)
        m1 = ~(m2 | m3)
        t = rho - P['DSW']
        u = np.where(m1, P['B0I'] + t * (P['B1I'] + t * (P['B2I'] + t * (P['B3I'] + t * P['B4I']))), u)
        du = np.where(m1, P['B1I'] + t * (2 * P['B2I'] + t * (3 * P['B3I'] + 4 * t * P['B4I'])), du)
        d2u = np.where(m1, 2 * P['B2I'] + t * (6 * P['B3I'] + 12 * t * P['B4I']), d2u)
        return u, du, d2u

_CACHE = {}
def model(fam):
    if fam not in _CACHE:
        _CACHE[fam] = _D(fam)
    return _CACHE[fam]

def _pairs(M, X):
    N = len(X)
    diff = X[:, None, :] - X[None, :, :]
    r2 = np.sum(diff * diff, axis=2)
    iu, ju = np.triu_indices(N, k=1)
    m = r2[iu, ju] < M.cut * M.cut
    im, jm = iu[m], ju[m]
    rm = np.sqrt(r2[iu, ju][m])
    return im, jm, rm, diff[im, jm]

def energy_grad_np(fam, X, grad=True):
    M = model(fam); N = len(X)
    im, jm, rm, dv_ = _pairs(M, X)
    v, dv, d2v, h, dh, d2h = M.pair(rm)
    rho = np.zeros(N)
    np.add.at(rho, im, h); np.add.at(rho, jm, h)
    u, du, d2u = M.embed(rho)
    E = float(np.sum(v) + np.sum(u))
    if not grad:
        return E, None
    fp = dv + (du[im] + du[jm]) * dh
    fv = (fp / rm)[:, None] * dv_
    g = np.zeros((N, 3))
    np.add.at(g, im, fv); np.add.at(g, jm, -fv)
    return E, g

def hessian_np(fam, X):
    M = model(fam); N = len(X)
    im, jm, rm, dv_ = _pairs(M, X)
    v, dv, d2v, h, dh, d2h = M.pair(rm)
    rho = np.zeros(N)
    np.add.at(rho, im, h); np.add.at(rho, jm, h)
    u, du, d2u = M.embed(rho)
    fp = dv + (du[im] + du[jm]) * dh
    fpp = d2v + (du[im] + du[jm]) * d2h
    H = np.zeros((3 * N, 3 * N))
    B = np.zeros((N, 3 * N))
    I3 = np.eye(3)
    for k in range(len(im)):
        i, j = im[k], jm[k]
        uu = dv_[k] / rm[k]
        out = np.outer(uu, uu)
        K = fpp[k] * out + (fp[k] / rm[k]) * (I3 - out)
        si = slice(3 * i, 3 * i + 3); sj = slice(3 * j, 3 * j + 3)
        H[si, si] += K; H[sj, sj] += K; H[si, sj] -= K; H[sj, si] -= K
        gv = dh[k] * uu
        B[i, si] += gv; B[i, sj] -= gv
        B[j, sj] -= gv; B[j, si] += gv   # d rho_j/dx_j = rho' * (x_j - x_i)/r
    # many-body term: derivative of du_k(rho_k) * grad rho_k through rho_k
    H += (B.T * d2u[None, :]) @ B
    return 0.5 * (H + H.T)

def fd_gradient_np(fam, X, h=1e-6):
    g = np.zeros_like(X)
    for a in range(len(X)):
        for c in range(3):
            Xp = X.copy(); Xp[a, c] += h
            Xm = X.copy(); Xm[a, c] -= h
            g[a, c] = (energy_grad_np(fam, Xp, False)[0] - energy_grad_np(fam, Xm, False)[0]) / (2 * h)
    return g

def fd_hessian_np(fam, X, h=1e-5):
    N = len(X); H = np.zeros((3 * N, 3 * N))
    F = X.reshape(-1)
    for k in range(3 * N):
        Fp = F.copy(); Fp[k] += h
        Fm = F.copy(); Fm[k] -= h
        gp = energy_grad_np(fam, Fp.reshape(N, 3))[1].reshape(-1)
        gm = energy_grad_np(fam, Fm.reshape(N, 3))[1].reshape(-1)
        H[:, k] = (gp - gm) / (2 * h)
    return 0.5 * (H + H.T)

def polish_np(fam, X, gtol=1e-11, maxit=60):
    X = X.copy(); lam = 1e-3
    E, g = energy_grad_np(fam, X)
    it = 0
    for it in range(1, maxit + 1):
        if float(np.linalg.norm(g)) < gtol:
            it -= 1
            break
        H = hessian_np(fam, X)
        step = None
        for _ in range(30):
            try:
                s = np.linalg.solve(H + lam * np.eye(len(H)), -g.reshape(-1)).reshape(X.shape)
            except np.linalg.LinAlgError:
                lam *= 10; continue
            En, gnew = energy_grad_np(fam, X + s)
            if En <= E + 1e-14:
                step = s; lam = max(lam / 3, 1e-12); break
            lam *= 10
        if step is None:
            break
        X = X + step; E, g = En, gnew
    return X, E, float(np.linalg.norm(g)), it

def geometry(X, bond):
    N = len(X)
    Dm = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    dmin = float(Dm[np.triu_indices(N, 1)].min())
    adj = Dm < bond
    seen = {0}; stack = [0]
    while stack:
        a = stack.pop()
        for b in np.nonzero(adj[a])[0]:
            if int(b) not in seen:
                seen.add(int(b)); stack.append(int(b))
    return dmin, len(seen) == N

def spectrum(X):
    Dm = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    return np.sort(Dm[np.triu_indices(len(X), 1)])

# ======================= high precision (Decimal) =======================
class _HP:
    def __init__(self, fam, prec):
        getcontext().prec = prec
        D = Decimal
        self.fam = fam
        if fam == 'al':
            self.cut = D(AL_ARGMAX)
            self.sp = {}
            for nm in ('v2', 'rh', 'uu'):
                self.sp[nm] = [[D(v) for v in globals()[('%s%s' % (p, nm)).upper()]] for p in 'xybcd']
        else:
            self.cut = D(PB_RRC)
            self.P = {k[3:]: D(v) for k, v in globals().items() if k.startswith('PB_')}

    def _seval(self, nm, u):
        x, y, b, c, d = self.sp[nm]
        n = len(x)
        if u < x[0]:
            i = 0
        elif u >= x[n - 1]:
            i = n - 1
        else:
            lo, hi = 0, n
            while hi > lo + 1:
                mid = (lo + hi) // 2
                if u < x[mid]: hi = mid
                else: lo = mid
            i = lo
        dx = u - x[i]
        return (y[i] + dx * (b[i] + dx * (c[i] + dx * d[i])),
                b[i] + dx * (2 * c[i] + 3 * dx * d[i]))

    def pair(self, r):
        D = Decimal; Z = D(0)
        if self.fam == 'al':
            v, dv = self._seval('v2', r)
            h, dh = self._seval('rh', r)
            return v, dv, h, dh
        P = self.P
        if r >= P['RC']:
            v = dv = Z
        elif r >= P['A']:
            t = r - P['RC']
            v = t**3 * (P['A5III'] * t**2 + P['A4III'] * t + P['A3III'])
            dv = t**2 * (5 * P['A5III'] * t**2 + 4 * P['A4III'] * t + 3 * P['A3III'])
        elif r >= P['D']:
            t = r - P['D']
            v = P['A0II'] + t * (P['A1II'] + t * (P['A2II'] + t * (P['A3II'] + t * (P['A4II'] + t * (P['A5II'] + t * P['A6II'])))))
            dv = P['A1II'] + t * (2 * P['A2II'] + t * (3 * P['A3II'] + t * (4 * P['A4II'] + t * (5 * P['A5II'] + t * 6 * P['A6II']))))
        else:
            t = r - P['D']
            v = P['A0I'] + t * (P['A1I'] + t * (P['A2I'] + t * (P['A3I'] + t * P['A4I'])))
            dv = P['A1I'] + t * (2 * P['A2I'] + t * (3 * P['A3I'] + t * 4 * P['A4I']))
        if r >= P['RRC']:
            h = dh = Z
        elif r >= P['RRB']:
            t = r - P['RRC']
            h = t**2 * (P['R2III'] + t * P['R3III'])
            dh = t * (2 * P['R2III'] + 3 * t * P['R3III'])
        elif r >= P['RRD']:
            t = r - P['RRD']
            h = P['RHOD'] + t * (P['R1II'] + t * (P['R2II'] + t * P['R3II']))
            dh = P['R1II'] + t * (2 * P['R2II'] + 3 * t * P['R3II'])
        else:
            t = r - P['RRD']
            h = P['RHOD'] + t * (P['R1I'] + t * (P['R2I'] + t * P['R3I']))
            dh = P['R1I'] + t * (2 * P['R2I'] + 3 * t * P['R3I'])
        return v, dv, h, dh

    def embed(self, rho):
        D = Decimal
        if self.fam == 'al':
            if rho <= 0:
                return D(0), D(0)
            return self._seval('uu', rho)
        P = self.P
        if rho > P['DB']:
            t = rho - P['DB']
            return P['UB'] + t**2 * (P['B2III'] + t * P['B3III']), t * (2 * P['B2III'] + 3 * t * P['B3III'])
        if rho > P['DSW']:
            t = rho - P['DB']
            return (P['UB'] + t**2 * (P['B2II'] + t * (P['B3II'] + t * P['B4II'])),
                    t * (2 * P['B2II'] + t * (3 * P['B3II'] + 4 * t * P['B4II'])))
        t = rho - P['DSW']
        return (P['B0I'] + t * (P['B1I'] + t * (P['B2I'] + t * (P['B3I'] + t * P['B4I']))),
                P['B1I'] + t * (2 * P['B2I'] + t * (3 * P['B3I'] + 4 * t * P['B4I'])))

def eg_hp(fam, rows, prec=45):
    M = _HP(fam, prec)
    D = Decimal
    X = [[D(v) for v in r] for r in rows]
    N = len(X)
    cut2 = M.cut * M.cut
    pairs = []
    rho = [D(0)] * N
    E = D(0)
    for i in range(N):
        for j in range(i + 1, N):
            d = [X[i][c] - X[j][c] for c in range(3)]
            r2 = d[0] * d[0] + d[1] * d[1] + d[2] * d[2]
            if r2 < cut2:
                r = r2.sqrt()
                v, dv, h, dh = M.pair(r)
                E += v
                rho[i] += h; rho[j] += h
                pairs.append((i, j, r, d, dv, dh))
    du = []
    for k in range(N):
        u, d_u = M.embed(rho[k])
        E += u; du.append(d_u)
    G = [[D(0)] * 3 for _ in range(N)]
    for (i, j, r, d, dv, dh) in pairs:
        f = (dv + (du[i] + du[j]) * dh) / r
        for c in range(3):
            G[i][c] += f * d[c]
            G[j][c] -= f * d[c]
    return E, G

def gnorm_hp(G):
    s = Decimal(0)
    for g in G:
        for v in g:
            s += v * v
    return s.sqrt()
