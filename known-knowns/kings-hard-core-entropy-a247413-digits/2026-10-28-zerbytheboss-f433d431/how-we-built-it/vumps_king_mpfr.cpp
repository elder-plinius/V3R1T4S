#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
#include <mpfr.h>

static mpfr_prec_t PREC = 260; // ~87 decimal digits

struct Real {
    mpfr_t v;
    Real() { mpfr_init2(v, PREC); mpfr_set_ui(v, 0, MPFR_RNDN); }
    Real(double x) { mpfr_init2(v, PREC); mpfr_set_d(v, x, MPFR_RNDN); }
    Real(long x) { mpfr_init2(v, PREC); mpfr_set_si(v, x, MPFR_RNDN); }
    Real(const Real& o) { mpfr_init2(v, PREC); mpfr_set(v, o.v, MPFR_RNDN); }
    Real(Real&& o) noexcept { mpfr_init2(v, PREC); mpfr_swap(v, o.v); }
    Real& operator=(const Real& o) { if (this != &o) mpfr_set(v, o.v, MPFR_RNDN); return *this; }
    Real& operator=(Real&& o) noexcept { if (this != &o) mpfr_swap(v, o.v); return *this; }
    ~Real() { mpfr_clear(v); }
    double to_double() const { return mpfr_get_d(v, MPFR_RNDN); }
    std::string str(int digits = 72) const {
        char buf[256];
        mpfr_snprintf(buf, sizeof(buf), "%.*Rf", digits, v);
        return std::string(buf);
    }
};

inline Real operator+(const Real& a, const Real& b) { Real r; mpfr_add(r.v, a.v, b.v, MPFR_RNDN); return r; }
inline Real operator-(const Real& a, const Real& b) { Real r; mpfr_sub(r.v, a.v, b.v, MPFR_RNDN); return r; }
inline Real operator-(const Real& a) { Real r; mpfr_neg(r.v, a.v, MPFR_RNDN); return r; }
inline Real operator*(const Real& a, const Real& b) { Real r; mpfr_mul(r.v, a.v, b.v, MPFR_RNDN); return r; }
inline Real operator/(const Real& a, const Real& b) { Real r; mpfr_div(r.v, a.v, b.v, MPFR_RNDN); return r; }
inline Real& operator+=(Real& a, const Real& b) { mpfr_add(a.v, a.v, b.v, MPFR_RNDN); return a; }
inline Real& operator-=(Real& a, const Real& b) { mpfr_sub(a.v, a.v, b.v, MPFR_RNDN); return a; }
inline Real& operator*=(Real& a, const Real& b) { mpfr_mul(a.v, a.v, b.v, MPFR_RNDN); return a; }
inline Real& operator/=(Real& a, const Real& b) { mpfr_div(a.v, a.v, b.v, MPFR_RNDN); return a; }
inline Real rabs(const Real& a) { Real r; mpfr_abs(r.v, a.v, MPFR_RNDN); return r; }
inline Real rsqrt(const Real& a) { Real r; mpfr_sqrt(r.v, a.v, MPFR_RNDN); return r; }
inline Real rlog(const Real& a) { Real r; mpfr_log(r.v, a.v, MPFR_RNDN); return r; }
inline bool operator<(const Real& a, const Real& b) { return mpfr_cmp(a.v, b.v) < 0; }
inline bool operator>(const Real& a, const Real& b) { return mpfr_cmp(a.v, b.v) > 0; }
inline bool operator<=(const Real& a, const Real& b) { return mpfr_cmp(a.v, b.v) <= 0; }
inline bool rzero(const Real& a) { return mpfr_zero_p(a.v) != 0; }

struct Mat {
    int r, c;
    std::vector<Real> d;
    Mat(int r_=0, int c_=0) : r(r_), c(c_), d(r_*c_) {}
    Real& operator()(int i, int j) { return d[i*c + j]; }
    const Real& operator()(int i, int j) const { return d[i*c + j]; }
};

Mat transpose(const Mat& A) {
    Mat B(A.c, A.r);
    for (int i = 0; i < A.r; ++i) for (int j = 0; j < A.c; ++j) B(j, i) = A(i, j);
    return B;
}

