/* Exact halting decision for capped programs, run 2026-12-09-0717.
 *
 * Same semantics as enum_sound.c: 8-bit cells, unbounded right tape as a sliding 4096-cell window with a
 * base offset, pointer never left of origin, no tape cap.
 *
 * Decision: Brent cycle detection on the exact configuration (pc, pointer, full window) compared with
 * memcmp, so there are no false positives and no hashing shortcut. On a window slide the tortoise state is
 * resynced (its window no longer exists), which can only delay detection, never cause a wrong verdict.
 *
 * Reads one program per line on stdin.
 * usage: ./exact_t wrap|nowrap STEPCAP < programs.txt > verdicts.txt
 * output: HALT <value> <len> <steps> <prog> | LOOP <steps> <prog> | UNRES <steps> <prog> | ILLEGAL 0 <prog>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define WINDOW 4096
#define SHIFT  2048

static int mode, L;
static char prog[512];
static int mt[512];
static long base;

typedef struct { unsigned char t[WINDOW]; int pc, p; } St;
static St cur;

static void slide(St *s)
{
    memmove(s->t, s->t + SHIFT, WINDOW - SHIFT);
    memset(s->t + (WINDOW - SHIFT), 0, SHIFT);
    s->p -= SHIFT;
}

static int build(void)
{
    int stk[512], sp = 0;
    memset(mt, 0, sizeof mt);
    for (int i = 0; i < L; i++) {
        if (prog[i] == '[') stk[sp++] = i;
        else if (prog[i] == ']') { if (!sp) return 0; int j = stk[--sp]; mt[i] = j; mt[j] = i; }
        else if (!strchr("+-<>", prog[i])) return 0;
    }
    return sp == 0;
}

/* 1 running, 0 illegal, 2 halted */
static int step(St *s)
{
    if (s->pc >= L) return 2;
    char c = prog[s->pc];
    if (c == '[') { if (s->t[s->p] == 0) s->pc = mt[s->pc]; s->pc++; return 1; }
    if (c == ']') { if (s->t[s->p] != 0) s->pc = mt[s->pc]; s->pc++; return 1; }
    if (c == '+') { if (mode == 1 && s->t[s->p] == 255) return 0; s->t[s->p] = (unsigned char)(s->t[s->p] + 1); s->pc++; return 1; }
    if (c == '-') { if (mode == 1 && s->t[s->p] == 0) return 0; s->t[s->p] = (unsigned char)(s->t[s->p] - 1); s->pc++; return 1; }
    if (c == '>') { if (s->p + 1 >= WINDOW) { slide(s); base += SHIFT; } s->p++; s->pc++; return 1; }
    if (c == '<') { if (s->p == 0) return 0; s->p--; s->pc++; return 1; }
    return 0;
}

int main(int argc, char **argv)
{
    if (argc < 3) { fprintf(stderr, "usage: exact_t wrap|nowrap STEPCAP < programs\n"); return 2; }
    mode = strcmp(argv[1], "nowrap") == 0;
    long cap = atol(argv[2]);
    char line[1024];
    long nprog = 0, nh = 0, nl = 0, nu = 0, ni = 0, best = 0;
    static St tort;

    while (fgets(line, sizeof line, stdin)) {
        size_t l = strlen(line);
        while (l && (line[l-1] == '\n' || line[l-1] == '\r')) line[--l] = 0;
        if (!l) continue;
        strncpy(prog, line, sizeof prog - 1); prog[sizeof prog - 1] = 0;
        L = (int)strlen(prog);
        nprog++;
        if (!build()) { printf("ILLEGAL 0 %s\n", prog); ni++; continue; }

        memset(&cur, 0, sizeof cur); base = 0;
        long power = 1, lam = 1, steps = 1;
        St tor = cur;                      /* tortoise: initial state */
        int r = step(&cur);                /* hare: state after one step */
        int status = 1;
        if (r == 0) status = -1; else if (r == 2) status = 0;

        while (status == 1) {
            if (cur.pc == tor.pc && cur.p == tor.p && memcmp(cur.t, tor.t, WINDOW) == 0) { status = -4; break; }
            if (power == lam) { memcpy(&tor, &cur, sizeof (St)); power *= 2; lam = 0; }
            r = step(&cur);
            steps++;
            if (r == 0) { status = -1; break; }
            if (r == 2) { status = 0; break; }
            lam++;
            if (steps > cap) { status = -3; break; }
        }
        if (status == 0) { printf("HALT %d %d %ld %s\n", cur.t[cur.p], L, steps, prog); nh++; if (steps > best) best = steps; }
        else if (status == -4) { printf("LOOP %ld %s\n", steps, prog); nl++; }
        else if (status == -3) { printf("UNRES %ld %s\n", steps, prog); nu++; }
        else { printf("ILLEGAL 0 %s\n", prog); ni++; }
    }
    fprintf(stderr, "programs %ld halt %ld loop %ld unres %ld illegal %ld best_steps %ld\n", nprog, nh, nl, nu, ni, best);
    return 0;
}
