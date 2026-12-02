// TTP Engine v5: Unshackled Strategic-Oscillation TTSA
// (`scans/2026-11-28-ttp-charlie/ttsa_v5.cpp`)
//
// Upgrades over ttsa_v4:
//   1. Removes the 8s-18s `cur = bestS` snap-back leash in modes 20/21: uses long 60s-90s
//      Anagnostopoulos strategic-oscillation cooling phases (`T: 0.45..0.90 * avg_d -> 0.025 * avg_d`),
//      reheating from `bestS` only when a full cooling phase stalls without improving `bestF`.
//   2. Dynamic infeasible bridge `v_cap = max(14, n / 2)` (vs fixed 6 in v4) with smooth concave
//      violation penalty and adaptive `w` oscillation, letting multi-slot PartialSwapTeams /
//      PartialSwapRounds cross infeasible bridges on n=18..40.
//   3. Excess short-trip & violation biased team sampling (40% weighted toward teams with singleton/
//      2-game away trips or violations, 60% uniform).
//   4. Reports `psr_valid_pct` & `pst_valid_pct` mobility diagnostics in output JSON.
//
// Modes:
//   2  = Random two-perm melt + long strategic oscillation
//   20 = Unshackled strategic oscillation from input schedule (0.45*avg_d phases)
//   21 = Deep basin-hopper from input schedule (0.85*avg_d phases)
//   22 = Tight ratchet polish from input schedule (14s waves, v_cap=8, 0.24*avg_d)
//
// Usage: ./ttsa_v5 <dist.txt> <seconds> <seed> <mode> <out.sched> <out_stats.json> [init.sched]

#include <algorithm>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <numeric>
#include <random>
#include <sys/resource.h>
#include <vector>

using namespace std;

static constexpr int MAXN = 42;
static constexpr int MAXR = 80;

struct State {
    int n = 0;
    int R = 0;
    int8_t S[MAXN][MAXR];
    int8_t home_slot[MAXN][MAXN];
    int64_t row_tr[MAXN];
    int row_v[MAXN];
    int64_t tot_tr = 0;
    int tot_v = 0;
};

static int64_t D[MAXN][MAXN];
static int nearest_nbr[MAXN][MAXN];

static inline int opp_of(int8_t v) { return (v > 0 ? v : -v) - 1; }
static inline int loc_of(int t, int8_t v) { return v > 0 ? t : (-v - 1); }

static inline void eval_raw_row(const int8_t* __restrict__ row, int t, int R, int64_t& tr_out, int& v_out) {
    int prev_loc = t, run = 0, prev_home = -1, prev_opp = -1, v = 0;
    int64_t tr = 0;
    for (int r = 0; r < R; ++r) {
        int8_t val = row[r];
        int is_h = (val > 0);
        int op = (is_h ? val : -val) - 1;
        int loc = is_h ? t : op;
        tr += D[prev_loc][loc];
        prev_loc = loc;
        if (is_h == prev_home) { if (++run > 3) ++v; } else { prev_home = is_h; run = 1; }
        if (op == prev_opp) ++v;
        prev_opp = op;
    }
    tr += D[prev_loc][t];
    tr_out = tr;
    v_out = v;
}

static inline int count_short_trip_weight(const int8_t* __restrict__ row, int R) {
    int wt = 1;
    int away_run = 0;
    for (int r = 0; r < R; ++r) {
        if (row[r] < 0) {
            ++away_run;
        } else if (away_run > 0) {
            if (away_run == 1) wt += 4;
            else if (away_run == 2) wt += 2;
            away_run = 0;
        }
    }
    if (away_run == 1) wt += 4;
    else if (away_run == 2) wt += 2;
    return wt;
}

static inline void single_slot_delta(const State& st, int t, int q, int8_t new_val, int64_t& d_tr, int& d_v) {
    const int R = st.R;
    const int8_t* __restrict__ row = st.S[t];
    int8_t old_val = row[q];
    if (old_val == new_val) { d_tr = 0; d_v = 0; return; }

    int prev_loc = (q == 0) ? t : loc_of(t, row[q - 1]);
    int next_loc = (q + 1 == R) ? t : loc_of(t, row[q + 1]);
    int old_loc = loc_of(t, old_val);
    int new_loc = loc_of(t, new_val);
    d_tr = (D[prev_loc][new_loc] + D[new_loc][next_loc]) - (D[prev_loc][old_loc] + D[old_loc][next_loc]);

    int dv = 0;
    int old_op = opp_of(old_val), new_op = opp_of(new_val);
    if (q > 0) { int p_op = opp_of(row[q - 1]); dv += (new_op == p_op) - (old_op == p_op); }
    if (q + 1 < R) { int n_op = opp_of(row[q + 1]); dv += (new_op == n_op) - (old_op == n_op); }
    if ((old_val > 0) != (new_val > 0)) {
        int s0 = max(0, q - 3), s1 = min(R - 4, q);
        for (int s = s0; s <= s1; ++s) {
            int h_old = 0, h_new = 0;
            for (int k = 0; k < 4; ++k) {
                int idx = s + k;
                h_old += (row[idx] > 0);
                int8_t nv = (idx == q) ? new_val : row[idx];
                h_new += (nv > 0);
            }
            dv += ((h_new == 0 || h_new == 4) ? 1 : 0) - ((h_old == 0 || h_old == 4) ? 1 : 0);
        }
    }
    d_v = dv;
}

