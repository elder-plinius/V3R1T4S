// rr: ruin-and-recreate search for larger binary constant-weight codes.
//
// usage: rr n d w codefile outfile --seed S --rounds R [--iters I] [--fmin F] [--fmax F] [--work W] [--ruin KIND]
//           [--every P] [--no-fill]
//   codefile  a valid code, one word per line, n characters 0/1, character i = coordinate i ('#' starts a comment).
//   outfile   written (outfile.tmp + rename) every time the code grows past every size seen before, so it always
//             holds the largest code of the run; '#' header with the options (no paths), round and size.
// Each round:
//   1. ruin: remove a region R of the code, between fmin and fmax of its words (default 0.03 and 0.12) and at most
//      W / ball words (default W = 2e7, ball = number of words closer than d to one word). KIND pattern removes the
//      words whose values on a random set of coordinates equal a random 0/1 pattern; KIND ball removes the words
//      sharing the most ones with a random code word; KIND mix (default) alternates at random.
//   2. recreate: every weight-w word at distance >= d from the rest of the code and closer than d to a removed word
//      (when the code is maximal these are all words compatible with the rest of the code; R is among them) is a
//      vertex, two vertices closer than d are adjacent, and an iterated local search for a maximum independent set
//      starts from R and runs I iterations (default 20000; exact search up to 64 vertices).
//   3. the region is replaced by the best set found when it is not smaller than R.
// Before round 1 the code is made maximal: free words are found exactly (when C(n,w) <= 2e9) and a maximum
// independent set of them is added (--no-fill skips this).
// The run is a function of the input file, the arguments and the seed only: no clock, no time limit, no threads, and
// no decision reads a hash container's iteration order. Rebuild any result by repeating the command line.
// stdout: "IMPROVE round r M m" on every new largest size, "round r M m R k K v best b" every P rounds (default 100),
// last line "RESULT start M0 best M rounds R".
#include "cwlib.hpp"

struct Opts {
    u64 seed = 0; long long rounds = -1, iters = 20000, every = 100; double fmin = 0.03, fmax = 0.12, work = 2e7;
    string ruin = "mix"; bool fill = true;
};

static bool parse(int argc, char** argv, Opts& o) {
    bool haveSeed = false;
    for (int i = 6; i < argc; i++) {
        string a = argv[i];
        if (a == "--no-fill") { o.fill = false; continue; }
        if (i + 1 >= argc) return false;
        const char* v = argv[++i];
        if (a == "--seed") { o.seed = strtoull(v, 0, 10); haveSeed = true; }
        else if (a == "--rounds") o.rounds = atoll(v);
        else if (a == "--iters") o.iters = atoll(v);
        else if (a == "--fmin") o.fmin = atof(v);
        else if (a == "--fmax") o.fmax = atof(v);
        else if (a == "--work") o.work = atof(v);
        else if (a == "--ruin") o.ruin = v;
        else if (a == "--every") o.every = atoll(v);
        else return false;
    }
    return haveSeed && o.rounds >= 0 && (o.ruin == "mix" || o.ruin == "pattern" || o.ruin == "ball");
}

struct Search {
    Cell c; Opts o; mt19937_64 rng; vector<u64> code; Blocker blk; double ball;
    size_t best = 0; string hdr; const char* out;

    size_t lo() const { return max<size_t>(1, (size_t)(o.fmin * code.size())); }
    size_t hi() const {
        size_t h = (size_t)(o.fmax * code.size());
        h = min(h, (size_t)(o.work / ball));
        return max(h, lo());
    }

    // Words whose values on a random coordinate set A equal a random pattern P; the first draw whose count lies in
    // [lo, hi] wins, else the draw closest to that range, cut to hi words.
    vector<size_t> ruin_pattern() {
        size_t L = lo(), H = hi();
        vector<size_t> bestSel; long bestGap = -1;
        int pos[64];
        for (int tries = 0; tries < 400; tries++) {
            for (int i = 0; i < c.n; i++) pos[i] = i;
            int a = 1 + (int)(rng() % min(8, c.n));
            u64 A = 0, P = 0;
            for (int i = 0; i < a; i++) {
                int j = i + (int)(rng() % (c.n - i)); swap(pos[i], pos[j]);
                A |= 1ULL << pos[i];
                if (rng() % c.n < (u64)c.w) P |= 1ULL << pos[i];
            }
            vector<size_t> sel;
            for (size_t i = 0; i < code.size(); i++) if ((code[i] & A) == P) sel.push_back(i);
            long gap = sel.size() < L ? (long)(L - sel.size()) : sel.size() > H ? (long)(sel.size() - H) : 0;
            if (bestGap < 0 || gap < bestGap) { bestGap = gap; bestSel = sel; }
            if (gap == 0) break;
        }
        if (bestSel.size() > H) bestSel.resize(H);
        return bestSel;
    }

    // Words sharing the most ones with a random code word z: all words sharing >= s ones, s as large as gives >= lo
    // words; ties at the last level are cut in code order to stay within hi.
    vector<size_t> ruin_ball() {
        size_t L = lo(), H = hi();
        u64 z = code[rng() % code.size()];
        vector<vector<size_t>> by(c.w + 1);
        for (size_t i = 0; i < code.size(); i++) by[pc(code[i] & z)].push_back(i);
        vector<size_t> sel;
        for (int s = c.w; s >= 0 && sel.size() < L; s--)
            for (size_t i : by[s]) { if (sel.size() >= H) break; sel.push_back(i); }
        return sel;
    }

