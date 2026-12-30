#!/usr/bin/env python3
"""
Standalone checker for Square-Grid Lattice Gas Exact OEIS Counts (dated 2026-10-29 p1 + verified Row 28 tables).
Verifies:
1. Reproduction of McKay (2024) A054759(1..14) against object/b054759.txt and independent C99 modular verification
   of all 16 terms A054759(1..16) mod 2147483647 (Mersenne 2^31 - 1), plus Lieb's constant entropy convergence.
   Integer terms are verified independently of elapsed time (time_sec).
2. Exact 2-prime broken-profile DP verification of every reported entry in A089980(28, 1..20)
   (reproducing Liang Kai's July 2025 b-file) and A210662(28, 1..18) (partial row 28).
3. Regression checks: adding 1 ms to the first runtime still passes, while incrementing a(15), a(16),
   A089980(28, 4), or A210662(28, 4) by 1 fails.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

EXPECTED_B054759_HASH = "26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada"
PRIMES = (2147483647, 2147483629)

C_DP_VERIFIER = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>

#define ICE_MOD 2147483647ULL

static inline uint64_t mod_m31(uint64_t x) {
    uint64_t r = (x & ICE_MOD) + (x >> 31);
    if (r >= ICE_MOD) r -= ICE_MOD;
    return r;
}

typedef struct { uint32_t dest; uint32_t weight; } IceEdge;
typedef struct {
    int n, half_a, half_b, dim;
    IceEdge **adj;
    int *deg;
    int *orb_rep;
    int *orb_sz;
    int n_orb;
    int next_orb;
    pthread_mutex_t lk;
    uint64_t partial_sum;
} IceWorkCtx;

static void *ice_worker(void *arg) {
    IceWorkCtx *ctx = (IceWorkCtx *)arg;
    int dim = ctx->dim;
    uint64_t *v = calloc((size_t)dim, sizeof(uint64_t));
    uint64_t *nv = calloc((size_t)dim, sizeof(uint64_t));
    int *active = malloc((size_t)dim * sizeof(int));
    int *touched = malloc((size_t)dim * sizeof(int));
    uint8_t *in_t = calloc((size_t)dim, 1);
    uint64_t sum = 0;

    while (1) {
        pthread_mutex_lock(&ctx->lk);
        int oi = ctx->next_orb++;
        pthread_mutex_unlock(&ctx->lk);
        if (oi >= ctx->n_orb) break;
        int rep = ctx->orb_rep[oi];
        uint64_t osz = (uint64_t)ctx->orb_sz[oi];
        int na = 1;
        active[0] = rep;
        v[rep] = 1;

        for (int step = 0; step < ctx->half_a; step++) {
            int nt = 0;
            for (int ai = 0; ai < na; ai++) {
                int s = active[ai];
                uint64_t vs = v[s];
                v[s] = 0;
                IceEdge *es = ctx->adj[s];
                int dg = ctx->deg[s];
                for (int ei = 0; ei < dg; ei++) {
                    int d = (int)es[ei].dest;
                    if (!in_t[d]) { in_t[d] = 1; touched[nt++] = d; }
                    uint64_t add = (es[ei].weight == 1) ? vs : mod_m31(vs * es[ei].weight);
                    uint64_t cur = nv[d] + add;
                    if (cur >= ICE_MOD) cur -= ICE_MOD;
                    nv[d] = cur;
                }
            }
            for (int ti = 0; ti < nt; ti++) {
                int d = touched[ti];
                v[d] = nv[d];
                nv[d] = 0;
                in_t[d] = 0;
            }
            int *tmp = active; active = touched; touched = tmp;
            na = nt;
        }

        uint64_t dot = 0;
        if (ctx->half_a == ctx->half_b) {
            for (int ai = 0; ai < na; ai++) {
                int j = active[ai];
                uint64_t x = v[j];
                v[j] = 0;
                dot = mod_m31(dot + mod_m31(x * x));
            }
        } else {
            int nt = 0;
            for (int ai = 0; ai < na; ai++) {
                int s = active[ai];
                uint64_t vs = v[s];
                IceEdge *es = ctx->adj[s];
                int dg = ctx->deg[s];
                for (int ei = 0; ei < dg; ei++) {
                    int d = (int)es[ei].dest;
                    if (!in_t[d]) { in_t[d] = 1; touched[nt++] = d; }
                    uint64_t add = (es[ei].weight == 1) ? vs : mod_m31(vs * es[ei].weight);
                    uint64_t cur = nv[d] + add;
                    if (cur >= ICE_MOD) cur -= ICE_MOD;
                    nv[d] = cur;
                }
            }
            for (int ai = 0; ai < na; ai++) {
                int j = active[ai];
                if (in_t[j]) dot = mod_m31(dot + mod_m31(v[j] * nv[j]));
                v[j] = 0;
            }
            for (int ti = 0; ti < nt; ti++) {
                int d = touched[ti];
                nv[d] = 0;
                in_t[d] = 0;
            }
        }
        sum = mod_m31(sum + mod_m31(dot * osz));
    }
    free(v); free(nv); free(active); free(touched); free(in_t);
    pthread_mutex_lock(&ctx->lk);
    ctx->partial_sum = mod_m31(ctx->partial_sum + sum);
    pthread_mutex_unlock(&ctx->lk);
    return NULL;
}

static uint64_t ice_torus_mod(int n) {
    int max_mask = 1 << n;
    int *s2i = malloc((size_t)max_mask * sizeof(int));
    uint64_t total = 0;
    int n_threads = 8;

    for (int k = 0; k <= n / 2; k++) {
        memset(s2i, -1, (size_t)max_mask * sizeof(int));
        int dim = 0;
        uint32_t *states = malloc((size_t)max_mask * sizeof(uint32_t));
        for (uint32_t m = 0; m < (uint32_t)max_mask; m++) {
            if (__builtin_popcount(m) == k) {
                s2i[m] = dim;
                states[dim++] = m;
            }
        }
        if (dim == 0) { free(states); continue; }

        IceEdge **adj = malloc((size_t)dim * sizeof(IceEdge *));
        int *deg = calloc((size_t)dim, sizeof(int));
        uint32_t *rcnt = calloc((size_t)dim, sizeof(uint32_t));
        int *rlist = malloc((size_t)dim * sizeof(int));

        for (int si = 0; si < dim; si++) {
            uint32_t u = states[si];
            int nr = 0;
            for (int h0 = 0; h0 <= 1; h0++) {
                int sc[20], sh[20];
                uint32_t sv[20];
                int sp = 0;
                sc[0] = 0; sh[0] = h0; sv[0] = 0; sp = 1;
                while (sp > 0) {
                    sp--;
                    int c = sc[sp], h = sh[sp];
                    uint32_t vm = sv[sp];
                    if (c == n) {
                        if (h == h0) {
                            int di = s2i[vm];
                            if (di >= 0) {
                                if (rcnt[di] == 0) rlist[nr++] = di;
                                rcnt[di]++;
                            }
                        }
                        continue;
                    }
                    int uc = (u >> c) & 1;
                    for (int vc = 0; vc <= 1; vc++) {
                        int nh = h + uc - vc;
                        if (nh == 0 || nh == 1) {
                            sc[sp] = c + 1; sh[sp] = nh; sv[sp] = vm | ((uint32_t)vc << c);
                            sp++;
                        }
                    }
                }
            }
            deg[si] = nr;
            adj[si] = malloc((size_t)nr * sizeof(IceEdge));
            for (int ri = 0; ri < nr; ri++) {
                int di = rlist[ri];
                adj[si][ri] = (IceEdge){(uint32_t)di, rcnt[di]};
                rcnt[di] = 0;
            }
        }
        free(rcnt); free(rlist);

        uint8_t *vis = calloc((size_t)dim, 1);
        int *orb_rep = malloc((size_t)dim * sizeof(int));
        int *orb_sz = malloc((size_t)dim * sizeof(int));
        int n_orb = 0;
        uint32_t mask_n = (uint32_t)(max_mask - 1);
        for (int i = 0; i < dim; i++) {
            if (vis[i]) continue;
            uint32_t cur = states[i];
            int sz = 0;
            for (int r = 0; r < n; r++) {
                cur = ((cur << 1) & mask_n) | (cur >> (n - 1));
                int idx = s2i[cur];
                if (!vis[idx]) { vis[idx] = 1; sz++; }
            }
            orb_rep[n_orb] = i;
            orb_sz[n_orb] = sz;
            n_orb++;
        }
        free(vis); free(states);

        IceWorkCtx ctx = {
            .n = n, .half_a = n / 2, .half_b = n - n / 2, .dim = dim,
            .adj = adj, .deg = deg, .orb_rep = orb_rep, .orb_sz = orb_sz,
            .n_orb = n_orb, .next_orb = 0, .lk = PTHREAD_MUTEX_INITIALIZER, .partial_sum = 0
        };
        pthread_t th[8];
        int nt = n_orb < n_threads ? n_orb : n_threads;
        for (int t = 0; t < nt; t++) pthread_create(&th[t], NULL, ice_worker, &ctx);
        for (int t = 0; t < nt; t++) pthread_join(th[t], NULL);

        uint64_t mult = (n % 2 == 0 && k == n / 2) ? 1ULL : 2ULL;
        total = mod_m31(total + mod_m31(ctx.partial_sum * mult));

        for (int si = 0; si < dim; si++) free(adj[si]);
        free(adj); free(deg); free(orb_rep); free(orb_sz);
    }
    free(s2i);
    return total;
}

static uint64_t hs_rect_mod(int rows, int cols, uint64_t mod) {
    int w = cols < rows ? cols : rows;
    int len = cols < rows ? rows : cols;
    size_t sz = (size_t)1 << w;
    uint64_t *dp0 = calloc(sz, sizeof(uint64_t));
    uint64_t *dp1 = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp0 = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp1 = calloc(sz, sizeof(uint64_t));
    dp0[0] = 1 % mod;
    size_t half = (size_t)1 << (w - 1);
    for (int r = 0; r < len; r++) {
        for (int c = 0; c < w; c++) {
            memset(ndp0, 0, sz * sizeof(uint64_t));
            memset(ndp1, 0, sz * sizeof(uint64_t));
            size_t mask_low = ((size_t)1 << c) - 1;
            size_t mask_high = ~mask_low;
            size_t bit = (size_t)1 << c;
            for (size_t u = 0; u < half; u++) {
                size_t u0 = ((u & mask_high) << 1) | (u & mask_low);
                size_t u1 = u0 | bit;
                uint64_t v0 = dp0[u0], v1 = dp0[u1], c0 = dp1[u0], c1 = dp1[u1];
                uint64_t s = v0 + v1; if (s >= mod) s -= mod;
                s += c0; if (s >= mod) s -= mod;
                s += c1; if (s >= mod) s -= mod;
                ndp0[u0] = s;
                ndp1[u1] = v0;
            }
            uint64_t *t = dp0; dp0 = ndp0; ndp0 = t;
            t = dp1; dp1 = ndp1; ndp1 = t;
        }
        for (size_t i = 0; i < sz; i++) {
            if (dp1[i]) {
                dp0[i] += dp1[i];
                if (dp0[i] >= mod) dp0[i] -= mod;
                dp1[i] = 0;
            }
        }
    }
    uint64_t tot = 0;
    for (size_t i = 0; i < sz; i++) {
        tot += dp0[i];
        if (tot >= mod) tot -= mod;
    }
    free(dp0); free(dp1); free(ndp0); free(ndp1);
    return tot;
}

static uint64_t md_rect_mod(int rows, int cols, uint64_t mod) {
    int w = cols < rows ? cols : rows;
    int len = cols < rows ? rows : cols;
    size_t sz = (size_t)1 << w;
    uint64_t *dp = calloc(sz, sizeof(uint64_t));
    uint64_t *ndp = calloc(sz, sizeof(uint64_t));
    dp[0] = 1 % mod;
    size_t half = (size_t)1 << (w - 1);
    for (int r = 0; r < len; r++) {
        for (int c = 0; c < w; c++) {
            memset(ndp, 0, sz * sizeof(uint64_t));
            size_t mask_low = ((size_t)1 << c) - 1;
            size_t mask_high = ~mask_low;
            size_t bit = (size_t)1 << c;
            size_t right_bit = (size_t)1 << (c + 1);
            for (size_t u = 0; u < half; u++) {
                size_t u0 = ((u & mask_high) << 1) | (u & mask_low);
                size_t u1 = u0 | bit;
                uint64_t v0 = dp[u0], v1 = dp[u1];
                if (v0) {
                    ndp[u0] += v0; if (ndp[u0] >= mod) ndp[u0] -= mod;
                    ndp[u1] += v0; if (ndp[u1] >= mod) ndp[u1] -= mod;
                    if (c + 1 < w && !(u0 & right_bit)) {
                        size_t u2 = u0 | right_bit;
                        ndp[u2] += v0; if (ndp[u2] >= mod) ndp[u2] -= mod;
                    }
                }
                if (v1) {
                    ndp[u0] += v1; if (ndp[u0] >= mod) ndp[u0] -= mod;
                }
            }
            uint64_t *t = dp; dp = ndp; ndp = t;
        }
    }
    uint64_t res = dp[0];
    free(dp); free(ndp);
    return res;
}

int main(int argc, char **argv) {
    if (strcmp(argv[1], "ice") == 0) {
        for (int n = 1; n <= 16; n++) {
            printf("ICE %d %llu\n", n, (unsigned long long)ice_torus_mod(n));
        }
        return 0;
    }
    uint64_t mod = strtoull(argv[1], NULL, 10);
    for (int k = 1; k <= 20; k++) {
        printf("HS %d %llu\n", k, (unsigned long long)hs_rect_mod(28, k, mod));
    }
    for (int k = 1; k <= 18; k++) {
        printf("MD %d %llu\n", k, (unsigned long long)md_rect_mod(28, k, mod));
    }
    return 0;
}
"""


