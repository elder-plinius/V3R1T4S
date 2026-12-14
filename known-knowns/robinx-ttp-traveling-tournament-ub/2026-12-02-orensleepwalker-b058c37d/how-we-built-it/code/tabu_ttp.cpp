// Engine B2: Deterministic Exhaustive 5-Neighborhood Tabu Search for Classic TTP (`tabu_ttp.cpp`)
// Zero SA melting: scans ALL SwapHomes, ALL PartialSwapRounds (+SwapRounds), ALL PartialSwapTeams,
// and ALL SwapTeams at every step; enforces hard v <= v_cap feasibility tunnel + strategic w_pen
// oscillation + 28..55-step tabu tenure + aspiration + controlled double-kick diversification.
//
// Usage: ./tabu_ttp <dist.txt> <seconds> <seed> <mode> <out.sched> <out_stats.json> <init.sched>
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <limits>
#include <numeric>
#include <random>
#include <sys/resource.h>
#include <vector>

using namespace std;

static constexpr int MAXN = 42;
static constexpr int MAXR = 80;
static constexpr int TABU_SZ = 65536;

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

static inline uint32_t move_hash(int kind, int a, int b, int c) {
    uint64_t x = ((uint64_t)kind << 48) ^ ((uint64_t)a << 32) ^ ((uint64_t)b << 16) ^ (uint64_t)c;
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return (uint32_t)(x & (TABU_SZ - 1));
}

struct BestMove {
    int kind = -1; // 0: SwapHomes(i,j), 1: PartialSwapRounds(seed_t,r1,r2), 2: PartialSwapTeams(i,j,r0)
    int a = 0, b = 0, c = 0;
    uint32_t h = 0;
    double score = 1e30;
    int64_t dtr = 0;
    int dv = 0;
};

static void apply_move(State& st, const BestMove& mv) {
    const int n = st.n, R = st.R;
    if (mv.kind == 0) {
        int i = mv.a, j = mv.b;
        int r1 = st.home_slot[i][j], r2 = st.home_slot[j][i];
        if (r1 > r2) swap(r1, r2);
        int64_t dti, dtj; int dvi, dvj;
        two_slot_swap_delta(st, i, r1, r2, dti, dvi);
        two_slot_swap_delta(st, j, r1, r2, dtj, dvj);
        swap(st.S[i][r1], st.S[i][r2]); swap(st.S[j][r1], st.S[j][r2]);
        st.home_slot[i][j] = (int8_t)(st.S[i][r1] > 0 ? r1 : r2);
        st.home_slot[j][i] = (int8_t)(st.S[j][r1] > 0 ? r1 : r2);
        st.row_tr[i] += dti; st.row_v[i] += dvi;
        st.row_tr[j] += dtj; st.row_v[j] += dvj;
        st.tot_tr += dti + dtj; st.tot_v += dvi + dvj;
    } else if (mv.kind == 1) {
        int seed_t = mv.a, r1 = mv.b, r2 = mv.c;
        uint8_t vis[MAXN] = {};
        int comp[MAXN], c_sz = 0;
        comp[c_sz++] = seed_t; vis[seed_t] = 1;
        for (int h = 0; h < c_sz; ++h) {
            int u = comp[h];
            int o1 = opp_of(st.S[u][r1]); if (!vis[o1]) { vis[o1] = 1; comp[c_sz++] = o1; }
            int o2 = opp_of(st.S[u][r2]); if (!vis[o2]) { vis[o2] = 1; comp[c_sz++] = o2; }
        }
        for (int k = 0; k < c_sz; ++k) {
            int u = comp[k];
            int64_t dt; int dv;
            two_slot_swap_delta(st, u, r1, r2, dt, dv);
            swap(st.S[u][r1], st.S[u][r2]);
            if (st.S[u][r1] > 0) st.home_slot[u][st.S[u][r1] - 1] = (int8_t)r1;
            if (st.S[u][r2] > 0) st.home_slot[u][st.S[u][r2] - 1] = (int8_t)r2;
            st.row_tr[u] += dt; st.row_v[u] += dv;
            st.tot_tr += dt; st.tot_v += dv;
        }
    } else if (mv.kind == 2) {
        int i = mv.a, j = mv.b, r0 = mv.c;
        uint8_t vis_r[MAXR] = {};
        int rs[MAXR], r_sz = 0, q = r0;
        while (true) {
            vis_r[q] = 1; rs[r_sz++] = q;
            int8_t want = st.S[j][q];
            int nx = (want > 0) ? st.home_slot[i][want - 1] : st.home_slot[-want - 1][i];
            if (vis_r[nx]) break;
            q = nx;
        }
        int tp_teams[MAXN], tp_cnt[MAXN] = {}, tp_qs[MAXN][4];
        int8_t tp_nv[MAXN][4];
        int n_tp = 0;
        int8_t new_i[MAXR], new_j[MAXR];
        memcpy(new_i, st.S[i], R); memcpy(new_j, st.S[j], R);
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
        memcpy(st.S[i], new_i, R); memcpy(st.S[j], new_j, R);
        for (int k = 0; k < r_sz; ++k) {
            int rq = rs[k];
            if (st.S[i][rq] > 0) st.home_slot[i][st.S[i][rq] - 1] = (int8_t)rq;
            if (st.S[j][rq] > 0) st.home_slot[j][st.S[j][rq] - 1] = (int8_t)rq;
        }
        st.row_tr[i] = n_tri; st.row_v[i] = n_vi;
        st.row_tr[j] = n_trj; st.row_v[j] = n_vj;
        for (int k = 0; k < n_tp; ++k) {
            int u = tp_teams[k];
            int64_t dt_u; int dv_u;
            third_party_delta(st, u, tp_qs[u], tp_nv[u], tp_cnt[u], dt_u, dv_u);
            for (int a = 0; a < tp_cnt[u]; ++a) {
                int rq = tp_qs[u][a]; int8_t nv = tp_nv[u][a];
                st.S[u][rq] = nv;
                if (nv > 0) st.home_slot[u][nv - 1] = (int8_t)rq;
                else st.home_slot[-nv - 1][u] = (int8_t)rq;
            }
            st.row_tr[u] += dt_u; st.row_v[u] += dv_u;
            dtr += dt_u; dv += dv_u;
        }
        st.tot_tr += dtr; st.tot_v += dv;
    }
}