void matmul_add(const Mat& A, const Mat& B, Mat& C) {
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (int i = 0; i < A.r; ++i)
        for (int k = 0; k < A.c; ++k) {
            const mpfr_t& aik = A(i, k).v;
            if (mpfr_zero_p(aik)) continue;
            for (int j = 0; j < B.c; ++j) {
                mpfr_mul(tmp, aik, B(k, j).v, MPFR_RNDN);
                mpfr_add(C(i, j).v, C(i, j).v, tmp, MPFR_RNDN);
            }
        }
    mpfr_clear(tmp);
}
Mat matmul(const Mat& A, const Mat& B) { Mat C(A.r, B.c); matmul_add(A, B, C); return C; }
Mat matmul_AT_B(const Mat& A, const Mat& B) {
    Mat C(A.c, B.c);
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (int k = 0; k < A.r; ++k)
        for (int i = 0; i < A.c; ++i) {
            const mpfr_t& aki = A(k, i).v;
            if (mpfr_zero_p(aki)) continue;
            for (int j = 0; j < B.c; ++j) {
                mpfr_mul(tmp, aki, B(k, j).v, MPFR_RNDN);
                mpfr_add(C(i, j).v, C(i, j).v, tmp, MPFR_RNDN);
            }
        }
    mpfr_clear(tmp);
    return C;
}
Mat matmul_A_BT(const Mat& A, const Mat& B) {
    Mat C(A.r, B.r);
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (int i = 0; i < A.r; ++i)
        for (int j = 0; j < B.r; ++j) {
            mpfr_t& cij = C(i, j).v;
            for (int k = 0; k < A.c; ++k) {
                mpfr_mul(tmp, A(i, k).v, B(j, k).v, MPFR_RNDN);
                mpfr_add(cij, cij, tmp, MPFR_RNDN);
            }
        }
    mpfr_clear(tmp);
    return C;
}
Real dot_mat(const Mat& A, const Mat& B) {
    Real s(0L);
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (size_t i = 0; i < A.d.size(); ++i) {
        mpfr_mul(tmp, A.d[i].v, B.d[i].v, MPFR_RNDN);
        mpfr_add(s.v, s.v, tmp, MPFR_RNDN);
    }
    mpfr_clear(tmp);
    return s;
}

void thin_qr(const Mat& A, Mat& Q, Mat& R) {
    int m = A.r, n = A.c;
    Q = A; R = Mat(n, n);
    for (int j = 0; j < n; ++j) {
        for (int pass = 0; pass < 2; ++pass)
            for (int i = 0; i < j; ++i) {
                Real h(0L);
                for (int k = 0; k < m; ++k) h += Q(k, i) * Q(k, j);
                R(i, j) += h;
                for (int k = 0; k < m; ++k) Q(k, j) -= h * Q(k, i);
            }
        Real nrm(0L);
        for (int k = 0; k < m; ++k) nrm += Q(k, j) * Q(k, j);
        nrm = rsqrt(nrm);
        R(j, j) = nrm;
        if (!rzero(nrm)) for (int k = 0; k < m; ++k) Q(k, j) /= nrm;
    }
}

void eigsy_dense(const Mat& Ain, std::vector<Real>& evals, Mat& Z) {
    int n = Ain.r;
    Z = Ain;
    std::vector<Real> d(n), e(n);
    Real zero(0L), one(1L);
    for (int i = n - 1; i >= 1; --i) {
        int l = i - 1;
        Real h(0L), scale(0L);
        if (l > 0) {
            for (int k = 0; k <= l; ++k) scale += rabs(Z(i, k));
            if (rzero(scale)) { e[i] = Z(i, l); }
            else {
                for (int k = 0; k <= l; ++k) { Z(i, k) /= scale; h += Z(i, k) * Z(i, k); }
                Real f = Z(i, l), g = rsqrt(h);
                if (mpfr_sgn(f.v) >= 0) g = -g;
                e[i] = scale * g; h -= f * g; Z(i, l) = f - g; f = zero;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h; g = zero;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h; f += e[j] * Z(i, j);
                }
                Real hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j); g = e[j] - hh * f; e[j] = g;
                    for (int k = 0; k <= j; ++k) Z(j, k) -= (f * e[k] + g * Z(i, k));
                }
            }
        } else { e[i] = Z(i, l); }
        d[i] = h;
    }
    d[0] = zero; e[0] = zero;
    for (int i = 0; i < n; ++i) {
        int l = i - 1;
        if (!rzero(d[i])) {
            for (int j = 0; j <= l; ++j) {
                Real g(0L);
                for (int k = 0; k <= l; ++k) g += Z(i, k) * Z(k, j);
                for (int k = 0; k <= l; ++k) Z(k, j) -= g * Z(k, i);
            }
        }
        d[i] = Z(i, i); Z(i, i) = one;
        for (int j = 0; j <= l; ++j) { Z(j, i) = zero; Z(i, j) = zero; }
    }
    for (int i = 1; i < n; ++i) e[i - 1] = e[i];
    e[n - 1] = zero;
    Real eps; mpfr_set_ui_2exp(eps.v, 1, -(long)(PREC - 6), MPFR_RNDN);
    for (int l = 0; l < n; ++l) {
        int iter = 0, m;
        do {
            for (m = l; m < n - 1; ++m) {
                Real dd = rabs(d[m]) + rabs(d[m + 1]);
                if (rabs(e[m]) <= eps * dd) break;
            }
            if (m != l) {
                if (++iter > 200) break;
                Real g = (d[l + 1] - d[l]) / (Real(2L) * e[l]);
                Real r = rsqrt(g * g + one);
                Real sr = (mpfr_sgn(g.v) >= 0) ? r : -r;
                g = d[m] - d[l] + e[l] / (g + sr);
                Real s(1L), c(1L), p(0L);
                for (int i = m - 1; i >= l; --i) {
                    Real f = s * e[i], b = c * e[i];
                    if (rabs(f) > rabs(g)) { c = g / f; r = rsqrt(c * c + one); e[i + 1] = f * r; s = one / r; c *= s; }
                    else { s = f / g; r = rsqrt(s * s + one); e[i + 1] = g * r; c = one / r; s *= c; }
                    g = d[i + 1] - p; r = (d[i] - g) * s + Real(2L) * c * b;
                    p = s * r; d[i + 1] = g + p; g = c * r - b;
                    for (int k = 0; k < n; ++k) {
                        f = Z(k, i + 1);
                        Z(k, i + 1) = s * Z(k, i) + c * f;
                        Z(k, i) = c * Z(k, i) - s * f;
                    }
                }
                d[l] -= p; e[l] = g; e[m] = zero;
            }
        } while (m != l);
    }
    evals = d;
}

