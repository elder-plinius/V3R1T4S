#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
#include <thread>
#include <mpfr.h>

static mpfr_prec_t PREC = 256; // ~87 decimal digits (ample for 64+ fractional digits!)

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

static int NTHREADS = 4;

Mat matmul_par(const Mat& A, const Mat& B) {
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
    if (NTHREADS <= 1 || A.r < 32) { worker(0, A.r); return C; }
    std::vector<std::thread> ts;
    for (int t = 0; t < NTHREADS; ++t) {
        int r0 = (A.r * t) / NTHREADS, r1 = (A.r * (t + 1)) / NTHREADS;
        ts.emplace_back(worker, r0, r1);
    }
    for (auto& th : ts) th.join();
    return C;
}

Mat matmul_AT_B_par(const Mat& A, const Mat& B) {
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
    if (NTHREADS <= 1 || A.c < 32) { worker(0, A.c); return C; }
    std::vector<std::thread> ts;
    for (int t = 0; t < NTHREADS; ++t) {
        int i0 = (A.c * t) / NTHREADS, i1 = (A.c * (t + 1)) / NTHREADS;
        ts.emplace_back(worker, i0, i1);
    }
    for (auto& th : ts) th.join();
    return C;
}

Mat scale_cols(const Mat& A, const std::vector<Real>& diag) {
    Mat B(A.r, A.c);
    for (int i = 0; i < A.r; ++i)
        for (int j = 0; j < A.c; ++j)
            mpfr_mul(B(i, j).v, A(i, j).v, diag[j].v, MPFR_RNDN);
    return B;
}

Mat scale_rows(const std::vector<Real>& diag, const Mat& A) {
    Mat B(A.r, A.c);
    for (int i = 0; i < A.r; ++i)
        for (int j = 0; j < A.c; ++j)
            mpfr_mul(B(i, j).v, diag[i].v, A(i, j).v, MPFR_RNDN);
    return B;
}

Real trace_mat(const Mat& A) {
    Real s(0L);
    for (int i = 0; i < A.r; ++i) s += A(i, i);
    return s;
}

Real trace_AB(const Mat& A, const Mat& B) {
    Real s(0L);
    mpfr_t tmp; mpfr_init2(tmp, PREC);
    for (int i = 0; i < A.r; ++i)
        for (int k = 0; k < A.c; ++k) {
            mpfr_mul(tmp, A(i, k).v, B(k, i).v, MPFR_RNDN);
            mpfr_add(s.v, s.v, tmp, MPFR_RNDN);
        }
    mpfr_clear(tmp);
    return s;
}

void eigsy(const Mat& Ain, std::vector<Real>& evals, Mat& Z) {
    int n = Ain.r;
    Z = Ain;
    std::vector<Real> d(n), e(n);
    Real zero(0L), one(1L);
    for (int i = n - 1; i >= 1; --i) {
        int l = i - 1;
        Real h(0L), scale(0L);
        if (l > 0) {
            for (int k = 0; k <= l; ++k) scale += rabs(Z(i, k));
            if (rzero(scale)) {
                e[i] = Z(i, l);
            } else {
                for (int k = 0; k <= l; ++k) { Z(i, k) /= scale; h += Z(i, k) * Z(i, k); }
                Real f = Z(i, l), g = rsqrt(h);
                if (mpfr_sgn(f.v) >= 0) g = -g;
                e[i] = scale * g;
                h -= f * g;
                Z(i, l) = f - g;
                f = zero;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h;
                    g = zero;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h;
                    f += e[j] * Z(i, j);
                }
                Real hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j);
                    g = e[j] - hh * f;
                    e[j] = g;
                    for (int k = 0; k <= j; ++k) Z(j, k) -= (f * e[k] + g * Z(i, k));
                }
            }
        } else {
            e[i] = Z(i, l);
        }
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
        d[i] = Z(i, i);
        Z(i, i) = one;
        for (int j = 0; j <= l; ++j) { Z(j, i) = zero; Z(i, j) = zero; }
    }
    for (int i = 1; i < n; ++i) e[i - 1] = e[i];
    e[n - 1] = zero;
    Real eps;
    mpfr_set_ui_2exp(eps.v, 1, -(long)(PREC - 6), MPFR_RNDN);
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
                    if (rabs(f) > rabs(g)) {
                        c = g / f; r = rsqrt(c * c + one); e[i + 1] = f * r; s = one / r; c *= s;
                    } else {
                        s = f / g; r = rsqrt(s * s + one); e[i + 1] = g * r; c = one / r; s *= c;
                    }
                    g = d[i + 1] - p;
                    r = (d[i] - g) * s + Real(2L) * c * b;
                    p = s * r;
                    d[i + 1] = g + p;
                    g = c * r - b;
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