def compute_modular_refs():
    cc_bin = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc_bin:
        raise RuntimeError("C compiler (cc/gcc/clang) required for independent modular DP verification")
    tmpdir = tempfile.mkdtemp(prefix="v3r1t4s_lat_")
    try:
        c_path = os.path.join(tmpdir, "dp_mod.c")
        bin_path = os.path.join(tmpdir, "dp_mod")
        with open(c_path, "w", encoding="utf-8") as f:
            f.write(C_DP_VERIFIER)
        subprocess.run([cc_bin, "-O3", "-pthread", c_path, "-o", bin_path], check=True)
        ice_refs = {}
        out_ice = subprocess.run([bin_path, "ice"], capture_output=True, text=True, check=True).stdout
        for line in out_ice.splitlines():
            _, n_s, val_s = line.split()
            ice_refs[int(n_s)] = int(val_s)

        rect_refs = {}
        for p in PRIMES:
            out = subprocess.run([bin_path, str(p)], capture_output=True, text=True, check=True).stdout
            for line in out.splitlines():
                kind, k_s, val_s = line.split()
                rect_refs[(p, kind, int(k_s))] = int(val_s)
        return ice_refs, rect_refs
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def verify_a054759_results(results, bfile_terms, ice_refs):
    """Verify A054759(1..16) integer terms independently of elapsed time_sec."""
    if len(results) != 16:
        return False, f"Expected 16 terms in a054759_results.json, got {len(results)}"

    seen_n = []
    for item in results:
        n = item.get("n")
        val_str = item.get("val", "")
        if not isinstance(n, int) or not isinstance(val_str, str) or not val_str.isdigit():
            return False, f"Malformed entry for n={n}"
        seen_n.append(n)
        if item.get("digits") != len(val_str):
            return False, f"Digit count mismatch at n={n}: {item.get('digits')} != {len(val_str)}"
        time_sec = item.get("time_sec")
        if time_sec is not None and time_sec <= 0:
            return False, f"Non-positive runtime for n={n}"

        val_int = int(val_str)
        if n in bfile_terms:
            if bfile_terms[n] != val_str:
                return False, f"Published b-file mismatch for a({n})"
        if val_int % PRIMES[0] != ice_refs[n]:
            return False, f"A054759({n}) failed modular verification mod {PRIMES[0]}"

    if seen_n != list(range(1, 17)):
        return False, f"Expected n=1..16 in order, got {seen_n}"

    w_lieb = (4.0 / 3.0) ** 1.5
    w15 = float(results[14]["val"]) ** (1.0 / (15 * 15))
    w16 = float(results[15]["val"]) ** (1.0 / (16 * 16))
    dev15 = abs(w15 - w_lieb) / w_lieb
    dev16 = abs(w16 - w_lieb) / w_lieb
    if dev15 >= 0.005 or dev16 >= 0.005 or not (w16 < w15):
        return False, "Lieb entropy convergence check failed"
    return True, (w15, w16, dev15, dev16)


