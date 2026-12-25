/* Standalone C verifier for one arc cell of a projective Hjelmslev plane.
 *
 * Usage: verify_arc FILE
 *
 * This copy checks one cell only: m_23(Z25) >= 567.
 * It builds the ring from its definition (procedurally, from the field arithmetic),
 * checks the ring axioms, enumerates the canonical points and lines of PHG(2,R),
 * checks every input point (range, free, canonical right-module representative,
 * distinct), and counts the arc points on every line with a . x == 0.
 *
 * Exit status: 0 accepted, 1 mathematical rejection (a line starting with "REJECT: "),
 * 2 usage error or unreadable file.
 *
 * Build: gcc -O2 -Wall -Wextra verify_arc.c -o verify_arc
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define RING "Z25"
#define N_LIM 23
#define K_CLAIM 567
#define LIVE_LB 565
#define LIVE_UB 585
#define TABLE "Table 6"

#define MAXE 25
#define MAXP 800
#define MAXK 800

static int Q, M;              /* residue field size, ring size */
static int ADD[MAXE][MAXE], MUL[MAXE][MAXE], UNIT[MAXE];
static int PTS[MAXP][3], NP;

static int reject(const char *msg) {
    printf("REJECT: %s\n", msg);
    return 1;
}

/* ---------- residue fields ---------- */
/* F4 coded 0,1,2 = w, 3 = w+1, with w^2 = w + 1 */
static int f4_mul(int a, int b) {
    int a0 = a & 1, a1 = a >> 1, b0 = b & 1, b1 = b >> 1;
    int c0 = (a0 & b0) ^ (a1 & b1);
    int c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1);
    return c0 | (c1 << 1);
}

static void build_ring(void) {
    int x, y;
    if (strcmp(RING, "S4") == 0 || strcmp(RING, "T4") == 0) {
        int skew = strcmp(RING, "T4") == 0;
        Q = 4; M = 16;
        for (x = 0; x < 16; x++) {
            int a = x & 3, b = x >> 2;
            for (y = 0; y < 16; y++) {
                int c = y & 3, d = y >> 2;
                int sig_c = skew ? f4_mul(c, c) : c;
                ADD[x][y] = (a ^ c) | ((b ^ d) << 2);
                MUL[x][y] = f4_mul(a, c) | ((f4_mul(a, d) ^ f4_mul(b, sig_c)) << 2);
            }
        }
    } else if (strcmp(RING, "Z25") == 0) {
        Q = 5; M = 25;
        for (x = 0; x < 25; x++)
            for (y = 0; y < 25; y++) {
                ADD[x][y] = (x + y) % 25;
                MUL[x][y] = (x * y) % 25;
            }
    } else if (strcmp(RING, "S5") == 0) {
        Q = 5; M = 25;
        for (x = 0; x < 25; x++) {
            int a = x % 5, b = x / 5;
            for (y = 0; y < 25; y++) {
                int c = y % 5, d = y / 5;
                ADD[x][y] = (a + c) % 5 + 5 * ((b + d) % 5);
                MUL[x][y] = (a * c) % 5 + 5 * ((a * d + b * c) % 5);
            }
        }
    } else {
        fprintf(stderr, "internal error: unknown ring\n");
        exit(2);
    }
}

