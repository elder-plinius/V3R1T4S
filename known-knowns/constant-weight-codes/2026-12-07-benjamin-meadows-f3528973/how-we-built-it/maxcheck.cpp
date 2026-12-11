// maxcheck: list every weight-w word that can be added to a binary constant-weight code, and extend the code by a
// maximum set of them that is itself at distance >= d.
//
// usage: maxcheck n d w codefile outfile [--seed S] [--iters I] [--enum-cap C] [--fcap F] [--nodes N]
//                 [--restarts R] [--tree-nodes T] [--free-out FILE]
//   codefile  one word per line, n characters 0/1, character i = coordinate i ('#' starts a comment); checked first.
//   outfile   always written: the extended code (sorted, '#' header with the command line).
//   --enum-cap  largest C(n,w) enumerated exactly (default 2e9). Up to it, the free words are found exactly, either by
//               marking the distance-<d ball of every code word in a bitset over all C(n,w) words, or by testing every
//               word against the code, whichever is cheaper.
//   --fcap      most free words collected for the exact extension (default 5e6); past it the code is extended greedily
//               in colex order during the enumeration instead (still maximal at the end).
//   --iters     iterations of the independent-set local search on the free words (default 200000; exact search when
//               there are at most 64 free words).
//   Above --enum-cap: a depth-first completion search over coordinates in a random order per restart (R restarts,
//   default 8, at most N nodes each, default 2e8), adding every word it reaches to the code at once. When a restart
//   finishes inside its node budget the extended code is maximal ("complete 1").
//   First choice when C(n,w) > 1e6: a depth-first walk over partial words that stops as soon as one shares t ones with
//   a code word (exact; at most --tree-nodes nodes, default about 3e10 elementary steps and at most 3e9 nodes, else the modes
//   above are used).
//   --free-out  writes the free words of the input code (exact modes only).
//
// stdout: "MODE <tree|ball|enum|greedy|dfs> complete <0|1>", "FREE <count>", last line "RESULT start M0 final M1 added A".
// Exit 0 when the input is a valid code, 3 when it is not, 2 on bad arguments.
#include "cwlib.hpp"

struct Opts {
    u64 seed = 1; long long iters = 200000; double enumCap = 2e9, fcap = 5e6, nodes = 2e8, treeNodes = 0; int restarts = 8;
    string freeOut;
};

static bool parse(int argc, char** argv, Opts& o) {
    for (int i = 6; i < argc; i++) {
        string a = argv[i];
        if (i + 1 >= argc) return false;
        const char* v = argv[++i];
        if (a == "--seed") o.seed = strtoull(v, 0, 10);
        else if (a == "--iters") o.iters = atoll(v);
        else if (a == "--enum-cap") o.enumCap = atof(v);
        else if (a == "--fcap") o.fcap = atof(v);
        else if (a == "--nodes") o.nodes = atof(v);
        else if (a == "--restarts") o.restarts = atoi(v);
        else if (a == "--tree-nodes") o.treeNodes = atof(v);
        else if (a == "--free-out") o.freeOut = v;
        else return false;
    }
    return true;
}

// Exact list of free words by marking every code word's ball in a bitset over the colex ranks; false when there are
// more than fcap of them (F then holds the first fcap + 1).
static bool free_by_ball(const Cell& c, const vector<u64>& code, double fcap, vector<u64>& F) {
    u64 N = BIN[c.n][c.w];
    vector<u64> bits((N + 63) / 64, 0);
    for (u64 x : code) for_ball(c, x, [&](u64 y) { u64 r = rank_word(y); bits[r >> 6] |= 1ULL << (r & 63); });
    for (u64 r = 0; r < N; r++) {
        if ((r & 63) == 0 && bits[r >> 6] == ~0ULL && r + 64 <= N) { r += 63; continue; }
        if (!(bits[r >> 6] >> (r & 63) & 1)) {
            F.push_back(unrank_word(r, c.n, c.w));
            if ((double)F.size() > fcap) return false;
        }
    }
    return true;
}

// Every weight-w word in colex order (Gosper's step), tested against the blocker. With greedy set, each free word
// is added to the code at once; otherwise collection stops at fcap words (returns false).
static bool free_by_enum(const Cell& c, Blocker& b, double fcap, bool greedy, vector<u64>& F) {
    u64 N = BIN[c.n][c.w], x = c.w == 64 ? ~0ULL : ((1ULL << c.w) - 1);
    for (u64 k = 0; k < N; k++) {
        if (b.free_(x)) {
            F.push_back(x);
            if (greedy) b.add(x);
            else if ((double)F.size() > fcap) return false;
        }
        if (k + 1 < N) { u64 lo = x & -x, r = x + lo; x = (((r ^ x) >> 2) / lo) | r; }
    }
    return true;
}