Real eval_kappa_diag(int mode, const std::vector<Real>& a0, const std::vector<Real>& a1, const Mat& F00, const Mat& F01) {
    int n0 = (int)a0.size(), n1 = (int)a1.size();
    std::vector<Real> a0_2(n0), a1_2(n1);
    Real num1(0L);
    for (int i = 0; i < n0; ++i) { a0_2[i] = a0[i] * a0[i]; num1 += a0_2[i] * a0_2[i]; }
    for (int i = 0; i < n1; ++i) { a1_2[i] = a1[i] * a1[i]; num1 += a1_2[i] * a1_2[i]; }

    Mat F10(n1, n0);
    for (int i = 0; i < n0; ++i) for (int j = 0; j < n1; ++j) F10(j, i) = F01(i, j);

    Mat AF00 = scale_rows(a0, F00);
    Mat AF01 = scale_rows(a0, F01);
    Mat AF10 = scale_rows(a1, F10);

    Mat AF00_2 = matmul_par(AF00, AF00);
    Real t0000 = trace_AB(AF00_2, AF00_2);
    Mat t10_00 = matmul_par(AF10, AF00_2);
    Real t1000 = trace_AB(t10_00, AF01);
    Real num2 = t0000 + Real(4L) * t1000;
    if (mode == 1) {
        Mat AF10_01 = matmul_par(AF10, AF01);
        num2 += Real(2L) * trace_AB(AF10_01, AF10_01);
    }
    Mat d00 = scale_rows(a0_2, F00);
    Real den = trace_AB(d00, d00);
    Mat d01 = scale_rows(a0_2, F01);
    Mat d10 = scale_rows(a1_2, F10);
    den += Real(2L) * trace_AB(d01, d10);
    return (num1 * num2) / (den * den);
}