def verify_row_tables(row_89980, row_210662, rect_refs):
    if len(row_89980) != 20:
        return False, f"A089980 row 28 length {len(row_89980)} != 20"
    if len(row_210662) != 18:
        return False, f"A210662 row 28 length {len(row_210662)} != 18"

    if row_89980[0]["val"] != "832040":
        return False, "A089980(28, 1) != 832040"
    if row_89980[1]["val"] != "63018038201":
        return False, "A089980(28, 2) Pell mismatch"
    if row_89980[2]["val"] != "6291263130892379":
        return False, "A089980(28, 3) 5-state mismatch"

    if row_210662[0]["val"] != "514229":
        return False, "A210662(28, 1) != 514229"
    if row_210662[1]["val"] != "104966044432531":
        return False, "A210662(28, 2) mismatch"
    if row_210662[2]["val"] != "8953334529817405734759":
        return False, "A210662(28, 3) mismatch"

    for i in range(1, len(row_89980)):
        if int(row_89980[i]["val"]) <= int(row_89980[i - 1]["val"]):
            return False, f"A089980 non-monotonic at k={i+1}"
    for i in range(1, len(row_210662)):
        if int(row_210662[i]["val"]) <= int(row_210662[i - 1]["val"]):
            return False, f"A210662 non-monotonic at k={i+1}"

    for k, item in enumerate(row_89980, 1):
        val = int(item["val"])
        for p in PRIMES:
            if val % p != rect_refs[(p, "HS", k)]:
                return False, f"A089980(28, {k}) failed modular DP check mod {p}"
    for k, item in enumerate(row_210662, 1):
        val = int(item["val"])
        for p in PRIMES:
            if val % p != rect_refs[(p, "MD", k)]:
                return False, f"A210662(28, {k}) failed modular DP check mod {p}"
    return True, "OK"


