#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
#include <thread>
#include <mpfr.h>

static mpfr_prec_t PREC = 256;
static int NTHREADS = 2;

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

Mat matmul(const Mat& A, const Mat& B) {
    Mat C(A.r, B.c);
    auto worker = [&](int r0, int r1) {
        mpfr_t tmp; mpfr_init2(tmp, PREC);
        for (int i = r0; i < r1; ++i)
            for (int k = 0; k < A.c; ++k) {
                const mpfr_t& aik = A(i, k).v;
                if (mpfr_zero_p(aik)) continue;
                for (int j = 0; j < B.c; ++j) {
                    mpfr_mul(tmp, aik, B(k, j).v, MPFR_RNDN);
                    mpfr_add(C(i, j).v, C(i, j).v, tmp, MPFR_RNDN);
                }
            }
        mpfr_clear(tmp);
    };
    if (NTHREADS <= 1 || A.r < 20) { worker(0, A.r); return C; }
    std::vector<std::thread> ts;
    for (int t = 0; t < NTHREADS; ++t) {
        int r0 = (A.r * t) / NTHREADS, r1 = (A.r * (t + 1)) / NTHREADS;
        ts.emplace_back(worker, r0, r1);
    }
    for (auto& th : ts) th.join();
    return C;
}

Mat matmul_AT_B(const Mat& A, const Mat& B) {
    Mat C(A.c, B.c);
    auto worker = [&](int i0, int i1) {
        mpfr_t tmp; mpfr_init2(tmp, PREC);
        for (int i = i0; i < i1; ++i)
            for (int k = 0; k < A.r; ++k) {
                const mpfr_t& aki = A(k, i).v;
                if (mpfr_zero_p(aki)) continue;
                for (int j = 0; j < B.c; ++j) {
                    mpfr_mul(tmp, aki, B(k, j).v, MPFR_RNDN);
                    mpfr_add(C(i, j).v, C(i, j).v, tmp, MPFR_RNDN);
                }
            }
        mpfr_clear(tmp);
    };
    if (NTHREADS <= 1 || A.c < 20) { worker(0, A.c); return C; }
    std::vector<std::thread> ts;
    for (int t = 0; t < NTHREADS; ++t) {
        int i0 = (A.c * t) / NTHREADS, i1 = (A.c * (t + 1)) / NTHREADS;
        ts.emplace_back(worker, i0, i1);
    }
    for (auto& th : ts) th.join();
    return C;
}