// Exact list of free words by a depth-first walk over words in increasing coordinate order that stops as soon as the
// partial word holds a t-subset of some code word (hash blocker only). Returns 0 when complete, 1 when there are more
// than fcap free words, 2 when the walk passes `budget` nodes.
// With counts set, the shared-ones count of every code word is kept along the path instead (cheaper when the code is
// small next to the number of t-subsets to look up).
struct Tree {
    const Cell& c; const CountMap* cm; double fcap, budget, nodes = 0; vector<u64>& F; int cur[64]; int st = 0;
    bool counts = false; vector<vector<int>> at; vector<int> cnt;
    Tree(const Cell& C, const CountMap* M, double fc, double b, vector<u64>& out) : c(C), cm(M), fcap(fc), budget(b), F(out) {}
    void use_counts(const vector<u64>& code) {
        counts = true; at.assign(c.n, {}); cnt.assign(code.size(), 0);
        for (size_t i = 0; i < code.size(); i++) for (int p = 0; p < c.n; p++) if (code[i] >> p & 1) at[p].push_back(i);
    }
    bool add_counts(int p) {  // adds p to every code word's count; true when one reaches t
        bool hit = false;
        for (int id : at[p]) if (++cnt[id] >= c.t) hit = true;
        return hit;
    }
    void sub_counts(int p) { for (int id : at[p]) cnt[id]--; }
    bool blocked(int k, int p) const {  // does cur[0..k-1] + p contain a t-subset of a code word through p?
        int r = c.t - 1;
        if (r > k) return false;
        u64 bp = 1ULL << p;
        if (r == 0) return cm->get(bp) != 0;
        int a[64];
        for (int i = 0; i < r; i++) a[i] = i;
        do {
            u64 s = bp;
            for (int i = 0; i < r; i++) s |= 1ULL << cur[a[i]];
            if (cm->get(s)) return true;
        } while (next_comb(a, r, k));
        return false;
    }
    void go(int k, int from, u64 x) {
        if (st) return;
        if (k == c.w) { F.push_back(x); if ((double)F.size() > fcap) st = 1; return; }
        for (int p = from; p <= c.n - (c.w - k); p++) {
            if (++nodes > budget) { st = 2; return; }
            if (counts) {
                bool hit = add_counts(p);
                cur[k] = p;
                if (!hit) go(k + 1, p + 1, x | 1ULL << p);
                sub_counts(p);
            } else {
                if (blocked(k, p)) continue;
                cur[k] = p;
                go(k + 1, p + 1, x | 1ULL << p);
            }
            if (st) return;
        }
    }
};

struct Dfs {
    const Cell& c; vector<vector<int>> at; vector<int> cnt; vector<u64>& code;
    vector<int> order; double budget, nodes = 0; bool abort_ = false; long added = 0; mt19937_64& rng;
    Dfs(const Cell& C, vector<u64>& K, mt19937_64& R) : c(C), at(C.n), code(K), rng(R) {
        for (size_t i = 0; i < code.size(); i++) for (int p = 0; p < c.n; p++) if (code[i] >> p & 1) at[p].push_back(i);
        cnt.assign(code.size(), 0);
    }
    void leaf(u64 x) {  // a free word: add it to the code with its shared-ones count equal to the current path (= w)
        int id = code.size(); code.push_back(x); cnt.push_back(c.w); added++;
        for (int p = 0; p < c.n; p++) if (x >> p & 1) at[p].push_back(id);
    }
    void go(int i, int k, u64 x) {
        if (abort_) return;
        if (k == c.w) { leaf(x); return; }
        if (c.n - i < c.w - k) return;
        if (++nodes > budget) { abort_ = true; return; }
        int p = order[i];
        bool oneFirst = rng() & 1;
        for (int side = 0; side < 2; side++) {
            if ((side == 0) == oneFirst) {
                bool ok = true;
                for (int id : at[p]) if (++cnt[id] >= c.t) ok = false;
                if (ok) go(i + 1, k + 1, x | 1ULL << p);
                // words added below this frame contain p and were counted from w, so one decrement each is right
                for (size_t j = 0; j < at[p].size(); j++) cnt[at[p][j]]--;
            } else {
                go(i + 1, k, x);
            }
            if (abort_) return;
        }
    }
    bool restart(double nb) {
        order.resize(c.n);
        for (int i = 0; i < c.n; i++) order[i] = i;
        shuffle(order.begin(), order.end(), rng);
        budget = nb; nodes = 0; abort_ = false;
        go(0, 0, 0);
        return !abort_;
    }
};

