#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

using namespace std;

static constexpr int GRID_W = 14;
static constexpr int GRID_H = 14;
static constexpr int GRID_N = GRID_W * GRID_H;
static constexpr int DX[4] = {0, 0, -1, 1};
static constexpr int DY[4] = {-1, 1, 0, 0};
static constexpr int OPP[4] = {1, 0, 3, 2};

struct Board {
    int S;
    int cells[40];       // grid index y*GRID_W + x
    int nbr[40][4];      // floor id neighbor or -1
    int8_t grid_id[GRID_N];
};

static inline void build_board(Board &b, const vector<int> &cells) {
    b.S = (int)cells.size();
    memset(b.grid_id, -1, sizeof(b.grid_id));
    for (int i = 0; i < b.S; ++i) {
        b.cells[i] = cells[i];
        b.grid_id[cells[i]] = (int8_t)i;
    }
    for (int i = 0; i < b.S; ++i) {
        int x = cells[i] % GRID_W;
        int y = cells[i] / GRID_W;
        for (int d = 0; d < 4; ++d) {
            int nx = x + DX[d], ny = y + DY[d];
            if (nx >= 0 && nx < GRID_W && ny >= 0 && ny < GRID_H) {
                b.nbr[i][d] = b.grid_id[ny * GRID_W + nx];
            } else {
                b.nbr[i][d] = -1;
            }
        }
    }
}

static bool is_connected_grid(const vector<int> &cells) {
    int S = (int)cells.size();
    if (S <= 1) return true;
    int8_t mark[GRID_N];
    memset(mark, 0, sizeof(mark));
    for (int c : cells) mark[c] = 1;
    int q[64], head = 0, tail = 0;
    q[tail++] = cells[0];
    mark[cells[0]] = 2;
    while (head < tail) {
        int c = q[head++];
        int x = c % GRID_W, y = c / GRID_W;
        for (int d = 0; d < 4; ++d) {
            int nx = x + DX[d], ny = y + DY[d];
            if (nx >= 0 && nx < GRID_W && ny >= 0 && ny < GRID_H) {
                int nc = ny * GRID_W + nx;
                if (mark[nc] == 1) {
                    mark[nc] = 2;
                    q[tail++] = nc;
                }
            }
        }
    }
    return tail == S;
}

static string format_sok(const Board &b, int p_start, const vector<int> &b_start, const vector<int> &goals) {
    int minx = GRID_W, maxx = -1, miny = GRID_H, maxy = -1;
    for (int i = 0; i < b.S; ++i) {
        int x = b.cells[i] % GRID_W, y = b.cells[i] / GRID_W;
        minx = min(minx, x); maxx = max(maxx, x);
        miny = min(miny, y); maxy = max(maxy, y);
    }
    int W = maxx - minx + 3;
    int H = maxy - miny + 3;
    vector<string> g(H, string(W, ' '));
    auto in_vec = [](const vector<int> &v, int x) {
        return find(v.begin(), v.end(), x) != v.end();
    };
    // Place walls around all 8 neighbors of floor squares (clean standard XSB enclosure)
    for (int i = 0; i < b.S; ++i) {
        int x = b.cells[i] % GRID_W - minx + 1;
        int y = b.cells[i] / GRID_W - miny + 1;
        for (int dy = -1; dy <= 1; ++dy) {
            for (int dx = -1; dx <= 1; ++dx) {
                g[y + dy][x + dx] = '#';
            }
        }
    }
    for (int i = 0; i < b.S; ++i) {
        int x = b.cells[i] % GRID_W - minx + 1;
        int y = b.cells[i] / GRID_W - miny + 1;
        bool isG = in_vec(goals, i);
        bool isB = in_vec(b_start, i);
        bool isP = (i == p_start);
        if (isP) g[y][x] = isG ? '+' : '@';
        else if (isB) g[y][x] = isG ? '*' : '$';
        else g[y][x] = isG ? '.' : ' ';
    }
    string out;
    for (int y = 0; y < H; ++y) {
        out += g[y] + "\n";
    }
    return out;
}