static inline void two_slot_swap_delta(const State& st, int t, int r1, int r2, int64_t& d_tr, int& d_v) {
    const int R = st.R;
    const int8_t* __restrict__ row = st.S[t];
    int8_t v1 = row[r1], v2 = row[r2];
    if (v1 == v2) { d_tr = 0; d_v = 0; return; }

    if (r2 - r1 <= 4) {
        int a = max(0, r1 - 3), b = min(R - 1, r2 + 3);
        int prev_loc = (a == 0) ? t : loc_of(t, row[a - 1]);
        int next_loc = (b + 1 == R) ? t : loc_of(t, row[b + 1]);
        int64_t tr_old = 0, tr_new = 0;
        int p_o = prev_loc, p_n = prev_loc;
        for (int q = a; q <= b; ++q) {
            int lo = loc_of(t, row[q]);
            int8_t nv = (q == r1) ? v2 : ((q == r2) ? v1 : row[q]);
            int ln = loc_of(t, nv);
            tr_old += D[p_o][lo]; p_o = lo;
            tr_new += D[p_n][ln]; p_n = ln;
        }
        tr_old += D[p_o][next_loc];
        tr_new += D[p_n][next_loc];
        d_tr = tr_new - tr_old;

        int dv = 0;
        int e0 = max(1, r1), e1 = min(R - 1, r2 + 1);
        for (int q = e0; q <= e1; ++q) {
            int8_t oa = row[q - 1], ob = row[q];
            int8_t na = (q - 1 == r1) ? v2 : ((q - 1 == r2) ? v1 : oa);
            int8_t nb = (q == r1) ? v2 : ((q == r2) ? v1 : ob);
            dv += (opp_of(na) == opp_of(nb)) - (opp_of(oa) == opp_of(ob));
        }
        if ((v1 > 0) != (v2 > 0)) {
            int w0 = max(0, r1 - 3), w1 = min(R - 4, r2);
            for (int s = w0; s <= w1; ++s) {
                int ho = 0, hn = 0;
                for (int k = 0; k < 4; ++k) {
                    int q = s + k;
                    int8_t ov = row[q];
                    int8_t nv = (q == r1) ? v2 : ((q == r2) ? v1 : ov);
                    ho += (ov > 0); hn += (nv > 0);
                }
                dv += ((hn == 0 || hn == 4) ? 1 : 0) - ((ho == 0 || ho == 4) ? 1 : 0);
            }
        }
        d_v = dv;
        return;
    }

    int64_t dt1, dt2; int dv1, dv2;
    single_slot_delta(st, t, r1, v2, dt1, dv1);
    single_slot_delta(st, t, r2, v1, dt2, dv2);
    d_tr = dt1 + dt2;
    d_v = dv1 + dv2;
}

static inline void third_party_delta(
    const State& st, int u, const int* qs, const int8_t* nvals, int m, int64_t& d_tr, int& d_v
) {
    if (m == 1) {
        const int R = st.R;
        const int8_t* __restrict__ row = st.S[u];
        int q = qs[0];
        int8_t ov = row[q], nv = nvals[0];
        if (ov > 0) {
            d_tr = 0;
        } else {
            int pl = (q == 0) ? u : loc_of(u, row[q - 1]);
            int nl = (q + 1 == R) ? u : loc_of(u, row[q + 1]);
            int ol = -ov - 1, nloc = -nv - 1;
            d_tr = (D[pl][nloc] + D[nloc][nl]) - (D[pl][ol] + D[ol][nl]);
        }
        int dv = 0;
        int o_op = opp_of(ov), n_op = opp_of(nv);
        if (q > 0) { int pop = opp_of(row[q - 1]); dv += (n_op == pop) - (o_op == pop); }
        if (q + 1 < R) { int nop = opp_of(row[q + 1]); dv += (n_op == nop) - (o_op == nop); }
        d_v = dv;
        return;
    }
    bool adj = false;
    for (int a = 0; a < m && !adj; ++a)
        for (int b = a + 1; b < m; ++b)
            if (abs(qs[a] - qs[b]) <= 1) { adj = true; break; }

    if (!adj) {
        d_tr = 0; d_v = 0;
        for (int a = 0; a < m; ++a) {
            int64_t dt; int dv;
            third_party_delta(st, u, &qs[a], &nvals[a], 1, dt, dv);
            d_tr += dt; d_v += dv;
        }
        return;
    }
    const int R = st.R;
    int8_t tmp[MAXR];
    memcpy(tmp, st.S[u], R);
    for (int a = 0; a < m; ++a) tmp[qs[a]] = nvals[a];
    int64_t tr_new; int v_new;
    eval_raw_row(tmp, u, R, tr_new, v_new);
    d_tr = tr_new - st.row_tr[u];
    d_v = v_new - st.row_v[u];
}

static void full_recompute(State& st) {
    memset(st.home_slot, -1, sizeof(st.home_slot));
    st.tot_tr = 0; st.tot_v = 0;
    for (int t = 0; t < st.n; ++t) {
        eval_raw_row(st.S[t], t, st.R, st.row_tr[t], st.row_v[t]);
        st.tot_tr += st.row_tr[t];
        st.tot_v += st.row_v[t];
        for (int r = 0; r < st.R; ++r)
            if (st.S[t][r] > 0) st.home_slot[t][st.S[t][r] - 1] = (int8_t)r;
    }
}

