/*
 * bf_audit.c — Multi-threaded 10,000,000-step / 4,096-cell auditor for STEP_ABORT logs
 * from bf_exact_v2. Classifies every logged abort into:
 *   - PROVEN_CYCLE (exact Brent cycle detection on trimmed tape)
 *   - INVALID (left-of-origin or non-wrapping overflow/underflow)
 *   - HALTED (reports final state and checks if any straight-line tail <= max_len beats best_len[])
 *   - STILL_STEP_ABORT (reached 10,000,000 steps without cycle or halt)
 *   - TAPE_OVERFLOW (reached ptr >= 4096)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>

#define AUDIT_TAPE 4096
#define MAX_PROGS 2000000

typedef struct {
    int d_new;
    char prog[40];
} AbortItem;

static AbortItem *G_items = NULL;
static size_t G_count = 0;
static size_t G_cap = 0;
static int G_max_len = 15;
static int G_wrapping = 1;
static uint32_t G_step_limit = 10000000;
static int G_best_len[256];

static size_t G_next = 0;
static pthread_mutex_t G_mtx = PTHREAD_MUTEX_INITIALIZER;

typedef struct {
    uint64_t halted;
    uint64_t cycles;
    uint64_t invalid;
    uint64_t step_aborts;
    uint64_t tape_ovf;
    uint32_t max_halt_steps;
    int improvements;
    int imp_n[256];
    int imp_len[256];
    uint32_t imp_steps[256];
    char imp_prog[256][64];
} AuditCtx;

static void eval_one(AuditCtx *ctx, const AbortItem *it) {
    const char *code = it->prog;
    int L = (int)strlen(code);
    uint8_t jump[64];
    int stk[64], sp = 0;
    for (int i = 0; i < L; i++) {
        if (code[i] == '[') stk[sp++] = i;
        else if (code[i] == ']') {
            int j = stk[--sp];
            jump[j] = (uint8_t)i;
            jump[i] = (uint8_t)j;
        }
    }
    uint8_t tape[AUDIT_TAPE];
    int cur_len = 0, ptr = 0, ip = 0;
    uint32_t steps = 0;
    uint32_t bp = 1, bl = 0;
    int tip = -1, tptr = -1, tlen = -1;
    uint8_t ttape[AUDIT_TAPE];

    while (ip < L) {
        if (steps >= G_step_limit) {
            ctx->step_aborts++;
            return;
        }
        char op = code[ip];
        if (op == '+') {
            if (ptr >= cur_len) { memset(tape + cur_len, 0, ptr - cur_len + 1); cur_len = ptr + 1; }
            if (!G_wrapping && tape[ptr] == 255) { ctx->invalid++; return; }
            tape[ptr]++;
        } else if (op == '-') {
            if (ptr >= cur_len) { memset(tape + cur_len, 0, ptr - cur_len + 1); cur_len = ptr + 1; }
            if (!G_wrapping && tape[ptr] == 0) { ctx->invalid++; return; }
            tape[ptr]--;
        } else if (op == '>') {
            ptr++;
            if (ptr >= AUDIT_TAPE) { ctx->tape_ovf++; return; }
        } else if (op == '<') {
            if (ptr == 0) { ctx->invalid++; return; }
            ptr--;
        } else if (op == '[') {
            uint8_t v = (ptr < cur_len) ? tape[ptr] : 0;
            if (v == 0) ip = jump[ip];
        } else if (op == ']') {
            uint8_t v = (ptr < cur_len) ? tape[ptr] : 0;
            if (v != 0) {
                while (cur_len > 0 && tape[cur_len - 1] == 0) cur_len--;
                if (ip == tip && ptr == tptr && cur_len == tlen &&
                    (cur_len == 0 || memcmp(tape, ttape, cur_len) == 0)) {
                    ctx->cycles++;
                    return;
                }
                if (bl == bp) {
                    tip = ip; tptr = ptr; tlen = cur_len;
                    if (cur_len > 0) memcpy(ttape, tape, cur_len);
                    bp <<= 1; bl = 0;
                }
                bl++;
                ip = jump[ip];
            }
        }
        ip++;
        steps++;
    }
    ctx->halted++;
    if (steps > ctx->max_halt_steps) ctx->max_halt_steps = steps;
    while (cur_len > 0 && tape[cur_len - 1] == 0) cur_len--;

    int rem = G_max_len - L;
    if (rem <= 0) return;
    int max_c = (cur_len > ptr) ? cur_len : ptr;
    int c_lo = (ptr > rem) ? (ptr - rem) : 0;
    int c_hi = ptr + rem;
    if (c_hi > max_c) c_hi = max_c;
    for (int c = c_lo; c <= c_hi; c++) {
        uint8_t v = (c < cur_len) ? tape[c] : 0;
        int mc = (c >= ptr) ? (c - ptr) : (ptr - c);
        int base = L + mc;
        int r = G_max_len - base;
        for (int k = 0; k <= r; k++) {
            int tot = base + k;
            if (G_wrapping || (int)v + k <= 255) {
                int n = (v + k) & 255;
                if (tot < ctx->imp_len[n]) {
                    ctx->imp_len[n] = tot;
                    ctx->imp_steps[n] = steps + (uint32_t)(mc + k);
                    int p = L;
                    memcpy(ctx->imp_prog[n], code, L);
                    char mch = (c >= ptr) ? '>' : '<';
                    for (int i = 0; i < mc; i++) ctx->imp_prog[n][p++] = mch;
                    for (int i = 0; i < k; i++) ctx->imp_prog[n][p++] = '+';
                    ctx->imp_prog[n][p] = '\0';
                    ctx->improvements++;
                }
            }
            if (k > 0 && (G_wrapping || (int)v - k >= 0)) {
                int n = (v - k) & 255;
                if (tot < ctx->imp_len[n]) {
                    ctx->imp_len[n] = tot;
                    ctx->imp_steps[n] = steps + (uint32_t)(mc + k);
                    int p = L;
                    memcpy(ctx->imp_prog[n], code, L);
                    char mch = (c >= ptr) ? '>' : '<';
                    for (int i = 0; i < mc; i++) ctx->imp_prog[n][p++] = mch;
                    for (int i = 0; i < k; i++) ctx->imp_prog[n][p++] = '-';
                    ctx->imp_prog[n][p] = '\0';
                    ctx->improvements++;
                }
            }
        }
    }
}

static void *worker(void *arg) {
    AuditCtx *ctx = (AuditCtx *)arg;
    for (;;) {
        size_t i0, i1;
        pthread_mutex_lock(&G_mtx);
        if (G_next >= G_count) { pthread_mutex_unlock(&G_mtx); break; }
        i0 = G_next;
        i1 = i0 + 64;
        if (i1 > G_count) i1 = G_count;
        G_next = i1;
        pthread_mutex_unlock(&G_mtx);
        for (size_t i = i0; i < i1; i++) eval_one(ctx, &G_items[i]);
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "Usage: %s <abort_log> <exact_table> <max_len> <wrap|nonwrap> [threads] [step_limit]\n", argv[0]);
        return 1;
    }
    const char *alog = argv[1];
    const char *etbl = argv[2];
    G_max_len = atoi(argv[3]);
    G_wrapping = (strcmp(argv[4], "wrap") == 0);
    int nt = (argc >= 6) ? atoi(argv[5]) : 12;
    if (argc >= 7) G_step_limit = (uint32_t)strtoul(argv[6], NULL, 10);

    for (int n = 0; n < 256; n++) G_best_len[n] = 999;
    FILE *ef = fopen(etbl, "r");
    if (ef) {
        char line[256];
        while (fgets(line, sizeof(line), ef)) {
            if (line[0] == '#') continue;
            int n, L;
            if (sscanf(line, "%d %d", &n, &L) == 2 && n >= 0 && n < 256) G_best_len[n] = L;
        }
        fclose(ef);
    }

    FILE *af = fopen(alog, "r");
    if (!af) { fprintf(stderr, "Cannot open %s\n", alog); return 1; }
    char tag[32], prog[64];
    int d_new;
    while (fscanf(af, "%31s %d %63s", tag, &d_new, prog) == 3) {
        if (strcmp(tag, "STEP_ABORT") != 0) continue;
        if (G_count == G_cap) {
            G_cap = G_cap ? G_cap * 2 : 16384;
            G_items = realloc(G_items, G_cap * sizeof(AbortItem));
        }
        G_items[G_count].d_new = d_new;
        strncpy(G_items[G_count].prog, prog, 39);
        G_items[G_count].prog[39] = '\0';
        G_count++;
    }
    fclose(af);

    AuditCtx *ctxs = calloc(nt, sizeof(AuditCtx));
    pthread_t *th = calloc(nt, sizeof(pthread_t));
    for (int t = 0; t < nt; t++) {
        for (int n = 0; n < 256; n++) ctxs[t].imp_len[n] = G_best_len[n];
        pthread_create(&th[t], NULL, worker, &ctxs[t]);
    }
    uint64_t halted = 0, cycles = 0, invalid = 0, step_aborts = 0, tape_ovf = 0;
    uint32_t max_hs = 0;
    int best_imp_len[256];
    uint32_t best_imp_steps[256];
    char best_imp_prog[256][64];
    for (int n = 0; n < 256; n++) { best_imp_len[n] = G_best_len[n]; best_imp_prog[n][0] = '\0'; best_imp_steps[n] = 0; }
    for (int t = 0; t < nt; t++) {
        pthread_join(th[t], NULL);
        halted += ctxs[t].halted;
        cycles += ctxs[t].cycles;
        invalid += ctxs[t].invalid;
        step_aborts += ctxs[t].step_aborts;
        tape_ovf += ctxs[t].tape_ovf;
        if (ctxs[t].max_halt_steps > max_hs) max_hs = ctxs[t].max_halt_steps;
        for (int n = 0; n < 256; n++) {
            if (ctxs[t].imp_len[n] < best_imp_len[n]) {
                best_imp_len[n] = ctxs[t].imp_len[n];
                best_imp_steps[n] = ctxs[t].imp_steps[n];
                strcpy(best_imp_prog[n], ctxs[t].imp_prog[n]);
            }
        }
    }
    int n_imp = 0;
    for (int n = 0; n < 256; n++) if (best_imp_len[n] < G_best_len[n]) n_imp++;
    printf("# bf_audit file=%s total=%zu step_limit=%u halted=%llu cycles=%llu invalid=%llu still_step_abort=%llu tape_ovf=%llu max_halt_steps=%u improvements=%d\n",
           alog, G_count, G_step_limit, (unsigned long long)halted, (unsigned long long)cycles,
           (unsigned long long)invalid, (unsigned long long)step_aborts, (unsigned long long)tape_ovf,
           max_hs, n_imp);
    for (int n = 0; n < 256; n++) {
        if (best_imp_len[n] < G_best_len[n]) {
            printf("IMPROVE %d %d -> %d %s # steps=%u\n", n, G_best_len[n], best_imp_len[n], best_imp_prog[n], best_imp_steps[n]);
        }
    }
    return 0;
}