def main():
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_dir = os.path.join(pkg_dir, "object")

    bfile_path = os.path.join(obj_dir, "b054759.txt")
    if not os.path.isfile(bfile_path):
        print(f"FAIL: Missing b054759.txt at {bfile_path}")
        sys.exit(1)
    with open(bfile_path, "rb") as f:
        bfile_hash = hashlib.sha256(f.read()).hexdigest()
    if bfile_hash != EXPECTED_B054759_HASH:
        print(f"FAIL: b054759.txt hash mismatch: {bfile_hash} != {EXPECTED_B054759_HASH}")
        sys.exit(1)

    bfile_terms = {}
    with open(bfile_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                bfile_terms[int(parts[0])] = parts[1]

    results_path = os.path.join(obj_dir, "a054759_results.json")
    with open(results_path, "r", encoding="utf-8") as f:
        results = json.load(f)

    ice_refs, rect_refs = compute_modular_refs()

    ok_ice, info_ice = verify_a054759_results(results, bfile_terms, ice_refs)
    if not ok_ice:
        print(f"FAIL: {info_ice}")
        sys.exit(1)
    w15, w16, dev15, dev16 = info_ice
    print(f"[PASS] Lens 1 (p1, dated 2026-10-29 snapshot): a(1..14) reproduced vs b054759.txt, a(1..16) verified mod {PRIMES[0]}")
    print(f"[PASS] Lieb constant convergence: W15={w15:.6f} ({dev15*100:.2f}%), W16={w16:.6f} ({dev16*100:.2f}%)")

    # Timing-independence regression test: adding 1 ms to first runtime must still pass
    shifted_time = [dict(x) for x in results]
    shifted_time[0]["time_sec"] = shifted_time[0]["time_sec"] + 0.001
    ok_t, msg_t = verify_a054759_results(shifted_time, bfile_terms, ice_refs)
    if not ok_t:
        print(f"FAIL: Adding 1 ms to first runtime unexpectedly failed: {msg_t}")
        sys.exit(1)

    # Count perturbation regression tests: +1 to a(15) and +1 to a(16) must fail
    for idx, label in ((14, "a(15)"), (15, "a(16)")):
        bad_ice = [dict(x) for x in results]
        bad_ice[idx]["val"] = str(int(bad_ice[idx]["val"]) + 1)
        ok_bad_ice, msg_bad_ice = verify_a054759_results(bad_ice, bfile_terms, ice_refs)
        if ok_bad_ice:
            print(f"FAIL: Mutating {label} + 1 unexpectedly passed")
            sys.exit(1)
        print(f"[PASS] Regression ({label}+1): rejected ({msg_bad_ice})")

    with open(os.path.join(obj_dir, "a089980_row28.json"), "r", encoding="utf-8") as f:
        row_89980 = json.load(f)
    with open(os.path.join(obj_dir, "a210662_row28.json"), "r", encoding="utf-8") as f:
        row_210662 = json.load(f)

    ok_rect, msg_rect = verify_row_tables(row_89980, row_210662, rect_refs)
    if not ok_rect:
        print(f"FAIL: {msg_rect}")
        sys.exit(1)

    # Regression tests: increment A210662(28, 4) by 1 and A089980(28, 4) by 1
    bad_210662 = [dict(x) for x in row_210662]
    bad_210662[3]["val"] = str(int(bad_210662[3]["val"]) + 1)
    ok_bad_md, msg_bad_md = verify_row_tables(row_89980, bad_210662, rect_refs)
    if ok_bad_md:
        print("FAIL: Mutating A210662(28, 4) + 1 unexpectedly passed")
        sys.exit(1)

    bad_89980 = [dict(x) for x in row_89980]
    bad_89980[3]["val"] = str(int(bad_89980[3]["val"]) + 1)
    ok_bad_hs, msg_bad_hs = verify_row_tables(bad_89980, row_210662, rect_refs)
    if ok_bad_hs:
        print("FAIL: Mutating A089980(28, 4) + 1 unexpectedly passed")
        sys.exit(1)

    print(f"[PASS] Lens 2 (verified tables): A089980 Row 28 (k=1..20, Liang Kai reproduction) and A210662 Row 28 (k=1..18) verified mod {PRIMES}")
    print(f"[PASS] Regression (+1ms runtime): passed; (A210662(28,4)+1): rejected ({msg_bad_md}); (A089980(28,4)+1): rejected ({msg_bad_hs})")
    print("PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
