// Fast Incremental C++20 TTSA for Classic TTP (`scans/2026-11-28-ttp-charlie/ttsa_fast.cpp`)
// 100% Fresh Starts (0 = Geometric Polygon-Sweep, 1 = Banded/Shifted Polygon-Sweep, 2 = Pure Random Circle).
// Zero heap allocations; O(1)/O(r_sz) incremental deltas;
// Faithful TTSA Cooling + Warm Reheats from `bestS` + Adaptive Feasibility-Band Oscillation (`[18%, 42%]`).
//
// Usage: ./ttsa_fast <dist.txt> <seconds> <seed> <init_mode> <out.sched> [out_stats.json]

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
    int8_t S[MAXN][MAXR];         // +(opp+1) if Home vs opp, -(opp+1) if Away at opp
    int8_t home_slot[MAXN][MAXN]; // slot where i hosts j (i != j)
    int64_t row_tr[MAXN];
    int row_v[MAXN];
    int64_t tot_tr = 0;
    int tot_v = 0;
};

static int64_t D[MAXN][MAXN];
static int nearest_nbr[MAXN][MAXN];

static inline int opp_of(int8_t v) { return (v > 0 ? v : -v) - 1; }
static inline int loc_of(int t, int8_t v) { return v > 0 ? t : (-v - 1); }

static inline void eval_team_row(const State& st, int t, int64_t& tr_out, int& v_out) {
    const int R = st.R;
    const int8_t* __restrict__ row = st.S[t];
    int prev_loc = t;
    int64_t tr = 0;
    int v = 0;
    int run = 0;
    int prev_home = -1;
    int prev_opp = -1;
    for (int r = 0; r < R; ++r) {
        int8_t val = row[r];
        int is_h = (val > 0);
        int op = (is_h ? val : -val) - 1;
        int loc = is_h ? t : op;
        tr += D[prev_loc][loc];
        prev_loc = loc;
        if (is_h == prev_home) {
            if (++run > 3) ++v;
        } else {
            prev_home = is_h;
            run = 1;
        }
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
    if (q > 0) {
        int p_op = opp_of(row[q - 1]);
        dv += (new_op == p_op) - (old_op == p_op);
    }
    if (q + 1 < R) {
        int n_op = opp_of(row[q + 1]);
        dv += (new_op == n_op) - (old_op == n_op);
    }
    if ((old_val > 0) != (new_val > 0)) {
        int s0 = max(0, q - 3);
        int s1 = min(R - 4, q);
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
                    ho += (ov > 0);
                    hn += (nv > 0);
                }
                dv += ((hn == 0 || hn == 4) ? 1 : 0) - ((ho == 0 || ho == 4) ? 1 : 0);
            }
        }
        d_v = dv;
        return;
    }

    int64_t dt1, dt2;
    int dv1, dv2;
    single_slot_delta(st, t, r1, v2, dt1, dv1);
    single_slot_delta(st, t, r2, v1, dt2, dv2);
    d_tr = dt1 + dt2;
    d_v = dv1 + dv2;
}

