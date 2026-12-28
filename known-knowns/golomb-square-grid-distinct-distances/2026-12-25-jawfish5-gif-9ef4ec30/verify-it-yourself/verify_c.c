#define _POSIX_C_SOURCE 200809L
/* Independent standalone C11 exact integer verifier for
 * golomb-square-grid-distinct-distances (OEIS A193838).
 *
 * Usage: verify_c FILE N K U [--geometry-only]
 *
 * FILE holds one point per line, two decimal integers x y separated by whitespace.
 * Checks, with exact 64-bit integers only (no floating point anywhere):
 *   - the file parses as integer pairs;
 *   - exactly N points are listed;
 *   - the points are pairwise distinct;
 *   - the points are in canonical position: min x = 0 and min y = 0;
 *   - every coordinate lies in {0, ..., K-1};
 *   - the translated bounding box satisfies max(x)-min(x)+1 <= K and max(y)-min(y)+1 <= K;
 *   - all C(N,2) squared Euclidean distances are pairwise distinct;
 *   - K is strictly less than U, the live best known upper bound for A193838(N)
 *     (skipped only with --geometry-only, used for calibration baselines).
 * Exit status: 0 = accepted, 1 = mathematical rejection, 2 = usage or input error.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
#include <errno.h>

#define MAXPTS 4096

static long long px[MAXPTS], py[MAXPTS];

static void usage_error(const char *msg) {
    printf("ERROR: %s\n", msg);
    printf("usage: verify_c FILE N K U [--geometry-only]\n");
    exit(2);
}

static int parse_ll(const char *s, long long *out) {
    char *end = NULL;
    errno = 0;
    if (*s == '\0') return 0;
    long long v = strtoll(s, &end, 10);
    if (errno != 0 || end == s || *end != '\0') return 0;
    const char *b = s;
    if (*b == '+' || *b == '-') b++;
    if (*b == '\0') return 0;
    for (; *b; b++) if (!isdigit((unsigned char)*b)) return 0;
    *out = v;
    return 1;
}

int main(int argc, char **argv) {
    int geometry_only = 0;
    if (argc == 6 && strcmp(argv[5], "--geometry-only") == 0) {
        geometry_only = 1;
        argc = 5;
    }
    if (argc != 5) usage_error("expected 4 positional arguments");
    long long n, k, u;
    if (!parse_ll(argv[2], &n) || !parse_ll(argv[3], &k) || !parse_ll(argv[4], &u))
        usage_error("N, K and U must be integers");
    if (n < 2 || k < 1 || u < 1 || n > MAXPTS) usage_error("need 2 <= N <= 4096, K >= 1, U >= 1");

    FILE *f = fopen(argv[1], "r");
    if (!f) usage_error("cannot open input file");
    char line[1024];
    long long m = 0;
    long long lineno = 0;
    while (fgets(line, sizeof line, f)) {
        lineno++;
        if (!strchr(line, '\n') && !feof(f)) {
            /* long line: check the rest is only newline */
            int ch, only_nl = 1;
            while ((ch = fgetc(f)) != EOF && ch != '\n') if (!isspace(ch)) only_nl = 0;
            if (!only_nl) { fclose(f); usage_error("input line too long"); }
        }
        char *save = NULL;
        char *t1 = strtok_r(line, " \t\r\n\v\f", &save);
        if (!t1) continue;
        char *t2 = strtok_r(NULL, " \t\r\n\v\f", &save);
        char *t3 = strtok_r(NULL, " \t\r\n\v\f", &save);
        if (!t2 || t3) {
            fclose(f);
            fprintf(stdout, "ERROR: line %lld does not contain exactly two integers\n", lineno);
            printf("usage: verify_c FILE N K U [--geometry-only]\n");
            return 2;
        }
        long long x, y;
        if (!parse_ll(t1, &x) || !parse_ll(t2, &y)) {
            fclose(f);
            printf("ERROR: line %lld contains a token that is not a decimal integer\n", lineno);
            printf("usage: verify_c FILE N K U [--geometry-only]\n");
            return 2;
        }
        if (x > 1000000000LL || x < -1000000000LL || y > 1000000000LL || y < -1000000000LL) {
            fclose(f);
            usage_error("coordinate magnitude too large");
        }
        if (m >= MAXPTS) { fclose(f); usage_error("too many points"); }
        px[m] = x;
        py[m] = y;
        m++;
    }
    fclose(f);

    if (m != n) {
        printf("REJECT: wrong point count: file lists %lld points, expected n = %lld\n", m, n);
        return 1;
    }
    for (long long i = 0; i < m; i++) {
        for (long long j = 0; j < i; j++) {
            if (px[i] == px[j] && py[i] == py[j]) {
                printf("REJECT: duplicate point: (%lld, %lld) appears on point %lld and point %lld\n",
                       px[i], py[i], j + 1, i + 1);
                return 1;
            }
        }
    }
    long long minx = px[0], miny = py[0], maxx = px[0], maxy = py[0];
    for (long long i = 1; i < m; i++) {
        if (px[i] < minx) minx = px[i];
        if (py[i] < miny) miny = py[i];
        if (px[i] > maxx) maxx = px[i];
        if (py[i] > maxy) maxy = py[i];
    }
    if (minx != 0 || miny != 0) {
        printf("REJECT: not canonical: min x = %lld, min y = %lld, expected min x = 0 and min y = 0\n", minx, miny);
        return 1;
    }
    for (long long i = 0; i < m; i++) {
        if (!(px[i] >= 0 && px[i] <= k - 1 && py[i] >= 0 && py[i] <= k - 1)) {
            printf("REJECT: out-of-bounds coordinate: point %lld (%lld, %lld) is outside {0, ..., %lld}^2 for k = %lld\n",
                   i + 1, px[i], py[i], k - 1, k);
            return 1;
        }
    }
    long long bx = maxx - minx + 1, by = maxy - miny + 1;
    if (bx > k || by > k) {
        printf("REJECT: bounding box %lld x %lld does not fit in a %lld x %lld grid\n", bx, by, k, k);
        return 1;
    }

    /* squared distances: insertion into a sorted array is unnecessary; compare all pairs of pairs
     * through a direct scan keyed by first occurrence, using a simple list of seen distances. */
    static long long dist[MAXPTS * (MAXPTS - 1) / 2];
    static long long di[MAXPTS * (MAXPTS - 1) / 2];
    static long long dj[MAXPTS * (MAXPTS - 1) / 2];
    long long pairs = 0;
    for (long long i = 0; i < m; i++) {
        for (long long j = i + 1; j < m; j++) {
            long long dx = px[i] - px[j];
            long long dy = py[i] - py[j];
            long long d = dx * dx + dy * dy;
            for (long long q = 0; q < pairs; q++) {
                if (dist[q] == d) {
                    printf("REJECT: duplicate squared distance: d^2 = %lld occurs for points %lld and %lld and for points %lld and %lld\n",
                           d, di[q] + 1, dj[q] + 1, i + 1, j + 1);
                    return 1;
                }
            }
            dist[pairs] = d;
            di[pairs] = i;
            dj[pairs] = j;
            pairs++;
        }
    }
    if (pairs != n * (n - 1) / 2) {
        printf("REJECT: pair count %lld differs from C(n,2) = %lld\n", pairs, n * (n - 1) / 2);
        return 1;
    }
    if (geometry_only) {
        printf("ACCEPT (geometry only): %lld distinct integer points in canonical position, bounding box %lld x %lld fits in a %lld x %lld grid, all %lld squared distances pairwise distinct; bound comparison skipped\n",
               m, bx, by, k, k, pairs);
        return 0;
    }
    if (!(k < u)) {
        printf("REJECT: k = %lld is not strictly less than the live upper bound U = %lld\n", k, u);
        return 1;
    }
    printf("ACCEPT: A193838(%lld) <= %lld: %lld distinct integer points in canonical position, bounding box %lld x %lld fits in a %lld x %lld grid, all %lld squared distances pairwise distinct, and k = %lld < live upper bound U = %lld\n",
           n, k, m, bx, by, k, k, pairs, k, u);
    return 0;
}
