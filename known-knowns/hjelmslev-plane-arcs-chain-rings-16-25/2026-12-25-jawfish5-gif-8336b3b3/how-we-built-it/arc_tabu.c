#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAXP 1024
#define MAXL 1024
#define MAXD 64

static int P, L, D;
static int line_pts[MAXL][MAXD];
static int pt_lines[MAXP][MAXD];
static int pt_deg[MAXP];

static uint8_t in_arc[MAXP];
static int cnt[MAXL];
static int over_gt[MAXP]; // #{l ni p : cnt[l] > N}
static int over_ge[MAXP]; // #{l ni p : cnt[l] >= N}
static int tabu_rem[MAXP];
static int tabu_add[MAXP];

static uint64_t rng_state = 88172645463325252ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    return rng_state = x;
}

static int N_lim;
static int energy;

static void add_pt(int p) {
    in_arc[p] = 1;
    int deg = pt_deg[p];
    for (int i = 0; i < deg; i++) {
        int l = pt_lines[p][i];
        int oldc = cnt[l];
        int newc = oldc + 1;
        cnt[l] = newc;
        if (newc > N_lim) energy++;
        if (oldc == N_lim - 1) {
            for (int j = 0; j < D; j++) over_ge[line_pts[l][j]]++;
        } else if (oldc == N_lim) {
            for (int j = 0; j < D; j++) over_gt[line_pts[l][j]]++;
        }
    }
}

static void rem_pt(int p) {
    in_arc[p] = 0;
    int deg = pt_deg[p];
    for (int i = 0; i < deg; i++) {
        int l = pt_lines[p][i];
        int oldc = cnt[l];
        int newc = oldc - 1;
        cnt[l] = newc;
        if (oldc > N_lim) energy--;
        if (oldc == N_lim) {
            for (int j = 0; j < D; j++) over_ge[line_pts[l][j]]--;
        } else if (oldc == N_lim + 1) {
            for (int j = 0; j < D; j++) over_gt[line_pts[l][j]]--;
        }
    }
}

static int verify_from_scratch(int k) {
    int c = 0;
    for (int p = 0; p < P; p++) c += in_arc[p];
    if (c != k) return 0;
    for (int l = 0; l < L; l++) {
        int lc = 0;
        for (int j = 0; j < D; j++) lc += in_arc[line_pts[l][j]];
        if (lc > N_lim) return 0;
    }
    return 1;
}

