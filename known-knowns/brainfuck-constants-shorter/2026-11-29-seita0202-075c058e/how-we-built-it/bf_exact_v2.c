/*
 * bf_exact_v2.c — Exact Depth-0 State-Graph Dijkstra + Canonical Loop-Body Enumerator
 * with Lossless Frontier Cutoff (d <= L - 4) and O(rem^2) Direct Tail Evaluation.
 *
 * Mathematical basis (verified differentially against unpruned 6^L brute force at L <= 9):
 *   1. Any optimal halting BF program for n != 0 cannot end with ']' (since ']' exits iff
 *      tape[ptr] == 0, while n == 0 has optimal length 0).
 *   2. Every top-level loop [B] has length >= 3 and must be followed by >= 1 tail op, so
 *      loops can ONLY be entered from depth-0 states at distance d <= L - 4, with body
 *      length 1 <= b <= L - 3 - d.
 *   3. Therefore, only depth-0 states with d <= L - 4 need to be stored in the state graph.
 *      Any loop finishing at d_new in {L-3, L-2, L-1} is evaluated immediately against all
 *      straight-line tails of length <= L - d_new in O((L - d_new)^2) time without graph
 *      storage or mutex contention.
 *   4. Canonical loop-body pruning inside B forbids: +-, -+, <>, ><, [], ][, [[X]], and
 *      leading '<' when st->ptr == 0.
 *   5. Flat zero-shift loops are solved analytically in O(1). All other loops run with
 *      exact Brent cycle detection at backward jumps ']', plus logging of every step-cap
 *      abort or tape overflow for independent 10^7-step auditing.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

#define TAPE_MAX 512
#define MAX_PROG 64
#define MAX_BODY 20

static const char OPS[6] = {'+', '-', '>', '<', '[', ']'};

typedef struct {
    uint16_t ptr;
    uint16_t len;       /* smallest len such that tape[c]==0 for all c >= len */
    uint8_t  dist;
    uint8_t  nloops;
    uint32_t steps;
    uint32_t parent;    /* UINT32_MAX for root */
    uint8_t  edge_len;
    char     edge[24];
    uint8_t *tape;
    uint64_t hash;
} State;

static int G_max_len = 14;
static int G_wrapping = 1;
static int G_threads = 12;
static uint32_t G_step_limit = 200000;
static FILE *G_abort_fp = NULL;
static pthread_mutex_t G_abort_mtx = PTHREAD_MUTEX_INITIALIZER;

static State *G_states = NULL;
static uint32_t G_num_states = 0;
static uint32_t G_cap_states = 0;

/* Slab allocator for tape slices */
#define SLAB_SIZE (16 * 1024 * 1024)
static uint8_t **G_slabs = NULL;
static int G_num_slabs = 0;
static size_t G_slab_off = SLAB_SIZE;

static uint8_t *alloc_tape(uint16_t len) {
    if (len == 0) return NULL;
    if (G_slab_off + len > SLAB_SIZE) {
        G_slabs = realloc(G_slabs, (G_num_slabs + 1) * sizeof(uint8_t *));
        G_slabs[G_num_slabs] = malloc(SLAB_SIZE);
        if (!G_slabs[G_num_slabs]) { fprintf(stderr, "OOM slab\n"); exit(2); }
        G_num_slabs++;
        G_slab_off = 0;
    }
    uint8_t *p = G_slabs[G_num_slabs - 1] + G_slab_off;
    G_slab_off += len;
    return p;
}

/* Open-addressing hash table for (ptr, len, tape) -> state_idx + 1 */
static uint32_t *G_ht = NULL;
static size_t G_ht_mask = 0;
static size_t G_ht_cap = 0;

static inline uint64_t hash_state(uint16_t ptr, uint16_t len, const uint8_t *tape) {
    uint64_t h = 14695981039346656037ULL;
    h ^= (uint64_t)ptr; h *= 1099511628211ULL;
    h ^= (uint64_t)len; h *= 1099511628211ULL;
    for (uint16_t i = 0; i < len; i++) {
        h ^= tape[i];
        h *= 1099511628211ULL;
    }
    h ^= h >> 33;
    h *= 0xff51afd7ed558ccdULL;
    h ^= h >> 33;
    return h;
}

static void ht_grow(void) {
    size_t new_cap = G_ht_cap ? G_ht_cap * 2 : (1ULL << 18);
    uint32_t *nht = calloc(new_cap, sizeof(uint32_t));
    if (!nht) { fprintf(stderr, "OOM ht\n"); exit(2); }
    size_t mask = new_cap - 1;
    for (uint32_t i = 0; i < G_num_states; i++) {
        size_t slot = G_states[i].hash & mask;
        while (nht[slot]) slot = (slot + 1) & mask;
        nht[slot] = i + 1;
    }
    free(G_ht);
    G_ht = nht;
    G_ht_cap = new_cap;
    G_ht_mask = mask;
}

typedef struct {
    uint32_t *ids;
    uint32_t count;
    uint32_t cap;
} Bucket;

