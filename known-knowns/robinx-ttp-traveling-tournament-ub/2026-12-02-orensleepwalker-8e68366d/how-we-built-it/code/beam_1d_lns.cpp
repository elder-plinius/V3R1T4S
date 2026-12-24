// Engine B1-v2: Upgraded Constructive 1D Randomized Parallel Beam Search (`beam_1d_v2.cpp`)
// Upgrades over B1:
//   - Keeps top-M (up to 5) distinct best completed leaves (deduplicated by schedule hash) for TTSA/CP-SAT polish.
//   - Optional `target_ub` early-exit the instant a strict world-record schedule (< target_ub) is constructed!
//   - Slightly relaxed ub_cut (`best + slack`) so near-best diverse topologies survive for post-polish.
//   - Stronger endgame B&B node_cap (`5000` for rem_after <= 5) + OpenMP 6-core scaling up to W = 120,000.
//
// Usage: ./beam_1d_v2 <dist> <W> <K> <noise> <seed> <time_limit_sec> <target_ub> <out_prefix> <out_json>
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <omp.h>
#include <sstream>
#include <string>
#include <unordered_set>
#include <vector>

static constexpr int MAXN = 24;
static constexpr int MAXR = 46;
static constexpr int TOP_M = 5;

struct XorShift64 {
    uint64_t s;
    explicit XorShift64(uint64_t seed = 88172645463325252ULL) : s(seed ? seed : 88172645463325252ULL) {}
    inline uint64_t next() {
        uint64_t x = s;
        x ^= x << 13;
        x ^= x >> 7;
        x ^= x << 17;
        return s = x;
    }
    inline double uniform01() {
        return (next() >> 11) * (1.0 / 9007199254740992.0);
    }
};

static int N = 0;
static int R = 0;
static int Dmat[MAXN][MAXN];
static int Xpos[MAXN];
static double StepT[MAXN];

static uint64_t Z_AWAY[MAXN][MAXN];
static uint64_t Z_LOC[MAXN][MAXN];
static uint64_t Z_STREAK[MAXN][7];
static uint64_t Z_LAST[MAXN][MAXN + 1];

static void init_zobrist() {
    XorShift64 rng(0x9E3779B97F4A7C15ULL);
    for (int i = 0; i < MAXN; ++i) {
        for (int j = 0; j < MAXN; ++j) {
            Z_AWAY[i][j] = rng.next();
            Z_LOC[i][j] = rng.next();
        }
        for (int k = 0; k < 7; ++k) Z_STREAK[i][k] = rng.next();
        for (int j = 0; j <= MAXN; ++j) Z_LAST[i][j] = rng.next();
    }
}

static inline int team_lb_1d(int t, int loc, int streak, uint32_t rem_away) {
    if (rem_away == 0) {
        return std::abs(Xpos[loc] - Xpos[t]);
    }
    int xt = Xpos[t];
    int L[MAXN], nl = 0;
    int Rset[MAXN], nr = 0;
    uint32_t m_left = rem_away & ((1u << t) - 1u);
    while (m_left) {
        int j = __builtin_ctz(m_left);
        L[nl++] = Xpos[j];
        m_left &= m_left - 1u;
    }
    uint32_t m_right = rem_away >> (t + 1);
    int r_tmp[MAXN], nrt = 0;
    while (m_right) {
        int off = __builtin_ctz(m_right);
        r_tmp[nrt++] = Xpos[t + 1 + off];
        m_right &= m_right - 1u;
    }
    for (int i = nrt - 1; i >= 0; --i) Rset[nr++] = r_tmp[i];

    auto lb_home = [&](int l_start, int r_start) -> int {
        int cost = 0;
        for (int i = l_start; i < nl; i += 3) cost += 2 * (xt - L[i]);
        for (int i = r_start; i < nr; i += 3) cost += 2 * (Rset[i] - xt);
        return cost;
    };

    if (loc == t) {
        return lb_home(0, 0);
    }
    int xloc = Xpos[loc];
    int a_cur = (streak < 0) ? -streak : 0;
    int c_rem = 3 - a_cur;
    int best = std::abs(xloc - xt) + lb_home(0, 0);
    if (c_rem <= 0) return best;

    if (xloc < xt) {
        int cmax = std::min(c_rem, nl);
        for (int c = 1; c <= cmax; ++c) {
            int l0 = L[0];
            int open_c = (xloc <= l0) ? (xt - xloc) : ((xloc - l0) + (xt - l0));
            int tot = open_c + lb_home(c, 0);
            if (tot < best) best = tot;
        }
    } else {
        int cmax = std::min(c_rem, nr);
        for (int c = 1; c <= cmax; ++c) {
            int r0 = Rset[0];
            int open_c = (xloc >= r0) ? (xloc - xt) : ((r0 - xloc) + (r0 - xt));
            int tot = open_c + lb_home(0, c);
            if (tot < best) best = tot;
        }
    }
    return best;
}

