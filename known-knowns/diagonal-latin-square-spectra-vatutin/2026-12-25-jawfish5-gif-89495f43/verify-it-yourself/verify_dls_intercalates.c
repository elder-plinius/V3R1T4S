/* verify_dls_intercalates.c - standalone verifier for the claim A307163(21) <= 7.
 *
 * Checks that the input file is an exact 21 x 21 grid of integers, every symbol in 0..20,
 * every row and every column a permutation of 0..20, the main diagonal and the
 * anti-diagonal each a permutation of 0..20 (a diagonal Latin square), and counts the
 * intercalates (2 x 2 Latin subsquares) by exhaustive enumeration of row pairs and column
 * pairs. By default it accepts only if the count is exactly 7 and strictly less than 11
 * (the live A307163 upper bound for n = 21 posted by E. I. Vatutin, as fetched on 2026-12-25).
 *
 * Usage: verify_dls_intercalates FILE [--expect K] [--bar B] [--dls-only]
 *   --expect K   require the intercalate count to be exactly K (default 7)
 *   --bar B      require the intercalate count to be strictly less than B (default 11)
 *   --dls-only   only check that the file is a diagonal Latin square and report its count
 * Exit status: 0 accepted, 1 mathematical rejection (a line starting "REJECT: "),
 *              2 usage error or unreadable file.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
#include <errno.h>

#define N 21
#define MAXTOK 4096

static int L[N][N];

static int reject(const char *msg) { printf("REJECT: %s\n", msg); return 1; }

int main(int argc, char **argv) {
    const char *path = NULL;
    long expect = 7, bar = 11;
    int dls_only = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--expect") == 0 && i + 1 < argc) expect = strtol(argv[++i], NULL, 10);
        else if (strcmp(argv[i], "--bar") == 0 && i + 1 < argc) bar = strtol(argv[++i], NULL, 10);
        else if (strcmp(argv[i], "--dls-only") == 0) dls_only = 1;
        else if (argv[i][0] == '-' && argv[i][1] == '-') { fprintf(stderr, "usage: %s FILE [--expect K] [--bar B] [--dls-only]\n", argv[0]); return 2; }
        else if (!path) path = argv[i];
        else { fprintf(stderr, "usage: %s FILE [--expect K] [--bar B] [--dls-only]\n", argv[0]); return 2; }
    }
    if (!path) { fprintf(stderr, "usage: %s FILE [--expect K] [--bar B] [--dls-only]\n", argv[0]); return 2; }
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open input file\n"); return 2; }

    /* read line by line so the grid shape is checked exactly */
    char line[65536];
    int rows = 0;
    char msg[160];
    while (fgets(line, sizeof line, f)) {
        /* skip lines that are empty or whitespace only */
        int blank = 1;
        for (char *p = line; *p; p++) if (!isspace((unsigned char)*p)) { blank = 0; break; }
        if (blank) continue;
        if (rows >= N) { fclose(f); snprintf(msg, sizeof msg, "expected %d rows, found more than %d", N, N); return reject(msg); }
        int cols = 0;
        char *p = line;
        while (*p) {
            while (*p && isspace((unsigned char)*p)) p++;
            if (!*p) break;
            char *end;
            errno = 0;
            long v = strtol(p, &end, 10);
            if (end == p) { fclose(f); snprintf(msg, sizeof msg, "non-integer token in row %d", rows); return reject(msg); }
            /* token must be an optionally signed decimal integer followed by space or end */
            for (char *q = p + (*p == '-' || *p == '+'); q < end; q++)
                if (!isdigit((unsigned char)*q)) { fclose(f); snprintf(msg, sizeof msg, "non-integer token in row %d", rows); return reject(msg); }
            if (*end && !isspace((unsigned char)*end)) { fclose(f); snprintf(msg, sizeof msg, "non-integer token in row %d", rows); return reject(msg); }
            if (cols >= N) { fclose(f); snprintf(msg, sizeof msg, "row %d has more than %d entries", rows, N); return reject(msg); }
            if (v < 0 || v >= N) { fclose(f); snprintf(msg, sizeof msg, "entry out of range at (%d,%d): %ld is not in 0..%d", rows, cols, v, N - 1); return reject(msg); }
            L[rows][cols++] = (int)v;
            p = end;
        }
        if (cols != N) { fclose(f); snprintf(msg, sizeof msg, "row %d has %d entries, expected %d", rows, cols, N); return reject(msg); }
        rows++;
    }
    fclose(f);
    if (rows != N) { snprintf(msg, sizeof msg, "expected %d rows, got %d", N, rows); return reject(msg); }

    for (int i = 0; i < N; i++) {
        int seen[N] = {0};
        for (int j = 0; j < N; j++) {
            if (seen[L[i][j]]) { snprintf(msg, sizeof msg, "row %d is not a permutation of 0..%d (repeats symbol %d)", i, N - 1, L[i][j]); return reject(msg); }
            seen[L[i][j]] = 1;
        }
    }
    for (int j = 0; j < N; j++) {
        int seen[N] = {0};
        for (int i = 0; i < N; i++) {
            if (seen[L[i][j]]) { snprintf(msg, sizeof msg, "column %d is not a permutation of 0..%d (repeats symbol %d)", j, N - 1, L[i][j]); return reject(msg); }
            seen[L[i][j]] = 1;
        }
    }
    {
        int seen[N] = {0};
        for (int i = 0; i < N; i++) {
            if (seen[L[i][i]]) { snprintf(msg, sizeof msg, "main diagonal is not a permutation of 0..%d (repeats symbol %d)", N - 1, L[i][i]); return reject(msg); }
            seen[L[i][i]] = 1;
        }
    }
    {
        int seen[N] = {0};
        for (int i = 0; i < N; i++) {
            if (seen[L[i][N - 1 - i]]) { snprintf(msg, sizeof msg, "anti-diagonal is not a permutation of 0..%d (repeats symbol %d)", N - 1, L[i][N - 1 - i]); return reject(msg); }
            seen[L[i][N - 1 - i]] = 1;
        }
    }

    long inter = 0;
    for (int r1 = 0; r1 < N; r1++)
        for (int r2 = r1 + 1; r2 < N; r2++)
            for (int c1 = 0; c1 < N; c1++)
                for (int c2 = c1 + 1; c2 < N; c2++)
                    if (L[r1][c1] == L[r2][c2] && L[r1][c2] == L[r2][c1] && L[r1][c1] != L[r1][c2]) inter++;

    printf("C verifier: n=%d grid=%dx%d symbols=0..%d rows=permutation columns=permutation main_diagonal=permutation anti_diagonal=permutation diagonal_latin_square=yes intercalates=%ld\n",
           N, N, N, N - 1, inter);
    if (dls_only) { printf("VALID DLS: intercalates=%ld\n", inter); return 0; }
    if (inter != expect) { snprintf(msg, sizeof msg, "intercalate count %ld does not equal expected %ld", inter, expect); return reject(msg); }
    if (!(inter < bar)) { snprintf(msg, sizeof msg, "intercalate count %ld is not strictly less than %ld", inter, bar); return reject(msg); }
    printf("ACCEPT: diagonal Latin square of order %d with %ld intercalates == %ld and %ld < %ld\n", N, inter, expect, inter, bar);
    return 0;
}