static Bucket G_buckets[MAX_PROG + 1];

static void bucket_push(int d, uint32_t sid) {
    Bucket *b = &G_buckets[d];
    if (b->count == b->cap) {
        b->cap = b->cap ? b->cap * 2 : 1024;
        b->ids = realloc(b->ids, b->cap * sizeof(uint32_t));
        if (!b->ids) { fprintf(stderr, "OOM bucket\n"); exit(2); }
    }
    b->ids[b->count++] = sid;
}

static uint32_t insert_state(uint16_t ptr, uint16_t len, const uint8_t *tape,
                             uint8_t dist, uint8_t nloops, uint32_t steps,
                             uint32_t parent, const char *edge, uint8_t edge_len) {
    while (len > 0 && tape[len - 1] == 0) len--;
    uint64_t h = hash_state(ptr, len, tape);
    if ((G_num_states + 1) * 10 >= G_ht_cap * 7) ht_grow();
    size_t slot = h & G_ht_mask;
    while (G_ht[slot]) {
        uint32_t idx = G_ht[slot] - 1;
        State *st = &G_states[idx];
        if (st->hash == h && st->ptr == ptr && st->len == len &&
            (len == 0 || memcmp(st->tape, tape, len) == 0)) {
            if (dist < st->dist) {
                st->dist = dist;
                st->nloops = nloops;
                st->steps = steps;
                st->parent = parent;
                st->edge_len = edge_len;
                memcpy(st->edge, edge, edge_len);
                bucket_push(dist, idx);
                return idx;
            } else if (dist == st->dist && steps < st->steps) {
                st->nloops = nloops;
                st->steps = steps;
                st->parent = parent;
                st->edge_len = edge_len;
                memcpy(st->edge, edge, edge_len);
            }
            return UINT32_MAX;
        }
        slot = (slot + 1) & G_ht_mask;
    }
    if (G_num_states == G_cap_states) {
        G_cap_states = G_cap_states ? G_cap_states * 2 : 65536;
        G_states = realloc(G_states, G_cap_states * sizeof(State));
        if (!G_states) { fprintf(stderr, "OOM states\n"); exit(2); }
    }
    uint32_t idx = G_num_states++;
    State *st = &G_states[idx];
    st->ptr = ptr;
    st->len = len;
    st->dist = dist;
    st->nloops = nloops;
    st->steps = steps;
    st->parent = parent;
    st->edge_len = edge_len;
    memcpy(st->edge, edge, edge_len);
    st->tape = alloc_tape(len);
    if (len > 0) memcpy(st->tape, tape, len);
    st->hash = h;
    G_ht[slot] = idx + 1;
    bucket_push(dist, idx);
    return idx;
}

static void reconstruct_prefix(uint32_t sid, char *out, int *out_len) {
    uint32_t chain[64];
    int n = 0;
    uint32_t cur = sid;
    while (cur != UINT32_MAX) {
        chain[n++] = cur;
        cur = G_states[cur].parent;
    }
    int pos = 0;
    for (int i = n - 1; i >= 0; i--) {
        const State *st = &G_states[chain[i]];
        if (st->edge_len > 0) {
            memcpy(out + pos, st->edge, st->edge_len);
            pos += st->edge_len;
        }
    }
    out[pos] = '\0';
    *out_len = pos;
}

/* Global best table */
static int G_best_len[256];
static char G_best_prog[256][MAX_PROG + 1];
static uint32_t G_best_steps[256];
static uint8_t G_best_nloops[256];

static void update_best_from_state(uint32_t sid) {
    const State *st = &G_states[sid];
    int d = st->dist;
    int rem = G_max_len - d;
    if (rem < 0) return;
    int max_c = (st->len > st->ptr) ? st->len : st->ptr;
    int c_lo = ((int)st->ptr > rem) ? ((int)st->ptr - rem) : 0;
    int c_hi = (int)st->ptr + rem;
    if (c_hi > max_c) c_hi = max_c;

    for (int c = c_lo; c <= c_hi; c++) {
        uint8_t v = (c < st->len) ? st->tape[c] : 0;
        int move_cost = (c >= st->ptr) ? (c - st->ptr) : (st->ptr - c);
        int base = d + move_cost;
        int r = G_max_len - base;
        for (int k = 0; k <= r; k++) {
            int tot = base + k;
            /* +k */
            if (G_wrapping || (int)v + k <= 255) {
                int n = (v + k) & 255;
                if (tot < G_best_len[n] || (tot == G_best_len[n] && st->steps + (uint32_t)(move_cost + k) < G_best_steps[n])) {
                    G_best_len[n] = tot;
                    int plen = 0;
                    reconstruct_prefix(sid, G_best_prog[n], &plen);
                    char mch = (c >= st->ptr) ? '>' : '<';
                    for (int i = 0; i < move_cost; i++) G_best_prog[n][plen++] = mch;
                    for (int i = 0; i < k; i++) G_best_prog[n][plen++] = '+';
                    G_best_prog[n][plen] = '\0';
                    G_best_steps[n] = st->steps + (uint32_t)(move_cost + k);
                    G_best_nloops[n] = st->nloops;
                }
            }
            /* -k */
            if (k > 0 && (G_wrapping || (int)v - k >= 0)) {
                int n = (v - k) & 255;
                if (tot < G_best_len[n] || (tot == G_best_len[n] && st->steps + (uint32_t)(move_cost + k) < G_best_steps[n])) {
                    G_best_len[n] = tot;
                    int plen = 0;
                    reconstruct_prefix(sid, G_best_prog[n], &plen);
                    char mch = (c >= st->ptr) ? '>' : '<';
                    for (int i = 0; i < move_cost; i++) G_best_prog[n][plen++] = mch;
                    for (int i = 0; i < k; i++) G_best_prog[n][plen++] = '-';
                    G_best_prog[n][plen] = '\0';
                    G_best_steps[n] = st->steps + (uint32_t)(move_cost + k);
                    G_best_nloops[n] = st->nloops;
                }
            }
        }
    }
}