static inline bool ca3_feasible(int rem_a, int rem_h, int streak) {
    int max_a = 3 * rem_h + (streak < 0 ? (3 + streak) : 3);
    if (rem_a > max_a) return false;
    int max_h = 3 * rem_a + (streak > 0 ? (3 - streak) : 3);
    if (rem_h > max_h) return false;
    return true;
}

struct State {
    uint32_t rem_away[MAXN];
    uint32_t rem_home[MAXN];
    uint8_t loc[MAXN];
    int8_t streak[MAXN];
    int8_t last_opp[MAXN];
    int8_t sched[MAXR][MAXN];
    int32_t g_cost;
    int32_t h_cost;
    int32_t f_cost;
    int32_t tie_pen;
    uint64_t hash;

    void finalize(int rem_after) {
        uint64_t h = 0;
        int pen = 0;
        for (int t = 0; t < N; ++t) {
            uint32_t ma = rem_away[t];
            int ra = __builtin_popcount(ma);
            int rh = __builtin_popcount(rem_home[t]);
            int diff = ra - rh;
            pen += diff * diff;
            if (rem_after <= 10) {
                pen += 4 * __builtin_popcount(ma & rem_home[t]);
            }
            if (streak[t] == 3 || streak[t] == -3) pen += 2;
            while (ma) {
                int j = __builtin_ctz(ma);
                h ^= Z_AWAY[t][j];
                ma &= ma - 1u;
            }
            h ^= Z_LOC[t][loc[t]];
            h ^= Z_STREAK[t][streak[t] + 3];
            h ^= Z_LAST[t][last_opp[t] + 1];
        }
        tie_pen = pen;
        hash = h;
    }

    uint64_t sched_hash() const {
        uint64_t h = 1469598103934665603ULL;
        for (int s = 0; s < R; ++s) {
            for (int t = 0; t < N; ++t) {
                h ^= static_cast<uint64_t>(static_cast<uint8_t>(sched[s][t]));
                h *= 1099511628211ULL;
            }
        }
        return h;
    }
};

static State make_initial_state() {
    State st{};
    uint32_t all_mask = (1u << N) - 1u;
    int h_sum = 0;
    for (int t = 0; t < N; ++t) {
        st.rem_away[t] = all_mask ^ (1u << t);
        st.rem_home[t] = all_mask ^ (1u << t);
        st.loc[t] = static_cast<uint8_t>(t);
        st.streak[t] = 0;
        st.last_opp[t] = -1;
        h_sum += team_lb_1d(t, t, 0, st.rem_away[t]);
    }
    st.g_cost = 0;
    st.h_cost = h_sum;
    st.f_cost = h_sum;
    st.finalize(R);
    return st;
}

struct CandEdge {
    int8_t opp;
    bool is_home;
    int32_t df;
    double score;
};