    // Candidate words: the balls of the removed words, deduplicated, kept when free with respect to the rest.
    vector<u64> candidates(const vector<u64>& R) {
        vector<u64> all;
        all.reserve((size_t)(R.size() * ball));
        for (u64 r : R) for_ball(c, r, [&](u64 y) { all.push_back(y); });
        sort(all.begin(), all.end());
        all.erase(unique(all.begin(), all.end()), all.end());
        vector<u64> K;
        for (u64 y : all) if (blk.free_(y)) K.push_back(y);
        return K;
    }

    void fill_free() {
        double N = binom_d(c.n, c.w);
        if (N > 2e9) { printf("fill: C(n,w) %.3g above 2e9, skipped\n", N); return; }
        vector<u64> F;
        u64 x = c.w == 64 ? ~0ULL : ((1ULL << c.w) - 1);
        for (u64 k = 0; k < (u64)N; k++) {
            if (blk.free_(x)) F.push_back(x);
            if (F.size() > 5000000) break;
            if (k + 1 < (u64)N) { u64 lo_ = x & -x, r = x + lo_; x = (((r ^ x) >> 2) / lo_) | r; }
        }
        Graph g = build_graph(c, F);
        vector<int> I = max_independent(g, {}, rng, o.iters * 10);
        for (int v : I) { code.push_back(F[v]); blk.add(F[v]); }
        sort(code.begin(), code.end());
        printf("fill: %zu free words, added %zu, M %zu\n", F.size(), I.size(), code.size());
    }

    void save(long long r) {
        best = code.size();
        string h = hdr + " | round " + to_string(r) + " M=" + to_string(best);
        if (!write_code(out, c, code, h)) printf("ERROR cannot write %s\n", out);
        printf("IMPROVE round %lld M %zu\n", r, best);
        fflush(stdout);
    }

    void round_(long long r) {
        bool pat = o.ruin == "pattern" || (o.ruin == "mix" && (rng() & 1));
        vector<size_t> sel = pat ? ruin_pattern() : ruin_ball();
        vector<u64> R;
        vector<char> gone(code.size(), 0);
        for (size_t i : sel) { R.push_back(code[i]); gone[i] = 1; }
        for (u64 x : R) blk.remove(x);
        vector<u64> K = candidates(R);
        vector<int> start;
        for (u64 x : R) start.push_back(lower_bound(K.begin(), K.end(), x) - K.begin());
        Graph g = build_graph(c, K);
        vector<int> I = max_independent(g, start, rng, o.iters);
        vector<u64> add;
        if (I.size() >= R.size()) for (int v : I) add.push_back(K[v]);
        else add = R;
        vector<u64> next;
        next.reserve(code.size() - R.size() + add.size());
        for (size_t i = 0; i < code.size(); i++) if (!gone[i]) next.push_back(code[i]);
        for (u64 x : add) { next.push_back(x); blk.add(x); }
        sort(next.begin(), next.end());
        code.swap(next);
        if (code.size() > best) save(r);
        if (o.every > 0 && r % o.every == 0) {
            printf("round %lld M %zu R %zu K %zu best %zu %s\n", r, code.size(), R.size(), K.size(), best, pat ? "pattern" : "ball");
            fflush(stdout);
        }
    }
};

int main(int argc, char** argv) {
    init_binom();
    Search s;
    if (argc < 6 || !parse(argc, argv, s.o)) {
        fprintf(stderr, "usage: rr n d w codefile outfile --seed S --rounds R [options]\n");
        return 2;
    }
    int n = atoi(argv[1]), d = atoi(argv[2]), w = atoi(argv[3]);
    if (n < 2 || n > 64 || w < 1 || w >= n || d < 2) { fprintf(stderr, "bad n d w\n"); return 2; }
    s.c = make_cell(n, d, w);
    string err;
    if (!read_code(argv[4], s.c, s.code, err) || !check_code(s.c, s.code, err)) { printf("INVALID %s\n", err.c_str()); return 3; }
    if (s.c.t <= 0 || s.code.size() < 2) { printf("trivial cell or code\n"); return 2; }
    sort(s.code.begin(), s.code.end());
    s.rng.seed(s.o.seed);
    s.out = argv[5];
    // header: the arguments without the file paths, so a rebuild from any directory gives the same bytes
    s.hdr = string("rr ") + argv[1] + " " + argv[2] + " " + argv[3] + " <code> <out>";
    for (int i = 6; i < argc; i++) s.hdr += string(" ") + argv[i];
    s.ball = ball_size(s.c);
    s.blk.init(s.c, s.code.size() * 2);
    for (u64 x : s.code) s.blk.add(x);
    size_t M0 = s.code.size();
    s.best = M0;
    printf("start M %zu ball %.0f blocker %s\n", M0, s.ball, s.blk.hash ? "hash" : "scan");
    if (s.o.fill) s.fill_free();
    if (s.code.size() > s.best) s.save(0);
    for (long long r = 1; r <= s.o.rounds; r++) s.round_(r);
    printf("RESULT start %zu best %zu rounds %lld\n", M0, s.best, s.o.rounds);
    return 0;
}