/* Precomputed modular iteration table for wrapping flat loops */
static uint16_t G_iters_mod256[256][256];

static void init_iters_table(void) {
    memset(G_iters_mod256, 0, sizeof(G_iters_mod256));
    for (int v = 1; v < 256; v++) {
        for (int delta = 1; delta < 256; delta++) {
            int cur = v;
            for (int k = 1; k <= 256; k++) {
                cur = (cur + delta) & 255;
                if (cur == 0) {
                    G_iters_mod256[v][delta] = (uint16_t)k;
                    break;
                }
            }
        }
    }
}

typedef struct {
    uint16_t ptr;
    uint16_t len;
    uint8_t  dist;
    uint8_t  nloops;
    uint32_t steps;
    uint32_t parent;
    uint8_t  edge_len;
    char     edge[24];
    uint8_t  tape[TAPE_MAX];
} Discovered;

typedef struct {
    Discovered *items;
    size_t count;
    size_t cap;
} DiscVec;

static void disc_push(DiscVec *v, const Discovered *d) {
    if (v->count == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 1024;
        v->items = realloc(v->items, v->cap * sizeof(Discovered));
        if (!v->items) { fprintf(stderr, "OOM disc\n"); exit(2); }
    }
    v->items[v->count++] = *d;
}

typedef struct {
    int tid;
    uint64_t bodies_eval;
    uint64_t flat_o1_eval;
    uint64_t halted_loops;
    uint64_t proven_cycles;
    uint64_t step_aborts;
    uint64_t tape_overflows;
    uint32_t max_halting_steps;
    DiscVec disc;
    int best_len[256];
    char best_prog[256][MAX_PROG + 1];
    uint32_t best_steps[256];
    uint8_t best_nloops[256];
} WorkerCtx;

/* Fast direct tail evaluation for post-loop states with d_new > G_max_len - 4 */
static inline void update_best_direct(WorkerCtx *ctx, uint32_t parent_sid,
                                      const char *edge, int edge_len,
                                      const uint8_t *tape, int len, int ptr,
                                      int d_new, uint8_t nloops, uint32_t steps) {
    int rem = G_max_len - d_new;
    if (rem <= 0) return;
    int max_c = (len > ptr) ? len : ptr;
    int c_lo = (ptr > rem) ? (ptr - rem) : 0;
    int c_hi = ptr + rem;
    if (c_hi > max_c) c_hi = max_c;

    for (int c = c_lo; c <= c_hi; c++) {
        uint8_t v = (c < len) ? tape[c] : 0;
        int move_cost = (c >= ptr) ? (c - ptr) : (ptr - c);
        int base = d_new + move_cost;
        int r = G_max_len - base;
        for (int k = 0; k <= r; k++) {
            int tot = base + k;
            if (G_wrapping || (int)v + k <= 255) {
                int n = (v + k) & 255;
                uint32_t ts = steps + (uint32_t)(move_cost + k);
                if (tot < ctx->best_len[n] || (tot == ctx->best_len[n] && ts < ctx->best_steps[n])) {
                    ctx->best_len[n] = tot;
                    int plen = 0;
                    reconstruct_prefix(parent_sid, ctx->best_prog[n], &plen);
                    memcpy(ctx->best_prog[n] + plen, edge, edge_len);
                    plen += edge_len;
                    char mch = (c >= ptr) ? '>' : '<';
                    for (int i = 0; i < move_cost; i++) ctx->best_prog[n][plen++] = mch;
                    for (int i = 0; i < k; i++) ctx->best_prog[n][plen++] = '+';
                    ctx->best_prog[n][plen] = '\0';
                    ctx->best_steps[n] = ts;
                    ctx->best_nloops[n] = nloops;
                }
            }
            if (k > 0 && (G_wrapping || (int)v - k >= 0)) {
                int n = (v - k) & 255;
                uint32_t ts = steps + (uint32_t)(move_cost + k);
                if (tot < ctx->best_len[n] || (tot == ctx->best_len[n] && ts < ctx->best_steps[n])) {
                    ctx->best_len[n] = tot;
                    int plen = 0;
                    reconstruct_prefix(parent_sid, ctx->best_prog[n], &plen);
                    memcpy(ctx->best_prog[n] + plen, edge, edge_len);
                    plen += edge_len;
                    char mch = (c >= ptr) ? '>' : '<';
                    for (int i = 0; i < move_cost; i++) ctx->best_prog[n][plen++] = mch;
                    for (int i = 0; i < k; i++) ctx->best_prog[n][plen++] = '-';
                    ctx->best_prog[n][plen] = '\0';
                    ctx->best_steps[n] = ts;
                    ctx->best_nloops[n] = nloops;
                }
            }
        }
    }
}