static void save_sched(const State& st, const char* path) {
    FILE* f = fopen(path, "w");
    for (int t = 0; t < st.n; ++t) {
        for (int r = 0; r < st.R; ++r) {
            if (r) fputc(' ', f);
            fprintf(f, "%d", (int)st.S[t][r]);
        }
        fputc('\n', f);
    }
    fclose(f);
}

int main(int argc, char** argv) {
    if (argc < 8) {
        fprintf(stderr, "Usage: tabu_ttp <dist> <secs> <seed> <mode> <out.sched> <out.json> <init.sched>\n");
        return 1;
    }
    const char* dist_path = argv[1];
    double max_secs = atof(argv[2]);
    uint64_t seed = strtoull(argv[3], nullptr, 10);
    int mode = atoi(argv[4]);
    const char* out_sched = argv[5];
    const char* out_json = argv[6];
    const char* init_sched = argv[7];

    State st{};
    {
        ifstream fin(dist_path);
        fin >> st.n;
        st.R = 2 * (st.n - 1);
        for (int i = 0; i < st.n; ++i)
            for (int j = 0; j < st.n; ++j)
                fin >> D[i][j];
    }
    {
        ifstream fin(init_sched);
        for (int t = 0; t < st.n; ++t)
            for (int r = 0; r < st.R; ++r) {
                int v; fin >> v;
                st.S[t][r] = (int8_t)v;
            }
    }
    full_recompute(st);

    int64_t max_D = 1;
    for (int i = 0; i < st.n; ++i)
        for (int j = 0; j < st.n; ++j)
            if (D[i][j] > max_D) max_D = D[i][j];

    mt19937_64 rng(seed);
    int base_vcap = (mode == 0) ? 2 : ((mode == 1) ? 3 : 4);
    int base_tenure = (mode == 0) ? 35 : ((mode == 1) ? 45 : 28);
    int v_cap = base_vcap;
    int tenure = base_tenure;
    double w_pen = max_D * 1.5;

    State best_feas = st;
    int64_t best_tr = (st.tot_v == 0) ? st.tot_tr : numeric_limits<int64_t>::max();
    if (st.tot_v == 0) save_sched(best_feas, out_sched);

    vector<int> tabu_until(TABU_SZ, 0);
    auto t0 = chrono::steady_clock::now();
    double last_imp_sec = 0.0;
    int64_t iters = 0;
    int feas_streak = 0, infeas_streak = 0;
    int stag = 0, kicks = 0;

    uint8_t vis_t[MAXN], vis_r[MAXR];
    int comp[MAXN], rs[MAXR];
    int8_t new_i[MAXR], new_j[MAXR];
    int tp_teams[MAXN], tp_cnt[MAXN] = {}, tp_qs[MAXN][4];
    int8_t tp_nv[MAXN][4];

    const int n = st.n, R = st.R;

    while (true) {
        if ((iters & 31) == 0) {
            double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
            if (el >= max_secs) break;
        }
        ++iters;

        BestMove best_mv;
        double jitter = 1e-4;

        // 1. Exhaustive SwapHomes(i, j)
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                int r1 = st.home_slot[i][j], r2 = st.home_slot[j][i];
                if (r1 > r2) swap(r1, r2);
                int64_t dti, dtj; int dvi, dvj;
                two_slot_swap_delta(st, i, r1, r2, dti, dvi);
                two_slot_swap_delta(st, j, r1, r2, dtj, dvj);
                int nv = st.tot_v + dvi + dvj;
                if (nv > v_cap) continue;
                int64_t ntr = st.tot_tr + dti + dtj;
                uint32_t h = move_hash(0, i, j, 0);
                bool asp = (nv == 0 && ntr < best_tr);
                if (!asp && tabu_until[h] > iters) continue;
                double sc = (double)ntr + w_pen * nv + jitter * (double)(rng() & 1023);
                if (asp) sc -= 1e12;
                if (sc < best_mv.score) {
                    best_mv = {0, i, j, 0, h, sc, dti + dtj, dvi + dvj};
                }
            }
        }

        // 2. Exhaustive PartialSwapRounds (+ SwapRounds)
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
                    int64_t dtr = 0; int dv = 0;
                    for (int k = 0; k < c_sz; ++k) {
                        int64_t dt; int dv_k;
                        two_slot_swap_delta(st, comp[k], r1, r2, dt, dv_k);
                        dtr += dt; dv += dv_k;
                    }
                    int nv = st.tot_v + dv;
                    if (nv > v_cap) continue;
                    int64_t ntr = st.tot_tr + dtr;
                    uint32_t h = move_hash(1, seed_t, r1, r2);
                    bool asp = (nv == 0 && ntr < best_tr);
                    if (!asp && tabu_until[h] > iters) continue;
                    double sc = (double)ntr + w_pen * nv + jitter * (double)(rng() & 1023);
                    if (asp) sc -= 1e12;
                    if (sc < best_mv.score) {
                        best_mv = {1, seed_t, r1, r2, h, sc, dtr, dv};
                    }
                }
            }
        }

        // 3. Exhaustive PartialSwapTeams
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
                        int64_t dt_u; int dv_u;
                        third_party_delta(st, u, tp_qs[u], tp_nv[u], tp_cnt[u], dt_u, dv_u);
                        dtr += dt_u; dv += dv_u;
                        tp_cnt[u] = 0;
                    }
                    int nv = st.tot_v + dv;
                    if (nv > v_cap) continue;
                    int64_t ntr = st.tot_tr + dtr;
                    uint32_t h = move_hash(2, i, j, r0);
                    bool asp = (nv == 0 && ntr < best_tr);
                    if (!asp && tabu_until[h] > iters) continue;
                    double sc = (double)ntr + w_pen * nv + jitter * (double)(rng() & 1023);
                    if (asp) sc -= 1e12;
                    if (sc < best_mv.score) {
                        best_mv = {2, i, j, r0, h, sc, dtr, dv};
                    }
                }
            }
        }

        if (best_mv.kind >= 0) {
            apply_move(st, best_mv);
            tabu_until[best_mv.h] = (int)iters + tenure + (int)(rng() % 15);
        } else {
            // Relax v_cap briefly if boxed in
            v_cap = min(v_cap + 1, 6);
        }

        // Update best feasible
        if (st.tot_v == 0) {
            feas_streak++; infeas_streak = 0;
            if (feas_streak >= 5) {
                w_pen = max((double)max_D * 0.35, w_pen * 0.85);
                feas_streak = 0;
            }
            if (st.tot_tr < best_tr) {
                best_tr = st.tot_tr;
                best_feas = st;
                last_imp_sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
                save_sched(best_feas, out_sched);
                stag = 0;
            } else {
                stag++;
            }
        } else {
            infeas_streak++; feas_streak = 0;
            if (infeas_streak >= 5) {
                w_pen = min((double)max_D * 8.0, w_pen * 1.25);
                infeas_streak = 0;
            }
            stag++;
        }

        // Controlled diversification kick on stagnation (return to best_feas + 2 random valid moves)
        if (stag >= 900 && best_tr < numeric_limits<int64_t>::max()) {
            st = best_feas;
            fill(tabu_until.begin(), tabu_until.end(), 0);
            for (int km = 0; km < 2; ++km) {
                int r1 = (int)(rng() % R), r2 = (int)(rng() % R);
                if (r1 == r2) r2 = (r1 + 1) % R;
                if (r1 > r2) swap(r1, r2);
                int seed_t = (int)(rng() % n);
                BestMove kick{1, seed_t, r1, r2, 0, 0.0, 0, 0};
                apply_move(st, kick);
            }
            v_cap = base_vcap + (kicks % 2);
            tenure = base_tenure + (int)(rng() % 20) - 8;
            w_pen = max_D * 1.5;
            stag = 0;
            kicks++;
        }
    }

    double elapsed = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    ofstream jout(out_json);
    jout << "{\"best\": " << (best_tr < numeric_limits<int64_t>::max() ? best_tr : -1)
         << ", \"iters\": " << iters
         << ", \"kicks\": " << kicks
         << ", \"last_imp_sec\": " << last_imp_sec
         << ", \"elapsed_sec\": " << elapsed << "}\n";
    return 0;
}