// Fast LU inverse of n x n matrix; returns false if singular
bool invert_mat(const Mat& A, Mat& inv) {
    int n = A.r;
    Mat M = A;
    inv = Mat(n, n);
    for (int i = 0; i < n; ++i) inv(i, i) = Real(1L);
    Real tiny; mpfr_set_str(tiny.v, "1e-80", 10, MPFR_RNDN);
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (int col = 0; col < n; ++col) {
        int piv = col;
        Real best = rabs(M(col, col));
        for (int r = col + 1; r < n; ++r) {
            Real v = rabs(M(r, col));
            if (v > best) { best = v; piv = r; }
        }
        if (best <= tiny) { mpfr_clear(tmp); return false; }
        if (piv != col) {
            for (int j = 0; j < n; ++j) {
                std::swap(M(col, j), M(piv, j));
                std::swap(inv(col, j), inv(piv, j));
            }
        }
        Real d = Real(1L) / M(col, col);
        for (int j = col; j < n; ++j) M(col, j) *= d;
        for (int j = 0; j < n; ++j) inv(col, j) *= d;
        for (int r = 0; r < n; ++r) {
            if (r == col) continue;
            const Real fac = M(r, col);
            if (rzero(fac)) continue;
            M(r, col) = Real(0L);
            for (int j = col + 1; j < n; ++j) {
                mpfr_mul(tmp, fac.v, M(col, j).v, MPFR_RNDN);
                mpfr_sub(M(r, j).v, M(r, j).v, tmp, MPFR_RNDN);
            }
            for (int j = 0; j < n; ++j) {
                mpfr_mul(tmp, fac.v, inv(col, j).v, MPFR_RNDN);
                mpfr_sub(inv(r, j).v, inv(r, j).v, tmp, MPFR_RNDN);
            }
        }
    }
    mpfr_clear(tmp);
    return true;
}

void jacobi_svd_fallback(const Mat& Ain, Mat& U, std::vector<Real>& S, Mat& V) {
    int m = Ain.r, n = Ain.c;
    U = Ain; V = Mat(n, n);
    for (int i = 0; i < n; ++i) V(i, i) = Real(1L);
    Real eps; mpfr_set_ui_2exp(eps.v, 1, -(long)(PREC - 10), MPFR_RNDN);
    Real one(1L), two(2L);
    for (int sweep = 0; sweep < 45; ++sweep) {
        bool conv = true;
        for (int p = 0; p < n - 1; ++p)
            for (int q = p + 1; q < n; ++q) {
                Real app(0L), aqq(0L), apq(0L);
                for (int k = 0; k < m; ++k) { app += U(k, p)*U(k, p); aqq += U(k, q)*U(k, q); apq += U(k, p)*U(k, q); }
                if (rabs(apq) <= eps * rsqrt(app * aqq)) continue;
                conv = false;
                Real tau = (aqq - app) / (two * apq);
                Real t = (mpfr_sgn(tau.v) >= 0) ? (one / (tau + rsqrt(one + tau*tau))) : (-one / (-tau + rsqrt(one + tau*tau)));
                Real c = one / rsqrt(one + t*t), s = t * c;
                for (int k = 0; k < m; ++k) { Real up = U(k, p), uq = U(k, q); U(k, p) = c*up - s*uq; U(k, q) = s*up + c*uq; }
                for (int k = 0; k < n; ++k) { Real vp = V(k, p), vq = V(k, q); V(k, p) = c*vp - s*vq; V(k, q) = s*vp + c*vq; }
            }
        if (conv) break;
    }
    S.resize(n);
    for (int j = 0; j < n; ++j) {
        Real nrm(0L);
        for (int k = 0; k < m; ++k) nrm += U(k, j)*U(k, j);
        S[j] = rsqrt(nrm);
        if (!rzero(S[j])) for (int k = 0; k < m; ++k) U(k, j) /= S[j];
    }
}