static void check_integrity(const State& st) {
    const int n = st.n, R = st.R;
    int64_t check_tr = 0; int check_v = 0;
    for (int t = 0; t < n; ++t) {
        int64_t rt; int rv;
        eval_raw_row(st.S[t], t, R, rt, rv);
        assert(rt == st.row_tr[t] && rv == st.row_v[t]);
        check_tr += rt; check_v += rv;
        uint64_t seen_pos = 0, seen_neg = 0;
        for (int r = 0; r < R; ++r) {
            int8_t val = st.S[t][r];
            int o = opp_of(val);
            assert(o >= 0 && o < n && o != t);
            if (val > 0) {
                assert(st.S[o][r] == -(t + 1) && st.home_slot[t][o] == r);
                assert(!(seen_pos & (1ULL << o)));
                seen_pos |= (1ULL << o);
            } else {
                assert(st.S[o][r] == +(t + 1));
                assert(!(seen_neg & (1ULL << o)));
                seen_neg |= (1ULL << o);
            }
        }
    }
    assert(check_tr == st.tot_tr && check_v == st.tot_v);
}

static void exhaustive_lex_descent(State& st, int max_passes = 15) {
    const int n = st.n, R = st.R;
    uint8_t vis_t[MAXN], vis_r[MAXR];
    int comp[MAXN], rs[MAXR];
    int8_t new_i[MAXR], new_j[MAXR];
    int tp_teams[MAXN], tp_cnt[MAXN], tp_qs[MAXN][4];
    int8_t tp_nv[MAXN][4];
    int64_t tp_dtr[MAXN];
    int tp_dv[MAXN];
    memset(tp_cnt, 0, sizeof(tp_cnt));

    for (int pass = 0; pass < max_passes; ++pass) {
        bool improved = false;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                int r1 = st.home_slot[i][j], r2 = st.home_slot[j][i];
                if (r1 > r2) swap(r1, r2);
                int64_t dti, dtj; int dvi, dvj;
                two_slot_swap_delta(st, i, r1, r2, dti, dvi);
                two_slot_swap_delta(st, j, r1, r2, dtj, dvj);
                int dv = dvi + dvj; int64_t dtr = dti + dtj;
                if (dv < 0 || (dv == 0 && dtr < 0)) {
                    swap(st.S[i][r1], st.S[i][r2]); swap(st.S[j][r1], st.S[j][r2]);
                    st.home_slot[i][j] = (int8_t)(st.S[i][r1] > 0 ? r1 : r2);
                    st.home_slot[j][i] = (int8_t)(st.S[j][r1] > 0 ? r1 : r2);
                    st.row_tr[i] += dti; st.row_v[i] += dvi;
                    st.row_tr[j] += dtj; st.row_v[j] += dvj;
                    st.tot_tr += dtr; st.tot_v += dv;
                    improved = true;
                }
            }
        }
        for (int r1 = 0; r1 < R; ++r1) {
            for (int r2 = r1 + 1; r2 < R; ++r2) {
                memset(vis_t, 0, n);
                for (int seed_t = 0; seed_t < n; ++seed_t) {
                    if (vis_t[seed_t]) continue;
                    int c_sz = 0;
                    comp[c_sz++] = seed_t; vis_t[seed_t] = 1;
                    for (int h = 0; h < c_sz; ++h) {
                        int u = comp[h];
                        int o1 = opp_of(st.S[u][r1]); if (!vis_t[o1]) { vis_t[o1] = 1; comp[c_sz++] = o1; }
                        int o2 = opp_of(st.S[u][r2]); if (!vis_t[o2]) { vis_t[o2] = 1; comp[c_sz++] = o2; }
                    }
                    int64_t dt_c[MAXN], dtr = 0; int dv_c[MAXN], dv = 0;
                    for (int k = 0; k < c_sz; ++k) {
                        two_slot_swap_delta(st, comp[k], r1, r2, dt_c[k], dv_c[k]);
                        dtr += dt_c[k]; dv += dv_c[k];
                    }
                    if (dv < 0 || (dv == 0 && dtr < 0)) {
                        for (int k = 0; k < c_sz; ++k) {
                            int u = comp[k];
                            swap(st.S[u][r1], st.S[u][r2]);
                            if (st.S[u][r1] > 0) st.home_slot[u][st.S[u][r1] - 1] = (int8_t)r1;
                            if (st.S[u][r2] > 0) st.home_slot[u][st.S[u][r2] - 1] = (int8_t)r2;
                            st.row_tr[u] += dt_c[k]; st.row_v[u] += dv_c[k];
                        }
                        st.tot_tr += dtr; st.tot_v += dv;
                        improved = true;
                    }
                }
            }
        }
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                memset(vis_r, 0, R);
                for (int r0 = 0; r0 < R; ++r0) {
                    if (vis_r[r0] || opp_of(st.S[i][r0]) == j) continue;
                    int r_sz = 0, q = r0; bool hit_ij = false;
                    while (true) {
                        if (opp_of(st.S[i][q]) == j || opp_of(st.S[j][q]) == i) { hit_ij = true; break; }
                        vis_r[q] = 1; rs[r_sz++] = q;
                        int8_t want = st.S[j][q];
                        int nx = (want > 0) ? st.home_slot[i][want - 1] : st.home_slot[-want - 1][i];
                        if (vis_r[nx]) break;
                        q = nx;
                    }
                    if (hit_ij) continue;
                    memcpy(new_i, st.S[i], R); memcpy(new_j, st.S[j], R);
                    int n_tp = 0;
                    for (int k = 0; k < r_sz; ++k) {
                        int rq = rs[k];
                        new_i[rq] = st.S[j][rq]; new_j[rq] = st.S[i][rq];
                        int oi = opp_of(st.S[i][rq]), oj = opp_of(st.S[j][rq]);
                        if (tp_cnt[oi] == 0) tp_teams[n_tp++] = oi;
                        int ci = tp_cnt[oi]++; tp_qs[oi][ci] = rq;
                        tp_nv[oi][ci] = (st.S[oi][rq] > 0) ? (int8_t)(j + 1) : (int8_t)(-(j + 1));
                        if (tp_cnt[oj] == 0) tp_teams[n_tp++] = oj;
                        int cj = tp_cnt[oj]++; tp_qs[oj][cj] = rq;
                        tp_nv[oj][cj] = (st.S[oj][rq] > 0) ? (int8_t)(i + 1) : (int8_t)(-(i + 1));
                    }
                    int64_t n_tri, n_trj; int n_vi, n_vj;
                    eval_raw_row(new_i, i, R, n_tri, n_vi); eval_raw_row(new_j, j, R, n_trj, n_vj);
                    int64_t dtr = (n_tri - st.row_tr[i]) + (n_trj - st.row_tr[j]);
                    int dv = (n_vi - st.row_v[i]) + (n_vj - st.row_v[j]);
                    for (int k = 0; k < n_tp; ++k) {
                        int u = tp_teams[k];
                        third_party_delta(st, u, tp_qs[u], tp_nv[u], tp_cnt[u], tp_dtr[k], tp_dv[k]);
                        dtr += tp_dtr[k]; dv += tp_dv[k];
                    }
                    if (dv < 0 || (dv == 0 && dtr < 0)) {
                        memcpy(st.S[i], new_i, R); memcpy(st.S[j], new_j, R);
                        st.row_tr[i] = n_tri; st.row_v[i] = n_vi;
                        st.row_tr[j] = n_trj; st.row_v[j] = n_vj;
                        for (int k = 0; k < n_tp; ++k) {
                            int u = tp_teams[k];
                            for (int a = 0; a < tp_cnt[u]; ++a) {
                                int rq = tp_qs[u][a]; int8_t nv = tp_nv[u][a];
                                st.S[u][rq] = nv;
                                if (nv > 0) st.home_slot[u][nv - 1] = (int8_t)rq;
                                else st.home_slot[-nv - 1][u] = (int8_t)rq;
                            }
                            st.row_tr[u] += tp_dtr[k]; st.row_v[u] += tp_dv[k];
                            tp_cnt[u] = 0;
                        }
                        st.tot_tr += dtr; st.tot_v += dv;
                        improved = true;
                        break;
                    } else {
                        for (int k = 0; k < n_tp; ++k) tp_cnt[tp_teams[k]] = 0;
                    }
                }
            }
        }
        if (!improved) break;
    }
}

