/* check_gallai.c — independent exhaustive checker for a 4-colouring of
 * {0,...,N-1} with no monochromatic homothet of {0,1,3}.
 *
 * A homothet is {b, b+k, b+3k}, k >= 1, b+3k <= N-1.
 *
 * Build: cc -O2 -o check_gallai check_gallai.c
 * Usage: ./check_gallai N cert.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s N cert\n", argv[0]); return 2; }
    int N = atoi(argv[1]);
    int *col = malloc(sizeof(int) * N);
    for (int i = 0; i < N; i++) col[i] = -1;
    FILE *f = fopen(argv[2], "r");
    if (!f) { perror(argv[2]); return 2; }
    char line[4096];
    while (fgets(line, sizeof line, f)) {
        /* certificate line: index, then zero or more key fields, then colour */
        int v[64], k = 0;
        char *q = line;
        while (k < 64) {
            while (*q == ' ' || *q == '\t') q++;
            if (*q == '\n' || *q == 0) break;
            v[k++] = (int)strtol(q, &q, 10);
        }
        if (k < 2) continue;
        int idx = v[0], c = v[k - 1];
        if (idx < 0 || idx >= N) { fprintf(stderr, "bad index %d\n", idx); return 2; }
        if (col[idx] != -1) { fprintf(stderr, "duplicate index %d\n", idx); return 2; }
        col[idx] = c;
    }
    fclose(f);
    for (int i = 0; i < N; i++) if (col[i] < 0) { fprintf(stderr, "missing %d\n", i); return 2; }

    long long checked = 0, bad = 0;
    for (int k = 1; 3 * k < N; k++)
        for (int b = 0; b + 3 * k < N; b++) {
            checked++;
            if (col[b] == col[b + k] && col[b] == col[b + 3 * k]) {
                bad++;
                if (bad <= 5) printf("BAD b=%d k=%d colour=%d\n", b, k, col[b]);
            }
        }
    printf("window: %d\n", N);
    printf("homothets checked: %lld\n", checked);
    printf("monochromatic homothets: %lld\n", bad);
    printf("%s\n", bad ? "FAIL" : "PASS");
    return bad ? 1 : 0;
}