// Ultra-fast polar factor of m x n matrix A (m >= n) using QR + Higham Scaled Newton Polar!
Mat polar_factor_fast(const Mat& A) {
    Mat Q, R;
    thin_qr(A, Q, R);
    int n = R.r;
    Mat X = R;
    Real tol, half(0.5);
    mpfr_set_str(tol.v, "1e-66", 10, MPFR_RNDN);
    bool ok = true;
    for (int it = 0; it < 28; ++it) {
        Mat Xinv;
        if (!invert_mat(X, Xinv)) { ok = false; break; }
        Real nX = rsqrt(dot_mat(X, X));
        Real nXi = rsqrt(dot_mat(Xinv, Xinv));
        Real gamma = rsqrt(nXi / nX);
        Real invg = Real(1L) / gamma;
        Real diff2(0L);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j) {
                Real xnew = (gamma * X(i, j) + invg * Xinv(j, i)) * half;
                Real d = xnew - X(i, j);
                diff2 += d * d;
                X(i, j) = xnew;
            }
        if (rsqrt(diff2) <= tol * rsqrt(Real((long)n))) break;
    }
    if (!ok) {
        Mat U, V; std::vector<Real> S;
        jacobi_svd_fallback(R, U, S, V);
        X = matmul_A_BT(U, V);
    }
    return matmul(Q, X);
}

// Fast exact polar factor for SYMMETRIC n x n matrix C = Q diag(lam) Q^T -> U_C = Q diag(sgn(lam)) Q^T
Mat polar_factor_sym(const Mat& C) {
    int n = C.r;
    std::vector<Real> ev; Mat V;
    eigsy_dense(C, ev, V);
    Mat Vs(n, n);
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            Vs(i, j) = (mpfr_sgn(ev[j].v) >= 0) ? V(i, j) : -V(i, j);
    return matmul_A_BT(Vs, V);
}

struct Entry { int s, sp, a, b; };
struct MPO {
    int mode; // 0=King, 2=MD, 3=DecHSQ
    int DW;
    std::vector<Entry> entries;
};

MPO make_mpo(int mode) {
    MPO m; m.mode = mode; m.DW = 2;
    if (mode == 0) { // King: F_R[0] = F_L[0]+F_L[1], F_R[1] = F_L[0]
        m.entries = {{0,0,0,0}, {0,0,1,0}, {0,1,0,1}, {1,0,0,1}};
    } else if (mode == 2) { // Monomer-Dimer: F_R = F_L
        for (int s = 0; s < 2; ++s)
            for (int sp = 0; sp < 2; ++sp)
                for (int a = 0; a < 2; ++a)
                    for (int b = 0; b < 2; ++b)
                        if (s + sp + a + b <= 1) m.entries.push_back({s, sp, a, b});
    } else { // mode == 3: 45-deg Decimated Hard-Square: F_R = F_L
        int L[2][2] = {{1, 0}, {1, 1}};
        for (int s = 0; s < 2; ++s)
            for (int sp = 0; sp < 2; ++sp) {
                int u = (1 - s) * (1 - sp);
                for (int a = 0; a < 2; ++a)
                    for (int b = 0; b < 2; ++b)
                        if (L[u][a] * L[u][b] == 1) m.entries.push_back({s, sp, a, b});
            }
    }
    return m;
}

using Env = std::vector<Mat>;
Real env_dot(const Env& X, const Env& Y) { Real s(0L); for (size_t k = 0; k < X.size(); ++k) s += dot_mat(X[k], Y[k]); return s; }
void env_scale(Env& X, const Real& a) { for (auto& M : X) for (auto& v : M.d) v *= a; }
void env_axpy(Env& Y, const Real& a, const Env& X) {
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (size_t k = 0; k < Y.size(); ++k)
        for (size_t i = 0; i < Y[k].d.size(); ++i) {
            mpfr_mul(tmp, a.v, X[k].d[i].v, MPFR_RNDN);
            mpfr_add(Y[k].d[i].v, Y[k].d[i].v, tmp, MPFR_RNDN);
        }
    mpfr_clear(tmp);
}
Env env_zeros(int K, int r, int c) { Env E(K); for (int k = 0; k < K; ++k) E[k] = Mat(r, c); return E; }

void sym_matrices(Env& F) {
    Real half(0.5);
    for (auto& M : F)
        for (int i = 0; i < M.r; ++i)
            for (int j = i + 1; j < M.c; ++j) {
                Real avg = (M(i, j) + M(j, i)) * half;
                M(i, j) = avg; M(j, i) = avg;
            }
}