static void init_random_two_perm(State& st, int n, mt19937_64& rng) {
    st.n = n;
    st.R = 2 * (n - 1);
    const int hR = n - 1;
    vector<int> perm1(n), perm2(n);
    iota(perm1.begin(), perm1.end(), 0);
    iota(perm2.begin(), perm2.end(), 0);
    shuffle(perm1.begin(), perm1.end(), rng);
    shuffle(perm2.begin(), perm2.end(), rng);

    int8_t first_host[MAXN][MAXN];
    memset(first_host, -1, sizeof(first_host));
    for (int s = 0; s < hR; ++s) {
        for (int k = 0; k < n / 2; ++k) {
            int a = (k == 0) ? (n - 1) : ((s + k) % hR);
            int b = (k == 0) ? s : ((s - k + hR) % hR);
            int x = perm1[a], y = perm1[b];
            if (rng() & 1) swap(x, y);
            st.S[x][s] = (int8_t)(y + 1);
            st.S[y][s] = (int8_t)(-(x + 1));
            first_host[min(x, y)][max(x, y)] = (int8_t)x;
        }
    }
    int8_t half2[MAXN][MAXR];
    for (int s = 0; s < hR; ++s) {
        for (int k = 0; k < n / 2; ++k) {
            int a = (k == 0) ? (n - 1) : ((s + k) % hR);
            int b = (k == 0) ? s : ((s - k + hR) % hR);
            int u = perm2[a], v = perm2[b];
            int h1 = first_host[min(u, v)][max(u, v)];
            int x = (h1 == u) ? v : u, y = (h1 == u) ? u : v;
            half2[x][s] = (int8_t)(y + 1);
            half2[y][s] = (int8_t)(-(x + 1));
        }
    }
    vector<int> ro2(hR);
    iota(ro2.begin(), ro2.end(), 0);
    shuffle(ro2.begin(), ro2.end(), rng);
    for (int s = 0; s < hR; ++s)
        for (int t = 0; t < n; ++t)
            st.S[t][hR + s] = half2[t][ro2[s]];

    full_recompute(st);
    check_integrity(st);
}

static inline double v_pen(int v) {
    if (v <= 0) return 0.0;
    if (v == 1) return 1.0;
    return (double)v * (0.90 + 0.18 * sqrt((double)v));
}

static void save_sched(const State& st, const string& path) {
    string tmp = path + ".tmp";
    FILE* f = fopen(tmp.c_str(), "w");
    if (!f) return;
    for (int t = 0; t < st.n; ++t)
        for (int r = 0; r < st.R; ++r)
            fprintf(f, "%d%c", (int)st.S[t][r], (r + 1 == st.R) ? '\n' : ' ');
    fclose(f);
    rename(tmp.c_str(), path.c_str());
}