// ==================== K = 1 SOLVER (ALL GOALS) ====================
struct Eval1 {
    int best_d = -1;
    int best_p = -1;
    int best_b = -1;
    int best_g = -1;
};

struct Workspace1 {
    uint32_t vis[40 * 40];
    uint32_t stamp = 1;
    int q_state[40 * 40];
    int16_t q_dist[40 * 40];

    Eval1 eval_all_goals(const Board &b) {
        Eval1 res;
        int S = b.S;
        for (int g = 0; g < S; ++g) {
            stamp++;
            if (stamp == 0) { memset(vis, 0, sizeof(vis)); stamp = 1; }
            int head = 0, tail = 0;
            for (int p = 0; p < S; ++p) {
                if (p == g) continue;
                int st = p * S + g;
                vis[st] = stamp;
                q_state[tail] = st;
                q_dist[tail] = 0;
                tail++;
            }
            while (head < tail) {
                int st = q_state[head];
                int d = q_dist[head];
                head++;
                int p = st / S;
                int bx = st % S;
                if (d > res.best_d) {
                    res.best_d = d;
                    res.best_p = p;
                    res.best_b = bx;
                    res.best_g = g;
                }
                for (int dir = 0; dir < 4; ++dir) {
                    int pp = b.nbr[p][dir];
                    if (pp < 0 || pp == bx) continue;
                    // Reverse walk
                    int nst = pp * S + bx;
                    if (vis[nst] != stamp) {
                        vis[nst] = stamp;
                        q_state[tail] = nst;
                        q_dist[tail] = (int16_t)(d + 1);
                        tail++;
                    }
                    // Reverse pull: if bx is opposite to dir from p
                    if (b.nbr[p][OPP[dir]] == bx) {
                        int nst2 = pp * S + p;
                        if (vis[nst2] != stamp) {
                            vis[nst2] = stamp;
                            q_state[tail] = nst2;
                            q_dist[tail] = (int16_t)(d + 1);
                            tail++;
                        }
                    }
                }
            }
        }
        return res;
    }
};

// ==================== K = 2 SOLVER ====================
struct Eval2 {
    int best_d = -1;
    int best_p = -1;
    int best_b0 = -1, best_b1 = -1;
    int best_g0 = -1, best_g1 = -1;
};

struct Workspace2 {
    static constexpr int MAX_ST = 36 * (36 * 35 / 2);
    uint32_t vis[MAX_ST];
    uint32_t stamp = 1;
    int q_state[MAX_ST];
    int16_t q_dist[MAX_ST];
    int pair_id[36][36];
    int pair_b0[36 * 35 / 2];
    int pair_b1[36 * 35 / 2];
    int cur_S = -1;

    void init_S(int S) {
        if (cur_S == S) return;
        cur_S = S;
        int id = 0;
        for (int a = 0; a < S; ++a) {
            for (int b = a + 1; b < S; ++b) {
                pair_id[a][b] = pair_id[b][a] = id;
                pair_b0[id] = a;
                pair_b1[id] = b;
                id++;
            }
        }
    }