Env derive_FR(const MPO& mpo, const Env& FL) {
    if (mpo.mode == 0) {
        // Exact algebraic reflection symmetry for King MPO: FR[0] = FL[0] + FL[1], FR[1] = FL[0]!
        int D = FL[0].r;
        Env FR = env_zeros(2, D, D);
        for (size_t i = 0; i < FL[0].d.size(); ++i) {
            FR[0].d[i] = FL[0].d[i] + FL[1].d[i];
            FR[1].d[i] = FL[0].d[i];
        }
        return FR;
    }
    return FL;
}

template<typename ApplyFn>
Real lanczos_max(ApplyFn apply, Env& v0, int krylov_m, int max_restarts, const Real& tol) {
    Real nrm = rsqrt(env_dot(v0, v0));
    env_scale(v0, Real(1L) / nrm);
    Real best_lam(0L);
    Real tiny; mpfr_set_ui_2exp(tiny.v, 1, -(long)(PREC - 18), MPFR_RNDN);
    for (int rst = 0; rst < max_restarts; ++rst) {
        std::vector<Env> Q; Q.reserve(krylov_m + 1); Q.push_back(v0);
        Mat H(krylov_m, krylov_m);
        int actual_m = 0;
        for (int j = 0; j < krylov_m; ++j) {
            Env w = apply(Q[j]);
            for (int pass = 0; pass < 2; ++pass)
                for (int i = 0; i <= j; ++i) {
                    Real h = env_dot(Q[i], w);
                    if (pass == 0) { H(i, j) = h; H(j, i) = h; } else { H(i, j) += h; H(j, i) += h; }
                    env_axpy(w, -h, Q[i]);
                }
            Real beta = rsqrt(env_dot(w, w));
            actual_m = j + 1;
            if (j + 1 < krylov_m) {
                if (beta <= tiny) break;
                H(j + 1, j) = beta; H(j, j + 1) = beta;
                env_scale(w, Real(1L) / beta);
                Q.push_back(std::move(w));
            }
        }
        Mat Hm(actual_m, actual_m);
        for (int i = 0; i < actual_m; ++i) for (int j = 0; j < actual_m; ++j) Hm(i, j) = H(i, j);
        std::vector<Real> evals; Mat Z;
        eigsy_dense(Hm, evals, Z);
        int best = 0;
        for (int i = 1; i < actual_m; ++i) if (evals[i] > evals[best]) best = i;
        best_lam = evals[best];
        Env vnew = env_zeros((int)v0.size(), v0[0].r, v0[0].c);
        for (int i = 0; i < actual_m; ++i) env_axpy(vnew, Z(i, best), Q[i]);
        Real rn = rsqrt(env_dot(vnew, vnew));
        env_scale(vnew, Real(1L) / rn);
        Env Av = apply(vnew);
        env_axpy(Av, -best_lam, vnew);
        Real res = rsqrt(env_dot(Av, Av));
        v0 = std::move(vnew);
        if (res <= tol * (Real(1L) + rabs(best_lam))) break;
    }
    return best_lam;
}

template<typename ApplyFn>
Real arnoldi_max(ApplyFn apply, Env& v0, int krylov_m, int max_restarts, const Real& tol) {
    Real nrm = rsqrt(env_dot(v0, v0));
    env_scale(v0, Real(1L) / nrm);
    Real best_lam(0L);
    Real tiny; mpfr_set_ui_2exp(tiny.v, 1, -(long)(PREC - 18), MPFR_RNDN);
    for (int rst = 0; rst < max_restarts; ++rst) {
        std::vector<Env> Q; Q.reserve(krylov_m + 1); Q.push_back(v0);
        Mat H(krylov_m, krylov_m);
        int actual_m = 0;
        for (int j = 0; j < krylov_m; ++j) {
            Env w = apply(Q[j]);
            for (int pass = 0; pass < 2; ++pass)
                for (int i = 0; i <= j; ++i) {
                    Real h = env_dot(Q[i], w);
                    H(i, j) += h;
                    env_axpy(w, -h, Q[i]);
                }
            Real beta = rsqrt(env_dot(w, w));
            actual_m = j + 1;
            if (j + 1 < krylov_m) {
                if (beta <= tiny) break;
                H(j + 1, j) = beta;
                env_scale(w, Real(1L) / beta);
                Q.push_back(std::move(w));
            }
        }
        std::vector<Real> y(actual_m, Real(0L)), ynext(actual_m);
        y[0] = Real(1L);
        Real lam(0L), shift(3L);
        for (int it = 0; it < 200; ++it) {
            for (int i = 0; i < actual_m; ++i) {
                Real s = shift * y[i];
                for (int j = 0; j < actual_m; ++j) s += H(i, j) * y[j];
                ynext[i] = s;
            }
            Real yn(0L), rq(0L);
            for (int i = 0; i < actual_m; ++i) { yn += ynext[i]*ynext[i]; rq += y[i]*ynext[i]; }
            yn = rsqrt(yn);
            if (rzero(yn)) break;
            lam = rq - shift;
            for (int i = 0; i < actual_m; ++i) y[i] = ynext[i] / yn;
            if (it > 10 && it % 5 == 0) {
                Real res2(0L);
                for (int i = 0; i < actual_m; ++i) {
                    Real s(0L);
                    for (int j = 0; j < actual_m; ++j) s += H(i, j) * y[j];
                    Real diff = s - lam * y[i];
                    res2 += diff * diff;
                }
                if (rsqrt(res2) <= tol) break;
            }
        }
        Env vnew = env_zeros((int)v0.size(), v0[0].r, v0[0].c);
        for (int i = 0; i < actual_m; ++i) env_axpy(vnew, y[i], Q[i]);
        Real rn = rsqrt(env_dot(vnew, vnew));
        env_scale(vnew, Real(1L) / rn);
        Env Av = apply(vnew);
        best_lam = env_dot(vnew, Av);
        env_axpy(Av, -best_lam, vnew);
        Real res = rsqrt(env_dot(Av, Av));
        v0 = std::move(vnew);
        if (res <= tol * (Real(1L) + rabs(best_lam))) break;
    }
    return best_lam;
}

