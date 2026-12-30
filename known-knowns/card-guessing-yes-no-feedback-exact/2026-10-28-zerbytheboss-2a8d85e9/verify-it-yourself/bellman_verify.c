#if defined(__APPLE__)
#define _DARWIN_C_SOURCE
#else
#define _POSIX_C_SOURCE 200809L
#endif
/*
 * bellman_verify.c - Standalone C99 Bellman certificate verifier and exact DP
 * generator for card guessing with yes/no feedback (m = 2 copies, n = 2..16).
 *
 * Implements Luo (arXiv:2609.25062, Appendix A):
 *   - Exact inclusion-exclusion count C(r, f) via polynomial convolution
 *   - Terminal boundary V+(0, s) = 0  <=>  W(0, s) = 0
 *   - Exact integer Bellman recurrence W(L, s) = C(s) * V+(L, s):
 *       W(L, s) = max_i [ C(s_{succ,i}) + W(L-1, s_{succ,i}) + W(L-1, s_{fail,i}) ]
 *     equivalent to V+(L, s) = max_i [ p_i (1 + V+(L-1, s_{succ,i})) + (1-p_i) V+(L-1, s_{fail,i}) ]
 *     under the verified conservation identity C(s) = C(s_{succ,i}) + C(s_{fail,i}).
 *
 * Modes:
 *   1. --verify-stored N TSV_PATH EXP_NUM EXP_DEN
 *      Independently verifies every row of a stored Bellman certificate table:
 *      complete reachable state coverage across layers L = 1..2N, exact C(s),
 *      terminal values at L = 1, Bellman recurrence from the table's own L-1 rows,
 *      optimal action attainment, and exact root fraction match.
 *   2. --verify-all NMAX VALUES_PATH
 *      Reproducibly generates and independently verifies the exact Bellman DP
 *      tables for all n = 2..NMAX (up to 16), checking state coverage for every n,
 *      count conservation, terminal values, Bellman recurrence on every reachable
 *      state, and exact root fraction match against object/values.txt.
 *   3. --dump-table N OUT_TSV_PATH
 *      Reproducibly generates and writes the full Bellman certificate TSV for n.
 *
 * Standard C99 + POSIX pthreads only; zero external libraries.
 */

#include <ctype.h>
#include <errno.h>
#include <pthread.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

typedef __uint128_t u128;
typedef __int128_t i128;

/* Active canonical state: up to 16 bytes sorted strictly non-increasing.
 * Each active label (r, f) with r in {1, 2}, f in [0..63] is encoded as (r << 6) | f.
 * Unused slots are 0. Empty state is all zeros.
 */
typedef union {
    uint8_t b[16];
    uint64_t u64[2];
    u128 u;
} State;

static u128 FACT[35];

static void init_fact(void) {
    FACT[0] = 1;
    for (int i = 1; i <= 34; i++) {
        FACT[i] = FACT[i - 1] * (u128)i;
    }
}

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

static inline uint64_t mix64(uint64_t x) {
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return x;
}

static inline uint64_t hash_state(u128 s) {
    uint64_t lo = (uint64_t)s;
    uint64_t hi = (uint64_t)(s >> 64);
    return mix64(lo ^ mix64(hi + 0x9e3779b97f4a7c15ULL));
}

static inline uint8_t encode_pair(int r, int f) {
    return (uint8_t)((r << 6) | f);
}

static inline int decode_r(uint8_t code) {
    return (int)(code >> 6);
}

static inline int decode_f(uint8_t code) {
    return (int)(code & 63);
}

/* Exact inclusion-exclusion count C(r, f) via polynomial convolution.
 * For n <= 16 (R <= 32, sum f_i <= 32):
 *   |poly[k]| <= 3^32 < 2^51 (fits in int64_t),
 *   sum_k |poly[k]| * (R-k)! < 2^122 (fits in i128 without overflow).
 */
static u128 calc_C(State s) {
    int64_t poly[36];
    poly[0] = 1;
    int deg = 0;
    int R = 0;
    int r2 = 0;

    for (int i = 0; i < 16; i++) {
        uint8_t code = s.b[i];
        if (code == 0) break;
        int r = decode_r(code);
        int f = decode_f(code);
        R += r;
        if (r == 2) {
            r2++;
            if (f == 1) {
                poly[deg + 1] = 0;
                for (int k = deg; k >= 0; k--) {
                    poly[k + 1] -= 2 * poly[k];
                }
                deg += 1;
            } else if (f > 1) {
                int64_t c1 = -2 * (int64_t)f;
                int64_t c2 = (int64_t)f * (int64_t)(f - 1);
                poly[deg + 1] = 0;
                poly[deg + 2] = 0;
                for (int k = deg; k >= 0; k--) {
                    int64_t v = poly[k];
                    poly[k + 2] += v * c2;
                    poly[k + 1] += v * c1;
                }
                deg += 2;
            }
        } else {
            if (f > 0) {
                int64_t c1 = -(int64_t)f;
                poly[deg + 1] = 0;
                for (int k = deg; k >= 0; k--) {
                    poly[k + 1] += poly[k] * c1;
                }
                deg += 1;
            }
        }
    }

    i128 total = 0;
    for (int k = 0; k <= deg; k++) {
        if (poly[k] != 0) {
            total += (i128)poly[k] * (i128)FACT[R - k];
        }
    }
    if (total < 0) {
        fprintf(stderr, "FAIL: negative C(s) encountered\n");
        exit(1);
    }
    u128 utot = (u128)total;
    if ((utot & (((u128)1 << r2) - 1)) != 0) {
        fprintf(stderr, "FAIL: C(s) not divisible by 2^r2\n");
        exit(1);
    }
    return utot >> r2;
}

static inline State make_succ(State s, int idx) {
    State out = s;
    uint8_t code = out.b[idx];
    int r = decode_r(code);
    int f = decode_f(code);
    if (r == 2) {
        uint8_t ncode = encode_pair(1, f);
        int i = idx;
        while (i < 15 && out.b[i + 1] > ncode) {
            out.b[i] = out.b[i + 1];
            i++;
        }
        out.b[i] = ncode;
    } else {
        int i = idx;
        while (i < 15 && out.b[i + 1] != 0) {
            out.b[i] = out.b[i + 1];
            i++;
        }
        out.b[i] = 0;
    }
    return out;
}