static int report(const Cell& c, const char* out, const vector<u64>& code, size_t M0, const string& hdr) {
    if (!write_code(out, c, code, hdr + " | M=" + to_string(code.size()))) { printf("ERROR cannot write %s\n", out); return 1; }
    printf("RESULT start %zu final %zu added %zu\n", M0, code.size(), code.size() - M0);
    return 0;
}

static vector<u64> extend_exact(const Cell& c, const vector<u64>& F, mt19937_64& rng, long long iters) {
    Graph g = build_graph(c, F);
    vector<int> I = max_independent(g, {}, rng, iters);
    vector<u64> add;
    for (int v : I) add.push_back(F[v]);
    return add;
}

int main(int argc, char** argv) {
    init_binom();
    Opts o;
    if (argc < 6 || !parse(argc, argv, o)) { fprintf(stderr, "usage: maxcheck n d w codefile outfile [options]\n"); return 2; }
    int n = atoi(argv[1]), d = atoi(argv[2]), w = atoi(argv[3]);
    if (n < 2 || n > 64 || w < 1 || w >= n || d < 2) { fprintf(stderr, "bad n d w\n"); return 2; }
    Cell c = make_cell(n, d, w);
    vector<u64> code; string err;
    if (!read_code(argv[4], c, code, err) || !check_code(c, code, err)) { printf("INVALID %s\n", err.c_str()); return 3; }
    if (c.t <= 0) { printf("MODE trivial complete 0\n"); return 2; }
    sort(code.begin(), code.end());
    mt19937_64 rng(o.seed);
    size_t M0 = code.size();
    string hdr = "maxcheck: " + arg_str(argc, argv);
    double N = binom_d(c.n, c.w), per = binom_d(c.w, c.t);
    {
        Blocker b; b.init(c, code.size() * 2);
        // per node: about C(w-1, t-1)/2 subset lookups in hash mode, M*w/n count updates in count mode
        bool cnt = !b.hash || (double)code.size() * c.w / c.n < binom_d(c.w - 1, c.t - 1) / 2;
        if (N > 1e6) {
            if (!cnt) for (u64 x : code) b.add(x);
            vector<u64> F;
            // node budget: about 3e10 elementary steps unless --tree-nodes says otherwise
            double perNode = cnt ? (double)code.size() * c.w / c.n + 1 : binom_d(c.w - 1, c.t - 1) / 2 + 1;
            double budget = o.treeNodes > 0 ? o.treeNodes : min(3e9, 3e10 / perNode);
            Tree tr(c, &b.cm, o.fcap, budget, F);
            if (cnt) tr.use_counts(code);
            tr.go(0, 0, 0);
            printf("tree %s nodes %.0f status %d\n", cnt ? "counts" : "subsets", tr.nodes, tr.st);
            if (tr.st == 0) {
                printf("MODE tree complete 1\nFREE %zu\n", F.size());
                if (!o.freeOut.empty()) write_code(o.freeOut.c_str(), c, F, "free words of " + string(argv[4]));
                vector<u64> add = extend_exact(c, F, rng, o.iters);
                for (u64 x : add) code.push_back(x);
                return report(c, argv[5], code, M0, hdr);
            }
        }
    }
    if (N <= o.enumCap) {
        Blocker b; b.init(c, code.size() * 2);
        for (u64 x : code) b.add(x);
        double ballWork = (double)code.size() * ball_size(c) * 1.5, enumWork = N * min(per * 3, (double)code.size());
        vector<u64> F; bool ok = true; const char* mode = "ball";
        if (ballWork <= enumWork && N / 8 <= 3e8) ok = free_by_ball(c, code, o.fcap, F);
        else { mode = "enum"; ok = free_by_enum(c, b, o.fcap, false, F); }
        if (!ok) {
            F.clear(); free_by_enum(c, b, o.fcap, true, F);
            printf("MODE greedy complete 1\nFREE >%.0f\n", o.fcap);
            for (u64 x : F) code.push_back(x);
            return report(c, argv[5], code, M0, hdr);
        }
        printf("MODE %s complete 1\nFREE %zu\n", mode, F.size());
        if (!o.freeOut.empty()) write_code(o.freeOut.c_str(), c, F, "free words of " + string(argv[4]));
        vector<u64> add = extend_exact(c, F, rng, o.iters);
        for (u64 x : add) code.push_back(x);
        return report(c, argv[5], code, M0, hdr);
    }
    Dfs s(c, code, rng);
    bool complete = false;
    for (int r = 0; r < o.restarts && !complete; r++) {
        complete = s.restart(o.nodes);
        printf("restart %d nodes %.0f added_total %ld complete %d\n", r, s.nodes, s.added, (int)complete);
        fflush(stdout);
    }
    printf("MODE dfs complete %d\nFREE %ld\n", (int)complete, s.added);
    return report(c, argv[5], code, M0, hdr);
}