int main(int argc, char** argv) {
    if (argc < 7) return 1;
    struct rlimit rl;
    rl.rlim_cur = rl.rlim_max = 1536ULL * 1024ULL * 1024ULL;
    setrlimit(RLIMIT_AS, &rl);

    ifstream in(argv[1]);
    int n; in >> n;
    int64_t d_sum = 0, max_d = 0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            in >> D[i][j];
            if (i != j) { d_sum += D[i][j]; max_d = max(max_d, D[i][j]); }
        }
    double avg_d = (double)d_sum / (double)(n * (n - 1));

    for (int i = 0; i < n; ++i) {
        vector<pair<int64_t, int>> cand;
        for (int j = 0; j < n; ++j) if (j != i) cand.push_back({D[i][j] + D[j][i], j});
        sort(cand.begin(), cand.end());
        for (int k = 0; k < n - 1; ++k) nearest_nbr[i][k] = cand[k].second;
    }

    double total_secs = atof(argv[2]);
    uint64_t seed = strtoull(argv[3], nullptr, 10);
    int mode = atoi(argv[4]);
    string out_sched = argv[5];
    string out_json = argv[6];

    mt19937_64 rng(seed);
    State cur;
    if (mode >= 10 && argc > 7) {
        cur.n = n; cur.R = 2 * (n - 1);
        ifstream sf(argv[7]);
        for (int t = 0; t < n; ++t)
            for (int r = 0; r < cur.R; ++r) { int v; sf >> v; cur.S[t][r] = (int8_t)v; }
        full_recompute(cur);
        check_integrity(cur);
    } else {
        init_random_two_perm(cur, n, rng);
    }

    State bestS = cur;
    int64_t bestF = (cur.tot_v == 0) ? cur.tot_tr : INT64_MAX;
    int64_t firstF = bestF;
    double last_imp_sec = 0.0;
    double half_best_sec = total_secs * 0.5;
    int64_t bestF_at_half = INT64_MAX;
    bool recorded_half = false;
    if (bestF < INT64_MAX) save_sched(bestS, out_sched);

    auto t_start = chrono::steady_clock::now();
    auto elapsed = [&]() -> double {
        return chrono::duration<double>(chrono::steady_clock::now() - t_start).count();
    };

    const bool tight_mode = (mode == 22 || mode == 10);
    const int v_cap = tight_mode ? 8 : max(14, n / 2);
    double T = (mode == 2) ? (1.25 * avg_d) : (mode == 21 ? (0.85 * avg_d) : (mode == 20 ? (0.48 * avg_d) : (0.24 * avg_d)));
    double w = max(1.0, (tight_mode ? 0.75 : 0.45) * (double)max_d);
    const double w_lo = max(0.5, (tight_mode ? 0.38 : 0.22) * (double)max_d);
    const double w_hi = max(5.0, 4.00 * (double)max_d);
    const double ff_lo = tight_mode ? 0.20 : 0.10;
    const double ff_hi = tight_mode ? 0.48 : 0.34;

    int last_phase = -1;
    int64_t phase_start_best = bestF;
    int reheat_cnt = 0;
    int64_t iters = 0, acc = 0, feas_steps = 0;
    int64_t psr_att = 0, psr_ok = 0, pst_att = 0, pst_ok = 0;
    int window_feas = 0;
    const int W_ADAPT = 4096;
    const int HARVEST_INT = max(65536, n * n * 400);
    int since_harvest = 0;

    // Short-trip / violation biased team sampling table
    int team_cdf[MAXN];
    int team_cdf_tot = n;
    auto rebuild_team_cdf = [&]() {
        int s = 0;
        for (int t = 0; t < n; ++t) {
            int wt = count_short_trip_weight(cur.S[t], cur.R) + cur.row_v[t] * 8;
            s += wt;
            team_cdf[t] = s;
        }
        team_cdf_tot = max(1, s);
    };
    rebuild_team_cdf();

    auto sample_team = [&](uint64_t rv) -> int {
        if ((rv & 7) < 3) { // 37.5% biased toward high-short-trip / violated teams
            int pick = (int)((rv >> 16) % (uint64_t)team_cdf_tot);
            int lo = 0, hi = n - 1;
            while (lo < hi) {
                int mid = (lo + hi) >> 1;
                if (team_cdf[mid] > pick) hi = mid; else lo = mid + 1;
            }
            return lo;
        }
        return (int)((rv >> 16) % (uint64_t)n);
    };

    int comp_list[MAXN];
    uint8_t in_comp[MAXN];
    int rs_list[MAXR];
    uint8_t used_r[MAXR];
    int8_t new_i_row[MAXR], new_j_row[MAXR];

    int tp_teams[MAXN], tp_cnt[MAXN], tp_qs[MAXN][4];
    int8_t tp_nv[MAXN][4];
    int64_t tp_dtr[MAXN];
    int tp_dv[MAXN];
    memset(tp_cnt, 0, sizeof(tp_cnt));

    uniform_real_distribution<double> uni(0.0, 1.0);
    const int R = cur.R;
    const int nbr_k = min(n - 1, max(3, n / 4));

    while (true) {
        if ((iters & 4095) == 0) {
            double el = elapsed();
            if (!recorded_half && el >= half_best_sec) {
                bestF_at_half = bestF;
                recorded_half = true;
            }
            if (el >= total_secs) break;

            if (tight_mode) {
                // Tight ratchet polish (v4 style, scaled wave length)
                const double WAVE_SECS = (total_secs <= 180.0) ? 10.0 : (total_secs <= 400.0 ? 14.0 : 18.0);
                int pid = (int)(el / WAVE_SECS);
                double pf = (el - pid * WAVE_SECS) / WAVE_SECS;
                if (pid != last_phase) {
                    last_phase = pid;
                    if (pid > 0) {
                        ++reheat_cnt;
                        if (bestF < INT64_MAX) cur = bestS;
                    }
                }
                static const double HI_TIGHT[6] = {0.24, 0.20, 0.16, 0.26, 0.18, 0.13};
                double hi_m = HI_TIGHT[pid % 6];
                double lo_m = 0.022;
                T = (hi_m * avg_d) * pow(lo_m / hi_m, pf);
            } else if (mode == 20 || mode == 21) {
                // Unshackled Anagnostopoulos Strategic Oscillation (long 50s-85s continuous cooling phases!)
                const double PHASE_SECS = max(35.0, min(85.0, total_secs / 3.0));
                int pid = (int)(el / PHASE_SECS);
                double pf = (el - pid * PHASE_SECS) / PHASE_SECS;
                if (pid != last_phase) {
                    last_phase = pid;
                    if (pid > 0) {
                        ++reheat_cnt;
                        // Only snap back to bestS if the previous full phase stalled OR every 2nd phase!
                        if (bestF < INT64_MAX && (bestF == phase_start_best || (pid & 1) == 0)) {
                            cur = bestS;
                        }
                    }
                    phase_start_best = bestF;
                }
                static const double HI_20[6] = {0.48, 0.34, 0.62, 0.28, 0.44, 0.24};
                static const double HI_21[6] = {0.88, 0.55, 1.05, 0.42, 0.72, 0.35};
                double hi_m = (mode == 21) ? HI_21[pid % 6] : HI_20[pid % 6];
                double lo_m = 0.022;
                T = (hi_m * avg_d) * pow(lo_m / hi_m, pf);
            } else {
                // mode == 2: Random two-perm melt -> long strategic oscillation
                double p = el / total_secs;
                if (p < 0.22) {
                    T = (1.35 * avg_d) * pow(0.32 / 1.35, p / 0.22);
                } else {
                    const double rem_s = max(1.0, total_secs * 0.78);
                    const double PHASE_SECS = max(30.0, min(75.0, rem_s / 3.0));
                    double el2 = el - total_secs * 0.22;
                    int pid = (int)(el2 / PHASE_SECS);
                    double pf = (el2 - pid * PHASE_SECS) / PHASE_SECS;
                    if (pid != last_phase) {
                        last_phase = pid;
                        if (pid > 0) {
                            ++reheat_cnt;
                            if (bestF < INT64_MAX && bestF == phase_start_best) cur = bestS;
                        }
                        phase_start_best = bestF;
                    }
                    static const double HI_2[4] = {0.42, 0.32, 0.50, 0.24};
                    double hi_m = HI_2[pid % 4];
                    double lo_m = 0.024;
                    T = (hi_m * avg_d) * pow(lo_m / hi_m, pf);
                }
            }
        }

        ++iters;
        ++since_harvest;
        if (cur.tot_v == 0) { ++feas_steps; ++window_feas; }

        if ((iters & (W_ADAPT - 1)) == 0) {
            double ff = (double)window_feas / (double)W_ADAPT;
            if (ff < ff_lo) w = min(w_hi, w * 1.07);
            else if (ff > ff_hi) w = max(w_lo, w * 0.93);
            window_feas = 0;
            rebuild_team_cdf();
        }

        if (since_harvest >= HARVEST_INT && cur.tot_v <= 5) {
            since_harvest = 0;
            State probe = cur;
            exhaustive_lex_descent(probe, 10);
            if (probe.tot_v == 0 && probe.tot_tr < bestF) {
                bestF = probe.tot_tr;
                if (firstF == INT64_MAX) firstF = bestF;
                bestS = probe;
                last_imp_sec = elapsed();
                save_sched(bestS, out_sched);
            }
        }

        uint64_t rv = rng();
        int msel = (int)(rv % 18);
        bool local_bias = ((rv >> 8) & 3) == 0;

        int64_t d_tr = 0;
        int d_v = 0;

        if (msel < 4) {
            // SwapHomes
            int i = sample_team(rv);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;
            int r1 = cur.home_slot[i][j], r2 = cur.home_slot[j][i];
            if (r1 > r2) swap(r1, r2);

            int64_t dti, dtj; int dvi, dvj;
            two_slot_swap_delta(cur, i, r1, r2, dti, dvi);
            two_slot_swap_delta(cur, j, r1, r2, dtj, dvj);
            d_tr = dti + dtj; d_v = dvi + dvj;

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if ((cur.tot_v > v_cap || cur.tot_v + d_v <= v_cap) && (dc <= 0.0 || uni(rng) < exp(-dc / T))) {
                swap(cur.S[i][r1], cur.S[i][r2]); swap(cur.S[j][r1], cur.S[j][r2]);
                cur.home_slot[i][j] = (int8_t)(cur.S[i][r1] > 0 ? r1 : r2);
                cur.home_slot[j][i] = (int8_t)(cur.S[j][r1] > 0 ? r1 : r2);
                cur.row_tr[i] += dti; cur.row_v[i] += dvi;
                cur.row_tr[j] += dtj; cur.row_v[j] += dvj;
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            }
        } else if (msel < 6) {
            // SwapRounds
            int r1 = (int)(rng() % R);
            int r2 = (int)(rng() % (R - 1));
            if (r2 >= r1) ++r2;
            if (r1 > r2) swap(r1, r2);

            int64_t dt_all[MAXN]; int dv_all[MAXN];
            for (int t = 0; t < n; ++t) {
                two_slot_swap_delta(cur, t, r1, r2, dt_all[t], dv_all[t]);
                d_tr += dt_all[t]; d_v += dv_all[t];
            }
            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if ((cur.tot_v > v_cap || cur.tot_v + d_v <= v_cap) && (dc <= 0.0 || uni(rng) < exp(-dc / T))) {
                for (int t = 0; t < n; ++t) {
                    swap(cur.S[t][r1], cur.S[t][r2]);
                    if (cur.S[t][r1] > 0) cur.home_slot[t][cur.S[t][r1] - 1] = (int8_t)r1;
                    if (cur.S[t][r2] > 0) cur.home_slot[t][cur.S[t][r2] - 1] = (int8_t)r2;
                    cur.row_tr[t] += dt_all[t]; cur.row_v[t] += dv_all[t];
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            }
        } else if (msel < 7) {
            // SwapTeams
            int i = sample_team(rv);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;

            memcpy(new_i_row, cur.S[i], R); memcpy(new_j_row, cur.S[j], R);
            int n_tp = 0;
            for (int r = 0; r < R; ++r) {
                int oi = opp_of(cur.S[i][r]); if (oi == j) continue;
                int oj = opp_of(cur.S[j][r]);
                new_i_row[r] = cur.S[j][r]; new_j_row[r] = cur.S[i][r];
                if (tp_cnt[oi] == 0) tp_teams[n_tp++] = oi;
                int ci = tp_cnt[oi]++; tp_qs[oi][ci] = r;
                tp_nv[oi][ci] = (cur.S[oi][r] > 0) ? (int8_t)(j + 1) : (int8_t)(-(j + 1));
                if (tp_cnt[oj] == 0) tp_teams[n_tp++] = oj;
                int cj = tp_cnt[oj]++; tp_qs[oj][cj] = r;
                tp_nv[oj][cj] = (cur.S[oj][r] > 0) ? (int8_t)(i + 1) : (int8_t)(-(i + 1));
            }

            int64_t n_tri, n_trj; int n_vi, n_vj;
            eval_raw_row(new_i_row, i, R, n_tri, n_vi); eval_raw_row(new_j_row, j, R, n_trj, n_vj);
            d_tr = (n_tri - cur.row_tr[i]) + (n_trj - cur.row_tr[j]);
            d_v = (n_vi - cur.row_v[i]) + (n_vj - cur.row_v[j]);
            for (int k = 0; k < n_tp; ++k) {
                int u = tp_teams[k];
                third_party_delta(cur, u, tp_qs[u], tp_nv[u], tp_cnt[u], tp_dtr[k], tp_dv[k]);
                d_tr += tp_dtr[k]; d_v += tp_dv[k];
            }

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if ((cur.tot_v > v_cap || cur.tot_v + d_v <= v_cap) && (dc <= 0.0 || uni(rng) < exp(-dc / T))) {
                memcpy(cur.S[i], new_i_row, R); memcpy(cur.S[j], new_j_row, R);
                cur.row_tr[i] = n_tri; cur.row_v[i] = n_vi;
                cur.row_tr[j] = n_trj; cur.row_v[j] = n_vj;
                for (int k = 0; k < n_tp; ++k) {
                    int u = tp_teams[k];
                    for (int a = 0; a < tp_cnt[u]; ++a) {
                        int rq = tp_qs[u][a]; int8_t nv = tp_nv[u][a];
                        cur.S[u][rq] = nv;
                        if (nv > 0) cur.home_slot[u][nv - 1] = (int8_t)rq;
                        else cur.home_slot[-nv - 1][u] = (int8_t)rq;
                    }
                    cur.row_tr[u] += tp_dtr[k]; cur.row_v[u] += tp_dv[k];
                    tp_cnt[u] = 0;
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            } else {
                for (int k = 0; k < n_tp; ++k) tp_cnt[tp_teams[k]] = 0;
            }
        } else if (msel < 12) {
            // PartialSwapRounds (higher weight: 5/18)
            ++psr_att;
            int t0 = sample_team(rv);
            int r1 = (int)(rng() % R);
            int r2 = (int)(rng() % (R - 1));
            if (r2 >= r1) ++r2;
            if (r1 > r2) swap(r1, r2);

            memset(in_comp, 0, n);
            int c_sz = 0;
            comp_list[c_sz++] = t0; in_comp[t0] = 1;
            for (int head = 0; head < c_sz; ++head) {
                int u = comp_list[head];
                int o1 = opp_of(cur.S[u][r1]); if (!in_comp[o1]) { in_comp[o1] = 1; comp_list[c_sz++] = o1; }
                int o2 = opp_of(cur.S[u][r2]); if (!in_comp[o2]) { in_comp[o2] = 1; comp_list[c_sz++] = o2; }
            }
            if (c_sz == n) continue;
            ++psr_ok;

            int64_t dt_c[MAXN]; int dv_c[MAXN];
            for (int k = 0; k < c_sz; ++k) {
                int u = comp_list[k];
                two_slot_swap_delta(cur, u, r1, r2, dt_c[k], dv_c[k]);
                d_tr += dt_c[k]; d_v += dv_c[k];
            }
            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if ((cur.tot_v > v_cap || cur.tot_v + d_v <= v_cap) && (dc <= 0.0 || uni(rng) < exp(-dc / T))) {
                for (int k = 0; k < c_sz; ++k) {
                    int u = comp_list[k];
                    swap(cur.S[u][r1], cur.S[u][r2]);
                    if (cur.S[u][r1] > 0) cur.home_slot[u][cur.S[u][r1] - 1] = (int8_t)r1;
                    if (cur.S[u][r2] > 0) cur.home_slot[u][cur.S[u][r2] - 1] = (int8_t)r2;
                    cur.row_tr[u] += dt_c[k]; cur.row_v[u] += dv_c[k];
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            }
        } else {
            // PartialSwapTeams (highest weight: 6/18)
            ++pst_att;
            int i = sample_team(rv);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;
            int r0 = (int)(rng() % R);
            if (opp_of(cur.S[i][r0]) == j) continue;

            memset(used_r, 0, R);
            int r_sz = 0, q = r0;
            bool bad = false;
            while (true) {
                if (opp_of(cur.S[i][q]) == j || opp_of(cur.S[j][q]) == i) { bad = true; break; }
                used_r[q] = 1; rs_list[r_sz++] = q;
                int8_t want = cur.S[j][q];
                int nx = (want > 0) ? cur.home_slot[i][want - 1] : cur.home_slot[-want - 1][i];
                if (used_r[nx]) break;
                q = nx;
            }
            if (bad || r_sz == R - 2) continue;
            ++pst_ok;

            memcpy(new_i_row, cur.S[i], R); memcpy(new_j_row, cur.S[j], R);
            int n_tp = 0;
            for (int k = 0; k < r_sz; ++k) {
                int rq = rs_list[k];
                new_i_row[rq] = cur.S[j][rq]; new_j_row[rq] = cur.S[i][rq];
                int oi = opp_of(cur.S[i][rq]), oj = opp_of(cur.S[j][rq]);
                if (tp_cnt[oi] == 0) tp_teams[n_tp++] = oi;
                int ci = tp_cnt[oi]++; tp_qs[oi][ci] = rq;
                tp_nv[oi][ci] = (cur.S[oi][rq] > 0) ? (int8_t)(j + 1) : (int8_t)(-(j + 1));
                if (tp_cnt[oj] == 0) tp_teams[n_tp++] = oj;
                int cj = tp_cnt[oj]++; tp_qs[oj][cj] = rq;
                tp_nv[oj][cj] = (cur.S[oj][rq] > 0) ? (int8_t)(i + 1) : (int8_t)(-(i + 1));
            }

            int64_t n_tri, n_trj; int n_vi, n_vj;
            eval_raw_row(new_i_row, i, R, n_tri, n_vi); eval_raw_row(new_j_row, j, R, n_trj, n_vj);
            d_tr = (n_tri - cur.row_tr[i]) + (n_trj - cur.row_tr[j]);
            d_v = (n_vi - cur.row_v[i]) + (n_vj - cur.row_v[j]);
            for (int k = 0; k < n_tp; ++k) {
                int u = tp_teams[k];
                third_party_delta(cur, u, tp_qs[u], tp_nv[u], tp_cnt[u], tp_dtr[k], tp_dv[k]);
                d_tr += tp_dtr[k]; d_v += tp_dv[k];
            }

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if ((cur.tot_v > v_cap || cur.tot_v + d_v <= v_cap) && (dc <= 0.0 || uni(rng) < exp(-dc / T))) {
                memcpy(cur.S[i], new_i_row, R); memcpy(cur.S[j], new_j_row, R);
                cur.row_tr[i] = n_tri; cur.row_v[i] = n_vi;
                cur.row_tr[j] = n_trj; cur.row_v[j] = n_vj;
                for (int k = 0; k < n_tp; ++k) {
                    int u = tp_teams[k];
                    for (int a = 0; a < tp_cnt[u]; ++a) {
                        int rq = tp_qs[u][a]; int8_t nv = tp_nv[u][a];
                        cur.S[u][rq] = nv;
                        if (nv > 0) cur.home_slot[u][nv - 1] = (int8_t)rq;
                        else cur.home_slot[-nv - 1][u] = (int8_t)rq;
                    }
                    cur.row_tr[u] += tp_dtr[k]; cur.row_v[u] += tp_dv[k];
                    tp_cnt[u] = 0;
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            } else {
                for (int k = 0; k < n_tp; ++k) tp_cnt[tp_teams[k]] = 0;
            }
        }

        if (cur.tot_v == 0 && cur.tot_tr < bestF) {
            State probe = cur;
            exhaustive_lex_descent(probe, 15);
            bestF = probe.tot_tr;
            if (firstF == INT64_MAX) firstF = bestF;
            bestS = probe;
            last_imp_sec = elapsed();
            save_sched(bestS, out_sched);
        }

        if ((iters & 0x3fffff) == 0) check_integrity(cur);
    }

    if (bestF < INT64_MAX) {
        exhaustive_lex_descent(bestS, 30);
        bestF = bestS.tot_tr;
        save_sched(bestS, out_sched);
        check_integrity(bestS);
    }
    double tot_el = elapsed();
    if (!recorded_half) bestF_at_half = bestF;

    FILE* jf = fopen(out_json.c_str(), "w");
    if (jf) {
        fprintf(jf,
            "{\"n\":%d,\"seed\":%llu,\"init_mode\":%d,\"secs\":%.2f,\"iters\":%lld,"
            "\"acc\":%lld,\"reheats\":%d,\"feas_pct\":%.2f,\"psr_pct\":%.1f,\"pst_pct\":%.1f,"
            "\"first_best\":%lld,\"half_best\":%lld,\"best\":%lld,\"last_imp_sec\":%.2f}\n",
            n, (unsigned long long)seed, mode, tot_el,
            (long long)iters, (long long)acc, reheat_cnt,
            100.0 * (double)feas_steps / max(1.0, (double)iters),
            100.0 * (double)psr_ok / max(1.0, (double)psr_att),
            100.0 * (double)pst_ok / max(1.0, (double)pst_att),
            (long long)(firstF == INT64_MAX ? -1 : firstF),
            (long long)(bestF_at_half == INT64_MAX ? -1 : bestF_at_half),
            (long long)(bestF == INT64_MAX ? -1 : bestF),
            last_imp_sec
        );
        fclose(jf);
    }
    return 0;
}
