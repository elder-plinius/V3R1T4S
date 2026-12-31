// cert.cpp -- low-memory two-sided certificate for the SECOND root of the three-body L = 1 generalized eigenproblem.
// Run 2026-12-16-1907, lens extender (live lead 3(a) of the muonic dossier).
//
// usage: cert BASIS VEC_SECOND VEC_FIRST BAR TOL ARBPREC CHOLPREC NT [TAU_OVERRIDE]
//
// Claim checked: BAR - TOL <= lambda_2 <= BAR + TOL for the pencil (H, S) of BASIS.
// Upper side (same as check_p2.py): U = larger root of the 2x2 pencil projected on span{v2, v1}, in arb ball arithmetic;
//   lambda_2 <= U by min-max; require upper(U) <= BAR + TOL.
// Lower side: tau = BAR - TOL (or TAU_OVERRIDE for negative controls); A = H - tau S; u = A v1; alpha = -v1.u > 0;
//   B = A + (2/alpha) u u^T.  If B is positive definite, at most one root lies below tau (any 2-d subspace on which A is
//   negative definite contains c != 0 with c.u = 0, where c.A c = c.B c > 0), so lambda_2 >= tau; also S is PD.
// PD certificate for B (new; see ../PROOF.md):
//   pass 1: matrix elements in arb -> u, alpha, 2x2 projections.  pass 2: elements again -> B_ij as an arb ball ->
//   rigorous interval [lo, hi] (arb_get_interval_mpfr, outward) -> point m_ij = RN((lo+hi)/2) at CHOLPREC bits and
//   radius r_ij >= |B_ij - m_ij| (rounded up).  Exact diagonal scaling by powers of two: m'_ij = 2^(s_i+s_j) m_ij.
//   M = m' - c I with c a power of two; floating Cholesky of M in MPFR (round to nearest, unit roundoff u = 2^-p).
//   If it completes with positive pivots and  c > gamma/(1-gamma) tr(M) + u max|M_ii| + N max_ij 2^(s_i+s_j) r_ij
//   (gamma = (N+1)u / (1-(N+1)u), Higham 2002 Thm 10.3), then D B D is PD, so B is PD.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <string>
#include <vector>
#include <fstream>
#include <atomic>
#include <mutex>
#include <thread>
#include <functional>
#include <climits>
static void par(int nt, const std::function<void(size_t)>& f){ std::vector<std::thread> th; for(int t=0;t<nt;t++) th.emplace_back(f,(size_t)t); for(auto&x:th) x.join(); }

extern "C" {
typedef unsigned long mp_limb_t;
typedef struct { long prec; int sign; long exp; mp_limb_t *d; } mpfr_struct;
typedef mpfr_struct mpfr_t[1];
enum { RNDN = 0, RNDZ = 1, RNDU = 2, RNDD = 3 };
void mpfr_init2(mpfr_struct*, long); void mpfr_clear(mpfr_struct*);
int mpfr_add(mpfr_struct*, const mpfr_struct*, const mpfr_struct*, int);
int mpfr_sub(mpfr_struct*, const mpfr_struct*, const mpfr_struct*, int);
int mpfr_mul(mpfr_struct*, const mpfr_struct*, const mpfr_struct*, int);
int mpfr_div(mpfr_struct*, const mpfr_struct*, const mpfr_struct*, int);
int mpfr_sqrt(mpfr_struct*, const mpfr_struct*, int);
int mpfr_mul_2si(mpfr_struct*, const mpfr_struct*, long, int);
int mpfr_set_d(mpfr_struct*, double, int);
int mpfr_set_str(mpfr_struct*, const char*, int, int);
int mpfr_cmp(const mpfr_struct*, const mpfr_struct*);
double mpfr_get_d(const mpfr_struct*, int);
char* mpfr_get_str(char*, long*, int, size_t, const mpfr_struct*, int);
void mpfr_free_str(char*);

typedef struct { alignas(8) unsigned char b[48]; } arb_struct;
void arb_init(arb_struct*); void arb_clear(arb_struct*);
void arb_set(arb_struct*, const arb_struct*);
void arb_add(arb_struct*, const arb_struct*, const arb_struct*, long);
void arb_sub(arb_struct*, const arb_struct*, const arb_struct*, long);
void arb_mul(arb_struct*, const arb_struct*, const arb_struct*, long);
void arb_div(arb_struct*, const arb_struct*, const arb_struct*, long);
void arb_mul_si(arb_struct*, const arb_struct*, long, long);
void arb_neg(arb_struct*, const arb_struct*);
void arb_addmul(arb_struct*, const arb_struct*, const arb_struct*, long);
int arb_set_str(arb_struct*, const char*, long);
char* arb_get_str(const arb_struct*, long, unsigned long);
void arb_get_interval_mpfr(mpfr_struct*, mpfr_struct*, const arb_struct*);
void flint_free(void*);
void arb_sqrt(arb_struct*, const arb_struct*, long);
}