// Fast O(1) delta for a third-party team `u` whose opponents change ONLY at <= 4 slots `qs[0..m-1]`
// WITHOUT changing `u`'s Home/Away sign at any slot (`CA3` delta is IDENTICALLY ZERO!).
static inline void third_party_delta(
    const State& st, int u, const int* qs, const int8_t* nvals, int m, int64_t& d_tr, int& d_v
) {
    if (m == 1) {
        // 90%+ common case: single slot changed, H/A sign unchanged!
        const int R = st.R;
        const int8_t* __restrict__ row = st.S[u];
        int q = qs[0];
        int8_t ov = row[q], nv = nvals[0];
        if (ov > 0) {
            // u is at HOME in slot q -> venue stays u, so travel delta is ZERO!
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
    // m in {2, 3, 4}: check if any two slots in `qs` are adjacent (`|qa - qb| == 1`)!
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
    // Rare adjacent case: evaluate row directly with patched stack copy of row u (`R <= 78` bytes!)
    const int R = st.R;
    int8_t tmp[MAXR];
    memcpy(tmp, st.S[u], R);
    for (int a = 0; a < m; ++a) tmp[qs[a]] = nvals[a];
    int prev_loc = u, prev_opp = -1, v_new = 0, run = 0, prev_h = -1;
    int64_t tr_new = 0;
    for (int r = 0; r < R; ++r) {
        int8_t val = tmp[r];
        int is_h = (val > 0);
        int op = (is_h ? val : -val) - 1;
        int loc = is_h ? u : op;
        tr_new += D[prev_loc][loc]; prev_loc = loc;
        if (is_h == prev_h) { if (++run > 3) ++v_new; } else { prev_h = is_h; run = 1; }
        if (op == prev_opp) ++v_new;
        prev_opp = op;
    }
    tr_new += D[prev_loc][u];
    d_tr = tr_new - st.row_tr[u];
    d_v = v_new - st.row_v[u];
}

static void full_recompute(State& st) {
    memset(st.home_slot, -1, sizeof(st.home_slot));
    st.tot_tr = 0;
    st.tot_v = 0;
    for (int t = 0; t < st.n; ++t) {
        eval_team_row(st, t, st.row_tr[t], st.row_v[t]);
        st.tot_tr += st.row_tr[t];
        st.tot_v += st.row_v[t];
        for (int r = 0; r < st.R; ++r) {
            if (st.S[t][r] > 0) {
                st.home_slot[t][st.S[t][r] - 1] = (int8_t)r;
            }
        }
    }
}

static void check_integrity(const State& st) {
    const int n = st.n, R = st.R;
    int64_t check_tr = 0;
    int check_v = 0;
    for (int t = 0; t < n; ++t) {
        int64_t rt; int rv;
        eval_team_row(st, t, rt, rv);
        assert(rt == st.row_tr[t]);
        assert(rv == st.row_v[t]);
        check_tr += rt;
        check_v += rv;
        uint64_t seen_pos = 0, seen_neg = 0;
        for (int r = 0; r < R; ++r) {
            int8_t val = st.S[t][r];
            int o = opp_of(val);
            assert(o >= 0 && o < n && o != t);
            if (val > 0) {
                assert(st.S[o][r] == -(t + 1));
                assert(st.home_slot[t][o] == r);
                assert(!(seen_pos & (1ULL << o)));
                seen_pos |= (1ULL << o);
            } else {
                assert(st.S[o][r] == +(t + 1));
                assert(!(seen_neg & (1ULL << o)));
                seen_neg |= (1ULL << o);
            }
        }
    }
    assert(check_tr == st.tot_tr);
    assert(check_v == st.tot_v);
}

static vector<int> compute_geo_order(int n, mt19937_64& rng, int mode) {
    bool is_1d = true;
    for (int i = 0; i + 2 < n; ++i) {
        if (D[0][i] > D[0][i + 1]) { is_1d = false; break; }
    }
    vector<int> ord(n);
    if (is_1d) {
        iota(ord.begin(), ord.end(), 0);
        if (rng() & 1) reverse(ord.begin(), ord.end());
    } else {
        int start = (int)(rng() % n);
        vector<char> vis(n, 0);
        ord[0] = start; vis[start] = 1;
        for (int k = 1; k < n; ++k) {
            int cur = ord[k - 1], best = -1;
            int64_t best_d = (1LL << 60);
            for (int j = 0; j < n; ++j)
                if (!vis[j] && D[cur][j] < best_d) { best_d = D[cur][j]; best = j; }
            ord[k] = best; vis[best] = 1;
        }
    }
    if (mode == 1) {
        int rot = (int)(rng() % n);
        rotate(ord.begin(), ord.begin() + rot, ord.end());
        int n_sw = max(1, n / 6);
        for (int k = 0; k < n_sw; ++k) {
            int p = (int)(rng() % (n - 1));
            swap(ord[p], ord[p + 1]);
        }
    }
    return ord;
}

static void init_fresh_schedule(State& st, int n, int init_mode, mt19937_64& rng) {
    st.n = n;
    st.R = 2 * (n - 1);
    const int hR = n - 1;

    if (init_mode == 0 || init_mode == 1) {
        vector<int> perm = compute_geo_order(n, rng, init_mode);
        int phase = (int)(rng() % 6);
        int half_shift = max(1, hR / 2);
        for (int r = 0; r < hR; ++r) {
            int r2 = hR + ((r + half_shift) % hR);
            for (int k = 0; k < n / 2; ++k) {
                int a = (k == 0) ? (n - 1) : ((r + k) % hR);
                int b = (k == 0) ? r : ((r - k + hR) % hR);
                int x = perm[a], y = perm[b];
                bool x_home = (((a + (r + phase) / 3 + (k & 1)) & 1) == 0);
                if (!x_home) swap(x, y);
                st.S[x][r] = (int8_t)(y + 1);
                st.S[y][r] = (int8_t)(-(x + 1));
                st.S[x][r2] = (int8_t)(-(y + 1));
                st.S[y][r2] = (int8_t)(x + 1);
            }
        }
    } else {
        vector<int> perm(n);
        iota(perm.begin(), perm.end(), 0);
        shuffle(perm.begin(), perm.end(), rng);
        int8_t tmp[MAXN][MAXR];
        for (int r = 0; r < hR; ++r) {
            for (int k = 0; k < n / 2; ++k) {
                int a = (k == 0) ? (n - 1) : ((r + k) % hR);
                int b = (k == 0) ? r : ((r - k + hR) % hR);
                int x = perm[a], y = perm[b];
                if (rng() & 1) swap(x, y);
                tmp[x][r] = (int8_t)(y + 1);
                tmp[y][r] = (int8_t)(-(x + 1));
                tmp[x][r + hR] = (int8_t)(-(y + 1));
                tmp[y][r + hR] = (int8_t)(x + 1);
            }
        }
        vector<int> ro(st.R);
        iota(ro.begin(), ro.end(), 0);
        shuffle(ro.begin(), ro.end(), rng);
        for (int t = 0; t < n; ++t)
            for (int r = 0; r < st.R; ++r)
                st.S[t][r] = tmp[t][ro[r]];
    }
    full_recompute(st);
    check_integrity(st);
}

static inline double v_pen(int v) {
    if (v <= 0) return 0.0;
    if (v == 1) return 1.0;
    return (double)v * (0.85 + 0.15 * sqrt((double)v));
}

static inline void eval_raw_row(const int8_t* __restrict__ row, int t, int R, int64_t& tr_out, int& v_out) {
    int prev_loc = t, run = 0, prev_home = -1, prev_opp = -1, v = 0;
    int64_t tr = 0;
    for (int r = 0; r < R; ++r) {
        int8_t val = row[r];
        int is_h = (val > 0);
        int op = (is_h ? val : -val) - 1;
        int loc = is_h ? t : op;
        tr += D[prev_loc][loc]; prev_loc = loc;
        if (is_h == prev_home) { if (++run > 3) ++v; } else { prev_home = is_h; run = 1; }
        if (op == prev_opp) ++v;
        prev_opp = op;
    }
    tr += D[prev_loc][t];
    tr_out = tr; v_out = v;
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
    if (argc < 6) return 1;
    struct rlimit rl;
    rl.rlim_cur = rl.rlim_max = 1536ULL * 1024ULL * 1024ULL;
    setrlimit(RLIMIT_AS, &rl);

    ifstream in(argv[1]);
    int n; in >> n;
    int64_t d_sum = 0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            in >> D[i][j];
            if (i != j) d_sum += D[i][j];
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
    int init_mode = atoi(argv[4]);
    string out_sched = argv[5];
    string out_json = (argc > 6) ? argv[6] : "";

    mt19937_64 rng(seed);
    State cur;
    init_fresh_schedule(cur, n, init_mode, rng);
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

    // Faithful TTSA Cooling + Reheat Parameters (scale-invariant via `avg_d`)
    const double T_init = max(0.5, 0.95 * avg_d);
    const double T_min  = max(0.02, 0.015 * avg_d);
    double T = T_init;
    double w = max(0.5, 1.35 * avg_d);
    const double w_lo = max(0.05, 0.08 * avg_d);
    const double w_hi = max(5.0, 25.0 * avg_d);

    // Phase-based geometric cooling (`beta = 0.965`) + warm TTSA reheats around `bestS` on stagnation!
    const int PHASE_ITERS = max(80000, n * n * 450);
    int phase_cnt = 0;
    int stag_phases = 0;
    int reheat_cnt = 0;
    int64_t phase_best_start = bestF;

    int64_t iters = 0, acc = 0, feas_steps = 0;
    int window_feas = 0;
    const int W_ADAPT = 2048;

    int comp_list[MAXN];
    uint8_t in_comp[MAXN];
    int rs_list[MAXR];
    uint8_t used_r[MAXR];
    int8_t new_i_row[MAXR], new_j_row[MAXR];

    // Per-third-party slot edit buffers (`<= 4` slots per team `u`)
    int tp_teams[MAXN];
    int tp_cnt[MAXN];
    int tp_qs[MAXN][4];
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
        }

        ++iters;
        ++phase_cnt;
        if (cur.tot_v == 0) { ++feas_steps; ++window_feas; }

        if ((iters & (W_ADAPT - 1)) == 0) {
            double ff = (double)window_feas / (double)W_ADAPT;
            if (ff < 0.18) w = min(w_hi, w * 1.06);
            else if (ff > 0.42) w = max(w_lo, w * 0.945);
            window_feas = 0;
        }

        if (phase_cnt >= PHASE_ITERS) {
            phase_cnt = 0;
            if (bestF < phase_best_start) {
                // Found a new global best in this phase -> hold T steady for one more phase to milk this valley!
                phase_best_start = bestF;
                stag_phases = 0;
            } else {
                T = max(T_min, T * 0.955);
                if (T <= T_min * 1.35) {
                    ++stag_phases;
                    if (stag_phases >= 5) {
                        // TTSA Strategic Reheat anchored at `bestS`!
                        ++reheat_cnt;
                        stag_phases = 0;
                        double prog = elapsed() / max(1.0, total_secs);
                        if (bestF < INT64_MAX) {
                            cur = bestS;
                        }
                        // Alternate medium-warm basin jump (`0.26 * avg_d`) and fine polish (`0.11 * avg_d`)
                        double r_mult = (reheat_cnt % 3 == 0) ? 0.30 : ((reheat_cnt % 3 == 1) ? 0.17 : 0.09);
                        r_mult *= (1.0 - 0.35 * prog);
                        T = max(T_min * 2.5, r_mult * avg_d);
                    }
                }
            }
        }

        uint64_t rv = rng();
        int msel = (int)(rv % 16);
        bool local_bias = ((rv >> 8) & 1) != 0;

        int64_t d_tr = 0;
        int d_v = 0;

        if (msel < 3) {
            // 0. SwapHomes(i, j)
            int i = (int)(rng() % n);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;
            int r1 = cur.home_slot[i][j], r2 = cur.home_slot[j][i];
            if (r1 > r2) swap(r1, r2);

            int64_t dti, dtj; int dvi, dvj;
            two_slot_swap_delta(cur, i, r1, r2, dti, dvi);
            two_slot_swap_delta(cur, j, r1, r2, dtj, dvj);
            d_tr = dti + dtj; d_v = dvi + dvj;

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if (dc <= 0.0 || uni(rng) < exp(-dc / T)) {
                swap(cur.S[i][r1], cur.S[i][r2]);
                swap(cur.S[j][r1], cur.S[j][r2]);
                cur.home_slot[i][j] = (int8_t)(cur.S[i][r1] > 0 ? r1 : r2);
                cur.home_slot[j][i] = (int8_t)(cur.S[j][r1] > 0 ? r1 : r2);
                cur.row_tr[i] += dti; cur.row_v[i] += dvi;
                cur.row_tr[j] += dtj; cur.row_v[j] += dvj;
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            }
        } else if (msel < 5) {
            // 1. SwapRounds(r1, r2)
            int r1 = (int)(rng() % R);
            int r2 = local_bias
                ? ((rng() & 1) ? (r1 + 1 + (int)(rng() % min(6, R - 1))) % R : (r1 - 1 - (int)(rng() % min(6, R - 1)) + R) % R)
                : (int)(rng() % (R - 1));
            if (!local_bias && r2 >= r1) ++r2;
            if (r1 == r2) continue;
            if (r1 > r2) swap(r1, r2);

            int64_t dt_all[MAXN]; int dv_all[MAXN];
            for (int t = 0; t < n; ++t) {
                two_slot_swap_delta(cur, t, r1, r2, dt_all[t], dv_all[t]);
                d_tr += dt_all[t]; d_v += dv_all[t];
            }
            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if (dc <= 0.0 || uni(rng) < exp(-dc / T)) {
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
            // 2. SwapTeams(i, j) — Read-Only Fast Delta (NO mutation of `cur.S` on reject!)
            int i = (int)(rng() % n);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;

            memcpy(new_i_row, cur.S[i], R);
            memcpy(new_j_row, cur.S[j], R);
            int n_tp = 0;
            for (int r = 0; r < R; ++r) {
                int oi = opp_of(cur.S[i][r]);
                if (oi == j) continue;
                int oj = opp_of(cur.S[j][r]);
                new_i_row[r] = cur.S[j][r];
                new_j_row[r] = cur.S[i][r];

                if (tp_cnt[oi] == 0) tp_teams[n_tp++] = oi;
                int ci = tp_cnt[oi]++;
                tp_qs[oi][ci] = r;
                tp_nv[oi][ci] = (cur.S[oi][r] > 0) ? (int8_t)(j + 1) : (int8_t)(-(j + 1));

                if (tp_cnt[oj] == 0) tp_teams[n_tp++] = oj;
                int cj = tp_cnt[oj]++;
                tp_qs[oj][cj] = r;
                tp_nv[oj][cj] = (cur.S[oj][r] > 0) ? (int8_t)(i + 1) : (int8_t)(-(i + 1));
            }

            int64_t n_tri, n_trj; int n_vi, n_vj;
            eval_raw_row(new_i_row, i, R, n_tri, n_vi);
            eval_raw_row(new_j_row, j, R, n_trj, n_vj);
            d_tr = (n_tri - cur.row_tr[i]) + (n_trj - cur.row_tr[j]);
            d_v = (n_vi - cur.row_v[i]) + (n_vj - cur.row_v[j]);

            for (int k = 0; k < n_tp; ++k) {
                int u = tp_teams[k];
                third_party_delta(cur, u, tp_qs[u], tp_nv[u], tp_cnt[u], tp_dtr[k], tp_dv[k]);
                d_tr += tp_dtr[k]; d_v += tp_dv[k];
            }

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if (dc <= 0.0 || uni(rng) < exp(-dc / T)) {
                memcpy(cur.S[i], new_i_row, R);
                memcpy(cur.S[j], new_j_row, R);
                cur.row_tr[i] = n_tri; cur.row_v[i] = n_vi;
                cur.row_tr[j] = n_trj; cur.row_v[j] = n_vj;
                for (int k = 0; k < n_tp; ++k) {
                    int u = tp_teams[k];
                    for (int a = 0; a < tp_cnt[u]; ++a) {
                        int rq = tp_qs[u][a];
                        int8_t nv = tp_nv[u][a];
                        cur.S[u][rq] = nv;
                        if (nv > 0) cur.home_slot[u][nv - 1] = (int8_t)rq;
                        else cur.home_slot[-nv - 1][u] = (int8_t)rq;
                    }
                    cur.row_tr[u] += tp_dtr[k];
                    cur.row_v[u] += tp_dv[k];
                    tp_cnt[u] = 0;
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            } else {
                for (int k = 0; k < n_tp; ++k) tp_cnt[tp_teams[k]] = 0;
            }
        } else if (msel < 11) {
            // 3. PartialSwapRounds(t0, r1, r2)
            int t0 = (int)(rng() % n);
            int r1 = (int)(rng() % R);
            int r2 = local_bias
                ? ((rng() & 1) ? (r1 + 1 + (int)(rng() % min(6, R - 1))) % R : (r1 - 1 - (int)(rng() % min(6, R - 1)) + R) % R)
                : (int)(rng() % (R - 1));
            if (!local_bias && r2 >= r1) ++r2;
            if (r1 == r2) continue;
            if (r1 > r2) swap(r1, r2);

            memset(in_comp, 0, n);
            int c_sz = 0;
            comp_list[c_sz++] = t0; in_comp[t0] = 1;
            for (int head = 0; head < c_sz; ++head) {
                int u = comp_list[head];
                int o1 = opp_of(cur.S[u][r1]);
                if (!in_comp[o1]) { in_comp[o1] = 1; comp_list[c_sz++] = o1; }
                int o2 = opp_of(cur.S[u][r2]);
                if (!in_comp[o2]) { in_comp[o2] = 1; comp_list[c_sz++] = o2; }
            }
            if (c_sz == n) continue;

            int64_t dt_c[MAXN]; int dv_c[MAXN];
            for (int k = 0; k < c_sz; ++k) {
                int u = comp_list[k];
                two_slot_swap_delta(cur, u, r1, r2, dt_c[k], dv_c[k]);
                d_tr += dt_c[k]; d_v += dv_c[k];
            }
            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if (dc <= 0.0 || uni(rng) < exp(-dc / T)) {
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
            // 4. PartialSwapTeams(i, j, r0) — Read-Only O(r_sz) Third-Party Delta (ZERO mutation on reject!)
            int i = (int)(rng() % n);
            int j = local_bias ? nearest_nbr[i][rng() % nbr_k] : (int)(rng() % (n - 1));
            if (!local_bias && j >= i) ++j;
            int r0 = (int)(rng() % R);
            if (opp_of(cur.S[i][r0]) == j) continue;

            memset(used_r, 0, R);
            int r_sz = 0, q = r0;
            bool hit_ij = false;
            while (true) {
                if (opp_of(cur.S[i][q]) == j || opp_of(cur.S[j][q]) == i) { hit_ij = true; break; }
                used_r[q] = 1;
                rs_list[r_sz++] = q;
                int8_t want = cur.S[j][q];
                int nx = (want > 0) ? cur.home_slot[i][want - 1] : cur.home_slot[-want - 1][i];
                if (used_r[nx]) break;
                q = nx;
            }
            if (hit_ij || r_sz == R - 2) continue;

            memcpy(new_i_row, cur.S[i], R);
            memcpy(new_j_row, cur.S[j], R);
            int n_tp = 0;
            for (int k = 0; k < r_sz; ++k) {
                int rq = rs_list[k];
                new_i_row[rq] = cur.S[j][rq];
                new_j_row[rq] = cur.S[i][rq];
                int oi = opp_of(cur.S[i][rq]);
                int oj = opp_of(cur.S[j][rq]);

                if (tp_cnt[oi] == 0) tp_teams[n_tp++] = oi;
                int ci = tp_cnt[oi]++;
                tp_qs[oi][ci] = rq;
                tp_nv[oi][ci] = (cur.S[oi][rq] > 0) ? (int8_t)(j + 1) : (int8_t)(-(j + 1));

                if (tp_cnt[oj] == 0) tp_teams[n_tp++] = oj;
                int cj = tp_cnt[oj]++;
                tp_qs[oj][cj] = rq;
                tp_nv[oj][cj] = (cur.S[oj][rq] > 0) ? (int8_t)(i + 1) : (int8_t)(-(i + 1));
            }

            int64_t n_tri, n_trj; int n_vi, n_vj;
            eval_raw_row(new_i_row, i, R, n_tri, n_vi);
            eval_raw_row(new_j_row, j, R, n_trj, n_vj);
            d_tr = (n_tri - cur.row_tr[i]) + (n_trj - cur.row_tr[j]);
            d_v = (n_vi - cur.row_v[i]) + (n_vj - cur.row_v[j]);

            for (int k = 0; k < n_tp; ++k) {
                int u = tp_teams[k];
                third_party_delta(cur, u, tp_qs[u], tp_nv[u], tp_cnt[u], tp_dtr[k], tp_dv[k]);
                d_tr += tp_dtr[k]; d_v += tp_dv[k];
            }

            double dc = (double)d_tr + w * (v_pen(cur.tot_v + d_v) - v_pen(cur.tot_v));
            if (dc <= 0.0 || uni(rng) < exp(-dc / T)) {
                memcpy(cur.S[i], new_i_row, R);
                memcpy(cur.S[j], new_j_row, R);
                cur.row_tr[i] = n_tri; cur.row_v[i] = n_vi;
                cur.row_tr[j] = n_trj; cur.row_v[j] = n_vj;
                for (int k = 0; k < n_tp; ++k) {
                    int u = tp_teams[k];
                    for (int a = 0; a < tp_cnt[u]; ++a) {
                        int rq = tp_qs[u][a];
                        int8_t nv = tp_nv[u][a];
                        cur.S[u][rq] = nv;
                        if (nv > 0) cur.home_slot[u][nv - 1] = (int8_t)rq;
                        else cur.home_slot[-nv - 1][u] = (int8_t)rq;
                    }
                    cur.row_tr[u] += tp_dtr[k];
                    cur.row_v[u] += tp_dv[k];
                    tp_cnt[u] = 0;
                }
                cur.tot_tr += d_tr; cur.tot_v += d_v;
                ++acc;
            } else {
                for (int k = 0; k < n_tp; ++k) tp_cnt[tp_teams[k]] = 0;
            }
        }

        if (cur.tot_v == 0 && cur.tot_tr < bestF) {
            bestF = cur.tot_tr;
            if (firstF == INT64_MAX) firstF = bestF;
            bestS = cur;
            last_imp_sec = elapsed();
            save_sched(bestS, out_sched);
        }

        if ((iters & 0x3fffff) == 0) {
            check_integrity(cur);
        }
    }

    check_integrity(cur);
    if (bestF < INT64_MAX) check_integrity(bestS);
    double tot_el = elapsed();
    if (!recorded_half) bestF_at_half = bestF;

    if (!out_json.empty()) {
        FILE* jf = fopen(out_json.c_str(), "w");
        if (jf) {
            fprintf(jf,
                "{\"n\":%d,\"seed\":%llu,\"init_mode\":%d,\"secs\":%.2f,\"iters\":%lld,"
                "\"acc\":%lld,\"reheats\":%d,\"feas_pct\":%.2f,\"first_best\":%lld,"
                "\"half_best\":%lld,\"best\":%lld,\"last_imp_sec\":%.2f}\n",
                n, (unsigned long long)seed, init_mode, tot_el,
                (long long)iters, (long long)acc, reheat_cnt,
                100.0 * (double)feas_steps / max(1.0, (double)iters),
                (long long)(firstF == INT64_MAX ? -1 : firstF),
                (long long)(bestF_at_half == INT64_MAX ? -1 : bestF_at_half),
                (long long)(bestF == INT64_MAX ? -1 : bestF),
                last_imp_sec
            );
            fclose(jf);
        }
    }
    printf("best=%lld half=%lld last_imp=%.1fs iters=%lld (%.1fM/s) reheats=%d feas=%.1f%%\n",
        (long long)(bestF == INT64_MAX ? -1 : bestF),
        (long long)(bestF_at_half == INT64_MAX ? -1 : bestF_at_half),
        last_imp_sec, (long long)iters,
        (double)iters / max(1e-3, tot_el) / 1e6,
        reheat_cnt,
        100.0 * (double)feas_steps / max(1.0, (double)iters));
    return 0;
}
