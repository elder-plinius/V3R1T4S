/* check_1d.c — independent exhaustive checker for 1-D Gallai/Rado colourings.
 *
 * Usage: check_1d N cert 0,a,b [0,c,d ...]
 * A homothet of S={s0,s1,s2} is {base+k*s0, base+k*s1, base+k*s2}, k>=1,
 * inside {0,...,N-1}.  Certificate lines: "position [key...] colour".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s N cert shape...\n", argv[0]); return 2; }
    int N = atoi(argv[1]);
    const char *cert = argv[2];
    int ns = argc - 3;
    int (*S)[3] = malloc(sizeof(int) * 3 * ns);
    for (int i = 0; i < ns; i++) {
        if (sscanf(argv[3 + i], "%d,%d,%d", &S[i][0], &S[i][1], &S[i][2]) != 3) {
            fprintf(stderr, "bad shape %s\n", argv[3 + i]); return 2;
        }
    }
    int *col = malloc(sizeof(int) * N);
    for (int i = 0; i < N; i++) col[i] = -1;
    FILE *f = fopen(cert, "r");
    if (!f) { perror(cert); return 2; }
    char line[4096];
    while (fgets(line, sizeof line, f)) {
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
        col[idx] = c;
    }
    fclose(f);
    for (int i = 0; i < N; i++) if (col[i] < 0) { fprintf(stderr, "missing %d\n", i); return 2; }
    long long checked = 0, bad = 0;
    for (int i = 0; i < ns; i++) {
        int m = S[i][0];
        if (S[i][1] > m) m = S[i][1];
        if (S[i][2] > m) m = S[i][2];
        for (int k = 1; k < N; k++) {
            for (int base = 0; base + k * m < N; base++) {
                int a = base + k * S[i][0], b = base + k * S[i][1], c = base + k * S[i][2];
                checked++;
                if (col[a] == col[b] && col[a] == col[c]) {
                    bad++;
                    if (bad <= 5) printf("BAD shape %d,%d,%d base=%d k=%d colour=%d\n",
                                         S[i][0], S[i][1], S[i][2], base, k, col[a]);
                }
            }
        }
    }
    printf("window: %d\n", N);
    printf("homothets checked: %lld\n", checked);
    printf("monochromatic homothets: %lld\n", bad);
    printf("%s\n", bad ? "FAIL" : "PASS");
    return bad ? 1 : 0;
}