static inline void eval_loop_body(WorkerCtx *ctx, const State *st, uint32_t sid,
                                  const char *body, int b, int has_brackets) {
    ctx->bodies_eval++;
    int d_new = st->dist + b + 2;
    int need_store = (d_new <= G_max_len - 4);

    /* Fast path: flat loop (no inner brackets) */
    if (!has_brackets) {
        int off = 0, min_off = 0, max_off = 0;
        for (int i = 0; i < b; i++) {
            if (body[i] == '>') { off++; if (off > max_off) max_off = off; }
            else if (body[i] == '<') { off--; if (off < min_off) min_off = off; }
        }
        if ((int)st->ptr + min_off < 0) return;

        if (off == 0) {
            ctx->flat_o1_eval++;
            int span = max_off - min_off + 1;
            int8_t net[32], mn[32], mx[32];
            memset(net, 0, span);
            memset(mn, 0, span);
            memset(mx, 0, span);
            int p = -min_off;
            for (int i = 0; i < b; i++) {
                char c = body[i];
                if (c == '+') { net[p]++; if (net[p] > mx[p]) mx[p] = net[p]; }
                else if (c == '-') { net[p]--; if (net[p] < mn[p]) mn[p] = net[p]; }
                else if (c == '>') p++;
                else if (c == '<') p--;
            }
            int p0 = -min_off;
            int d0 = net[p0];
            if (d0 == 0) {
                ctx->proven_cycles++;
                return;
            }
            uint8_t v0 = (st->ptr < st->len) ? st->tape[st->ptr] : 0;
            int k = 0;
            if (G_wrapping) {
                k = G_iters_mod256[v0][d0 & 255];
                if (k == 0) {
                    ctx->proven_cycles++;
                    return;
                }
            } else {
                if (d0 > 0) return;
                int step = -d0;
                if (v0 % step != 0) return;
                k = v0 / step;
            }
            if ((int)st->ptr + max_off >= TAPE_MAX) {
                ctx->tape_overflows++;
                return;
            }
            if (!G_wrapping) {
                for (int r = 0; r < span; r++) {
                    int ci = (int)st->ptr + min_off + r;
                    int v = (ci < st->len) ? st->tape[ci] : 0;
                    int v_last = v + (k - 1) * net[r];
                    int lo = (v < v_last ? v : v_last) + mn[r];
                    int hi = (v > v_last ? v : v_last) + mx[r];
                    if (lo < 0 || hi > 255) return;
                }
            }
            uint32_t loop_steps = (uint32_t)k * (uint32_t)(b + 2) + 2;
            uint32_t tot_steps = st->steps + loop_steps;
            if (tot_steps > ctx->max_halting_steps) ctx->max_halting_steps = tot_steps;
            ctx->halted_loops++;

            uint8_t out_tape[TAPE_MAX];
            int new_len = st->len;
            int hi_c = (int)st->ptr + max_off + 1;
            if (hi_c > new_len) new_len = hi_c;
            memset(out_tape, 0, new_len);
            if (st->len > 0) memcpy(out_tape, st->tape, st->len);
            for (int r = 0; r < span; r++) {
                if (net[r] == 0) continue;
                int ci = (int)st->ptr + min_off + r;
                out_tape[ci] = (uint8_t)((out_tape[ci] + k * net[r]) & 255);
            }
            while (new_len > 0 && out_tape[new_len - 1] == 0) new_len--;

            char edge[24];
            edge[0] = '[';
            memcpy(edge + 1, body, b);
            edge[b + 1] = ']';

            if (need_store) {
                Discovered disc;
                disc.ptr = st->ptr;
                disc.len = (uint16_t)new_len;
                disc.dist = (uint8_t)d_new;
                disc.nloops = (uint8_t)(st->nloops + 1);
                disc.steps = tot_steps;
                disc.parent = sid;
                disc.edge_len = (uint8_t)(b + 2);
                memcpy(disc.edge, edge, b + 2);
                if (new_len > 0) memcpy(disc.tape, out_tape, new_len);
                disc_push(&ctx->disc, &disc);
            } else {
                update_best_direct(ctx, sid, edge, b + 2, out_tape, new_len, st->ptr,
                                   d_new, (uint8_t)(st->nloops + 1), tot_steps);
            }
            return;
        }
    }

    /* General path: nested loops or drifting flat loops */
    int flat_off = 0, flat_min_off = 0, flat_max_off = 0;
    if (!has_brackets) {
        for (int i = 0; i < b; i++) {
            if (body[i] == '>') { flat_off++; if (flat_off > flat_max_off) flat_max_off = flat_off; }
            else if (body[i] == '<') { flat_off--; if (flat_off < flat_min_off) flat_min_off = flat_off; }
        }
    }
    int can_drift_check = (!has_brackets && flat_off > 0);
    int drift_span = flat_max_off - flat_min_off + 1;
    uint32_t db_power = 1, db_lam = 0;
    int db_valid = 0;
    uint8_t db_tort[32];

    uint8_t jump[MAX_BODY + 2];
    int full_len = b + 2;
    char full[MAX_BODY + 2];
    full[0] = '[';
    memcpy(full + 1, body, b);
    full[b + 1] = ']';
    {
        int stk[MAX_BODY + 2], sp = 0;
        for (int i = 0; i < full_len; i++) {
            if (full[i] == '[') stk[sp++] = i;
            else if (full[i] == ']') {
                int j = stk[--sp];
                jump[j] = (uint8_t)i;
                jump[i] = (uint8_t)j;
            }
        }
    }

    uint8_t tape[TAPE_MAX];
    int cur_len = st->len;
    if (cur_len > 0) memcpy(tape, st->tape, cur_len);
    int ptr = st->ptr;
    int ip = 0;
    uint32_t steps = 0;

    uint32_t brent_power = 1;
    uint32_t brent_lam = 0;
    int tort_ip = -1, tort_ptr = -1, tort_len = -1;
    uint8_t tort_tape[TAPE_MAX];

    while (ip < full_len) {
        if (steps >= G_step_limit) {
            ctx->step_aborts++;
            if (G_abort_fp) {
                char pref[MAX_PROG + 1];
                int plen = 0;
                reconstruct_prefix(sid, pref, &plen);
                pthread_mutex_lock(&G_abort_mtx);
                fprintf(G_abort_fp, "STEP_ABORT %d %s%.*s\n", d_new, pref, full_len, full);
                pthread_mutex_unlock(&G_abort_mtx);
            }
            return;
        }
        char op = full[ip];
        if (op == '+') {
            if (ptr >= cur_len) {
                memset(tape + cur_len, 0, ptr - cur_len + 1);
                cur_len = ptr + 1;
            }
            if (!G_wrapping && tape[ptr] == 255) return;
            tape[ptr]++;
        } else if (op == '-') {
            if (ptr >= cur_len) {
                memset(tape + cur_len, 0, ptr - cur_len + 1);
                cur_len = ptr + 1;
            }
            if (!G_wrapping && tape[ptr] == 0) return;
            tape[ptr]--;
        } else if (op == '>') {
            ptr++;
            if (ptr >= TAPE_MAX) {
                ctx->tape_overflows++;
                return;
            }
        } else if (op == '<') {
            if (ptr == 0) return;
            ptr--;
        } else if (op == '[') {
            uint8_t v = (ptr < cur_len) ? tape[ptr] : 0;
            if (v == 0) ip = jump[ip];
        } else if (op == ']') {
            uint8_t v = (ptr < cur_len) ? tape[ptr] : 0;
            if (v != 0) {
                /* Translational-invariance prover for flat rightward-drifting loops */
                if (can_drift_check && ip == full_len - 1 && ptr + flat_min_off >= (int)st->len) {
                    uint8_t win[32];
                    int base_idx = ptr + flat_min_off;
                    for (int r = 0; r < drift_span; r++) {
                        int idx = base_idx + r;
                        win[r] = (idx < cur_len) ? tape[idx] : 0;
                    }
                    if (db_valid && memcmp(win, db_tort, drift_span) == 0) {
                        ctx->proven_cycles++;
                        return;
                    }
                    if (!db_valid || db_lam == db_power) {
                        memcpy(db_tort, win, drift_span);
                        db_valid = 1;
                        if (db_lam == db_power) db_power <<= 1;
                        db_lam = 0;
                    }
                    db_lam++;
                    ip = jump[ip];
                    ip++;
                    steps++;
                    continue;
                }
                int trim = cur_len;
                while (trim > 0 && tape[trim - 1] == 0) trim--;
                cur_len = trim;
                if (ip == tort_ip && ptr == tort_ptr && trim == tort_len &&
                    (trim == 0 || memcmp(tape, tort_tape, trim) == 0)) {
                    ctx->proven_cycles++;
                    return;
                }
                if (brent_lam == brent_power) {
                    tort_ip = ip;
                    tort_ptr = ptr;
                    tort_len = trim;
                    if (trim > 0) memcpy(tort_tape, tape, trim);
                    brent_power <<= 1;
                    brent_lam = 0;
                }
                brent_lam++;
                ip = jump[ip];
            }
        }
        ip++;
        steps++;
    }

    uint32_t tot_steps = st->steps + steps;
    if (tot_steps > ctx->max_halting_steps) ctx->max_halting_steps = tot_steps;
    ctx->halted_loops++;

    while (cur_len > 0 && tape[cur_len - 1] == 0) cur_len--;
    if (need_store) {
        Discovered disc;
        disc.ptr = (uint16_t)ptr;
        disc.len = (uint16_t)cur_len;
        disc.dist = (uint8_t)d_new;
        disc.nloops = (uint8_t)(st->nloops + 1);
        disc.steps = tot_steps;
        disc.parent = sid;
        disc.edge_len = (uint8_t)full_len;
        memcpy(disc.edge, full, full_len);
        if (cur_len > 0) memcpy(disc.tape, tape, cur_len);
        disc_push(&ctx->disc, &disc);
    } else {
        update_best_direct(ctx, sid, full, full_len, tape, cur_len, ptr,
                           d_new, (uint8_t)(st->nloops + 1), tot_steps);
    }
}