static void init_greedy(int k) {
    memset(in_arc, 0, sizeof(in_arc));
    memset(cnt, 0, sizeof(cnt));
    memset(over_gt, 0, sizeof(over_gt));
    memset(over_ge, 0, sizeof(over_ge));
    memset(tabu_rem, 0, sizeof(tabu_rem));
    memset(tabu_add, 0, sizeof(tabu_add));
    energy = 0;

    // Random greedy: pick points with minimal over_ge
    int perm[MAXP];
    for (int i = 0; i < P; i++) perm[i] = i;
    for (int i = P - 1; i > 0; i--) {
        int j = (int)(xorshift64() % (uint64_t)(i + 1));
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    for (int step = 0; step < k; step++) {
        int best_p = -1, best_val = 1000000;
        int ties = 0;
        for (int i = 0; i < P; i++) {
            int p = perm[i];
            if (in_arc[p]) continue;
            int v = over_ge[p];
            if (v < best_val) {
                best_val = v; best_p = p; ties = 1;
            } else if (v == best_val) {
                ties++;
                if ((int)(xorshift64() % (uint64_t)ties) == 0) best_p = p;
            }
        }
        add_pt(best_p);
    }
}

static void save_witness(const char *path, int k) {
    FILE *f = fopen(path, "w");
    if (!f) return;
    fprintf(f, "%d %d\n", k, N_lim);
    for (int p = 0; p < P; p++) {
        if (in_arc[p]) fprintf(f, "%d ", p);
    }
    fprintf(f, "\n");
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "Usage: %s <inc_file> <n> <target_k> <max_sec> <seed> [out_file]\n", argv[0]);
        return 1;
    }
    const char *inc_path = argv[1];
    N_lim = atoi(argv[2]);
    int k = atoi(argv[3]);
    double max_sec = atof(argv[4]);
    rng_state = (uint64_t)atoll(argv[5]) * 6364136223846793005ULL + 1442695040888963407ULL;
    const char *out_path = (argc >= 7) ? argv[6] : NULL;

    FILE *f = fopen(inc_path, "r");
    if (!f) { perror("fopen"); return 1; }
    if (fscanf(f, "%d %d %d", &P, &L, &D) != 3) return 1;
    memset(pt_deg, 0, sizeof(pt_deg));
    for (int l = 0; l < L; l++) {
        for (int j = 0; j < D; j++) {
            int p;
            if (fscanf(f, "%d", &p) != 1) return 1;
            line_pts[l][j] = p;
            pt_lines[p][pt_deg[p]++] = l;
        }
    }
    fclose(f);

    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    int best_k = k - 1;
    int restarts = 0;
    long long total_steps = 0;

    init_greedy(k);
    int best_E = energy;
    long long last_improv = 0;
    int step = 0;

    while (1) {
        if ((step & 4095) == 0) {
            clock_gettime(CLOCK_MONOTONIC, &t1);
            double elapsed = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
            if (elapsed >= max_sec) break;
        }

        if (energy == 0) {
            if (!verify_from_scratch(k)) {
                fprintf(stderr, "INTERNAL VERIFY FAIL at k=%d!\n", k);
                return 2;
            }
            best_k = k;
            clock_gettime(CLOCK_MONOTONIC, &t1);
            double elapsed = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
            printf("FOUND n=%d k=%d (t=%.3fs, steps=%lld, restarts=%d)\n", N_lim, k, elapsed, total_steps, restarts);
            fflush(stdout);
            if (out_path) save_witness(out_path, k);
            // Try k+1 immediately!
            k++;
            int best_q = -1, bv = 1000000, ties = 0;
            for (int q = 0; q < P; q++) {
                if (in_arc[q]) continue;
                int v = over_ge[q];
                if (v < bv) { bv = v; best_q = q; ties = 1; }
                else if (v == bv) { ties++; if ((int)(xorshift64() % (uint64_t)ties) == 0) best_q = q; }
            }
            if (best_q < 0) break;
            add_pt(best_q);
            best_E = energy;
            last_improv = total_steps;
            continue;
        }

        step++;
        total_steps++;

        // Restart if stuck for 120k steps
        if (total_steps - last_improv > 120000) {
            restarts++;
            init_greedy(k);
            best_E = energy;
            last_improv = total_steps;
            step = 0;
            continue;
        }

        // Choose p in S to remove (highest over_gt[p], respecting tabu unless aspiration)
        int best_p = -1, best_pg = -1, pties = 0;
        int noise = (int)(xorshift64() & 31);
        if (noise == 0) {
            // Random point with over_gt > 0
            int cnt_c = 0;
            for (int p = 0; p < P; p++) {
                if (in_arc[p] && over_gt[p] > 0) {
                    cnt_c++;
                    if ((int)(xorshift64() % (uint64_t)cnt_c) == 0) best_p = p;
                }
            }
        } else {
            for (int p = 0; p < P; p++) {
                if (!in_arc[p]) continue;
                int g = over_gt[p];
                if (g == 0) continue;
                if (tabu_rem[p] > step && energy - g > 0) continue;
                if (g > best_pg) { best_pg = g; best_p = p; pties = 1; }
                else if (g == best_pg) { pties++; if ((int)(xorshift64() % (uint64_t)pties) == 0) best_p = p; }
            }
        }
        if (best_p < 0) {
            // Fallback ignoring tabu
            for (int p = 0; p < P; p++) {
                if (!in_arc[p] || over_gt[p] == 0) continue;
                int g = over_gt[p];
                if (g > best_pg) { best_pg = g; best_p = p; pties = 1; }
                else if (g == best_pg) { pties++; if ((int)(xorshift64() % (uint64_t)pties) == 0) best_p = p; }
            }
        }

        rem_pt(best_p);

        // Choose q not in S (q != best_p) minimizing over_ge[q]
        int best_q = -1, best_qc = 1000000, qties = 0;
        for (int q = 0; q < P; q++) {
            if (in_arc[q] || q == best_p) continue;
            int c = over_ge[q];
            if (tabu_add[q] > step && energy + c >= best_E) continue;
            if (c < best_qc) { best_qc = c; best_q = q; qties = 1; }
            else if (c == best_qc) { qties++; if ((int)(xorshift64() % (uint64_t)qties) == 0) best_q = q; }
        }
        if (best_q < 0) {
            for (int q = 0; q < P; q++) {
                if (in_arc[q] || q == best_p) continue;
                int c = over_ge[q];
                if (c < best_qc) { best_qc = c; best_q = q; qties = 1; }
                else if (c == best_qc) { qties++; if ((int)(xorshift64() % (uint64_t)qties) == 0) best_q = q; }
            }
        }

        add_pt(best_q);
        int ten1 = 6 + (int)(xorshift64() % 13);
        int ten2 = 6 + (int)(xorshift64() % 13);
        tabu_add[best_p] = step + ten1;
        tabu_rem[best_q] = step + ten2;

        if (energy < best_E) {
            best_E = energy;
            last_improv = total_steps;
        }
    }

    printf("DONE n=%d best_k=%d (tried k=%d, best_E=%d, steps=%lld, restarts=%d)\n",
           N_lim, best_k, k, best_E, total_steps, restarts);
    return 0;
}