static void expand_state(
    const State& par,
    int s,
    int branch_k,
    double noise_scale,
    int ub_cut,
    XorShift64& rng,
    std::vector<State>& out_children
) {
    if (par.f_cost >= ub_cut) return;
    const int rem_after = R - s - 1;
    int team_lb_old[MAXN];
    int rem_a_cnt[MAXN], rem_h_cnt[MAXN];
    for (int t = 0; t < N; ++t) {
        team_lb_old[t] = team_lb_1d(t, par.loc[t], par.streak[t], par.rem_away[t]);
        rem_a_cnt[t] = __builtin_popcount(par.rem_away[t]);
        rem_h_cnt[t] = __builtin_popcount(par.rem_home[t]);
    }

    uint32_t valid_host[MAXN] = {};
    int32_t df_edge[MAXN][MAXN];

    for (int u = 0; u < N; ++u) {
        if (par.streak[u] >= 3) continue;
        int ns_u = (par.streak[u] > 0) ? (par.streak[u] + 1) : 1;
        if (!ca3_feasible(rem_a_cnt[u], rem_h_cnt[u] - 1, ns_u)) continue;
        int dg_u = Dmat[par.loc[u]][u];
        int lb_u_new = (rem_after == 0) ? 0 : team_lb_1d(u, u, ns_u, par.rem_away[u]);
        int df_u = dg_u + lb_u_new - team_lb_old[u];

        uint32_t mh = par.rem_home[u];
        if (par.last_opp[u] >= 0) mh &= ~(1u << par.last_opp[u]);
        while (mh) {
            int v = __builtin_ctz(mh);
            mh &= mh - 1u;
            if (par.streak[v] <= -3) continue;
            int ns_v = (par.streak[v] < 0) ? (par.streak[v] - 1) : -1;
            if (!ca3_feasible(rem_a_cnt[v] - 1, rem_h_cnt[v], ns_v)) continue;

            uint32_t v_new_away = par.rem_away[v] ^ (1u << u);
            uint32_t u_new_home = par.rem_home[u] ^ (1u << v);
            if (rem_after == 1) {
                if ((u_new_home & (1u << v)) || (par.rem_away[u] & (1u << v))) continue;
                if ((par.rem_home[v] & (1u << u)) || (v_new_away & (1u << u))) continue;
            } else if (rem_after == 2) {
                if (u_new_home & par.rem_away[u]) continue;
                if (par.rem_home[v] & v_new_away) continue;
            } else if (rem_after == 3) {
                if (__builtin_popcount(u_new_home & par.rem_away[u]) >= 2) continue;
                if (__builtin_popcount(par.rem_home[v] & v_new_away) >= 2) continue;
            }

            int dg_v = Dmat[par.loc[v]][u] + (rem_after == 0 ? Dmat[u][v] : 0);
            int lb_v_new = (rem_after == 0) ? 0 : team_lb_1d(v, u, ns_v, v_new_away);
            int df_v = dg_v + lb_v_new - team_lb_old[v];
            int tot_df = df_u + df_v;
            if (par.f_cost + tot_df >= ub_cut) continue;

            valid_host[u] |= (1u << v);
            df_edge[u][v] = tot_df;
        }
    }

    uint32_t valid_away[MAXN] = {};
    for (int u = 0; u < N; ++u) {
        uint32_t mh = valid_host[u];
        while (mh) {
            int v = __builtin_ctz(mh);
            valid_away[v] |= (1u << u);
            mh &= mh - 1u;
        }
    }
    for (int t = 0; t < N; ++t) {
        if ((valid_host[t] | valid_away[t]) == 0) return;
    }

    struct MatchSol {
        double score;
        int acc_df;
        int8_t slot[MAXN];
    };
    MatchSol top_sols[32];
    int n_sols = 0;
    int max_sols = std::min(branch_k, 32);

    double edge_sc[MAXN][MAXN];
    for (int u = 0; u < N; ++u) {
        uint32_t mh = valid_host[u];
        while (mh) {
            int v = __builtin_ctz(mh);
            mh &= mh - 1u;
            double loc_sc = 0.5 * (StepT[u] + StepT[v]);
            edge_sc[u][v] = df_edge[u][v] + (noise_scale > 0.0 ? noise_scale * loc_sc * rng.uniform01() : 0.0);
        }
    }

    int node_cap = (rem_after <= 6) ? 8000 : ((N >= 16) ? 1000 : 1400);
    int nodes = 0;
    int8_t cur_slot[MAXN];
    double worst_top = 1e18;

    auto dfs = [&](auto& self, uint32_t unmatched, int acc_df, double acc_sc) -> void {
        if (par.f_cost + acc_df >= ub_cut) return;
        if (n_sols == max_sols && acc_sc >= worst_top - 1e-9) return;
        if (unmatched == 0) {
            if (n_sols < max_sols) {
                top_sols[n_sols].score = acc_sc;
                top_sols[n_sols].acc_df = acc_df;
                for (int t = 0; t < N; ++t) top_sols[n_sols].slot[t] = cur_slot[t];
                n_sols++;
                if (n_sols == max_sols) {
                    std::sort(top_sols, top_sols + n_sols, [](const MatchSol& a, const MatchSol& b) {
                        return a.score < b.score;
                    });
                    worst_top = top_sols[n_sols - 1].score;
                }
            } else if (acc_sc < worst_top) {
                top_sols[n_sols - 1].score = acc_sc;
                top_sols[n_sols - 1].acc_df = acc_df;
                for (int t = 0; t < N; ++t) top_sols[n_sols - 1].slot[t] = cur_slot[t];
                std::sort(top_sols, top_sols + n_sols, [](const MatchSol& a, const MatchSol& b) {
                    return a.score < b.score;
                });
                worst_top = top_sols[n_sols - 1].score;
            }
            return;
        }
        if (++nodes > node_cap) return;

        int best_t = -1;
        int best_deg = 1000;
        int lb_df_2 = 0;
        uint32_t m = unmatched;
        while (m) {
            int t = __builtin_ctz(m);
            m &= m - 1u;
            uint32_t mh = valid_host[t] & unmatched;
            uint32_t ma = valid_away[t] & unmatched;
            int deg = __builtin_popcount(mh) + __builtin_popcount(ma);
            if (deg == 0) return;
            int min_d = 1000000000;
            while (mh) {
                int v = __builtin_ctz(mh);
                mh &= mh - 1u;
                if (df_edge[t][v] < min_d) min_d = df_edge[t][v];
            }
            while (ma) {
                int u = __builtin_ctz(ma);
                ma &= ma - 1u;
                if (df_edge[u][t] < min_d) min_d = df_edge[u][t];
            }
            lb_df_2 += min_d;
            if (deg < best_deg) {
                best_deg = deg;
                best_t = t;
            }
        }
        if (par.f_cost + acc_df + (lb_df_2 + 1) / 2 >= ub_cut) return;
        if (n_sols == max_sols && acc_sc + lb_df_2 * 0.5 >= worst_top - 1e-9) return;

        CandEdge cands[2 * MAXN];
        int nc = 0;
        uint32_t mh = valid_host[best_t] & unmatched;
        while (mh) {
            int v = __builtin_ctz(mh);
            mh &= mh - 1u;
            int df = df_edge[best_t][v];
            if (par.f_cost + acc_df + df >= ub_cut) continue;
            cands[nc++] = {static_cast<int8_t>(v), true, df, edge_sc[best_t][v]};
        }
        uint32_t ma = valid_away[best_t] & unmatched;
        while (ma) {
            int u = __builtin_ctz(ma);
            ma &= ma - 1u;
            int df = df_edge[u][best_t];
            if (par.f_cost + acc_df + df >= ub_cut) continue;
            cands[nc++] = {static_cast<int8_t>(u), false, df, edge_sc[u][best_t]};
        }
        if (nc == 0) return;

        std::sort(cands, cands + nc, [](const CandEdge& a, const CandEdge& b) {
            return a.score < b.score;
        });

        int try_lim = (rem_after <= 5) ? nc : std::min(nc, 6);
        for (int i = 0; i < try_lim; ++i) {
            if (nodes > node_cap) break;
            if (n_sols == max_sols && acc_sc + cands[i].score >= worst_top - 1e-9) break;
            int o = cands[i].opp;
            if (cands[i].is_home) {
                cur_slot[best_t] = static_cast<int8_t>(o + 1);
                cur_slot[o] = static_cast<int8_t>(-(best_t + 1));
            } else {
                cur_slot[best_t] = static_cast<int8_t>(-(o + 1));
                cur_slot[o] = static_cast<int8_t>(best_t + 1);
            }
            uint32_t nxt_un = unmatched ^ (1u << best_t) ^ (1u << o);
            self(self, nxt_un, acc_df + cands[i].df, acc_sc + cands[i].score);
        }
    };

    dfs(dfs, (1u << N) - 1u, 0, 0.0);

    for (int si = 0; si < n_sols; ++si) {
        State ch = par;
        int dg_tot = 0;
        int h_tot = 0;
        for (int t = 0; t < N; ++t) {
            int8_t val = top_sols[si].slot[t];
            ch.sched[s][t] = val;
            int opp = std::abs(val) - 1;
            ch.last_opp[t] = static_cast<int8_t>(opp);
            if (val > 0) {
                ch.rem_home[t] ^= (1u << opp);
                dg_tot += Dmat[ch.loc[t]][t];
                ch.loc[t] = static_cast<uint8_t>(t);
                ch.streak[t] = (ch.streak[t] > 0) ? static_cast<int8_t>(ch.streak[t] + 1) : 1;
            } else {
                ch.rem_away[t] ^= (1u << opp);
                dg_tot += Dmat[ch.loc[t]][opp];
                ch.loc[t] = static_cast<uint8_t>(opp);
                ch.streak[t] = (ch.streak[t] < 0) ? static_cast<int8_t>(ch.streak[t] - 1) : -1;
            }
            if (rem_after == 0) {
                dg_tot += Dmat[ch.loc[t]][t];
                ch.loc[t] = static_cast<uint8_t>(t);
            } else {
                h_tot += team_lb_1d(t, ch.loc[t], ch.streak[t], ch.rem_away[t]);
            }
        }
        ch.g_cost = par.g_cost + dg_tot;
        ch.h_cost = h_tot;
        ch.f_cost = ch.g_cost + ch.h_cost;
        if (ch.f_cost >= ub_cut) continue;
        ch.finalize(rem_after);
        out_children.push_back(ch);
    }
}