void run_turbo_irf(const char* name, int mode, const std::vector<int>& chis, int digits) {
    printf("=== %s (Turbo Diagonal-Scaled Block-Sparse CTMRG) ===\n", name);
    std::vector<Real> a0(1, Real(1L)), a1(1, Real(1L));
    Mat F00(1, 1), F01(1, 1);
    F00(0, 0) = Real(1L); F01(0, 0) = Real(1L);

    Real tol, half(0.5);
    mpfr_set_str(tol.v, (mode == 0) ? "1e-48" : "1e-69", 10, MPFR_RNDN);

    for (int chi : chis) {
        Real prev_k(0L);
        int conv_step = 0;
        for (int step = 1; step <= 250; ++step) {
            int n0 = (int)a0.size(), n1 = (int)a1.size();
            Mat F10(n1, n0);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n1; ++j) F10(j, i) = F01(i, j);

            // O(n^2) diagonal scaling instead of O(n^3) matmul!
            Mat F00_A0 = scale_cols(F00, a0);
            Mat F01_A1 = scale_cols(F01, a1);
            Mat F10_A0 = scale_cols(F10, a0);

            Mat B00 = matmul_par(F00_A0, F00);
            Mat B00_1 = matmul_par(F01_A1, F10);
            Mat B00_tot(n0, n0);
            for (size_t i = 0; i < B00.d.size(); ++i) B00_tot.d[i] = B00.d[i] + B00_1.d[i];
            Mat B01 = matmul_par(F00_A0, F01);

            int N0 = n0 + n1;
            Mat Al0(N0, N0);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n0; ++j) Al0(i, j) = B00_tot(i, j);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n1; ++j) { Al0(i, n0 + j) = B01(i, j); Al0(n0 + j, i) = B01(i, j); }
            if (mode == 1) {
                Mat B11 = matmul_par(F10_A0, F01);
                for (int i = 0; i < n1; ++i) for (int j = 0; j < n1; ++j) Al0(n0 + i, n0 + j) = B11(i, j);
            }
            for (int i = 0; i < N0; ++i)
                for (int j = i + 1; j < N0; ++j) {
                    Real avg = (Al0(i, j) + Al0(j, i)) * half;
                    Al0(i, j) = avg; Al0(j, i) = avg;
                }

            Mat Al1 = (mode == 0) ? B00 : B00_tot;
            for (int i = 0; i < n0; ++i)
                for (int j = i + 1; j < n0; ++j) {
                    Real avg = (Al1(i, j) + Al1(j, i)) * half;
                    Al1(i, j) = avg; Al1(j, i) = avg;
                }

            // Diagonalize Al0 and Al1 IN PARALLEL!
            std::vector<Real> ev0, ev1;
            Mat V0, V1;
            std::thread t1([&]() { eigsy(Al1, ev1, V1); });
            eigsy(Al0, ev0, V0);
            t1.join();

            int c0 = std::min(N0, chi);
            int c1 = std::min(n0, chi);
            std::vector<int> idx0(N0), idx1(n0);
            for (int i = 0; i < N0; ++i) idx0[i] = i;
            for (int i = 0; i < n0; ++i) idx1[i] = i;
            std::sort(idx0.begin(), idx0.end(), [&](int x, int y) { return rabs(ev0[x]) > rabs(ev0[y]); });
            std::sort(idx1.begin(), idx1.end(), [&](int x, int y) { return rabs(ev1[x]) > rabs(ev1[y]); });

            Mat P0(N0, c0), P1(n0, c1);
            for (int col = 0; col < c0; ++col)
                for (int r = 0; r < N0; ++r) P0(r, col) = V0(r, idx0[col]);
            for (int col = 0; col < c1; ++col)
                for (int r = 0; r < n0; ++r) P1(r, col) = V1(r, idx1[col]);

            Mat Fl00(N0, N0);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n0; ++j) Fl00(i, j) = F00(i, j);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n1; ++j) { Fl00(i, n0 + j) = F01(i, j); Fl00(n0 + j, i) = F01(i, j); }

            Mat Fl01(N0, n0);
            for (int i = 0; i < n0; ++i) for (int j = 0; j < n0; ++j) Fl01(i, j) = F00(i, j);
            if (mode == 1) {
                for (int i = 0; i < n1; ++i) for (int j = 0; j < n0; ++j) Fl01(n0 + i, j) = F10(i, j);
            }

            a0.resize(c0); for (int i = 0; i < c0; ++i) a0[i] = ev0[idx0[i]];
            a1.resize(c1); for (int i = 0; i < c1; ++i) a1[i] = ev1[idx1[i]];

            F00 = matmul_AT_B_par(P0, matmul_par(Fl00, P0));
            F01 = matmul_AT_B_par(P0, matmul_par(Fl01, P1));
            for (int i = 0; i < c0; ++i)
                for (int j = i + 1; j < c0; ++j) {
                    Real avg = (F00(i, j) + F00(j, i)) * half;
                    F00(i, j) = avg; F00(j, i) = avg;
                }

            Real normA = rabs(a0[0]);
            for (auto& x : a0) x /= normA;
            for (auto& x : a1) x /= normA;

            Real normF(0L);
            for (auto& x : F00.d) if (rabs(x) > normF) normF = rabs(x);
            for (auto& x : F00.d) x /= normF;
            for (auto& x : F01.d) x /= normF;

            if (step >= 10 && step % 4 == 0) {
                Real cur_k = eval_kappa_diag(mode, a0, a1, F00, F01);
                if (step > 10 && rabs(cur_k - prev_k) < tol) {
                    conv_step = step;
                    prev_k = cur_k;
                    break;
                }
                prev_k = cur_k;
                conv_step = step;
            }
        }
        Real k_val = eval_kappa_diag(mode, a0, a1, F00, F01);
        printf("chi=%3d (step=%3d): %s\n", chi, conv_step, k_val.str(digits).c_str());
        fflush(stdout);
    }
}

int main(int argc, char** argv) {
    int mode = (argc > 1) ? atoi(argv[1]) : 1;
    NTHREADS = (argc > 2) ? atoi(argv[2]) : 4;
    if (mode == 0) { PREC = 192; run_turbo_irf("KING A247413", 0, {16, 24, 32, 44, 48, 52, 56, 60, 64}, 45); }
    else run_turbo_irf("HARD-SQUARE A085850", 1, {24, 48, 72, 88, 96, 100, 104, 108, 112}, 72);
    return 0;
}