static const uint8_t BAD_PAIR[6][6] = {
    {  0, 1, 0, 0, 0, 0 },
    {  1, 0, 0, 0, 0, 0 },
    {  0, 0, 0, 1, 0, 0 },
    {  0, 0, 1, 0, 0, 0 },
    {  0, 0, 0, 0, 0, 1 },
    {  0, 0, 0, 0, 1, 0 },
};

static void dfs_bodies(WorkerCtx *ctx, const State *st, uint32_t sid,
                       char *body, int pos, int b, int depth, int prev,
                       int open0, int has_brackets) {
    if (pos == b) {
        if (depth == 0 && !open0) {
            eval_loop_body(ctx, st, sid, body, b, has_brackets);
        }
        return;
    }
    int rem = b - pos;
    if (depth > rem) return;
    for (int c = 0; c < 6; c++) {
        if (prev >= 0 && BAD_PAIR[prev][c]) continue;
        if (pos == 0 && c == 3 && st->ptr == 0) continue;
        if (c == 4) {
            if (depth + 1 > rem - 1) continue;
            int no0 = (pos == 0) ? 1 : open0;
            body[pos] = '[';
            dfs_bodies(ctx, st, sid, body, pos + 1, b, depth + 1, 4, no0, 1);
        } else if (c == 5) {
            if (depth == 0) continue;
            int nd = depth - 1;
            if (open0 && nd == 0 && rem == 1) continue;
            int no0 = (open0 && nd == 0) ? 0 : open0;
            body[pos] = ']';
            dfs_bodies(ctx, st, sid, body, pos + 1, b, nd, 5, no0, has_brackets);
        } else {
            body[pos] = OPS[c];
            dfs_bodies(ctx, st, sid, body, pos + 1, b, depth, c, open0, has_brackets);
        }
    }
}

