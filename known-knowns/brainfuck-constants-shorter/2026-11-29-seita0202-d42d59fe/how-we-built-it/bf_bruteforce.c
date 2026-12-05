/*
 * bf_bruteforce.c — Naive unpruned exhaustive Brainfuck constants enumerator
 * Used for exact differential verification of bf_exact_v2.c at small L (L <= 9).
 * ZERO canonical pruning: enumerates EVERY syntactically balanced string over +-<>[]
 * of length 0..max_len.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define TAPE_MAX 256
#define STEP_LIMIT 100000

static const char OPS[6] = {'+', '-', '>', '<', '[', ']'};

static int max_len = 8;
static int wrapping = 1;
static int best_len[256];
static char best_prog[256][32];
static uint64_t total_tested = 0;
static uint64_t total_halted = 0;
static uint64_t total_aborts = 0;

static char buf[32];
static int jump_tbl[32];

static void eval_prog(int L) {
    total_tested++;
    int stack[32], sp = 0;
    for (int i = 0; i < L; i++) {
        if (buf[i] == '[') stack[sp++] = i;
        else if (buf[i] == ']') {
            int j = stack[--sp];
            jump_tbl[j] = i;
            jump_tbl[i] = j;
        }
    }
    uint8_t tape[TAPE_MAX];
    memset(tape, 0, sizeof(tape));
    int ptr = 0, ip = 0, steps = 0, cur_len = 0;
    uint32_t bp = 1, bl = 0;
    int tip = -1, tptr = -1, tlen = -1;
    uint8_t ttape[TAPE_MAX];
    while (ip < L) {
        if (steps >= STEP_LIMIT) {
            total_aborts++;
            return;
        }
        char op = buf[ip];
        if (op == '+') {
            if (!wrapping && tape[ptr] == 255) return;
            tape[ptr]++;
            if (ptr + 1 > cur_len) cur_len = ptr + 1;
        } else if (op == '-') {
            if (!wrapping && tape[ptr] == 0) return;
            tape[ptr]--;
            if (ptr + 1 > cur_len) cur_len = ptr + 1;
        } else if (op == '>') {
            ptr++;
            if (ptr >= TAPE_MAX) { total_aborts++; return; }
        } else if (op == '<') {
            if (ptr == 0) return;
            ptr--;
        } else if (op == '[') {
            if (tape[ptr] == 0) ip = jump_tbl[ip];
        } else if (op == ']') {
            if (tape[ptr] != 0) {
                while (cur_len > 0 && tape[cur_len - 1] == 0) cur_len--;
                if (ip == tip && ptr == tptr && cur_len == tlen &&
                    (cur_len == 0 || memcmp(tape, ttape, cur_len) == 0)) {
                    return;
                }
                if (bl == bp) {
                    tip = ip; tptr = ptr; tlen = cur_len;
                    if (cur_len > 0) memcpy(ttape, tape, cur_len);
                    bp <<= 1; bl = 0;
                }
                bl++;
                ip = jump_tbl[ip];
            }
        }
        ip++;
        steps++;
    }
    total_halted++;
    int v = tape[ptr];
    if (L < best_len[v]) {
        best_len[v] = L;
        memcpy(best_prog[v], buf, L);
        best_prog[v][L] = '\0';
    }
}

static void dfs(int pos, int L, int depth) {
    if (pos == L) {
        if (depth == 0) eval_prog(L);
        return;
    }
    int rem = L - pos;
    if (depth > rem) return;
    for (int c = 0; c < 6; c++) {
        if (c == 4 && depth + 1 > rem - 1) continue;
        if (c == 5 && depth == 0) continue;
        buf[pos] = OPS[c];
        dfs(pos + 1, L, depth + (c == 4 ? 1 : (c == 5 ? -1 : 0)));
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <max_len> <wrap|nonwrap>\n", argv[0]);
        return 1;
    }
    max_len = atoi(argv[1]);
    wrapping = (strcmp(argv[2], "wrap") == 0);
    for (int i = 0; i < 256; i++) best_len[i] = 999;
    best_len[0] = 0;
    best_prog[0][0] = '\0';

    for (int L = 1; L <= max_len; L++) {
        dfs(0, L, 0);
    }
    printf("# bf_bruteforce max_len=%d mode=%s tested=%llu halted=%llu aborts=%llu\n",
           max_len, wrapping ? "wrapping" : "non-wrapping",
           (unsigned long long)total_tested, (unsigned long long)total_halted,
           (unsigned long long)total_aborts);
    for (int n = 0; n < 256; n++) {
        if (best_len[n] <= max_len) {
            printf("%d %d %s\n", n, best_len[n], best_prog[n]);
        }
    }
    return 0;
}