/* returns NULL if all axioms hold, else a reason */
static const char *check_ring(int *nunits, int *nrad, int *comm) {
    int a, b, c, i;
    for (a = 0; a < M; a++) {
        if (ADD[0][a] != a || ADD[a][0] != a) return "0 is not an additive identity";
        if (MUL[1][a] != a || MUL[a][1] != a) return "1 is not a multiplicative identity";
        if (MUL[0][a] != 0 || MUL[a][0] != 0) return "0 is not absorbing";
        {
            int inv = 0;
            for (b = 0; b < M; b++) if (ADD[a][b] == 0) inv = 1;
            if (!inv) return "an element has no additive inverse";
        }
        for (b = 0; b < M; b++) {
            if (ADD[a][b] != ADD[b][a]) return "addition is not commutative";
            for (c = 0; c < M; c++) {
                if (ADD[ADD[a][b]][c] != ADD[a][ADD[b][c]]) return "addition is not associative";
                if (MUL[MUL[a][b]][c] != MUL[a][MUL[b][c]]) return "multiplication is not associative";
                if (MUL[a][ADD[b][c]] != ADD[MUL[a][b]][MUL[a][c]]) return "left distributivity fails";
                if (MUL[ADD[a][b]][c] != ADD[MUL[a][c]][MUL[b][c]]) return "right distributivity fails";
            }
        }
    }
    *nunits = 0;
    for (a = 0; a < M; a++) {
        int two = 0, left = 0, right = 0;
        for (b = 0; b < M; b++) {
            if (MUL[a][b] == 1 && MUL[b][a] == 1) two = 1;
            if (MUL[b][a] == 1) left = 1;
            if (MUL[a][b] == 1) right = 1;
        }
        UNIT[a] = two;
        if (two) (*nunits)++;
        if (left != two || right != two) return "one-sided units differ from two-sided units";
    }
    if (*nunits != Q * Q - Q) return "wrong number of units";
    *nrad = M - *nunits;
    if (*nrad != Q) return "wrong radical size";
    for (a = 0; a < M; a++) {
        if (UNIT[a]) continue;
        for (b = 0; b < M; b++) {
            if (!UNIT[b] && MUL[a][b] != 0) return "radical squared is not zero";
            if (!UNIT[b] && UNIT[ADD[a][b]]) return "non-units not closed under addition";
            if (UNIT[MUL[a][b]] || UNIT[MUL[b][a]]) return "non-units are not an ideal";
        }
    }
    /* residue classes modulo the radical: expect Q of them */
    {
        int seen[MAXE] = {0}, classes = 0;
        for (a = 0; a < M; a++) {
            if (seen[a]) continue;
            classes++;
            for (b = 0; b < M; b++)
                if (!UNIT[b]) seen[ADD[a][b]] = 1;
        }
        if (classes != Q) return "residue ring does not have q elements";
    }
    *comm = 1;
    for (a = 0; a < M; a++)
        for (i = 0; i < M; i++)
            if (MUL[a][i] != MUL[i][a]) *comm = 0;
    return NULL;
}

static int leftmost_unit(const int *p) {
    int i;
    for (i = 0; i < 3; i++)
        if (p[i] >= 0 && p[i] < M && UNIT[p[i]]) return i;
    return -1;
}

static void enumerate_canonical(void) {
    int x0, x1, x2;
    NP = 0;
    for (x0 = 0; x0 < M; x0++)
        for (x1 = 0; x1 < M; x1++)
            for (x2 = 0; x2 < M; x2++) {
                int p[3];
                int i;
                p[0] = x0; p[1] = x1; p[2] = x2;
                i = leftmost_unit(p);
                if (i >= 0 && p[i] == 1) {
                    PTS[NP][0] = x0; PTS[NP][1] = x1; PTS[NP][2] = x2; NP++;
                }
            }
}

static int dot(const int *a, const int *x) {
    return ADD[ADD[MUL[a[0]][x[0]]][MUL[a[1]][x[1]]]][MUL[a[2]][x[2]]];
}

/* ---------- input ---------- */
static char *trim(char *s) {
    char *e;
    while (*s && isspace((unsigned char)*s)) s++;
    e = s + strlen(s);
    while (e > s && isspace((unsigned char)e[-1])) *--e = '\0';
    return s;
}

static int is_uint(const char *t) {
    if (!*t) return 0;
    for (; *t; t++) if (!isdigit((unsigned char)*t)) return 0;
    return 1;
}