    Eval2 eval_goal(const Board &b, int g0, int g1) {
        int S = b.S;
        init_S(S);
        if (g0 > g1) swap(g0, g1);
        stamp++;
        if (stamp == 0) { memset(vis, 0, sizeof(vis)); stamp = 1; }
        int gid = pair_id[g0][g1];
        int head = 0, tail = 0;
        for (int p = 0; p < S; ++p) {
            if (p == g0 || p == g1) continue;
            int st = gid * S + p;
            vis[st] = stamp;
            q_state[tail] = st;
            q_dist[tail] = 0;
            tail++;
        }
        Eval2 res;
        res.best_g0 = g0;
        res.best_g1 = g1;
        while (head < tail) {
            int st = q_state[head];
            int d = q_dist[head];
            head++;
            int pid = st / S;
            int p = st % S;
            int b0 = pair_b0[pid];
            int b1 = pair_b1[pid];
            if (d > res.best_d) {
                res.best_d = d;
                res.best_p = p;
                res.best_b0 = b0;
                res.best_b1 = b1;
            }
            for (int dir = 0; dir < 4; ++dir) {
                int pp = b.nbr[p][dir];
                if (pp < 0 || pp == b0 || pp == b1) continue;
                int nst = pid * S + pp;
                if (vis[nst] != stamp) {
                    vis[nst] = stamp;
                    q_state[tail] = nst;
                    q_dist[tail] = (int16_t)(d + 1);
                    tail++;
                }
                int opp_sq = b.nbr[p][OPP[dir]];
                if (opp_sq == b0) {
                    int npid = pair_id[p][b1];
                    int nst2 = npid * S + pp;
                    if (vis[nst2] != stamp) {
                        vis[nst2] = stamp;
                        q_state[tail] = nst2;
                        q_dist[tail] = (int16_t)(d + 1);
                        tail++;
                    }
                } else if (opp_sq == b1) {
                    int npid = pair_id[b0][p];
                    int nst2 = npid * S + pp;
                    if (vis[nst2] != stamp) {
                        vis[nst2] = stamp;
                        q_state[tail] = nst2;
                        q_dist[tail] = (int16_t)(d + 1);
                        tail++;
                    }
                }
            }
        }
        return res;
    }

    Eval2 eval_all_goals(const Board &b) {
        Eval2 best;
        for (int g0 = 0; g0 < b.S; ++g0) {
            for (int g1 = g0 + 1; g1 < b.S; ++g1) {
                Eval2 e = eval_goal(b, g0, g1);
                if (e.best_d > best.best_d) best = e;
            }
        }
        return best;
    }
};

// ==================== K = 3 SOLVER ====================
struct Eval3 {
    int best_d = -1;
    int best_p = -1;
    int best_b[3] = {-1, -1, -1};
    int best_g[3] = {-1, -1, -1};
};

struct Workspace3 {
    // Supports S <= 26: C(26,3) = 2600, 26 * 2600 = 67600
    static constexpr int MAX_TR = 2600;
    static constexpr int MAX_ST = 26 * MAX_TR;
    uint32_t vis[MAX_ST];
    uint32_t stamp = 1;
    int q_state[MAX_ST];
    int16_t q_dist[MAX_ST];
    int c2[32], c3[32];
    uint8_t tr_b[MAX_TR][3];
    int cur_S = -1;

    void init_S(int S) {
        if (cur_S == S) return;
        cur_S = S;
        for (int i = 0; i < 32; ++i) {
            c2[i] = i * (i - 1) / 2;
            c3[i] = i * (i - 1) * (i - 2) / 6;
        }
        for (int a = 0; a < S; ++a)
            for (int b = a + 1; b < S; ++b)
                for (int c = b + 1; c < S; ++c) {
                    int id = a + c2[b] + c3[c];
                    tr_b[id][0] = (uint8_t)a;
                    tr_b[id][1] = (uint8_t)b;
                    tr_b[id][2] = (uint8_t)c;
                }
    }

    inline int tri_id(int a, int b, int c) const {
        if (a > b) swap(a, b);
        if (b > c) swap(b, c);
        if (a > b) swap(a, b);
        return a + c2[b] + c3[c];
    }