void run_sym_vumps(const char* name, int mode, const std::vector<int>& Ds, int digits) {
    printf("=== %s (Turbo Reflection-Symmetric VUMPS) ===\n", name);
    MPO mpo = make_mpo(mode);
    int DW = mpo.DW;

    int D = 1;
    Env AL = env_zeros(2, 1, 1), AC = env_zeros(2, 1, 1);
    Mat C(1, 1);
    AL[0](0, 0) = Real(0.8); AL[1](0, 0) = Real(0.6);
    C(0, 0) = Real(1L);
    AC[0](0, 0) = Real(0.8); AC[1](0, 0) = Real(0.6);

    Env FL = env_zeros(DW, 1, 1);
    for (int a = 0; a < DW; ++a) FL[a](0, 0) = Real(1L);

    Real tol_env, tol_grad, half(0.5);
    mpfr_set_str(tol_env.v, (mode == 3) ? "1e-69" : "1e-48", 10, MPFR_RNDN);
    mpfr_set_str(tol_grad.v, (mode == 3) ? "1e-34" : "1e-23", 10, MPFR_RNDN);

    for (int D_target : Ds) {
        while (D < D_target) {
            int D_new = std::min(D_target, 2 * D);
            Env FR = derive_FR(mpo, FL);
            // Symmetric 2-site expansion: H2X is SYMMETRIC (2D x 2D)! Use eigsy instead of jacobi_svd!
            std::vector<Env> L1(DW), R1(DW);
            for (int m = 0; m < DW; ++m) { L1[m] = env_zeros(2, D, D); R1[m] = env_zeros(2, D, D); }
            Env AR = {transpose(AL[0]), transpose(AL[1])};
            for (auto& e : mpo.entries) {
                matmul_add(FL[e.a], AC[e.sp], L1[e.b][e.s]);
                matmul_add(AR[e.sp], FR[e.b], R1[e.a][e.s]);
            }
            Mat H2X(2 * D, 2 * D);
            for (int s1 = 0; s1 < 2; ++s1)
                for (int s2 = 0; s2 < 2; ++s2) {
                    Mat blk(D, D);
                    for (int m = 0; m < DW; ++m) matmul_add(L1[m][s1], R1[m][s2], blk);
                    for (int i = 0; i < D; ++i)
                        for (int j = 0; j < D; ++j)
                            H2X(s1 * D + i, s2 * D + j) = blk(i, j);
                }
            // Project (I - AL AL^T) H2X (I - AL AL^T) -> SYMMETRIC!
            Mat ALs(2 * D, D);
            for (int s = 0; s < 2; ++s)
                for (int i = 0; i < D; ++i)
                    for (int j = 0; j < D; ++j)
                        ALs(s * D + i, j) = AL[s](i, j);
            Mat P = H2X;
            Mat t1 = matmul(ALs, matmul_AT_B(ALs, P));
            for (size_t i = 0; i < P.d.size(); ++i) P.d[i] -= t1.d[i];
            Mat t2 = matmul_A_BT(matmul(P, ALs), ALs);
            for (size_t i = 0; i < P.d.size(); ++i) P.d[i] -= t2.d[i];
            // Symmetrize P and take top extra eigenvectors by |eval|!
            for (int i = 0; i < 2 * D; ++i)
                for (int j = i + 1; j < 2 * D; ++j) {
                    Real avg = (P(i, j) + P(j, i)) * half;
                    P(i, j) = avg; P(j, i) = avg;
                }
            std::vector<Real> ev; Mat V;
            eigsy_dense(P, ev, V);
            std::vector<int> idx(2 * D);
            for (int i = 0; i < 2 * D; ++i) idx[i] = i;
            std::sort(idx.begin(), idx.end(), [&](int a, int b) { return rabs(ev[a]) > rabs(ev[b]); });

            int extra = D_new - D;
            Mat NL(2 * D, extra);
            for (int j = 0; j < extra; ++j)
                for (int r = 0; r < 2 * D; ++r) NL(r, j) = V(r, idx[j]);
            // Orthonormalize NL strictly against ALs and itself
            for (int j = 0; j < extra; ++j) {
                for (int pass = 0; pass < 2; ++pass) {
                    for (int i = 0; i < D; ++i) {
                        Real h(0L);
                        for (int k = 0; k < 2 * D; ++k) h += ALs(k, i) * NL(k, j);
                        for (int k = 0; k < 2 * D; ++k) NL(k, j) -= h * ALs(k, i);
                    }
                    for (int i = 0; i < j; ++i) {
                        Real h(0L);
                        for (int k = 0; k < 2 * D; ++k) h += NL(k, i) * NL(k, j);
                        for (int k = 0; k < 2 * D; ++k) NL(k, j) -= h * NL(k, i);
                    }
                }
                Real nrm(0L);
                for (int k = 0; k < 2 * D; ++k) nrm += NL(k, j) * NL(k, j);
                if (nrm < Real(1e-20)) {
                    for (int cand = 0; cand < 2 * D; ++cand) {
                        for (int k = 0; k < 2 * D; ++k) NL(k, j) = (k == cand) ? Real(1L) : Real(0L);
                        for (int pass = 0; pass < 2; ++pass) {
                            for (int i = 0; i < D; ++i) {
                                Real h(0L);
                                for (int k = 0; k < 2 * D; ++k) h += ALs(k, i) * NL(k, j);
                                for (int k = 0; k < 2 * D; ++k) NL(k, j) -= h * ALs(k, i);
                            }
                            for (int i = 0; i < j; ++i) {
                                Real h(0L);
                                for (int k = 0; k < 2 * D; ++k) h += NL(k, i) * NL(k, j);
                                for (int k = 0; k < 2 * D; ++k) NL(k, j) -= h * NL(k, i);
                            }
                        }
                        nrm = Real(0L);
                        for (int k = 0; k < 2 * D; ++k) nrm += NL(k, j) * NL(k, j);
                        if (nrm > Real(1e-6)) break;
                    }
                }
                nrm = rsqrt(nrm);
                for (int k = 0; k < 2 * D; ++k) NL(k, j) /= nrm;
            }

            Env AL_new = env_zeros(2, D_new, D_new);
            Mat C_new(D_new, D_new);
            for (int s = 0; s < 2; ++s)
                for (int i = 0; i < D; ++i) {
                    for (int j = 0; j < D; ++j) AL_new[s](i, j) = AL[s](i, j);
                    for (int j = 0; j < extra; ++j) AL_new[s](i, D + j) = NL(s * D + i, j);
                }
            for (int i = 0; i < D; ++i) for (int j = 0; j < D; ++j) C_new(i, j) = C(i, j);
            Env FL_pad = env_zeros(DW, D_new, D_new);
            for (int a = 0; a < DW; ++a)
                for (int i = 0; i < D; ++i) for (int j = 0; j < D; ++j) FL_pad[a](i, j) = FL[a](i, j);
            Env FL_new = env_zeros(DW, D_new, D_new);
            for (auto& e : mpo.entries) {
                Mat tmp = matmul(FL_pad[e.a], AL_new[e.sp]);
                Mat t2 = matmul_AT_B(AL_new[e.s], tmp);
                for (size_t idx2 = 0; idx2 < t2.d.size(); ++idx2) FL_new[e.b].d[idx2] += t2.d[idx2];
            }
            sym_matrices(FL_new);
            FL = std::move(FL_new);
            AL = std::move(AL_new);
            C = std::move(C_new);
            AC = {matmul(AL[0], C), matmul(AL[1], C)};
            D = D_new;
        }

        // Reflection-symmetric VUMPS loop!
        Real lam_L(0L), grad(1L);
        int conv_it = 0;
        for (int it = 1; it <= 90; ++it) {
            Real cur_tol = grad * Real(1e-3);
            if (cur_tol > Real(1e-6)) cur_tol = Real(1e-6);
            if (cur_tol < tol_env) cur_tol = tol_env;
            int n_rst = (grad > Real(1e-12)) ? 1 : 2;
            int km = (grad > Real(1e-12)) ? 8 : 10;

            auto apply_TL = [&](const Env& X) {
                Env Y = env_zeros(DW, D, D);
                for (auto& e : mpo.entries) {
                    Mat tmp = matmul(X[e.a], AL[e.sp]);
                    Mat t2 = matmul_AT_B(AL[e.s], tmp);
                    for (size_t idx2 = 0; idx2 < t2.d.size(); ++idx2) Y[e.b].d[idx2] += t2.d[idx2];
                }
                return Y;
            };
            lam_L = arnoldi_max(apply_TL, FL, km, n_rst, cur_tol);
            sym_matrices(FL);
            Env FR = derive_FR(mpo, FL);
            // Ensure <C, FL C FR> > 0 (since FR is linear in FL, FL*FR is always >= 0 if FL has consistent sign, check anyway!)
            {
                Real tr_pair(0L);
                for (int a = 0; a < DW; ++a) tr_pair += dot_mat(C, matmul(matmul(FL[a], C), FR[a]));
                if (mpfr_sgn(tr_pair.v) < 0) { env_scale(FL, Real(-1L)); FR = derive_FR(mpo, FL); }
            }

            auto apply_HAC = [&](const Env& X) {
                Env Y = env_zeros(2, D, D);
                for (auto& e : mpo.entries) {
                    Mat tmp = matmul(FL[e.a], X[e.sp]);
                    matmul_add(tmp, FR[e.b], Y[e.s]);
                }
                // Enforce reflection symmetry X[s]^T = X[s] on symmetric subspace!
                sym_matrices(Y);
                return Y;
            };
            auto apply_HC = [&](const Env& X) {
                Env Y = env_zeros(1, D, D);
                for (int a = 0; a < DW; ++a) {
                    Mat tmp = matmul(FL[a], X[0]);
                    matmul_add(tmp, FR[a], Y[0]);
                }
                sym_matrices(Y);
                return Y;
            };

            sym_matrices(AC);
            lanczos_max(apply_HAC, AC, km, n_rst, cur_tol);
            sym_matrices(AC);
            Env Cenv = {C};
            sym_matrices(Cenv);
            lanczos_max(apply_HC, Cenv, km, n_rst, cur_tol);
            C = std::move(Cenv[0]);

            Mat AC_L(2 * D, D);
            for (int s = 0; s < 2; ++s)
                for (int i = 0; i < D; ++i)
                    for (int j = 0; j < D; ++j)
                        AC_L(s * D + i, j) = AC[s](i, j);
            Mat U_ACL = polar_factor_fast(AC_L);
            Mat U_CL = polar_factor_sym(C);
            Mat AL_mat = matmul_A_BT(U_ACL, U_CL);
            for (int s = 0; s < 2; ++s)
                for (int i = 0; i < D; ++i)
                    for (int j = 0; j < D; ++j)
                        AL[s](i, j) = AL_mat(s * D + i, j);

            Real gL2(0L);
            for (int s = 0; s < 2; ++s) {
                Mat ALC = matmul(AL[s], C);
                for (size_t idx2 = 0; idx2 < AC[s].d.size(); ++idx2) {
                    Real dL = AC[s].d[idx2] - ALC.d[idx2];
                    gL2 += dL * dL;
                }
            }
            grad = rsqrt(gL2);
            conv_it = it;
            if (grad <= tol_grad) break;
        }
        // Always perform final tight eigenvalue evaluation of lam_L!
        auto apply_TL_final = [&](const Env& X) {
            Env Y = env_zeros(DW, D, D);
            for (auto& e : mpo.entries) {
                Mat tmp = matmul(X[e.a], AL[e.sp]);
                Mat t2 = matmul_AT_B(AL[e.s], tmp);
                for (size_t idx2 = 0; idx2 < t2.d.size(); ++idx2) Y[e.b].d[idx2] += t2.d[idx2];
            }
            return Y;
        };
        lam_L = arnoldi_max(apply_TL_final, FL, 14, 12, tol_env);

        if (mode == 2) {
            Real h2 = rlog(lam_L);
            printf("D=%2d (it=%2d, grad=%.2e): h2=%s  kappa=%s\n", D, conv_it, grad.to_double(), h2.str(digits).c_str(), lam_L.str(digits).c_str());
        } else if (mode == 3) {
            Real kap = rsqrt(lam_L);
            printf("D=%2d (it=%2d, grad=%.2e): kappa=%s\n", D, conv_it, grad.to_double(), kap.str(digits).c_str());
        } else {
            printf("D=%2d (it=%2d, grad=%.2e): kappa=%s\n", D, conv_it, grad.to_double(), lam_L.str(digits).c_str());
        }
        fflush(stdout);
    }
}

int main(int argc, char** argv) {
    if (argc > 1 && atoi(argv[1]) != 3) PREC = 192;
    int mode = (argc > 1) ? atoi(argv[1]) : 0;
    if (mode == 0) run_sym_vumps("KING A247413", 0, {16, 28, 40, 48, 52, 56, 60, 64, 68}, 45);
    else if (mode == 2) run_sym_vumps("MONOMER-DIMER A028420", 2, {12, 16, 20, 24, 28, 32}, 45);
    else if (mode == 3) run_sym_vumps("HARD-SQUARE A085850 (45-deg Decimated)", 3, {12, 20, 28, 36, 44, 52, 56, 60, 64}, 72);
    return 0;
}