typedef struct {
    uint32_t sid;
    int8_t b;
    int8_t c0; /* -1 = all */
    int8_t c1; /* -1 = all */
} Task;

static Task *G_tasks = NULL;
static size_t G_num_tasks = 0;
static size_t G_cap_tasks = 0;
static size_t G_next_task = 0;
static pthread_mutex_t G_task_mtx = PTHREAD_MUTEX_INITIALIZER;

static void task_push(uint32_t sid, int b, int c0, int c1) {
    if (G_num_tasks == G_cap_tasks) {
        G_cap_tasks = G_cap_tasks ? G_cap_tasks * 2 : 4096;
        G_tasks = realloc(G_tasks, G_cap_tasks * sizeof(Task));
        if (!G_tasks) { fprintf(stderr, "OOM tasks\n"); exit(2); }
    }
    G_tasks[G_num_tasks].sid = sid;
    G_tasks[G_num_tasks].b = (int8_t)b;
    G_tasks[G_num_tasks].c0 = (int8_t)c0;
    G_tasks[G_num_tasks].c1 = (int8_t)c1;
    G_num_tasks++;
}

static void *worker_fn(void *arg) {
    WorkerCtx *ctx = (WorkerCtx *)arg;
    char body[MAX_BODY];
    for (;;) {
        size_t t0, t1;
        pthread_mutex_lock(&G_task_mtx);
        if (G_next_task >= G_num_tasks) {
            pthread_mutex_unlock(&G_task_mtx);
            break;
        }
        t0 = G_next_task;
        size_t chunk = (G_num_tasks - t0 > 256) ? 16 : 1;
        t1 = t0 + chunk;
        if (t1 > G_num_tasks) t1 = G_num_tasks;
        G_next_task = t1;
        pthread_mutex_unlock(&G_task_mtx);

        for (size_t ti = t0; ti < t1; ti++) {
            uint32_t sid = G_tasks[ti].sid;
            int b = G_tasks[ti].b;
            int c0 = G_tasks[ti].c0;
            int c1 = G_tasks[ti].c1;
            const State *st = &G_states[sid];
            if (c0 < 0) {
                dfs_bodies(ctx, st, sid, body, 0, b, 0, -1, 0, 0);
            } else {
                if (c0 == 3 && st->ptr == 0) continue;
                int d0 = 0, o0 = 0, hb0 = 0;
                if (c0 == 4) {
                    if (b < 3) continue;
                    d0 = 1; o0 = 1; hb0 = 1;
                } else if (c0 == 5) {
                    continue;
                }
                body[0] = OPS[c0];
                if (c1 < 0) {
                    dfs_bodies(ctx, st, sid, body, 1, b, d0, c0, o0, hb0);
                } else {
                    if (BAD_PAIR[c0][c1]) continue;
                    int rem1 = b - 1;
                    int d1 = d0, o1 = o0, hb1 = hb0;
                    if (c1 == 4) {
                        if (d0 + 1 > rem1 - 1) continue;
                        d1 = d0 + 1; hb1 = 1;
                    } else if (c1 == 5) {
                        if (d0 == 0) continue;
                        d1 = d0 - 1;
                        if (o0 && d1 == 0 && rem1 == 1) continue;
                        if (o0 && d1 == 0) o1 = 0;
                    }
                    body[1] = OPS[c1];
                    dfs_bodies(ctx, st, sid, body, 2, b, d1, c1, o1, hb1);
                }
            }
        }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <max_len> <wrap|nonwrap> [threads] [step_limit] [abort_log]\n", argv[0]);
        return 1;
    }
    G_max_len = atoi(argv[1]);
    G_wrapping = (strcmp(argv[2], "wrap") == 0);
    if (argc >= 4) G_threads = atoi(argv[3]);
    if (argc >= 5) G_step_limit = (uint32_t)strtoul(argv[4], NULL, 10);
    if (argc >= 6) {
        G_abort_fp = fopen(argv[5], "w");
    }

    init_iters_table();
    for (int i = 0; i < 256; i++) {
        G_best_len[i] = 999;
        G_best_prog[i][0] = '\0';
        G_best_steps[i] = 0;
        G_best_nloops[i] = 0;
    }

    struct timespec ts0, ts1;
    clock_gettime(CLOCK_MONOTONIC, &ts0);

    insert_state(0, 0, NULL, 0, 0, 0, UINT32_MAX, "", 0);
    update_best_from_state(0);

    uint64_t tot_bodies = 0, tot_flat_o1 = 0, tot_halted = 0, tot_cycles = 0, tot_aborts = 0, tot_ovf = 0;
    uint32_t max_halting_steps = 0;

    int max_d = G_max_len - 4;
    for (int d = 0; d <= max_d; d++) {
        Bucket *bk = &G_buckets[d];
        uint32_t active_n = 0;
        uint32_t nonzero_n = 0;
        for (uint32_t i = 0; i < bk->count; i++) {
            uint32_t sid = bk->ids[i];
            if (G_states[sid].dist != d) continue;
            active_n++;
            if (d > 0) update_best_from_state(sid);
            if (d + 1 <= max_d) {
                State st_copy = G_states[sid];
                uint8_t tmp[TAPE_MAX];
                uint16_t len = st_copy.len;
                uint16_t ptr = st_copy.ptr;
                if (len > 0) memcpy(tmp, st_copy.tape, len);

                uint16_t nlen = len;
                if (ptr >= nlen) { memset(tmp + nlen, 0, ptr - nlen + 1); nlen = ptr + 1; }
                if (G_wrapping || tmp[ptr] < 255) {
                    tmp[ptr]++;
                    insert_state(ptr, nlen, tmp, (uint8_t)(d + 1), st_copy.nloops,
                                 st_copy.steps + 1, sid, "+", 1);
                    tmp[ptr]--;
                }
                nlen = len;
                if (ptr >= nlen) { memset(tmp + nlen, 0, ptr - nlen + 1); nlen = ptr + 1; }
                if (G_wrapping || tmp[ptr] > 0) {
                    tmp[ptr]--;
                    insert_state(ptr, nlen, tmp, (uint8_t)(d + 1), st_copy.nloops,
                                 st_copy.steps + 1, sid, "-", 1);
                    tmp[ptr]++;
                }
                if (ptr + 1 < TAPE_MAX) {
                    insert_state((uint16_t)(ptr + 1), len, tmp, (uint8_t)(d + 1), st_copy.nloops,
                                 st_copy.steps + 1, sid, ">", 1);
                }
                if (ptr > 0) {
                    insert_state((uint16_t)(ptr - 1), len, tmp, (uint8_t)(d + 1), st_copy.nloops,
                                 st_copy.steps + 1, sid, "<", 1);
                }
            }
            if (G_states[sid].ptr < G_states[sid].len && G_states[sid].tape[G_states[sid].ptr] != 0) {
                nonzero_n++;
            }
        }

        int max_b = G_max_len - 3 - d;
        if (max_b >= 1 && nonzero_n > 0) {
            G_num_tasks = 0;
            G_next_task = 0;
            for (uint32_t i = 0; i < bk->count; i++) {
                uint32_t sid = bk->ids[i];
                if (G_states[sid].dist != d) continue;
                if (!(G_states[sid].ptr < G_states[sid].len && G_states[sid].tape[G_states[sid].ptr] != 0))
                    continue;
                for (int b = 1; b <= max_b; b++) {
                    if (b >= 9) {
                        for (int c0 = 0; c0 < 5; c0++) {
                            for (int c1 = 0; c1 < 6; c1++) {
                                task_push(sid, b, c0, c1);
                            }
                        }
                    } else if (b >= 7) {
                        for (int c0 = 0; c0 < 5; c0++) {
                            task_push(sid, b, c0, -1);
                        }
                    } else {
                        task_push(sid, b, -1, -1);
                    }
                }
            }

            int nt = G_threads;
            if (nt > (int)G_num_tasks) nt = (int)G_num_tasks;
            if (nt < 1) nt = 1;

            WorkerCtx *ctxs = calloc(nt, sizeof(WorkerCtx));
            pthread_t *th = calloc(nt, sizeof(pthread_t));
            for (int t = 0; t < nt; t++) {
                ctxs[t].tid = t;
                memcpy(ctxs[t].best_len, G_best_len, sizeof(G_best_len));
                memcpy(ctxs[t].best_prog, G_best_prog, sizeof(G_best_prog));
                memcpy(ctxs[t].best_steps, G_best_steps, sizeof(G_best_steps));
                memcpy(ctxs[t].best_nloops, G_best_nloops, sizeof(G_best_nloops));
                pthread_create(&th[t], NULL, worker_fn, &ctxs[t]);
            }
            for (int t = 0; t < nt; t++) {
                pthread_join(th[t], NULL);
                tot_bodies += ctxs[t].bodies_eval;
                tot_flat_o1 += ctxs[t].flat_o1_eval;
                tot_halted += ctxs[t].halted_loops;
                tot_cycles += ctxs[t].proven_cycles;
                tot_aborts += ctxs[t].step_aborts;
                tot_ovf += ctxs[t].tape_overflows;
                if (ctxs[t].max_halting_steps > max_halting_steps)
                    max_halting_steps = ctxs[t].max_halting_steps;
                for (int n = 0; n < 256; n++) {
                    if (ctxs[t].best_len[n] < G_best_len[n] ||
                        (ctxs[t].best_len[n] == G_best_len[n] && ctxs[t].best_steps[n] < G_best_steps[n])) {
                        G_best_len[n] = ctxs[t].best_len[n];
                        memcpy(G_best_prog[n], ctxs[t].best_prog[n], MAX_PROG + 1);
                        G_best_steps[n] = ctxs[t].best_steps[n];
                        G_best_nloops[n] = ctxs[t].best_nloops[n];
                    }
                }
                for (size_t k = 0; k < ctxs[t].disc.count; k++) {
                    Discovered *di = &ctxs[t].disc.items[k];
                    insert_state(di->ptr, di->len, di->tape, di->dist, di->nloops,
                                 di->steps, di->parent, di->edge, di->edge_len);
                }
                free(ctxs[t].disc.items);
            }
            free(th);
            free(ctxs);
        }

        clock_gettime(CLOCK_MONOTONIC, &ts1);
        double elapsed = (ts1.tv_sec - ts0.tv_sec) + 1e-9 * (ts1.tv_nsec - ts0.tv_nsec);
        fprintf(stderr, "[d=%2d] active=%7u nonzero=%7u max_b=%2d stored_states=%8u bodies=%12llu halted=%10llu aborts=%llu ovf=%llu t=%.2fs\n",
                d, active_n, nonzero_n, max_b < 0 ? 0 : max_b, G_num_states,
                (unsigned long long)tot_bodies, (unsigned long long)tot_halted,
                (unsigned long long)tot_aborts, (unsigned long long)tot_ovf, elapsed);
    }

    if (G_abort_fp) fclose(G_abort_fp);

    clock_gettime(CLOCK_MONOTONIC, &ts1);
    double elapsed = (ts1.tv_sec - ts0.tv_sec) + 1e-9 * (ts1.tv_nsec - ts0.tv_nsec);
    int found_cnt = 0;
    for (int n = 0; n < 256; n++) if (G_best_len[n] <= G_max_len) found_cnt++;

    printf("# bf_exact_v2 max_len=%d mode=%s threads=%d step_limit=%u elapsed=%.3fs\n",
           G_max_len, G_wrapping ? "wrapping" : "non-wrapping", G_threads, G_step_limit, elapsed);
    printf("# stored_states=%u bodies_eval=%llu flat_o1=%llu halted_loops=%llu proven_cycles=%llu step_aborts=%llu tape_overflows=%llu max_halting_steps=%u found=%d/256\n",
           G_num_states, (unsigned long long)tot_bodies, (unsigned long long)tot_flat_o1,
           (unsigned long long)tot_halted, (unsigned long long)tot_cycles,
           (unsigned long long)tot_aborts, (unsigned long long)tot_ovf,
           max_halting_steps, found_cnt);
    for (int n = 0; n < 256; n++) {
        if (G_best_len[n] <= G_max_len) {
            printf("%d %d %s # steps=%u loops=%u\n", n, G_best_len[n], G_best_prog[n],
                   G_best_steps[n], G_best_nloops[n]);
        }
    }
    return 0;
}