Mat matmul_A_BT(const Mat& A, const Mat& B) {
    Mat C(A.r, B.r);
    auto worker = [&](int r0, int r1) {
        mpfr_t tmp; mpfr_init2(tmp, PREC);
        for (int i = r0; i < r1; ++i)
            for (int j = 0; j < B.r; ++j) {
                mpfr_t& cij = C(i, j).v;
                for (int k = 0; k < A.c; ++k) {
                    mpfr_mul(tmp, A(i, k).v, B(j, k).v, MPFR_RNDN);
                    mpfr_add(cij, cij, tmp, MPFR_RNDN);
                }
            }
        mpfr_clear(tmp);
    };
    if (NTHREADS <= 1 || A.r < 20) { worker(0, A.r); return C; }
    std::vector<std::thread> ts;
    for (int t = 0; t < NTHREADS; ++t) {
        int r0 = (A.r * t) / NTHREADS, r1 = (A.r * (t + 1)) / NTHREADS;
        ts.emplace_back(worker, r0, r1);
    }
    for (auto& th : ts) th.join();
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

Mat polar_factor_fast(const Mat& A) {
    Mat Q, R;
    thin_qr(A, Q, R);
    int n = R.r;
    Mat X = R;
    Real tol, half(0.5);
    mpfr_set_str(tol.v, "1e-66", 10, MPFR_RNDN);
    for (int it = 0; it < 28; ++it) {
        Mat Xinv;
        if (!invert_mat(X, Xinv)) break;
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
    return matmul(Q, X);
}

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

Mat add_mats(const Mat& A, const Mat& B) {
    Mat C(A.r, A.c);
    for (size_t i = 0; i < A.d.size(); ++i) C.d[i] = A.d[i] + B.d[i];
    return C;
}

// Factored 5-matmul apply_TL for 45-degree bipartite-decimated Hard-Square MPO!
Env apply_TL_hsq(const Env& X, const Env& AL) {
    int D = AL[0].r;
    Mat S = add_mats(X[0], X[1]);
    Mat Q0 = matmul(S, AL[0]);
    Mat M00 = matmul_AT_B(AL[0], Q0);
    Mat P1 = matmul(X[0], AL[1]);
    Mat T01 = matmul_AT_B(AL[0], P1);
    Mat T11 = matmul_AT_B(AL[1], P1);
    Env Y(2);
    Y[1] = M00;
    Y[0] = Mat(D, D);
    for (int i = 0; i < D; ++i)
        for (int j = 0; j < D; ++j)
            Y[0](i, j) = M00(i, j) + T01(i, j) + T01(j, i) + T11(i, j);
    return Y;
}

// Factored 6-matmul apply_HAC for 45-degree bipartite-decimated Hard-Square MPO (FR = FL)!
Env apply_HAC_hsq(const Env& X, const Env& FL) {
    Mat S = add_mats(FL[0], FL[1]);
    Mat SX0S = matmul(matmul(S, X[0]), S);
    Mat F0X1F0 = matmul(matmul(FL[0], X[1]), FL[0]);
    Mat F0X0F0 = matmul(matmul(FL[0], X[0]), FL[0]);
    Env Y(2);
    Y[0] = add_mats(SX0S, F0X1F0);
    Y[1] = add_mats(F0X0F0, F0X1F0);
    sym_matrices(Y);
    return Y;
}

// 4-matmul apply_HC for 45-degree bipartite-decimated Hard-Square MPO (FR = FL)!
Env apply_HC_hsq(const Env& X, const Env& FL) {
    Mat t0 = matmul(matmul(FL[0], X[0]), FL[0]);
    Mat t1 = matmul(matmul(FL[1], X[0]), FL[1]);
    Env Y = {add_mats(t0, t1)};
    sym_matrices(Y);
    return Y;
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

int main(int argc, char** argv) {
    NTHREADS = (argc > 1) ? atoi(argv[1]) : 2;
    printf("=== HARD-SQUARE A085850 (Parallel Factored 45-deg Decimated VUMPS, threads=%d) ===\n", NTHREADS);
    std::vector<int> Ds = {12, 28, 52, 80, 108, 120, 124, 128, 132};

    int D = 1;
    Env AL = env_zeros(2, 1, 1), AC = env_zeros(2, 1, 1);
    Mat C(1, 1);
    AL[0](0, 0) = Real(0.8); AL[1](0, 0) = Real(0.6);
    C(0, 0) = Real(1L);
    AC[0](0, 0) = Real(0.8); AC[1](0, 0) = Real(0.6);
    Env FL = env_zeros(2, 1, 1);
    FL[0](0, 0) = Real(1L); FL[1](0, 0) = Real(1L);

    Real tol_env_hi, half(0.5);
    mpfr_set_str(tol_env_hi.v, "1e-69", 10, MPFR_RNDN);

    for (int D_target : Ds) {
        while (D < D_target) {
            int D_new = std::min(D_target, 2 * D);
            Mat S = add_mats(FL[0], FL[1]);
            Env AR = {transpose(AL[0]), transpose(AL[1])};
            // L1[0][0] = S*AC[0] + FL[0]*AC[1], L1[1][0] = S*AC[0], L1[0][1] = FL[0]*(AC[0]+AC[1]), L1[1][1] = 0
            // R1[0][0] = AR[0]*S + AR[1]*FL[0], R1[1][0] = AR[0]*S, R1[0][1] = (AR[0]+AR[1])*FL[0], R1[1][1] = 0
            Mat L100 = add_mats(matmul(S, AC[0]), matmul(FL[0], AC[1]));
            Mat L110 = matmul(S, AC[0]);
            Mat L101 = matmul(FL[0], add_mats(AC[0], AC[1]));
            Mat R100 = add_mats(matmul(AR[0], S), matmul(AR[1], FL[0]));
            Mat R110 = matmul(AR[0], S);
            Mat R101 = matmul(add_mats(AR[0], AR[1]), FL[0]);

            Mat B00 = add_mats(matmul(L100, R100), matmul(L110, R110));
            Mat B01 = matmul(L100, R101);
            Mat B10 = matmul(L101, R100);
            Mat B11 = matmul(L101, R101);

            Mat H2X(2 * D, 2 * D);
            for (int i = 0; i < D; ++i)
                for (int j = 0; j < D; ++j) {
                    H2X(i, j) = B00(i, j);
                    H2X(i, D + j) = B01(i, j);
                    H2X(D + i, j) = B10(i, j);
                    H2X(D + i, D + j) = B11(i, j);
                }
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
            Env FL_pad = env_zeros(2, D_new, D_new);
            for (int a = 0; a < 2; ++a)
                for (int i = 0; i < D; ++i) for (int j = 0; j < D; ++j) FL_pad[a](i, j) = FL[a](i, j);
            Env FL_new = apply_TL_hsq(FL_pad, AL_new);
            sym_matrices(FL_new);
            FL = std::move(FL_new);
            AL = std::move(AL_new);
            C = std::move(C_new);
            AC = {matmul(AL[0], C), matmul(AL[1], C)};
            D = D_new;
        }

        // Adaptive tolerance: fast warm-up for small D, full 69-digit precision for D >= 68
        Real tol_grad, tol_env;
        int max_it = (D < 110) ? 10 : 18;
        if (D <= 52) { mpfr_set_str(tol_grad.v, "1e-18", 10, MPFR_RNDN); mpfr_set_str(tol_env.v, "1e-36", 10, MPFR_RNDN); }
        else if (D < 110) { mpfr_set_str(tol_grad.v, "1e-24", 10, MPFR_RNDN); mpfr_set_str(tol_env.v, "1e-48", 10, MPFR_RNDN); }
        else { mpfr_set_str(tol_grad.v, "1e-34", 10, MPFR_RNDN); mpfr_set_str(tol_env.v, "1e-68", 10, MPFR_RNDN); }

        Real lam_L(0L), grad(1L);
        int conv_it = 0;
        for (int it = 1; it <= max_it; ++it) {
            Real cur_tol = grad * Real(1e-3);
            if (cur_tol > Real(1e-6)) cur_tol = Real(1e-6);
            if (cur_tol < tol_env) cur_tol = tol_env;
            int n_rst = (grad > Real(1e-14)) ? 1 : 2;
            int km = (grad > Real(1e-14)) ? 6 : 8;

            lam_L = arnoldi_max([&](const Env& X) { return apply_TL_hsq(X, AL); }, FL, km, n_rst, cur_tol);
            sym_matrices(FL);
            {
                Real tr_pair = dot_mat(C, matmul(matmul(FL[0], C), FL[0])) + dot_mat(C, matmul(matmul(FL[1], C), FL[1]));
                if (mpfr_sgn(tr_pair.v) < 0) env_scale(FL, Real(-1L));
            }

            sym_matrices(AC);
            lanczos_max([&](const Env& X) { return apply_HAC_hsq(X, FL); }, AC, km, n_rst, cur_tol);
            sym_matrices(AC);
            Env Cenv = {C};
            sym_matrices(Cenv);
            lanczos_max([&](const Env& X) { return apply_HC_hsq(X, FL); }, Cenv, km, n_rst, cur_tol);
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
        lam_L = arnoldi_max([&](const Env& X) { return apply_TL_hsq(X, AL); }, FL, 12, 10, tol_env_hi);
        Real kap = rsqrt(lam_L);
        printf("D=%2d (it=%2d, grad=%.2e): kappa=%s\n", D, conv_it, grad.to_double(), kap.str(72).c_str());
        fflush(stdout);
    }
    return 0;
}