static long APREC = 768;
struct Arb {
  arb_struct s;
  Arb() { arb_init(&s); }
  Arb(const Arb& o) { arb_init(&s); arb_set(&s, &o.s); }
  explicit Arb(const char* str) { arb_init(&s); if (arb_set_str(&s, str, APREC)) { fprintf(stderr, "bad number %s\n", str); exit(2); } }
  explicit Arb(long k) { arb_init(&s); Arb one("1"); arb_mul_si(&s, &one.s, k, APREC); }
  ~Arb() { arb_clear(&s); }
  Arb& operator=(const Arb& o) { if (this != &o) arb_set(&s, &o.s); return *this; }
  Arb& operator+=(const Arb& o) { arb_add(&s, &s, &o.s, APREC); return *this; }
};
static inline Arb operator+(const Arb& x, const Arb& y) { Arb r; arb_add(&r.s, &x.s, &y.s, APREC); return r; }
static inline Arb operator-(const Arb& x, const Arb& y) { Arb r; arb_sub(&r.s, &x.s, &y.s, APREC); return r; }
static inline Arb operator*(const Arb& x, const Arb& y) { Arb r; arb_mul(&r.s, &x.s, &y.s, APREC); return r; }
static inline Arb operator/(const Arb& x, const Arb& y) { Arb r; arb_div(&r.s, &x.s, &y.s, APREC); return r; }
static inline Arb operator-(const Arb& x) { Arb r; arb_neg(&r.s, &x.s); return r; }
static inline Arb operator*(long k, const Arb& x) { Arb r; arb_mul_si(&r.s, &x.s, k, APREC); return r; }
static inline Arb operator*(const Arb& x, long k) { Arb r; arb_mul_si(&r.s, &x.s, k, APREC); return r; }
static std::string str(const Arb& x, long d = 40) { char* c = arb_get_str(&x.s, d, 0); std::string r(c); flint_free(c); return r; }

#include "elems_L1.h"

struct Fn { int type; Arb a, b, c; };
static int L = 1, kappa = 0, N = 0, NT = 8;
static Arb W1, W2, W3, Q13, Q23, Q12;
static std::vector<Fn> F;

static Arb parse_ratio(const std::string& s) {
  size_t p = s.find('/');
  if (p == std::string::npos) return Arb(s.c_str());
  Arb n(s.substr(0, p).c_str()), d(s.substr(p + 1).c_str()); return n / d;
}
static void prim(const Fn& x, const Fn& y, Arb& S, Arb& H) {
  Arb A = x.a + y.a, B = x.b + y.b, C = x.c + y.c;
  Arb one("1"); Arb u = one / (A + B), wq = one / (A + C), v = one / (B + C);
  el_L1<Arb>(x.type, y.type, x.a, x.b, x.c, y.a, y.b, y.c, u, wq, v, W1, W2, W3, Q13, Q23, Q12, S, H);
}
static void exch(const Fn& f, Fn& o, int& sg) {  // L = 1 exchange of particles 1 and 2 (as engine.cpp)
  o.type = f.type; o.a = f.b; o.b = f.a; o.c = f.c; sg = 1;
  if (f.type == 0) o.type = 1; else if (f.type == 1) o.type = 0; else sg = -1;
}
static void element(int i, int j, Arb& S, Arb& H) {
  prim(F[i], F[j], S, H);
  if (kappa) { Fn o; int sg; exch(F[j], o, sg); Arb s2, h2; prim(F[i], o, s2, h2); long k = kappa * sg; S = S + k * s2; H = H + k * h2; }
}
static std::vector<Arb> readvec(const char* fn) {
  std::ifstream in(fn); std::vector<Arb> v; std::string t;
  while (in >> t) v.emplace_back(t.c_str());
  if ((int)v.size() != N) { fprintf(stderr, "vector %s has %zu entries, N = %d\n", fn, v.size(), N); exit(2); }
  return v;
}
static long expo(const mpfr_struct* x) { return x->exp; }  // value = mantissa in [1/2,1) * 2^exp (regular numbers)