static inline State make_fail(State s, int idx) {
    State out = s;
    int r = decode_r(out.b[idx]);
    int f = decode_f(out.b[idx]);
    if (f >= 62) {
        fprintf(stderr, "FAIL: f overflow in make_fail\n");
        exit(1);
    }
    uint8_t ncode = encode_pair(r, f + 1);
    int i = idx;
    while (i > 0 && out.b[i - 1] < ncode) {
        out.b[i] = out.b[i - 1];
        i--;
    }
    out.b[i] = ncode;
    return out;
}

static u128 gcd128(u128 a, u128 b) {
    while (b != 0) {
        u128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static void u128_to_str(u128 v, char *buf) {
    if (v == 0) {
        buf[0] = '0';
        buf[1] = '\0';
        return;
    }
    char tmp[64];
    int n = 0;
    while (v > 0) {
        tmp[n++] = (char)('0' + (int)(v % 10));
        v /= 10;
    }
    for (int i = 0; i < n; i++) buf[i] = tmp[n - 1 - i];
    buf[n] = '\0';
}

static bool parse_u128_range(const char *s, const char *end, u128 *out) {
    if (s >= end) return false;
    u128 v = 0;
    for (const char *p = s; p < end; p++) {
        if (*p < '0' || *p > '9') return false;
        u128 d = (u128)(*p - '0');
        if (v > ((~(u128)0) - d) / 10) return false;
        v = v * 10 + d;
    }
    *out = v;
    return true;
}

static bool parse_u128_str(const char *s, u128 *out) {
    return parse_u128_range(s, s + strlen(s), out);
}

static void format_state(State s, char *buf, size_t bufsz) {
    size_t pos = 0;
    for (int i = 0; i < 16; i++) {
        if (s.b[i] == 0) break;
        int w = snprintf(buf + pos, bufsz - pos, "%s(%d,%d)",
                         i == 0 ? "" : ",", decode_r(s.b[i]), decode_f(s.b[i]));
        if (w < 0 || (size_t)w >= bufsz - pos) {
            fprintf(stderr, "FAIL: format_state buffer overflow\n");
            exit(1);
        }
        pos += (size_t)w;
    }
    buf[pos] = '\0';
}

/* Parse canonical state string "(r1,f1),(r2,f2),..." into State.
 * Enforces strict syntax and non-increasing canonical sort order.
 */
static bool parse_state_str(const char *s, const char *end, int max_n, State *out) {
    out->u = 0;
    int idx = 0;
    const char *p = s;
    uint8_t prev_code = 255;
    while (p < end) {
        if (idx >= max_n || idx >= 16) return false;
        if (*p != '(') return false;
        p++;
        if (p >= end || (*p != '1' && *p != '2')) return false;
        int r = *p - '0';
        p++;
        if (p >= end || *p != ',') return false;
        p++;
        if (p >= end || *p < '0' || *p > '9') return false;
        int f = 0;
        while (p < end && *p >= '0' && *p <= '9') {
            f = f * 10 + (*p - '0');
            if (f > 2 * max_n) return false;
            p++;
        }
        if (p >= end || *p != ')') return false;
        p++;
        uint8_t code = encode_pair(r, f);
        if (code > prev_code) return false;
        prev_code = code;
        out->b[idx++] = code;
        if (p < end) {
            if (*p != ',') return false;
            p++;
            if (p >= end) return false;
        }
    }
    return idx > 0;
}

/* Open-addressing hash table mapping State.u -> uint32_t id (1..count-1).
 * id 0 is reserved for the empty state (C[0] = 1).
 */
typedef struct {
    uint32_t *slots;
    size_t mask;
    size_t cap;

    State *states;
    u128 *C;
    uint32_t *reach_L;
    uint32_t count;
    uint32_t state_cap;
} StateTable;

static void table_init(StateTable *t, size_t init_ht_pow2, uint32_t init_state_cap) {
    t->cap = (size_t)1 << init_ht_pow2;
    t->mask = t->cap - 1;
    t->slots = (uint32_t *)calloc(t->cap, sizeof(uint32_t));
    t->state_cap = init_state_cap;
    t->states = (State *)malloc((size_t)init_state_cap * sizeof(State));
    t->C = (u128 *)malloc((size_t)init_state_cap * sizeof(u128));
    t->reach_L = (uint32_t *)calloc((size_t)init_state_cap, sizeof(uint32_t));
    if (!t->slots || !t->states || !t->C || !t->reach_L) {
        fprintf(stderr, "FAIL: out of memory in table_init\n");
        exit(1);
    }
    t->states[0].u = 0;
    t->C[0] = 1;
    t->reach_L[0] = 0;
    t->count = 1;
}

static void table_free(StateTable *t) {
    free(t->slots);
    free(t->states);
    free(t->C);
    free(t->reach_L);
    memset(t, 0, sizeof(*t));
}

static void table_rehash(StateTable *t) {
    size_t new_cap = t->cap * 2;
    size_t new_mask = new_cap - 1;
    uint32_t *nslots = (uint32_t *)calloc(new_cap, sizeof(uint32_t));
    if (!nslots) {
        fprintf(stderr, "FAIL: out of memory in table_rehash\n");
        exit(1);
    }
    for (uint32_t id = 1; id < t->count; id++) {
        size_t pos = (size_t)hash_state(t->states[id].u) & new_mask;
        while (nslots[pos] != 0) pos = (pos + 1) & new_mask;
        nslots[pos] = id;
    }
    free(t->slots);
    t->slots = nslots;
    t->cap = new_cap;
    t->mask = new_mask;
}

static void table_grow_states(StateTable *t) {
    uint32_t ncap = t->state_cap * 2;
    t->states = (State *)realloc(t->states, (size_t)ncap * sizeof(State));
    t->C = (u128 *)realloc(t->C, (size_t)ncap * sizeof(u128));
    t->reach_L = (uint32_t *)realloc(t->reach_L, (size_t)ncap * sizeof(uint32_t));
    if (!t->states || !t->C || !t->reach_L) {
        fprintf(stderr, "FAIL: out of memory in table_grow_states\n");
        exit(1);
    }
    memset(t->reach_L + t->state_cap, 0, (size_t)(ncap - t->state_cap) * sizeof(uint32_t));
    t->state_cap = ncap;
}

static inline uint32_t table_get_or_insert(StateTable *t, State s) {
    if (s.u == 0) return 0;
    if ((size_t)t->count * 10 >= t->cap * 6) table_rehash(t);
    size_t pos = (size_t)hash_state(s.u) & t->mask;
    while (true) {
        uint32_t id = t->slots[pos];
        if (id == 0) {
            if (t->count == t->state_cap) table_grow_states(t);
            uint32_t nid = t->count++;
            t->states[nid] = s;
            t->reach_L[nid] = 0;
            t->slots[pos] = nid;
            return nid;
        }
        if (t->states[id].u == s.u) return id;
        pos = (pos + 1) & t->mask;
    }
}

static inline uint32_t table_find(const StateTable *t, State s) {
    if (s.u == 0) return 0;
    size_t pos = (size_t)hash_state(s.u) & t->mask;
    while (true) {
        uint32_t id = t->slots[pos];
        if (id == 0) return UINT32_MAX;
        if (t->states[id].u == s.u) return id;
        pos = (pos + 1) & t->mask;
    }
}

typedef struct {
    uint32_t succ;
    uint32_t fail;
    uint8_t act_code;
} Edge;

typedef struct {
    StateTable *tab;
    uint32_t start_id;
    uint32_t end_id;
} CalcCTask;

static void *calc_c_worker(void *arg) {
    CalcCTask *task = (CalcCTask *)arg;
    StateTable *tab = task->tab;
    for (uint32_t id = task->start_id; id < task->end_id; id++) {
        tab->C[id] = calc_C(tab->states[id]);
    }
    return NULL;
}

static void parallel_calc_C(StateTable *tab, uint32_t start_id, uint32_t end_id, int nthreads) {
    uint32_t n = end_id - start_id;
    if (n == 0) return;
    if (n < 4096 || nthreads <= 1) {
        for (uint32_t id = start_id; id < end_id; id++) {
            tab->C[id] = calc_C(tab->states[id]);
        }
        return;
    }
    pthread_t th[64];
    CalcCTask tasks[64];
    int nt = nthreads > 64 ? 64 : nthreads;
    uint32_t chunk = (n + (uint32_t)nt - 1) / (uint32_t)nt;
    int launched = 0;
    for (int i = 0; i < nt; i++) {
        uint32_t s = start_id + (uint32_t)i * chunk;
        if (s >= end_id) break;
        uint32_t e = s + chunk;
        if (e > end_id) e = end_id;
        tasks[i] = (CalcCTask){ .tab = tab, .start_id = s, .end_id = e };
        pthread_create(&th[i], NULL, calc_c_worker, &tasks[i]);
        launched++;
    }
    for (int i = 0; i < launched; i++) pthread_join(th[i], NULL);
}

typedef struct {
    StateTable tab;
    int nmax;
    int maxL;
    uint32_t *layer_ids[33];
    uint32_t layer_len[33];
    Edge *edges;
    uint32_t *edge_start;
    uint32_t *edge_end;
    uint32_t edge_count;
} ReachGraph;

static void build_reach_graph(ReachGraph *g, int nmax, int nthreads) {
    memset(g, 0, sizeof(*g));
    g->nmax = nmax;
    g->maxL = 2 * nmax;

    size_t ht_pow2 = (nmax <= 10) ? 18 : (nmax <= 12 ? 20 : 24);
    uint32_t init_cap = (nmax <= 10) ? (1u << 17) : (nmax <= 12 ? (1u << 19) : (1u << 23));
    table_init(&g->tab, ht_pow2, init_cap);

    State root;
    root.u = 0;
    for (int i = 0; i < nmax; i++) root.b[i] = encode_pair(2, 0);
    uint32_t root_id = table_get_or_insert(&g->tab, root);
    g->tab.C[root_id] = calc_C(root);
    g->tab.reach_L[root_id] = 1u << (g->maxL - 1);

    g->layer_ids[g->maxL] = (uint32_t *)malloc(sizeof(uint32_t));
    if (!g->layer_ids[g->maxL]) {
        fprintf(stderr, "FAIL: out of memory allocating root layer\n");
        exit(1);
    }
    g->layer_ids[g->maxL][0] = root_id;
    g->layer_len[g->maxL] = 1;

    size_t edge_cap = (nmax <= 12) ? (1u << 21) : (1u << 25);
    g->edges = (Edge *)malloc(edge_cap * sizeof(Edge));
    uint32_t es_cap = g->tab.state_cap;
    g->edge_start = (uint32_t *)calloc(es_cap, sizeof(uint32_t));
    g->edge_end = (uint32_t *)calloc(es_cap, sizeof(uint32_t));
    if (!g->edges || !g->edge_start || !g->edge_end) {
        fprintf(stderr, "FAIL: out of memory allocating edge graph\n");
        exit(1);
    }

    for (int L = g->maxL; L >= 2; L--) {
        uint32_t n_cur = g->layer_len[L];
        uint32_t *cur = g->layer_ids[L];
        uint32_t new_start_id = g->tab.count;

        if (g->tab.count > es_cap) {
            uint32_t ncap = es_cap;
            while (ncap < g->tab.count) ncap *= 2;
            g->edge_start = (uint32_t *)realloc(g->edge_start, (size_t)ncap * sizeof(uint32_t));
            g->edge_end = (uint32_t *)realloc(g->edge_end, (size_t)ncap * sizeof(uint32_t));
            if (!g->edge_start || !g->edge_end) {
                fprintf(stderr, "FAIL: out of memory growing edge offsets\n");
                exit(1);
            }
            memset(g->edge_start + es_cap, 0, (size_t)(ncap - es_cap) * sizeof(uint32_t));
            memset(g->edge_end + es_cap, 0, (size_t)(ncap - es_cap) * sizeof(uint32_t));
            es_cap = ncap;
        }

        for (uint32_t k = 0; k < n_cur; k++) {
            uint32_t id = cur[k];
            if (g->edge_end[id] != 0) continue;
            State s = g->tab.states[id];
            if (g->edge_count + 16 > edge_cap) {
                edge_cap *= 2;
                g->edges = (Edge *)realloc(g->edges, edge_cap * sizeof(Edge));
                if (!g->edges) {
                    fprintf(stderr, "FAIL: out of memory growing edges\n");
                    exit(1);
                }
            }
            g->edge_start[id] = g->edge_count;
            uint8_t prev = 0;
            for (int i = 0; i < 16; i++) {
                uint8_t code = s.b[i];
                if (code == 0) break;
                if (code == prev) continue;
                prev = code;
                State ss = make_succ(s, i);
                State sf = make_fail(s, i);
                uint32_t sid = table_get_or_insert(&g->tab, ss);
                uint32_t fid = table_get_or_insert(&g->tab, sf);
                g->edges[g->edge_count++] = (Edge){ .succ = sid, .fail = fid, .act_code = code };
            }
            g->edge_end[id] = g->edge_count;
        }

        parallel_calc_C(&g->tab, new_start_id, g->tab.count, nthreads);

        uint32_t next_bit = 1u << (L - 2);
        uint32_t nxt_cap = n_cur < 1024 ? 2048 : n_cur * 2;
        uint32_t *nxt = (uint32_t *)malloc((size_t)nxt_cap * sizeof(uint32_t));
        if (!nxt) {
            fprintf(stderr, "FAIL: out of memory allocating layer %d\n", L - 1);
            exit(1);
        }
        uint32_t nxt_len = 0;

        for (uint32_t k = 0; k < n_cur; k++) {
            uint32_t id = cur[k];
            uint32_t e0 = g->edge_start[id], e1 = g->edge_end[id];
            for (uint32_t e = e0; e < e1; e++) {
                uint32_t sid = g->edges[e].succ;
                uint32_t fid = g->edges[e].fail;
                if (sid != 0 && g->tab.C[sid] > 0) {
                    if (!(g->tab.reach_L[sid] & next_bit)) {
                        g->tab.reach_L[sid] |= next_bit;
                        if (nxt_len == nxt_cap) {
                            nxt_cap *= 2;
                            nxt = (uint32_t *)realloc(nxt, (size_t)nxt_cap * sizeof(uint32_t));
                            if (!nxt) { fprintf(stderr, "FAIL: OOM layer\n"); exit(1); }
                        }
                        nxt[nxt_len++] = sid;
                    }
                }
                if (g->tab.C[fid] > 0) {
                    if (!(g->tab.reach_L[fid] & next_bit)) {
                        g->tab.reach_L[fid] |= next_bit;
                        if (nxt_len == nxt_cap) {
                            nxt_cap *= 2;
                            nxt = (uint32_t *)realloc(nxt, (size_t)nxt_cap * sizeof(uint32_t));
                            if (!nxt) { fprintf(stderr, "FAIL: OOM layer\n"); exit(1); }
                        }
                        nxt[nxt_len++] = fid;
                    }
                }
            }
        }
        g->layer_ids[L - 1] = nxt;
        g->layer_len[L - 1] = nxt_len;
    }
}

static void free_reach_graph(ReachGraph *g) {
    for (int L = 1; L <= g->maxL; L++) free(g->layer_ids[L]);
    free(g->edges);
    free(g->edge_start);
    free(g->edge_end);
    table_free(&g->tab);
    memset(g, 0, sizeof(*g));
}

/* ============================================================================
 * Mode 1: Verify a stored Bellman certificate TSV (e.g. n=11 or n=12).
 * Checks EVERY stored row directly against:
 *   - exact mathematical state coverage across all layers L = 1..2n
 *   - exact C(s) from inclusion-exclusion polynomial convolution
 *   - count conservation C(s) = C(s_succ) + C(s_fail)
 *   - terminal values at L = 1 (using W(0, *) = 0)
 *   - exact Bellman recurrence at L >= 2 using ONLY the stored table's own L-1 rows
 *   - stored optimal action attainment
 *   - exact root fraction match with object/values.txt
 * ============================================================================ */

static bool read_next_data_line(FILE *fp, char *buf, size_t bufsz, size_t *lineno) {
    while (fgets(buf, (int)bufsz, fp) != NULL) {
        (*lineno)++;
        size_t len = strlen(buf);
        while (len > 0 && (buf[len - 1] == '\n' || buf[len - 1] == '\r')) {
            buf[--len] = '\0';
        }
        if (len == 0 || buf[0] == '#') continue;
        return true;
    }
    return false;
}

static int verify_stored_table(int n, const char *tsv_path, u128 exp_num, u128 exp_den, int nthreads) {
    double t0 = now_sec();
    ReachGraph g;
    build_reach_graph(&g, n, nthreads);

    size_t total_expected = 0;
    for (int L = 1; L <= g.maxL; L++) total_expected += g.layer_len[L];

    FILE *fp = fopen(tsv_path, "r");
    if (!fp) {
        fprintf(stderr, "FAIL: cannot open stored certificate %s: %s\n", tsv_path, strerror(errno));
        free_reach_graph(&g);
        return 1;
    }
    char *iobuf = (char *)malloc(1u << 20);
    if (iobuf) setvbuf(fp, iobuf, _IOFBF, 1u << 20);

    u128 *W_prev = (u128 *)calloc(g.tab.count, sizeof(u128));
    u128 *W_cur  = (u128 *)calloc(g.tab.count, sizeof(u128));
    uint8_t *seen_prev = (uint8_t *)calloc(g.tab.count, sizeof(uint8_t));
    uint8_t *seen_cur  = (uint8_t *)calloc(g.tab.count, sizeof(uint8_t));
    if (!W_prev || !W_cur || !seen_prev || !seen_cur) {
        fprintf(stderr, "FAIL: out of memory in verify_stored_table\n");
        fclose(fp); free(iobuf); free(W_prev); free(W_cur); free(seen_prev); free(seen_cur);
        free_reach_graph(&g);
        return 1;
    }

    char line[4096];
    size_t lineno = 0;
    size_t total_rows = 0;
    size_t transitions_checked = 0;
    int rc = 0;

    for (int L = 1; L <= g.maxL && rc == 0; L++) {
        uint32_t need = g.layer_len[L];
        uint32_t cur_bit = 1u << (L - 1);
        for (uint32_t r = 0; r < need; r++) {
            if (!read_next_data_line(fp, line, sizeof(line), &lineno)) {
                fprintf(stderr, "FAIL: stored n=%d table truncated at layer L=%d (row %u/%u)\n",
                        n, L, r, need);
                rc = 1;
                break;
            }
            total_rows++;

            char *t1 = strchr(line, '\t');
            char *t2 = t1 ? strchr(t1 + 1, '\t') : NULL;
            char *t3 = t2 ? strchr(t2 + 1, '\t') : NULL;
            char *t4 = t3 ? strchr(t3 + 1, '\t') : NULL;
            if (!t1 || !t2 || !t3 || t4) {
                fprintf(stderr, "FAIL: stored n=%d line %zu malformed column count\n", n, lineno);
                rc = 1;
                break;
            }

            State st;
            if (!parse_state_str(line, t1, n, &st)) {
                fprintf(stderr, "FAIL: stored n=%d line %zu invalid canonical state\n", n, lineno);
                rc = 1;
                break;
            }

            u128 c_stored = 0, w_stored = 0;
            if (!parse_u128_range(t1 + 1, t2, &c_stored) || !parse_u128_range(t2 + 1, t3, &w_stored)) {
                fprintf(stderr, "FAIL: stored n=%d line %zu invalid integer field\n", n, lineno);
                rc = 1;
                break;
            }

            const char *ap = t3 + 1;
            const char *comma = strchr(ap, ',');
            if (!comma || comma == ap || *(comma + 1) == '\0') {
                fprintf(stderr, "FAIL: stored n=%d line %zu invalid action field\n", n, lineno);
                rc = 1;
                break;
            }
            u128 ar_u = 0, af_u = 0;
            if (!parse_u128_range(ap, comma, &ar_u) ||
                !parse_u128_str(comma + 1, &af_u) ||
                (ar_u != 1 && ar_u != 2) || af_u > (u128)(2 * n)) {
                fprintf(stderr, "FAIL: stored n=%d line %zu action out of range\n", n, lineno);
                rc = 1;
                break;
            }
            uint8_t act_code = encode_pair((int)ar_u, (int)af_u);

            uint32_t id = table_find(&g.tab, st);
            if (id == UINT32_MAX || !(g.tab.reach_L[id] & cur_bit)) {
                fprintf(stderr, "FAIL: stored n=%d line %zu state not reachable at layer L=%d\n",
                        n, lineno, L);
                rc = 1;
                break;
            }
            if (seen_cur[id] == (uint8_t)L) {
                fprintf(stderr, "FAIL: stored n=%d line %zu duplicate state in layer L=%d\n",
                        n, lineno, L);
                rc = 1;
                break;
            }
            seen_cur[id] = (uint8_t)L;

            u128 c_exact = g.tab.C[id];
            if (c_stored != c_exact) {
                fprintf(stderr, "FAIL: stored n=%d line %zu C(s) mismatch at layer L=%d\n",
                        n, lineno, L);
                rc = 1;
                break;
            }

            u128 best_rhs = 0;
            u128 act_rhs = 0;
            bool act_found = false;

            if (L == 1) {
                uint8_t prev = 0;
                for (int i = 0; i < 16; i++) {
                    uint8_t code = st.b[i];
                    if (code == 0) break;
                    if (code == prev) continue;
                    prev = code;
                    State ss = make_succ(st, i);
                    State sf = make_fail(st, i);
                    u128 cs = calc_C(ss);
                    u128 cf = calc_C(sf);
                    if (cs + cf != c_exact) {
                        fprintf(stderr, "FAIL: stored n=%d line %zu count conservation failed at L=1\n",
                                n, lineno);
                        rc = 1;
                        break;
                    }
                    transitions_checked++;
                    if (cs > best_rhs) best_rhs = cs;
                    if (code == act_code) {
                        act_found = true;
                        act_rhs = cs;
                    }
                }
            } else {
                uint32_t e0 = g.edge_start[id], e1 = g.edge_end[id];
                if (e0 == e1) {
                    fprintf(stderr, "FAIL: stored n=%d line %zu missing edges at L=%d\n", n, lineno, L);
                    rc = 1;
                    break;
                }
                for (uint32_t e = e0; e < e1; e++) {
                    uint32_t sid = g.edges[e].succ;
                    uint32_t fid = g.edges[e].fail;
                    u128 cs = g.tab.C[sid];
                    u128 cf = g.tab.C[fid];
                    if (cs + cf != c_exact) {
                        fprintf(stderr, "FAIL: stored n=%d line %zu count conservation failed at L=%d\n",
                                n, lineno, L);
                        rc = 1;
                        break;
                    }
                    u128 ws = 0, wf = 0;
                    if (sid != 0 && cs > 0) {
                        if (seen_prev[sid] != (uint8_t)(L - 1)) {
                            fprintf(stderr, "FAIL: stored n=%d line %zu missing succ state in stored layer L=%d\n",
                                    n, lineno, L - 1);
                            rc = 1;
                            break;
                        }
                        ws = W_prev[sid];
                    }
                    if (cf > 0) {
                        if (seen_prev[fid] != (uint8_t)(L - 1)) {
                            fprintf(stderr, "FAIL: stored n=%d line %zu missing fail state in stored layer L=%d\n",
                                    n, lineno, L - 1);
                            rc = 1;
                            break;
                        }
                        wf = W_prev[fid];
                    }
                    u128 rhs = cs + ws + wf;
                    transitions_checked++;
                    if (rhs > best_rhs) best_rhs = rhs;
                    if (g.edges[e].act_code == act_code) {
                        act_found = true;
                        act_rhs = rhs;
                    }
                }
            }
            if (rc != 0) break;

            if (!act_found) {
                fprintf(stderr, "FAIL: stored n=%d line %zu stored action not present in state\n", n, lineno);
                rc = 1;
                break;
            }
            if (w_stored != best_rhs) {
                char sb_got[64], sb_exp[64];
                u128_to_str(w_stored, sb_got);
                u128_to_str(best_rhs, sb_exp);
                fprintf(stderr, "FAIL: stored n=%d line %zu (L=%d) Bellman recurrence mismatch: stored W=%s != rhs=%s\n",
                        n, lineno, L, sb_got, sb_exp);
                rc = 1;
                break;
            }
            if (act_rhs != best_rhs) {
                fprintf(stderr, "FAIL: stored n=%d line %zu (L=%d) stored best_action is suboptimal\n",
                        n, lineno, L);
                rc = 1;
                break;
            }

            W_cur[id] = w_stored;
        }

        if (rc == 0) {
            for (uint32_t k = 0; k < need; k++) {
                if (seen_cur[g.layer_ids[L][k]] != (uint8_t)L) {
                    fprintf(stderr, "FAIL: stored n=%d incomplete coverage at layer L=%d\n", n, L);
                    rc = 1;
                    break;
                }
            }
        }

        u128 *tmp = W_prev;
        W_prev = W_cur;
        W_cur = tmp;
        uint8_t *stmp = seen_prev;
        seen_prev = seen_cur;
        seen_cur = stmp;
    }

    if (rc == 0 && read_next_data_line(fp, line, sizeof(line), &lineno)) {
        fprintf(stderr, "FAIL: stored n=%d has unexpected extra data row at line %zu\n", n, lineno);
        rc = 1;
    }

    if (rc == 0) {
        uint32_t root_id = g.layer_ids[g.maxL][0];
        u128 W_root = W_prev[root_id];
        u128 C_root = g.tab.C[root_id];
        if (C_root != (FACT[2 * n] >> n)) {
            fprintf(stderr, "FAIL: stored n=%d root C(root) != (2n)!/2^n\n", n);
            rc = 1;
        } else {
            u128 gval = gcd128(W_root, C_root);
            u128 rnum = W_root / gval;
            u128 rden = C_root / gval;
            if (rnum != exp_num || rden != exp_den) {
                char s1[64], s2[64], s3[64], s4[64];
                u128_to_str(rnum, s1); u128_to_str(rden, s2);
                u128_to_str(exp_num, s3); u128_to_str(exp_den, s4);
                fprintf(stderr, "FAIL: stored n=%d root %s/%s != values.txt %s/%s\n",
                        n, s1, s2, s3, s4);
                rc = 1;
            } else {
                char s1[64], s2[64];
                u128_to_str(rnum, s1); u128_to_str(rden, s2);
                printf("STORED_OK n=%d rows=%zu/%zu transitions=%zu root=%s/%s time=%.2fs\n",
                       n, total_rows, total_expected, transitions_checked, s1, s2, now_sec() - t0);
            }
        }
    }

    fclose(fp);
    free(iobuf);
    free(W_prev);
    free(W_cur);
    free(seen_prev);
    free(seen_cur);
    free_reach_graph(&g);
    return rc;
}

/* ============================================================================
 * Mode 2: Reproducibly generate and independently verify full Bellman DP
 * tables for ALL n = 2..NMAX (default NMAX = 16).
 * ============================================================================ */

typedef struct {
    const ReachGraph *g;
    int L;
    size_t start;
    size_t end;
    const u128 *W_prev;
    u128 *W_cur;
    uint8_t *best_act;
    int phase; /* 0 = generate, 1 = independent verify */
    size_t transitions;
    int err;
} DpVerifyTask;

static void *dp_verify_worker(void *arg) {
    DpVerifyTask *t = (DpVerifyTask *)arg;
    const ReachGraph *g = t->g;
    int L = t->L;
    const uint32_t *lids = g->layer_ids[L];
    size_t trans = 0;

    if (L == 1) {
        for (size_t k = t->start; k < t->end; k++) {
            uint32_t id = lids[k];
            State s = g->tab.states[id];
            u128 cs_total = g->tab.C[id];
            if (cs_total == 0) { t->err = 1; return NULL; }
            u128 best = 0;
            uint8_t best_code = 0;
            uint8_t prev = 0;
            for (int i = 0; i < 16; i++) {
                uint8_t code = s.b[i];
                if (code == 0) break;
                if (code == prev) continue;
                prev = code;
                State ss = make_succ(s, i);
                State sf = make_fail(s, i);
                u128 cs = calc_C(ss);
                u128 cf = calc_C(sf);
                if (cs + cf != cs_total) { t->err = 2; return NULL; }
                trans++;
                if (cs > best) {
                    best = cs;
                    best_code = code;
                }
            }
            if (best == 0 || best > cs_total) { t->err = 3; return NULL; }
            if (t->phase == 0) {
                t->W_cur[id] = best;
                if (t->best_act) t->best_act[id] = best_code;
            } else {
                if (t->W_cur[id] != best) { t->err = 10; return NULL; }
            }
        }
    } else {
        uint32_t prev_bit = 1u << (L - 2);
        for (size_t k = t->start; k < t->end; k++) {
            uint32_t id = lids[k];
            u128 cs_total = g->tab.C[id];
            if (cs_total == 0) { t->err = 4; return NULL; }
            uint32_t e0 = g->edge_start[id], e1 = g->edge_end[id];
            if (e0 == e1) { t->err = 5; return NULL; }
            u128 best = 0;
            uint8_t best_code = 0;
            for (uint32_t e = e0; e < e1; e++) {
                uint32_t sid = g->edges[e].succ;
                uint32_t fid = g->edges[e].fail;
                u128 cs = g->tab.C[sid];
                u128 cf = g->tab.C[fid];
                if (cs + cf != cs_total) { t->err = 6; return NULL; }
                if (sid != 0 && cs > 0 && !(g->tab.reach_L[sid] & prev_bit)) { t->err = 7; return NULL; }
                if (cf > 0 && !(g->tab.reach_L[fid] & prev_bit)) { t->err = 8; return NULL; }
                u128 val = cs + t->W_prev[sid] + t->W_prev[fid];
                trans++;
                if (val > best) {
                    best = val;
                    best_code = g->edges[e].act_code;
                }
            }
            if (t->phase == 0) {
                t->W_cur[id] = best;
                if (t->best_act) t->best_act[id] = best_code;
            } else {
                if (t->W_cur[id] != best) { t->err = 11; return NULL; }
            }
        }
    }
    t->transitions = trans;
    return NULL;
}

static int run_layer_workers(const ReachGraph *g, int L, const u128 *W_prev, u128 *W_cur,
                             uint8_t *best_act, int phase, int nthreads, size_t *out_trans) {
    uint32_t n_cur = g->layer_len[L];
    int nt = (n_cur < 2048 || nthreads <= 1) ? 1 : (nthreads > 64 ? 64 : nthreads);
    pthread_t th[64];
    DpVerifyTask tasks[64];
    size_t chunk = ((size_t)n_cur + (size_t)nt - 1) / (size_t)nt;
    int launched = 0;

    for (int i = 0; i < nt; i++) {
        size_t s = (size_t)i * chunk;
        if (s >= n_cur) break;
        size_t e = s + chunk;
        if (e > n_cur) e = n_cur;
        tasks[i] = (DpVerifyTask){
            .g = g, .L = L, .start = s, .end = e,
            .W_prev = W_prev, .W_cur = W_cur, .best_act = best_act,
            .phase = phase, .transitions = 0, .err = 0
        };
        if (nt == 1) {
            dp_verify_worker(&tasks[0]);
            launched = 1;
            break;
        } else {
            pthread_create(&th[i], NULL, dp_verify_worker, &tasks[i]);
            launched++;
        }
    }
    if (nt > 1) {
        for (int i = 0; i < launched; i++) pthread_join(th[i], NULL);
    }
    size_t sum_t = 0;
    for (int i = 0; i < launched; i++) {
        if (tasks[i].err != 0) return tasks[i].err;
        sum_t += tasks[i].transitions;
    }
    if (out_trans) *out_trans += sum_t;
    return 0;
}

static bool parse_values_txt(const char *path, int nmax, u128 exp_num[17], u128 exp_den[17], bool seen_n[17]) {
    FILE *fp = fopen(path, "r");
    if (!fp) {
        fprintf(stderr, "FAIL: cannot open %s: %s\n", path, strerror(errno));
        return false;
    }
    for (int i = 0; i <= 16; i++) seen_n[i] = false;
    char line[1024];
    while (fgets(line, sizeof(line), fp)) {
        char *p = line;
        while (*p && isspace((unsigned char)*p)) p++;
        if (*p == '\0' || *p == '#') continue;
        if (*p != 'n') { fclose(fp); return false; }
        p++;
        while (*p && isspace((unsigned char)*p)) p++;
        if (*p != '=') { fclose(fp); return false; }
        p++;
        while (*p && isspace((unsigned char)*p)) p++;
        char *endp = NULL;
        long nv = strtol(p, &endp, 10);
        if (endp == p || nv < 2 || nv > 16) { fclose(fp); return false; }
        p = endp;
        while (*p && isspace((unsigned char)*p)) p++;
        if (*p != ':') { fclose(fp); return false; }
        p++;
        while (*p && isspace((unsigned char)*p)) p++;
        const char *num_s = p;
        while (*p && *p >= '0' && *p <= '9') p++;
        const char *num_e = p;
        while (*p && isspace((unsigned char)*p)) p++;
        if (*p != '/') { fclose(fp); return false; }
        p++;
        while (*p && isspace((unsigned char)*p)) p++;
        const char *den_s = p;
        while (*p && *p >= '0' && *p <= '9') p++;
        const char *den_e = p;

        u128 num = 0, den = 0;
        if (!parse_u128_range(num_s, num_e, &num) || !parse_u128_range(den_s, den_e, &den) || den == 0) {
            fclose(fp);
            return false;
        }
        exp_num[nv] = num;
        exp_den[nv] = den;
        seen_n[nv] = true;
    }
    fclose(fp);
    for (int n = 2; n <= nmax; n++) {
        if (!seen_n[n]) return false;
    }
    return true;
}

static int verify_all_dp(int nmax, const char *values_path, int nthreads) {
    u128 exp_num[17], exp_den[17];
    bool seen_n[17];
    if (!parse_values_txt(values_path, nmax, exp_num, exp_den, seen_n)) {
        fprintf(stderr, "FAIL: malformed or incomplete %s\n", values_path);
        return 1;
    }

    double t0 = now_sec();
    ReachGraph g;
    build_reach_graph(&g, nmax, nthreads);
    double t_reach = now_sec();

    uint16_t *nm_cur = (uint16_t *)calloc(g.tab.count, sizeof(uint16_t));
    uint16_t *nm_nxt = (uint16_t *)calloc(g.tab.count, sizeof(uint16_t));
    if (!nm_cur || !nm_nxt) {
        fprintf(stderr, "FAIL: OOM in per-n reachability sweep\n");
        free(nm_cur); free(nm_nxt); free_reach_graph(&g);
        return 1;
    }
    size_t per_n_states[17];
    memset(per_n_states, 0, sizeof(per_n_states));

    for (int L = g.maxL; L >= 1; L--) {
        if ((L % 2) == 0 && L >= 4) {
            int n = L / 2;
            State rn;
            rn.u = 0;
            for (int i = 0; i < n; i++) rn.b[i] = encode_pair(2, 0);
            uint32_t rid = table_find(&g.tab, rn);
            if (rid == UINT32_MAX || !(g.tab.reach_L[rid] & (1u << (L - 1)))) {
                fprintf(stderr, "FAIL: root state for n=%d missing from reachable graph\n", n);
                free(nm_cur); free(nm_nxt); free_reach_graph(&g);
                return 1;
            }
            nm_cur[rid] |= (uint16_t)(1u << (n - 2));
        }
        uint32_t n_cur = g.layer_len[L];
        const uint32_t *cur = g.layer_ids[L];
        for (uint32_t k = 0; k < n_cur; k++) {
            uint32_t id = cur[k];
            uint16_t m = nm_cur[id];
            nm_cur[id] = 0;
            if (m == 0) continue;
            for (int n = 2; n <= nmax; n++) {
                if (m & (uint16_t)(1u << (n - 2))) per_n_states[n]++;
            }
            if (L >= 2) {
                uint32_t e0 = g.edge_start[id], e1 = g.edge_end[id];
                for (uint32_t e = e0; e < e1; e++) {
                    uint32_t sid = g.edges[e].succ;
                    uint32_t fid = g.edges[e].fail;
                    if (sid != 0 && g.tab.C[sid] > 0) nm_nxt[sid] |= m;
                    if (g.tab.C[fid] > 0) nm_nxt[fid] |= m;
                }
            }
        }
        uint16_t *tmp = nm_cur;
        nm_cur = nm_nxt;
        nm_nxt = tmp;
    }
    free(nm_cur);
    free(nm_nxt);

    u128 *W_prev = (u128 *)calloc(g.tab.count, sizeof(u128));
    u128 *W_cur  = (u128 *)calloc(g.tab.count, sizeof(u128));
    if (!W_prev || !W_cur) {
        fprintf(stderr, "FAIL: OOM allocating W buffers\n");
        free(W_prev); free(W_cur); free_reach_graph(&g);
        return 1;
    }

    size_t gen_transitions = 0;
    size_t ver_transitions = 0;
    int rc = 0;

    for (int L = 1; L <= g.maxL; L++) {
        int err = run_layer_workers(&g, L, W_prev, W_cur, NULL, 0, nthreads, &gen_transitions);
        if (err != 0) {
            fprintf(stderr, "FAIL: DP generation error %d at L=%d\n", err, L);
            rc = 1;
            break;
        }
        err = run_layer_workers(&g, L, W_prev, W_cur, NULL, 1, nthreads, &ver_transitions);
        if (err != 0) {
            fprintf(stderr, "FAIL: DP verification error %d at L=%d\n", err, L);
            rc = 1;
            break;
        }

        if ((L % 2) == 0 && L >= 4) {
            int n = L / 2;
            State rn;
            rn.u = 0;
            for (int i = 0; i < n; i++) rn.b[i] = encode_pair(2, 0);
            uint32_t rid = table_find(&g.tab, rn);
            u128 W = W_cur[rid];
            u128 C = g.tab.C[rid];
            if (C != (FACT[2 * n] >> n)) {
                fprintf(stderr, "FAIL: generated n=%d root C != (2n)!/2^n\n", n);
                rc = 1;
                break;
            }
            u128 gval = gcd128(W, C);
            u128 num = W / gval;
            u128 den = C / gval;
            char s1[64], s2[64];
            u128_to_str(num, s1);
            u128_to_str(den, s2);
            if (num != exp_num[n] || den != exp_den[n]) {
                char s3[64], s4[64];
                u128_to_str(exp_num[n], s3);
                u128_to_str(exp_den[n], s4);
                fprintf(stderr, "FAIL: generated n=%d root %s/%s != values.txt %s/%s\n",
                        n, s1, s2, s3, s4);
                rc = 1;
                break;
            }
            printf("GENERATED_OK n=%2d states=%zu root=%s/%s\n", n, per_n_states[n], s1, s2);
        }

        u128 *tmp = W_prev;
        W_prev = W_cur;
        W_cur = tmp;
    }

    if (rc == 0) {
        printf("FULL_DP_OK n=2..%d unique_states=%u total_L_states=%zu verified_transitions=%zu reach_time=%.2fs dp_time=%.2fs\n",
               nmax, g.tab.count - 1, per_n_states[nmax], ver_transitions, t_reach - t0, now_sec() - t_reach);
    }

    free(W_prev);
    free(W_cur);
    free_reach_graph(&g);
    return rc;
}

/* ============================================================================
 * Mode 3: Reproducibly dump a Bellman certificate TSV for any n in 2..16.
 * ============================================================================ */

static int dump_table(int n, const char *out_path, int nthreads) {
    ReachGraph g;
    build_reach_graph(&g, n, nthreads);

    FILE *fp = fopen(out_path, "w");
    if (!fp) {
        fprintf(stderr, "FAIL: cannot open %s for writing: %s\n", out_path, strerror(errno));
        free_reach_graph(&g);
        return 1;
    }
    char *iobuf = (char *)malloc(1u << 20);
    if (iobuf) setvbuf(fp, iobuf, _IOFBF, 1u << 20);

    fprintf(fp, "# Bellman Certificate for n = %d\n", n);
    fprintf(fp, "# format: state | C(state) | W(state) | best_action_(r,f)\n");

    u128 *W_prev = (u128 *)calloc(g.tab.count, sizeof(u128));
    u128 *W_cur  = (u128 *)calloc(g.tab.count, sizeof(u128));
    uint8_t *best_act = (uint8_t *)calloc(g.tab.count, sizeof(uint8_t));
    if (!W_prev || !W_cur || !best_act) {
        fprintf(stderr, "FAIL: OOM in dump_table\n");
        fclose(fp); free(iobuf); free(W_prev); free(W_cur); free(best_act);
        free_reach_graph(&g);
        return 1;
    }

    int rc = 0;
    char stbuf[256], cbuf[64], wbuf[64];
    size_t written = 0;

    for (int L = 1; L <= g.maxL; L++) {
        int err = run_layer_workers(&g, L, W_prev, W_cur, best_act, 0, nthreads, NULL);
        if (err != 0) {
            fprintf(stderr, "FAIL: DP error %d at L=%d\n", err, L);
            rc = 1;
            break;
        }
        uint32_t n_cur = g.layer_len[L];
        const uint32_t *cur = g.layer_ids[L];
        for (uint32_t k = 0; k < n_cur; k++) {
            uint32_t id = cur[k];
            format_state(g.tab.states[id], stbuf, sizeof(stbuf));
            u128_to_str(g.tab.C[id], cbuf);
            u128_to_str(W_cur[id], wbuf);
            uint8_t ac = best_act[id];
            fprintf(fp, "%s\t%s\t%s\t%d,%d\n", stbuf, cbuf, wbuf, decode_r(ac), decode_f(ac));
            written++;
        }
        u128 *tmp = W_prev;
        W_prev = W_cur;
        W_cur = tmp;
    }

    fclose(fp);
    free(iobuf);
    free(W_prev);
    free(W_cur);
    free(best_act);
    free_reach_graph(&g);
    if (rc == 0) {
        printf("DUMP_OK n=%d rows=%zu path=%s\n", n, written, out_path);
    }
    return rc;
}

int main(int argc, char **argv) {
    init_fact();
    int nthreads = 4;
#ifdef _SC_NPROCESSORS_ONLN
    long nc = sysconf(_SC_NPROCESSORS_ONLN);
    if (nc > 0 && nc <= 64) nthreads = (int)nc;
#endif

    if (argc == 6 && strcmp(argv[1], "--verify-stored") == 0) {
        int n = atoi(argv[2]);
        u128 en = 0, ed = 0;
        if (n < 2 || n > 16 || !parse_u128_str(argv[4], &en) || !parse_u128_str(argv[5], &ed) || ed == 0) {
            fprintf(stderr, "FAIL: invalid --verify-stored arguments\n");
            return 1;
        }
        return verify_stored_table(n, argv[3], en, ed, nthreads);
    }
    if (argc == 4 && strcmp(argv[1], "--verify-all") == 0) {
        int nmax = atoi(argv[2]);
        if (nmax < 2 || nmax > 16) {
            fprintf(stderr, "FAIL: invalid NMAX for --verify-all\n");
            return 1;
        }
        return verify_all_dp(nmax, argv[3], nthreads);
    }
    if (argc == 4 && strcmp(argv[1], "--dump-table") == 0) {
        int n = atoi(argv[2]);
        if (n < 2 || n > 16) {
            fprintf(stderr, "FAIL: invalid N for --dump-table\n");
            return 1;
        }
        return dump_table(n, argv[3], nthreads);
    }

    fprintf(stderr,
            "Usage:\n"
            "  %s --verify-stored N TSV_PATH EXP_NUM EXP_DEN\n"
            "  %s --verify-all NMAX VALUES_PATH\n"
            "  %s --dump-table N OUT_TSV_PATH\n",
            argv[0], argv[0], argv[0]);
    return 1;
}