    Eval3 eval_goal(const Board &b, int g0, int g1, int g2) {
        int S = b.S;
        init_S(S);
        int gs[3] = {g0, g1, g2};
        sort(gs, gs + 3);
        stamp++;
        if (stamp == 0) { memset(vis, 0, sizeof(vis)); stamp = 1; }
        int gid = tri_id(gs[0], gs[1], gs[2]);
        int head = 0, tail = 0;
        for (int p = 0; p < S; ++p) {
            if (p == gs[0] || p == gs[1] || p == gs[2]) continue;
            int st = gid * S + p;
            vis[st] = stamp;
            q_state[tail] = st;
            q_dist[tail] = 0;
            tail++;
        }
        Eval3 res;
        res.best_g[0] = gs[0]; res.best_g[1] = gs[1]; res.best_g[2] = gs[2];
        while (head < tail) {
            int st = q_state[head];
            int d = q_dist[head];
            head++;
            int tid = st / S;
            int p = st % S;
            int b0 = tr_b[tid][0], b1 = tr_b[tid][1], b2 = tr_b[tid][2];
            if (d > res.best_d) {
                res.best_d = d;
                res.best_p = p;
                res.best_b[0] = b0; res.best_b[1] = b1; res.best_b[2] = b2;
            }
            for (int dir = 0; dir < 4; ++dir) {
                int pp = b.nbr[p][dir];
                if (pp < 0 || pp == b0 || pp == b1 || pp == b2) continue;
                int nst = tid * S + pp;
                if (vis[nst] != stamp) {
                    vis[nst] = stamp;
                    q_state[tail] = nst;
                    q_dist[tail] = (int16_t)(d + 1);
                    tail++;
                }
                int opp_sq = b.nbr[p][OPP[dir]];
                if (opp_sq >= 0) {
                    int ntid = -1;
                    if (opp_sq == b0) ntid = tri_id(p, b1, b2);
                    else if (opp_sq == b1) ntid = tri_id(b0, p, b2);
                    else if (opp_sq == b2) ntid = tri_id(b0, b1, p);
                    if (ntid >= 0) {
                        int nst2 = ntid * S + pp;
                        if (vis[nst2] != stamp) {
                            vis[nst2] = stamp;
                            q_state[tail] = nst2;
                            q_dist[tail] = (int16_t)(d + 1);
                            tail++;
                        }
                    }
                }
            }
        }
        return res;
    }
};

// ==================== POLYOMINO MUTATION ====================
static vector<int> random_polyomino(int S, mt19937_64 &rng) {
    vector<int> cells;
    int8_t used[GRID_N];
    memset(used, 0, sizeof(used));
    int start = (GRID_H / 2) * GRID_W + (GRID_W / 2);
    cells.push_back(start);
    used[start] = 1;
    while ((int)cells.size() < S) {
        int c = cells[rng() % cells.size()];
        int x = c % GRID_W, y = c / GRID_W;
        int d = rng() % 4;
        int nx = x + DX[d], ny = y + DY[d];
        if (nx >= 1 && nx < GRID_W - 1 && ny >= 1 && ny < GRID_H - 1) {
            int nc = ny * GRID_W + nx;
            if (!used[nc]) {
                used[nc] = 1;
                cells.push_back(nc);
            }
        }
    }
    return cells;
}

static bool mutate_polyomino(vector<int> &cells, mt19937_64 &rng, int &removed_idx, int &added_cell) {
    int S = (int)cells.size();
    int8_t used[GRID_N];
    memset(used, 0, sizeof(used));
    for (int c : cells) used[c] = 1;

    // Try picking a removable cell
    for (int tries = 0; tries < 25; ++tries) {
        int idx = (int)(rng() % S);
        int old_c = cells[idx];
        // Collect boundary candidates adjacent to remaining cells
        cells[idx] = cells[S - 1];
        cells.pop_back();
        if (!is_connected_grid(cells)) {
            cells.push_back(cells[idx]);
            cells[idx] = old_c;
            continue;
        }
        used[old_c] = 0;
        int cand[256];
        int ncand = 0;
        int8_t seen[GRID_N];
        memset(seen, 0, sizeof(seen));
        for (int c : cells) {
            int x = c % GRID_W, y = c / GRID_W;
            for (int d = 0; d < 4; ++d) {
                int nx = x + DX[d], ny = y + DY[d];
                if (nx >= 1 && nx < GRID_W - 1 && ny >= 1 && ny < GRID_H - 1) {
                    int nc = ny * GRID_W + nx;
                    if (!used[nc] && !seen[nc] && nc != old_c) {
                        seen[nc] = 1;
                        cand[ncand++] = nc;
                    }
                }
            }
        }
        if (ncand == 0) {
            cells.push_back(cells[idx]);
            cells[idx] = old_c;
            return false;
        }
        int new_c = cand[rng() % ncand];
        // Put new_c back at idx so indices of other cells stay stable!
        cells.push_back(cells[idx]);
        cells[idx] = new_c;
        removed_idx = idx;
        added_cell = new_c;
        return true;
    }
    return false;
}