int main(int argc, char** argv) {
  if (argc < 9) { fprintf(stderr, "usage: cert BASIS VEC2 VEC1 BAR TOL ARBPREC CHOLPREC NT [TAU]\n"); return 1; }
  APREC = atol(argv[6]); long P = atol(argv[7]); NT = atoi(argv[8]);
  std::ifstream in(argv[1]); std::string key, m1, m2, m3; int q1 = 1, q2 = 1, q3 = -1;
  while (in >> key) {
    if (key == "L") in >> L; else if (key == "prec") { long p; in >> p; }
    else if (key == "masses") in >> m1 >> m2 >> m3; else if (key == "charges") in >> q1 >> q2 >> q3;
    else if (key == "sym") in >> kappa; else if (key == "N") { in >> N; break; }
  }
  if (L != 1) { fprintf(stderr, "L = 1 only\n"); return 1; }
  Arb one("1"), M1 = parse_ratio(m1), M2 = parse_ratio(m2), M3 = parse_ratio(m3);
  W1 = one / M1 + one / M3; W2 = one / M2 + one / M3; W3 = one / M3;
  Q13 = Arb((long)(q1 * q3)); Q23 = Arb((long)(q2 * q3)); Q12 = Arb((long)(q1 * q2));
  F.resize(N);
  for (int i = 0; i < N; i++) {
    std::string a, ai, b, bi, c, ci; in >> F[i].type >> a >> ai >> b >> bi >> c >> ci;
    if (atof(ai.c_str()) != 0 || atof(bi.c_str()) != 0 || atof(ci.c_str()) != 0) { fprintf(stderr, "complex exponents not supported\n"); return 1; }
    F[i].a = Arb(a.c_str()); F[i].b = Arb(b.c_str()); F[i].c = Arb(c.c_str());
  }
  std::vector<Arb> V2 = readvec(argv[2]), V1 = readvec(argv[3]);
  Arb BAR(argv[4]), TOL(argv[5]); Arb tau = BAR - TOL;
  if (argc > 9) tau = Arb(argv[9]);
  printf("basis %s N %d sym %d masses %s %s %s arbprec %ld cholprec %ld threads %d\n", argv[1], N, kappa, m1.c_str(), m2.c_str(), m3.c_str(), APREC, P, NT);
  printf("tau %s\n", str(tau, 30).c_str()); fflush(stdout);

  // ---------- pass 1: u = A v1, 2x2 projections ----------
  std::vector<std::vector<Arb>> uT(NT, std::vector<Arb>(N));
  std::vector<std::vector<Arb>> accT(NT, std::vector<Arb>(6));  // S00 S01 S11 H00 H01 H11 (0 = v2, 1 = v1)
  par(NT, [&](size_t t) {
    std::vector<Arb>& u = uT[t]; std::vector<Arb>& acc = accT[t];
    for (int i = N - 1 - (int)t; i >= 0; i -= NT) for (int j = 0; j <= i; j++) {
      Arb S, H; element(i, j, S, H); Arb A = H - tau * S;
      Arb w00, w01, w11;
      if (i == j) { w00 = V2[i] * V2[i]; w01 = V2[i] * V1[i]; w11 = V1[i] * V1[i]; }
      else { w00 = 2L * (V2[i] * V2[j]); w01 = V2[i] * V1[j] + V2[j] * V1[i]; w11 = 2L * (V1[i] * V1[j]); }
      acc[0] += w00 * S; acc[1] += w01 * S; acc[2] += w11 * S; acc[3] += w00 * H; acc[4] += w01 * H; acc[5] += w11 * H;
      u[i] += A * V1[j]; if (i != j) u[j] += A * V1[i];
    }
  });
  std::vector<Arb> u(N); Arb acc[6];
  for (int t = 0; t < NT; t++) { for (int i = 0; i < N; i++) u[i] += uT[t][i]; for (int k = 0; k < 6; k++) acc[k] += accT[t][k]; }
  uT.clear(); accT.clear();
  Arb s11 = acc[0], s12 = acc[1], s22 = acc[2], h11 = acc[3], h12 = acc[4], h22 = acc[5];
  Arb qa = s11 * s22 - s12 * s12, qb = -(h11 * s22 + h22 * s11 - 2L * (h12 * s12)), qc = h11 * h22 - h12 * h12;
  Arb disc = qb * qb - 4L * (qa * qc);
  mpfr_t lo, hi; mpfr_init2(lo, 128); mpfr_init2(hi, 128);
  auto positive = [&](const Arb& x) { arb_get_interval_mpfr(lo, hi, &x.s); mpfr_t z; mpfr_init2(z, 64); mpfr_set_d(z, 0.0, RNDN); bool r = mpfr_cmp(lo, z) > 0; mpfr_clear(z); return r; };
  bool okS = positive(s11) && positive(qa) && positive(disc);
  Arb sq; arb_sqrt(&sq.s, &disc.s, APREC);
  Arb U = (-qb + sq) / (2L * qa), Lo = (-qb - sq) / (2L * qa);
  printf("2x2 projected roots: lower %s\n                     upper %s\n", str(Lo, 40).c_str(), str(U, 50).c_str());
  Arb diffU = U - BAR; arb_get_interval_mpfr(lo, hi, &diffU.s);
  mpfr_t tolm; mpfr_init2(tolm, 128); { arb_get_interval_mpfr(tolm, hi, &TOL.s); arb_get_interval_mpfr(lo, hi, &diffU.s); }
  // need upper(U - BAR) <= lower(TOL)
  bool up_ok = okS && mpfr_cmp(hi, tolm) <= 0;
  printf("upper end of U - BAR = %.6e  (must be <= TOL) %s\n", mpfr_get_d(hi, RNDU), up_ok ? "OK" : "FAIL");
  Arb alpha; for (int i = 0; i < N; i++) alpha = alpha - V1[i] * u[i];
  printf("alpha = -v1.A v1 = %s\n", str(alpha, 20).c_str());
  if (!positive(alpha)) { printf("alpha not certified > 0: NOT CERTIFIED\n"); return 1; }
  Arb two_over_alpha = Arb(2L) / alpha;
  std::vector<Arb> tu(N); for (int i = 0; i < N; i++) tu[i] = two_over_alpha * u[i];
  fflush(stdout);

  // ---------- pass 2: B midpoints (P bits) and radius exponents ----------
  size_t NN = (size_t)N * (N + 1) / 2;
  std::vector<mpfr_struct> Bm(NN); std::vector<int> rexp(NN);  // radius <= 2^rexp
  auto ix = [](int i, int j) { return (size_t)i * (i + 1) / 2 + j; };
  std::atomic<long> zerorad(0);
  par(NT, [&](size_t t) {
    mpfr_t l, h, d; mpfr_init2(l, P); mpfr_init2(h, P); mpfr_init2(d, 64);
    for (int i = N - 1 - (int)t; i >= 0; i -= NT) for (int j = 0; j <= i; j++) {
      Arb S, H; element(i, j, S, H); Arb B = H - tau * S + tu[i] * u[j];
      arb_get_interval_mpfr(l, h, &B.s);
      mpfr_struct* m = &Bm[ix(i, j)]; mpfr_init2(m, P);
      mpfr_add(m, l, h, RNDN); mpfr_mul_2si(m, m, -1, RNDN);
      mpfr_sub(d, h, m, RNDU); mpfr_t d2; mpfr_init2(d2, 64); mpfr_sub(d2, m, l, RNDU);
      if (mpfr_cmp(d2, d) > 0) mpfr_mul_2si(d, d2, 0, RNDU);
      mpfr_clear(d2);
      // radius bound 2^rexp >= d
      mpfr_t z; mpfr_init2(z, 64); mpfr_set_d(z, 0.0, RNDN);
      if (mpfr_cmp(d, z) == 0) { rexp[ix(i, j)] = INT32_MIN; zerorad++; } else rexp[ix(i, j)] = (int)expo(d);  // d < 2^exp
      mpfr_clear(z);
    }
    mpfr_clear(l); mpfr_clear(h); mpfr_clear(d);
  });
  printf("pass 2 done (%ld entries with zero radius)\n", (long)zerorad.load()); fflush(stdout);

  // ---------- exact power-of-two diagonal scaling ----------
  std::vector<long> s(N);
  mpfr_t z0; mpfr_init2(z0, 64); mpfr_set_d(z0, 0.0, RNDN);
  for (int i = 0; i < N; i++) {
    mpfr_struct* d = &Bm[ix(i, i)];
    if (mpfr_cmp(d, z0) <= 0) { printf("diagonal entry %d not positive: NOT CERTIFIED\n", i); return 1; }
    s[i] = -(expo(d) / 2);  // 2^(2 s_i) * d_ii in about [2^-2, 2^1]
  }
  long maxr = LONG_MIN;  // max over ij of rexp + s_i + s_j  (log2 of scaled radius bound)
  for (int i = 0; i < N; i++) for (int j = 0; j <= i; j++) {
    size_t k = ix(i, j); mpfr_mul_2si(&Bm[k], &Bm[k], s[i] + s[j], RNDN);  // exact (power of two)
    if (rexp[k] != INT32_MIN) { long e = rexp[k] + s[i] + s[j]; if (e > maxr) maxr = e; }
  }
  rexp.clear(); rexp.shrink_to_fit();
  // bounds (64-bit, rounded up)
  mpfr_t tr, mx, uu, g, tmp, c, need; mpfr_init2(tr, 64); mpfr_init2(mx, 64); mpfr_init2(uu, 64); mpfr_init2(g, 64); mpfr_init2(tmp, 64); mpfr_init2(c, 64); mpfr_init2(need, 64);
  mpfr_set_d(tr, 0.0, RNDN); mpfr_set_d(mx, 0.0, RNDN);
  for (int i = 0; i < N; i++) { mpfr_struct* d = &Bm[ix(i, i)]; mpfr_add(tr, tr, d, RNDU); if (mpfr_cmp(d, mx) > 0) mpfr_set_d(mx, 0.0, RNDN), mpfr_add(mx, mx, d, RNDU); }
  mpfr_set_d(uu, 1.0, RNDN); mpfr_mul_2si(uu, uu, -P, RNDN);                                 // u = 2^-P
  mpfr_set_d(tmp, (double)(N + 1), RNDN); mpfr_mul(g, tmp, uu, RNDU);                         // (N+1)u
  mpfr_set_d(tmp, 1.0, RNDN); mpfr_sub(tmp, tmp, g, RNDD); mpfr_div(g, g, tmp, RNDU);         // gamma
  mpfr_set_d(tmp, 1.0, RNDN); mpfr_sub(tmp, tmp, g, RNDD); mpfr_div(need, g, tmp, RNDU);      // gamma/(1-gamma)
  mpfr_mul(need, need, tr, RNDU);                                                             // * tr(B') >= tr(M)
  mpfr_t t2; mpfr_init2(t2, 64); mpfr_mul(t2, uu, mx, RNDU); mpfr_mul_2si(t2, t2, 1, RNDU); mpfr_add(need, need, t2, RNDU);  // u * 2 max diag
  if (maxr != LONG_MIN) { mpfr_set_d(t2, (double)N, RNDN); mpfr_mul_2si(t2, t2, maxr, RNDU); mpfr_add(need, need, t2, RNDU); }
  // c = smallest power of two strictly greater than 2*need
  long ec = expo(need) + 1; mpfr_set_d(c, 1.0, RNDN); mpfr_mul_2si(c, c, ec, RNDN);
  printf("scaled trace %.6e  max diag %.6e  log2 max scaled radius %ld  need %.6e  shift c = 2^%ld\n",
         mpfr_get_d(tr, RNDU), mpfr_get_d(mx, RNDU), maxr, mpfr_get_d(need, RNDU), ec);
  if (mpfr_cmp(c, mx) >= 0) { printf("shift too large vs diagonal: NOT CERTIFIED\n"); return 1; }
  for (int i = 0; i < N; i++) mpfr_sub(&Bm[ix(i, i)], &Bm[ix(i, i)], c, RNDN);
  fflush(stdout);

  // ---------- floating Cholesky (right-looking), round to nearest, P bits ----------
  std::atomic<int> fail(-1);
  for (int k = 0; k < N; k++) {
    mpfr_struct* dk = &Bm[ix(k, k)];
    if (mpfr_cmp(dk, z0) <= 0) { fail = k; break; }
    mpfr_sqrt(dk, dk, RNDN);
    int m = N - k - 1; if (m <= 0) break;
    for (int i = k + 1; i < N; i++) mpfr_div(&Bm[ix(i, k)], &Bm[ix(i, k)], dk, RNDN);
    int nt = (m > 64) ? NT : 1;
    par(nt, [&](size_t t) {
      mpfr_t tmp2; mpfr_init2(tmp2, P);
      for (int i = N - 1 - (int)t; i > k; i -= nt) {
        const mpfr_struct* li = &Bm[ix(i, k)]; mpfr_struct* row = &Bm[ix(i, 0)];
        for (int j = k + 1; j <= i; j++) { mpfr_mul(tmp2, li, &Bm[ix(j, k)], RNDN); mpfr_sub(&row[j], &row[j], tmp2, RNDN); }
      }
      mpfr_clear(tmp2);
    });
    if ((k & 511) == 0) { printf("cholesky column %d\n", k); fflush(stdout); }
  }
  bool pd = fail.load() < 0;
  if (!pd) printf("Cholesky of D B D - c I failed at pivot %d (non-positive)\n", fail.load());
  else printf("Cholesky of D B D - c I completed with positive pivots: B positive definite (certified)\n");
  if (up_ok && pd) { printf("CERTIFIED: tau <= second root <= U <= BAR + TOL  (BAR %s, TOL %s)\n", argv[4], argv[5]); return 0; }
  printf("NOT CERTIFIED\n"); return 1;
}