static void write_sched(const State& st, const std::string& path) {
    std::ofstream fout(path);
    for (int t = 0; t < N; ++t) {
        for (int s = 0; s < R; ++s) {
            if (s) fout << " ";
            fout << static_cast<int>(st.sched[s][t]);
        }
        fout << "\n";
    }
}

int main(int argc, char** argv) {
    if (argc < 10) {
        std::cerr << "Usage: beam_1d_v2 <dist> <W> <K> <noise> <seed> <time_limit_sec> <target_ub> <out_prefix> <out_json>\n";
        return 1;
    }
    std::string dist_path = argv[1];
    int beam_w = std::atoi(argv[2]);
    int branch_k = std::atoi(argv[3]);
    double noise_scale = std::atof(argv[4]);
    uint64_t base_seed = std::strtoull(argv[5], nullptr, 10);
    double time_limit = std::atof(argv[6]);
    int target_ub = std::atoi(argv[7]);
    std::string out_prefix = argv[8];
    std::string out_json = argv[9];

    std::ifstream fin(dist_path);
    if (!fin) return 1;
    fin >> N;
    R = 2 * (N - 1);
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j)
            fin >> Dmat[i][j];

    for (int i = 0; i < N; ++i) Xpos[i] = Dmat[0][i];
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j)
            if (Dmat[i][j] != std::abs(Xpos[i] - Xpos[j])) {
                std::cerr << "Error: beam_1d_v2 requires 1D distances.\n";
                return 2;
            }

    // B1-v2.1: Per-team local 1D neighbor step (fixes INCR quadratic left/right scale skew!)
    for (int i = 0; i < N; ++i) {
        if (i == 0) StepT[i] = std::max(1.0, (double)std::abs(Xpos[1] - Xpos[0]));
        else if (i == N - 1) StepT[i] = std::max(1.0, (double)std::abs(Xpos[N - 1] - Xpos[N - 2]));
        else StepT[i] = std::max(1.0, 0.5 * (std::abs(Xpos[i] - Xpos[i - 1]) + std::abs(Xpos[i + 1] - Xpos[i])));
    }
    double eff_noise_base = noise_scale;

    init_zobrist();

    // Optional Half-Season Beam-LNS warm prefix (`argv[10] = init_sched`, `argv[11] = s_cut`)
    int s_cut = 0;
    State start_state = make_initial_state();
    if (argc >= 12) {
        std::string init_sched = argv[10];
        s_cut = std::atoi(argv[11]);
        if (s_cut > 0 && s_cut < R) {
            std::ifstream sin(init_sched);
            int8_t full_s[MAXN][MAXR];
            for (int t = 0; t < N; ++t)
                for (int s = 0; s < R; ++s) {
                    int v; sin >> v;
                    full_s[t][s] = static_cast<int8_t>(v);
                }
            int g_acc = 0;
            for (int s = 0; s < s_cut; ++s) {
                for (int t = 0; t < N; ++t) {
                    int8_t val = full_s[t][s];
                    start_state.sched[s][t] = val;
                    int opp = std::abs(val) - 1;
                    start_state.last_opp[t] = static_cast<int8_t>(opp);
                    if (val > 0) {
                        start_state.rem_home[t] ^= (1u << opp);
                        g_acc += Dmat[start_state.loc[t]][t];
                        start_state.loc[t] = static_cast<uint8_t>(t);
                        start_state.streak[t] = (start_state.streak[t] > 0) ? static_cast<int8_t>(start_state.streak[t] + 1) : 1;
                    } else {
                        start_state.rem_away[t] ^= (1u << opp);
                        g_acc += Dmat[start_state.loc[t]][opp];
                        start_state.loc[t] = static_cast<uint8_t>(opp);
                        start_state.streak[t] = (start_state.streak[t] < 0) ? static_cast<int8_t>(start_state.streak[t] - 1) : -1;
                    }
                }
            }
            int h_acc = 0;
            for (int t = 0; t < N; ++t) {
                h_acc += team_lb_1d(t, start_state.loc[t], start_state.streak[t], start_state.rem_away[t]);
            }
            start_state.g_cost = g_acc;
            start_state.h_cost = h_acc;
            start_state.f_cost = g_acc + h_acc;
            start_state.finalize(R - s_cut);
        } else {
            s_cut = 0;
        }
    }

    auto t0 = std::chrono::steady_clock::now();

    struct TopEntry {
        int cost;
        uint64_t shash;
        State st;
    };
    std::vector<TopEntry> top_leaves;

    int best_travel = std::numeric_limits<int>::max();
    bool has_best = false;
    int completed_runs = 0;
    int total_runs = 0;
    double last_imp_sec = 0.0;
    bool early_win = false;

    int n_threads = std::min(6, omp_get_max_threads());
    omp_set_num_threads(n_threads);

    while (true) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (total_runs > 0 && el >= time_limit) break;
        if (early_win) break;

        int r_idx = total_runs++;
        std::vector<State> beam;
        beam.push_back(start_state);
        double cur_noise = eff_noise_base * (0.4 + 1.2 * ((r_idx % 7) / 6.0));

        // Allow small slack above best_travel so diverse near-best topologies survive for TTSA/CP-SAT polish
        int ub_slack = has_best ? std::max(4, (int)(best_travel * 0.012)) : 0;
        int ub_cut = has_best ? (best_travel + ub_slack) : std::numeric_limits<int>::max();

        for (int s = s_cut; s < R && !beam.empty(); ++s) {
            double el_s = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
            if (total_runs > 1 && el_s >= time_limit) {
                beam.clear();
                break;
            }
            std::vector<std::vector<State>> local_bufs(n_threads);
            int cur_sz = static_cast<int>(beam.size());
            int eff_k = (cur_sz < beam_w / 4) ? std::min(24, branch_k * 3) : branch_k;

            #pragma omp parallel
            {
                int tid = omp_get_thread_num();
                XorShift64 rng(base_seed + r_idx * 1000003ULL + s * 10007ULL + tid * 997ULL + 17ULL);
                auto& lbuf = local_bufs[tid];
                lbuf.reserve((cur_sz / n_threads + 2) * eff_k);

                #pragma omp for schedule(dynamic, 4)
                for (int i = 0; i < cur_sz; ++i) {
                    expand_state(beam[i], s, eff_k, cur_noise, ub_cut, rng, lbuf);
                }
            }

            std::vector<State> next_all;
            size_t tot_n = 0;
            for (auto& b : local_bufs) tot_n += b.size();
            next_all.reserve(tot_n);
            for (auto& b : local_bufs) {
                for (auto& st : b) next_all.push_back(std::move(st));
            }
            if (next_all.empty()) {
                beam.clear();
                break;
            }

            std::sort(next_all.begin(), next_all.end(), [](const State& a, const State& b) {
                if (a.f_cost != b.f_cost) return a.f_cost < b.f_cost;
                if (a.tie_pen != b.tie_pen) return a.tie_pen < b.tie_pen;
                return a.hash < b.hash;
            });

            beam.clear();
            beam.reserve(std::min<int>(beam_w, static_cast<int>(next_all.size())));
            std::unordered_set<uint64_t> seen;
            seen.reserve(beam_w * 2);
            for (auto& st : next_all) {
                if (seen.insert(st.hash).second) {
                    beam.push_back(std::move(st));
                    if (static_cast<int>(beam.size()) >= beam_w) break;
                }
            }
        }

        if (!beam.empty()) {
            completed_runs++;
            int take = std::min<int>(TOP_M, static_cast<int>(beam.size()));
            for (int bi = 0; bi < take; ++bi) {
                const State& cand = beam[bi];
                uint64_t sh = cand.sched_hash();
                bool dup = false;
                for (auto& e : top_leaves) {
                    if (e.shash == sh) { dup = true; break; }
                }
                if (dup) continue;
                top_leaves.push_back({cand.g_cost, sh, cand});
                std::sort(top_leaves.begin(), top_leaves.end(), [](const TopEntry& a, const TopEntry& b) {
                    return a.cost < b.cost;
                });
                if (static_cast<int>(top_leaves.size()) > TOP_M) top_leaves.pop_back();
            }

            if (beam[0].g_cost < best_travel) {
                best_travel = beam[0].g_cost;
                has_best = true;
                last_imp_sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                if (target_ub > 0 && best_travel < target_ub) {
                    early_win = true;
                }
            }
        }
    }

    int n_saved = static_cast<int>(top_leaves.size());
    for (int i = 0; i < n_saved; ++i) {
        write_sched(top_leaves[i].st, out_prefix + "_" + std::to_string(i) + ".sched");
    }

    double elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::ofstream jout(out_json);
    jout << "{\"best\": " << (has_best ? best_travel : -1)
         << ", \"top_costs\": [";
    for (int i = 0; i < n_saved; ++i) {
        if (i) jout << ", ";
        jout << top_leaves[i].cost;
    }
    jout << "], \"n_saved\": " << n_saved
         << ", \"completed_runs\": " << completed_runs
         << ", \"total_runs\": " << total_runs
         << ", \"beam_w\": " << beam_w
         << ", \"branch_k\": " << branch_k
         << ", \"early_win\": " << (early_win ? "true" : "false")
         << ", \"last_imp_sec\": " << last_imp_sec
         << ", \"elapsed_sec\": " << elapsed << "}\n";

    return 0;
}