static vector<int> recenter(const vector<int> &cells) {
    int minx = GRID_W, maxx = -1, miny = GRID_H, maxy = -1;
    for (int c : cells) {
        int x = c % GRID_W, y = c / GRID_W;
        minx = min(minx, x); maxx = max(maxx, x);
        miny = min(miny, y); maxy = max(maxy, y);
    }
    int ox = (GRID_W - (maxx - minx + 1)) / 2 - minx;
    int oy = (GRID_H - (maxy - miny + 1)) / 2 - miny;
    if (ox == 0 && oy == 0) return cells;
    vector<int> out;
    out.reserve(cells.size());
    for (int c : cells) {
        int x = c % GRID_W + ox, y = c / GRID_W + oy;
        out.push_back(y * GRID_W + x);
    }
    return out;
}

static vector<int> load_seed_file(const string &path, int target_S, mt19937_64 &rng) {
    ifstream f(path);
    if (!f) return random_polyomino(target_S, rng);
    vector<string> lines;
    string line;
    while (getline(f, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        if (!line.empty()) lines.push_back(line);
    }
    int H = (int)lines.size();
    int W = 0;
    for (auto &l : lines) W = max(W, (int)l.size());
    for (auto &l : lines) l.resize(W, ' ');
    // Find player to flood-fill interior floor squares
    int px = -1, py = -1;
    for (int y = 0; y < H; ++y)
        for (int x = 0; x < W; ++x)
            if (lines[y][x] == '@' || lines[y][x] == '+') { px = x; py = y; }
    if (px < 0) return random_polyomino(target_S, rng);
    vector<vector<bool>> vis(H, vector<bool>(W, false));
    vector<pair<int,int>> q = {{px, py}};
    vis[py][px] = true;
    for (size_t i = 0; i < q.size(); ++i) {
        auto [x, y] = q[i];
        for (int d = 0; d < 4; ++d) {
            int nx = x + DX[d], ny = y + DY[d];
            if (nx >= 0 && nx < W && ny >= 0 && ny < H && !vis[ny][nx] && lines[ny][nx] != '#') {
                vis[ny][nx] = true;
                q.push_back({nx, ny});
            }
        }
    }
    vector<int> cells;
    for (auto [x, y] : q) {
        if (x < GRID_W && y < GRID_H) cells.push_back(y * GRID_W + x);
    }
    cells = recenter(cells);
    // Adjust size to target_S if needed
    while ((int)cells.size() > target_S) {
        bool removed = false;
        for (int tries = 0; tries < 50; ++tries) {
            int idx = (int)(rng() % cells.size());
            int old_c = cells[idx];
            cells.erase(cells.begin() + idx);
            if (is_connected_grid(cells)) { removed = true; break; }
            cells.insert(cells.begin() + idx, old_c);
        }
        if (!removed) return random_polyomino(target_S, rng);
    }
    while ((int)cells.size() < target_S) {
        int8_t used[GRID_N];
        memset(used, 0, sizeof(used));
        for (int c : cells) used[c] = 1;
        int c = cells[rng() % cells.size()];
        int x = c % GRID_W, y = c / GRID_W;
        int d = rng() % 4;
        int nx = x + DX[d], ny = y + DY[d];
        if (nx >= 1 && nx < GRID_W - 1 && ny >= 1 && ny < GRID_H - 1 && !used[ny * GRID_W + nx]) {
            cells.push_back(ny * GRID_W + nx);
        }
    }
    return recenter(cells);
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s <K:1|2|3> <S> <seconds> [threads=2] [target_to_beat=0] [seed_sok_file]\n", argv[0]);
        return 1;
    }
    int K = atoi(argv[1]);
    int S = atoi(argv[2]);
    double max_sec = atof(argv[3]);
    int nthreads = (argc >= 5) ? min(2, max(1, atoi(argv[4]))) : 2;
    int target_beat = (argc >= 6) ? atoi(argv[5]) : 0;
    string seed_file = (argc >= 7) ? argv[6] : "";

    auto t0 = chrono::steady_clock::now();
    atomic<int> global_best(-1);
    atomic<uint64_t> total_evals(0);
    mutex mtx;
    string best_sok;

    auto worker = [&](int tid) {
        mt19937_64 rng(0x9e3779b97f4a7c15ULL ^ (uint64_t)(tid + 1) * 0xbf58476d1ce4e5b9ULL ^ (uint64_t)chrono::high_resolution_clock::now().time_since_epoch().count());
        unique_ptr<Workspace1> w1;
        unique_ptr<Workspace2> w2;
        unique_ptr<Workspace3> w3;
        if (K == 1) w1 = make_unique<Workspace1>();
        else if (K == 2) w2 = make_unique<Workspace2>();
        else if (K == 3) w3 = make_unique<Workspace3>();

        int restart = 0;
        while (true) {
            double elapsed = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
            if (elapsed >= max_sec) break;

            vector<int> cur_cells;
            if (!seed_file.empty() && (restart % 2 == 0)) {
                cur_cells = load_seed_file(seed_file, S, rng);
                // Perturb slightly on later restarts
                int pert = (restart == 0) ? 0 : (1 + (restart % 4));
                for (int p = 0; p < pert; ++p) {
                    int ridx, ac;
                    mutate_polyomino(cur_cells, rng, ridx, ac);
                }
            } else {
                cur_cells = random_polyomino(S, rng);
            }
            restart++;

            Board b;
            build_board(b, cur_cells);

            int cur_score = 0;
            int g[3] = {0, 1, 2};
            if (K >= 2) {
                for (int i = 0; i < K; ++i) {
                    while (true) {
                        g[i] = (int)(rng() % S);
                        bool dup = false;
                        for (int j = 0; j < i; ++j) if (g[j] == g[i]) dup = true;
                        if (!dup) break;
                    }
                }
            }

            auto report_if_best = [&](int score, const Board &bb, int p, const vector<int> &bs, const vector<int> &gs) {
                if (score > global_best.load(memory_order_relaxed)) {
                    lock_guard<mutex> lk(mtx);
                    if (score > global_best.load()) {
                        global_best.store(score);
                        best_sok = format_sok(bb, p, bs, gs);
                        double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
                        printf("[%.2fs] NEW BEST K=%d S=%d => %d moves (target>%d, evals=%llu)\n%s\n",
                               el, K, S, score, target_beat, (unsigned long long)total_evals.load(), best_sok.c_str());
                        fflush(stdout);
                    }
                }
            };

            if (K == 1) {
                Eval1 e = w1->eval_all_goals(b);
                cur_score = e.best_d;
                report_if_best(cur_score, b, e.best_p, {e.best_b}, {e.best_g});
            } else if (K == 2) {
                Eval2 e = w2->eval_all_goals(b);
                cur_score = e.best_d;
                g[0] = e.best_g0; g[1] = e.best_g1;
                report_if_best(cur_score, b, e.best_p, {e.best_b0, e.best_b1}, {e.best_g0, e.best_g1});
            } else {
                Eval3 e = w3->eval_goal(b, g[0], g[1], g[2]);
                cur_score = e.best_d;
                report_if_best(cur_score, b, e.best_p, {e.best_b[0], e.best_b[1], e.best_b[2]}, {e.best_g[0], e.best_g[1], e.best_g[2]});
            }

            int steps = (K == 1) ? 12000 : (K == 2 ? 25000 : 12000);
            double T0 = (K == 1) ? 4.0 : (K == 2 ? 6.0 : 10.0);
            double T1 = 0.25;
            int local_best = cur_score;
            uint64_t local_evals = 0;

            for (int step = 0; step < steps; ++step) {
                if ((step & 255) == 0) {
                    total_evals.fetch_add(local_evals, memory_order_relaxed);
                    local_evals = 0;
                    if (chrono::duration<double>(chrono::steady_clock::now() - t0).count() >= max_sec) break;
                }
                double frac = (double)step / steps;
                double T = T0 * pow(T1 / T0, frac);

                vector<int> next_cells = cur_cells;
                int ng[3] = {g[0], g[1], g[2]};
                bool board_changed = false;

                if (K == 1 || (rng() % 100) < 55) {
                    int ridx = -1, ac = -1;
                    if (!mutate_polyomino(next_cells, rng, ridx, ac)) continue;
                    if ((rng() % 100) < 15) {
                        int r2, a2;
                        mutate_polyomino(next_cells, rng, r2, a2);
                    }
                    if ((step & 63) == 0) next_cells = recenter(next_cells);
                    board_changed = true;
                } else {
                    // Mutate one goal
                    int gi = (int)(rng() % K);
                    int cand = (int)(rng() % S);
                    bool dup = false;
                    for (int j = 0; j < K; ++j) if (j != gi && ng[j] == cand) dup = true;
                    if (dup || cand == ng[gi]) continue;
                    ng[gi] = cand;
                }

                Board nb;
                if (board_changed) build_board(nb, next_cells);
                else nb = b;

                int nscore = -1;
                if (K == 1) {
                    Eval1 e = w1->eval_all_goals(nb);
                    nscore = e.best_d;
                    local_evals++;
                    if (nscore > local_best) {
                        local_best = nscore;
                        report_if_best(nscore, nb, e.best_p, {e.best_b}, {e.best_g});
                    }
                } else if (K == 2) {
                    Eval2 e = w2->eval_goal(nb, ng[0], ng[1]);
                    nscore = e.best_d;
                    local_evals++;
                    if (nscore > local_best) {
                        // Also check all goal pairs on this promising board!
                        Eval2 eall = w2->eval_all_goals(nb);
                        if (eall.best_d > nscore) {
                            e = eall;
                            nscore = e.best_d;
                            ng[0] = e.best_g0; ng[1] = e.best_g1;
                        }
                        local_best = nscore;
                        report_if_best(nscore, nb, e.best_p, {e.best_b0, e.best_b1}, {e.best_g0, e.best_g1});
                    }
                } else {
                    Eval3 e = w3->eval_goal(nb, ng[0], ng[1], ng[2]);
                    nscore = e.best_d;
                    local_evals++;
                    if (nscore > local_best) {
                        local_best = nscore;
                        report_if_best(nscore, nb, e.best_p, {e.best_b[0], e.best_b[1], e.best_b[2]}, {e.best_g[0], e.best_g[1], e.best_g[2]});
                    }
                }

                int delta = nscore - cur_score;
                if (delta >= 0 || exp((double)delta / T) > (double)(rng() & 0xFFFFFF) / (double)0x1000000) {
                    cur_score = nscore;
                    if (board_changed) {
                        cur_cells = move(next_cells);
                        b = nb;
                    }
                    g[0] = ng[0]; g[1] = ng[1]; g[2] = ng[2];
                }
            }
            total_evals.fetch_add(local_evals, memory_order_relaxed);
        }
    };

    vector<thread> threads;
    for (int t = 0; t < nthreads; ++t) threads.emplace_back(worker, t);
    for (auto &th : threads) th.join();

    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("DONE K=%d S=%d in %.2fs | best=%d (target>%d) | total_evals=%llu\n",
           K, S, el, global_best.load(), target_beat, (unsigned long long)total_evals.load());
    return 0;
}