int main(int argc, char **argv) {
    FILE *f;
    char buf[1024], msg[512];
    int nunits = 0, nrad = 0, comm = 0;
    const char *why;
    int i, j, l;
    int arc[MAXK][3], arcline[MAXK], k = 0;
    int header_seen = 0, header_k = -1;
    int lineno = 0;
    int parse_bad = 0;
    char parse_msg[512] = "";
    int max_on_line = 0, worst = -1;
    int spectrum[MAXK + 1];
    int expect_pl, line_size;

    if (argc != 2) {
        fprintf(stderr, "usage: verify_arc FILE\n");
        return 2;
    }
    f = fopen(argv[1], "r");
    if (!f) {
        fprintf(stderr, "usage: cannot read %s\n", argv[1]);
        return 2;
    }

    build_ring();
    why = check_ring(&nunits, &nrad, &comm);
    if (why) {
        fclose(f);
        snprintf(msg, sizeof msg, "ring axiom check failed for %s: %s", RING, why);
        return reject(msg);
    }
    printf("C verifier: ring %s built from its definition; ring axioms OK: addition abelian group, multiplication associative, "
           "both distributive laws, identity 1, units=%d == q^2-q=%d, radical=%d elements with radical^2=0, residue field of size %d, commutative=%s\n",
           RING, nunits, Q * Q - Q, nrad, Q, comm ? "yes" : "no");
    if (strcmp(RING, "T4") == 0)
        printf("C verifier: T4 left/right multiplication: X*w = %d, w*X = %d (points are free rank-1 right submodules, "
               "scaled on the right; lines are given by left coefficient rows)\n", MUL[4][2], MUL[2][4]);

    enumerate_canonical();
    expect_pl = Q * Q * (Q * Q + Q + 1);
    line_size = Q * (Q + 1);
    if (NP != expect_pl) {
        fclose(f);
        snprintf(msg, sizeof msg, "enumerated %d canonical points, expected %d", NP, expect_pl);
        return reject(msg);
    }
    for (l = 0; l < NP; l++) {
        int c = 0;
        for (i = 0; i < NP; i++) if (dot(PTS[l], PTS[i]) == 0) c++;
        if (c != line_size) {
            fclose(f);
            snprintf(msg, sizeof msg, "a line contains %d points, expected %d", c, line_size);
            return reject(msg);
        }
    }
    printf("C verifier: PHG(2,%s): canonical points=%d, lines=%d, each line has %d points\n", RING, NP, NP, line_size);

    while (fgets(buf, sizeof buf, f)) {
        char *s;
        size_t len = strlen(buf);
        lineno++;
        if (len > 0 && buf[len - 1] != '\n' && !feof(f)) {
            int ch;
            while ((ch = fgetc(f)) != EOF && ch != '\n') { }
            if (!parse_bad) {
                parse_bad = 1;
                snprintf(parse_msg, sizeof parse_msg, "malformed line %d: line too long", lineno);
            }
            continue;
        }
        s = trim(buf);
        if (*s == '\0') continue;
        if (*s == '#') {
            char t[6][128];
            int nt = 0;
            char *p = s;
            if (header_seen || k > 0) {
                if (!parse_bad) { parse_bad = 1; snprintf(parse_msg, sizeof parse_msg, "malformed line %d: unexpected comment line", lineno); }
                continue;
            }
            header_seen = 1;
            while (*p && nt < 6) {
                int n = 0;
                while (*p && !isspace((unsigned char)*p) && n < 127) t[nt][n++] = *p++;
                t[nt][n] = '\0';
                while (*p && !isspace((unsigned char)*p)) p++;
                nt++;
                while (*p && isspace((unsigned char)*p)) p++;
            }
            {
                char w1[64], w2[64], w4[64], w5[64];
                snprintf(w1, sizeof w1, "ring=%s", RING);
                snprintf(w2, sizeof w2, "n=%d", N_LIM);
                snprintf(w4, sizeof w4, "live_LB=%d", LIVE_LB);
                snprintf(w5, sizeof w5, "live_UB=%d", LIVE_UB);
                if (*p != '\0' || nt != 6 || strcmp(t[0], "#") != 0 || strcmp(t[1], w1) != 0 || strcmp(t[2], w2) != 0
                    || strncmp(t[3], "k=", 2) != 0 || strcmp(t[4], w4) != 0 || strcmp(t[5], w5) != 0) {
                    if (!parse_bad) {
                        parse_bad = 1;
                        snprintf(parse_msg, sizeof parse_msg, "malformed line %d: header must be '# ring=%s n=%d k=<k> live_LB=%d live_UB=%d'",
                                 lineno, RING, N_LIM, LIVE_LB, LIVE_UB);
                    }
                    continue;
                }
                if (!is_uint(t[3] + 2)) {
                    if (!parse_bad) { parse_bad = 1; snprintf(parse_msg, sizeof parse_msg, "malformed line %d: header k is not a non-negative integer", lineno); }
                    continue;
                }
                header_k = atoi(t[3] + 2);
            }
            continue;
        }
        {
            char *tok[4];
            int nt = 0;
            char *p = s;
            int vals[3];
            int bad = 0;
            while (*p) {
                if (nt < 4) tok[nt] = p;
                nt++;
                while (*p && !isspace((unsigned char)*p)) p++;
                if (*p) { *p++ = '\0'; while (*p && isspace((unsigned char)*p)) p++; }
            }
            if (nt != 3) bad = 1;
            else for (i = 0; i < 3; i++) if (!is_uint(tok[i]) || strlen(tok[i]) > 9) bad = 1;
            if (bad) {
                if (!parse_bad) {
                    parse_bad = 1;
                    snprintf(parse_msg, sizeof parse_msg, "malformed line %d: expected three non-negative integers", lineno);
                }
                continue;
            }
            for (i = 0; i < 3; i++) vals[i] = atoi(tok[i]);
            if (k >= MAXK) {
                if (!parse_bad) { parse_bad = 1; snprintf(parse_msg, sizeof parse_msg, "malformed line %d: too many points", lineno); }
                continue;
            }
            arc[k][0] = vals[0]; arc[k][1] = vals[1]; arc[k][2] = vals[2];
            arcline[k] = lineno;
            k++;
        }
    }
    fclose(f);
    if (!header_seen && !parse_bad) {
        parse_bad = 1;
        snprintf(parse_msg, sizeof parse_msg, "malformed file: missing header line '# ring=%s n=%d k=<k> live_LB=%d live_UB=%d'", RING, N_LIM, LIVE_LB, LIVE_UB);
    }
    if (parse_bad) return reject(parse_msg);

    for (i = 0; i < k; i++) {
        int li;
        for (j = 0; j < 3; j++) {
            if (arc[i][j] >= M) {
                snprintf(msg, sizeof msg, "ring element out of range at line %d: %d is not in 0..%d", arcline[i], arc[i][j], M - 1);
                return reject(msg);
            }
        }
        li = leftmost_unit(arc[i]);
        if (li < 0) {
            snprintf(msg, sizeof msg, "point at line %d is not a free point: (%d %d %d) has no unit coordinate", arcline[i], arc[i][0], arc[i][1], arc[i][2]);
            return reject(msg);
        }
        if (arc[i][li] != 1) {
            snprintf(msg, sizeof msg, "point at line %d is not canonical: (%d %d %d), leftmost unit coordinate is %d, not 1",
                     arcline[i], arc[i][0], arc[i][1], arc[i][2], arc[i][li]);
            return reject(msg);
        }
        for (j = 0; j < i; j++) {
            if (arc[j][0] == arc[i][0] && arc[j][1] == arc[i][1] && arc[j][2] == arc[i][2]) {
                snprintf(msg, sizeof msg, "duplicate point at line %d: (%d %d %d) already appears at line %d",
                         arcline[i], arc[i][0], arc[i][1], arc[i][2], arcline[j]);
                return reject(msg);
            }
        }
    }
    if (header_k != k) {
        snprintf(msg, sizeof msg, "header k=%d does not equal the number of listed points %d", header_k, k);
        return reject(msg);
    }

    memset(spectrum, 0, sizeof spectrum);
    for (l = 0; l < NP; l++) {
        int c = 0;
        for (i = 0; i < k; i++) if (dot(PTS[l], arc[i]) == 0) c++;
        spectrum[c]++;
        if (c > max_on_line) { max_on_line = c; worst = l; }
    }
    printf("C verifier: listed points=%d, all canonical and distinct; incidence checked over all %d lines; max_on_line=%d; line spectrum {",
           k, NP, max_on_line);
    {
        int first = 1;
        for (i = 0; i <= k; i++) {
            if (spectrum[i]) {
                printf("%s%d: %d", first ? "" : ", ", i, spectrum[i]);
                first = 0;
            }
        }
    }
    printf("}\n");
    if (max_on_line > N_LIM) {
        snprintf(msg, sizeof msg, "max_on_line %d exceeds n=%d (line (%d %d %d) contains %d arc points)",
                 max_on_line, N_LIM, PTS[worst][0], PTS[worst][1], PTS[worst][2], max_on_line);
        return reject(msg);
    }
    if (k > LIVE_UB) {
        snprintf(msg, sizeof msg, "arc size k=%d exceeds the published upper bound %d", k, LIVE_UB);
        return reject(msg);
    }
    if (!(k > LIVE_LB)) {
        snprintf(msg, sizeof msg, "arc size k=%d is not strictly greater than the live lower bound %d", k, LIVE_LB);
        return reject(msg);
    }
    if (k != K_CLAIM) {
        snprintf(msg, sizeof msg, "arc size k=%d does not equal the claimed size %d", k, K_CLAIM);
        return reject(msg);
    }
    printf("ACCEPT: (%d,%d)-arc of PHG(2,%s): %d distinct canonical points, max_on_line=%d <= %d over all %d lines, "
           "and k=%d > %d (live lower bound, arXiv:2409.02099 %s)\n",
           k, N_LIM, RING, k, max_on_line, N_LIM, NP, k, LIVE_LB, TABLE);
    return 0;
}
