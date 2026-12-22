#!/usr/bin/env python3
"""Supercharged RTX 5070 CUDA Hunter for OEIS A399997 n=18..25 (m <= 310).

Two-phase attack per n (time-budgeted, e.g. 600s = 10 min per n):
  Phase A (Twin-Golomb locked + unlocked):
    Seeds 16,384 chains with G union (G + T) union M for diverse k-mark Golomb rulers G
    (k in {5, 6, 7, 8}, spanning optimal and near-optimal lengths) and shifts T near m - len(G).
    First optimizes ONLY the interior marks M (fixing the 2k twin-Golomb marks), then unlocks
    all n marks for full SA + 1-opt + 2-mark kick polish!
  Phase B (Unconstrained multi-basin SA + collision-concentration + Wichmann AP + elite crossover):
    Runs diverse pure-D and beta>0 collision-concentration chains seeded from Phase A elites,
    Wichmann/AP-middle constructions, end-clustered sets, and fresh random starts, with
    exact 1-opt polish and multi-mark ruin-and-recreate every round.
"""
import argparse
import ctypes as C
import json
import sys
import time
from pathlib import Path
import numpy as np
from cuda.bindings import driver as cu, nvrtc as nv

KERNEL_SRC = r"""
typedef unsigned char uint8_t;
typedef unsigned int uint32_t;
typedef unsigned long long uint64_t;

// Compiled with -DN=... -DM=... (supports M <= 315 via 5 x 64-bit occ)
#define M_PAD (((M + 4) + 3) & ~3)

__device__ __forceinline__ uint32_t xorshift32(uint32_t &s) {
    s ^= s << 13;
    s ^= s >> 17;
    s ^= s << 5;
    return s;
}

__device__ __forceinline__ int iabs(int x) { return x < 0 ? -x : x; }

__device__ __forceinline__ bool occ_test(const uint64_t *occ, int v) {
    return ((occ[v >> 6] >> (v & 63)) & 1ULL) != 0ULL;
}
__device__ __forceinline__ void occ_set(uint64_t *occ, int v) {
    occ[v >> 6] |= (1ULL << (v & 63));
}
__device__ __forceinline__ void occ_reset(uint64_t *occ, int v) {
    occ[v >> 6] &= ~(1ULL << (v & 63));
}

__device__ __forceinline__ void rebuild_state(
    const int *pos, uint8_t *cnt, uint64_t *occ, int &cur_d, int &sum_sq
) {
    for (int d = 0; d <= M; ++d) cnt[d] = 0;
    occ[0] = occ[1] = occ[2] = occ[3] = occ[4] = 0ULL;
    for (int i = 0; i < N; ++i) occ_set(occ, pos[i]);
    cur_d = 0;
    sum_sq = 0;
    for (int i = 0; i < N; ++i) {
        for (int j = i + 1; j < N; ++j) {
            int diff = iabs(pos[j] - pos[i]);
            int c = cnt[diff];
            if (c == 0) cur_d++;
            sum_sq += 2 * c + 1;
            cnt[diff] = (uint8_t)(c + 1);
        }
    }
}

extern "C" __global__ void pegg_hunt_kernel(
    const int *init_sets,   // [num_chains, N]
    const int *lock_counts, // [num_chains]: first lock_k marks are pinned during locked phase (0 = free)
    int *out_sets,          // [num_chains, N]
    int *out_best_d,        // [num_chains]
    int num_chains,
    int steps,
    uint32_t base_seed,
    float t_min,
    float t_max,
    int use_beta
) {
    int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= num_chains) return;

    extern __shared__ uint8_t smem[];
    uint8_t *cnt = smem + threadIdx.x * M_PAD;

    int pos[N];
    uint64_t occ[5];
    const int *src = init_sets + tid * N;
    for (int i = 0; i < N; ++i) pos[i] = src[i];
    int lock_k = lock_counts[tid];
    if (lock_k < 0 || lock_k >= N) lock_k = 0;

    int cur_d = 0, sum_sq = 0;
    rebuild_state(pos, cnt, occ, cur_d, sum_sq);

    int best_d = cur_d;
    int best_pos[N];
    for (int i = 0; i < N; ++i) best_pos[i] = pos[i];

    uint32_t rng = base_seed ^ (uint32_t)(tid * 747796405u + 2891336453u);
    xorshift32(rng); xorshift32(rng);

    int beta = 0;
    if (use_beta) {
        int lane = tid & 7;
        if (lane == 5) beta = 3;
        else if (lane == 6) beta = 8;
        else if (lane == 7) beta = 18;
    }

    float t_mult = 0.55f + 0.90f * ((float)((tid >> 3) & 15) / 15.0f);
    float T_hi = t_max * t_mult;
    float T_lo = t_min * t_mult;
    float log_ratio = logf(T_lo / T_hi);

    // 3 cycles: if lock_k > 0, first 2 cycles optimize ONLY unlocked interior marks [lock_k..N-1],
    // and 3rd cycle unlocks ALL marks for full polish (or keeps locked for half of threads)!
    int cycle_len = steps / 3;
    if (cycle_len < 1) cycle_len = 1;
    int active_lo = lock_k;

    for (int step = 0; step < steps; ++step) {
        if (step > 0 && (step % cycle_len) == 0) {
            int cyc = step / cycle_len;
            if (cyc == 2 && lock_k > 0 && (tid & 1) == 0) {
                // Unlock all marks on final cycle for half of locked threads
                active_lo = 0;
            }
            if ((xorshift32(rng) & 1) == 0) {
                for (int i = 0; i < N; ++i) pos[i] = best_pos[i];
                rebuild_state(pos, cnt, occ, cur_d, sum_sq);
                int movable = N - active_lo;
                int kicks = movable >= 4 ? (2 + (int)(xorshift32(rng) & 1)) : 1;
                for (int kk = 0; kk < kicks; ++kk) {
                    int k = active_lo + (int)(xorshift32(rng) % movable);
                    int oldv = pos[k];
                    int newv;
                    do { newv = (int)(xorshift32(rng) % (M + 1)); } while (occ_test(occ, newv));
                    occ_reset(occ, oldv);
                    occ_set(occ, newv);
                    pos[k] = newv;
                }
                rebuild_state(pos, cnt, occ, cur_d, sum_sq);
            }
        }

        int in_cycle = step % cycle_len;
        float frac = (float)in_cycle / (float)cycle_len;
        float T = T_hi * expf(log_ratio * frac);

        int movable = N - active_lo;
        uint32_t r = xorshift32(rng);
        int k = active_lo + (int)(r % movable);
        int oldv = pos[k];
        int newv;
        if (((r >> 8) & 3) == 0) {
            int delta = ((int)((r >> 10) % 13)) - 6;
            newv = oldv + delta;
            if (newv < 0 || newv > M || occ_test(occ, newv)) {
                do { newv = (int)(xorshift32(rng) % (M + 1)); } while (occ_test(occ, newv));
            }
        } else {
            do { newv = (int)(xorshift32(rng) % (M + 1)); } while (occ_test(occ, newv));
        }

        int dd = 0;
        int dsq = 0;
        for (int j = 0; j < N; ++j) {
            if (j == k) continue;
            int diff = iabs(oldv - pos[j]);
            int c = cnt[diff] - 1;
            cnt[diff] = (uint8_t)c;
            if (c == 0) dd--;
            dsq -= 2 * c + 1;
        }
        for (int j = 0; j < N; ++j) {
            if (j == k) continue;
            int diff = iabs(newv - pos[j]);
            int c = cnt[diff];
            if (c == 0) dd++;
            dsq += 2 * c + 1;
            cnt[diff] = (uint8_t)(c + 1);
        }

        int dE = 256 * dd + beta * dsq;
        bool accept = (dE >= 0);
        if (!accept) {
            float prob = expf((float)dE / (256.0f * T));
            float u = (float)(xorshift32(rng) & 0xFFFFFF) * (1.0f / 16777216.0f);
            accept = (u < prob);
        }

        if (accept) {
            occ_reset(occ, oldv);
            occ_set(occ, newv);
            pos[k] = newv;
            cur_d += dd;
            sum_sq += dsq;
            if (cur_d > best_d) {
                best_d = cur_d;
                for (int i = 0; i < N; ++i) best_pos[i] = pos[i];
            }
        } else {
            for (int j = 0; j < N; ++j) {
                if (j == k) continue;
                cnt[iabs(newv - pos[j])]--;
            }
            for (int j = 0; j < N; ++j) {
                if (j == k) continue;
                cnt[iabs(oldv - pos[j])]++;
            }
        }
    }

    // Final exact 1-opt greedy polish on ALL marks from best_pos
    for (int i = 0; i < N; ++i) pos[i] = best_pos[i];
    rebuild_state(pos, cnt, occ, cur_d, sum_sq);
    bool improved = true;
    while (improved) {
        improved = false;
        for (int k = 0; k < N; ++k) {
            int oldv = pos[k];
            int base_d = cur_d;
            for (int j = 0; j < N; ++j) {
                if (j == k) continue;
                if (--cnt[iabs(oldv - pos[j])] == 0) base_d--;
            }
            int best_y = oldv;
            int best_y_d = cur_d;
            for (int y = 0; y <= M; ++y) {
                if (y != oldv && occ_test(occ, y)) continue;
                int gain = 0;
                for (int j = 0; j < N; ++j) {
                    if (j == k) continue;
                    if (cnt[iabs(y - pos[j])]++ == 0) gain++;
                }
                for (int j = 0; j < N; ++j) {
                    if (j == k) continue;
                    cnt[iabs(y - pos[j])]--;
                }
                if (base_d + gain > best_y_d) {
                    best_y_d = base_d + gain;
                    best_y = y;
                }
            }
            occ_reset(occ, oldv);
            occ_set(occ, best_y);
            pos[k] = best_y;
            for (int j = 0; j < N; ++j) {
                if (j == k) continue;
                if (cnt[iabs(best_y - pos[j])]++ == 0) base_d++;
            }
            if (best_y_d > cur_d) {
                cur_d = best_y_d;
                improved = true;
            }
        }
    }
    if (cur_d > best_d) {
        best_d = cur_d;
        for (int i = 0; i < N; ++i) best_pos[i] = pos[i];
    }

    out_best_d[tid] = best_d;
    int *dst = out_sets + tid * N;
    for (int i = 0; i < N; ++i) dst[i] = best_pos[i];
}
"""


def ok(res):
    if int(res[0]) != 0:
        raise RuntimeError(f"CUDA error: {res}")
    return res[1] if len(res) > 1 else None


def verify_exact(n, m, arr):
    s = sorted(int(x) for x in arr)
    assert len(s) == n and len(set(s)) == n and 0 <= s[0] and s[-1] <= m
    diffs = {s[j] - s[i] for i in range(n) for j in range(i + 1, n)}
    norm = [x - s[0] for x in s]
    rev = sorted(norm[-1] - x for x in norm)
    return len(diffs), min(norm, rev)


def gen_golomb_rulers(k: int, max_len: int, cap: int = 2000) -> list[list[int]]:
    """Fast deterministic generator of k-mark Golomb rulers with 0 = g[0] < ... < g[k-1] <= max_len."""
    out = []
    cur = [0]
    used = set()

    def rec():
        if len(out) >= cap:
            return
        if len(cur) == k:
            out.append(cur.copy())
            return
        rem = k - len(cur)
        for x in range(cur[-1] + 1, max_len - rem + 2):
            new_d = []
            bad = False
            for g in cur:
                d = x - g
                if d in used:
                    bad = True
                    break
                new_d.append(d)
            if bad:
                continue
            for d in new_d:
                used.add(d)
            cur.append(x)
            rec()
            cur.pop()
            for d in new_d:
                used.remove(d)
            if len(out) >= cap:
                return

    rec()
    return out


def build_golomb_bank(n: int):
    """Build rich bank of k-mark Golomb rulers appropriate for twin-Golomb G u (G+T) u M at size n."""
    bank = []
    if n >= 18:
        bank.extend(gen_golomb_rulers(6, 24, cap=800))
    if n >= 19:
        bank.extend(gen_golomb_rulers(7, 33, cap=1200))
    if n >= 21:
        bank.extend(gen_golomb_rulers(8, 44, cap=1200))
    if n >= 24:
        bank.extend(gen_golomb_rulers(9, 55, cap=600))
    return bank


def fill_twin_seed(n, m, g, rng, near_twin=False):
    ell = g[-1]
    span_lo = max(2 * ell + 2, m - 10)
    span = int(rng.integers(span_lo, m + 1))
    T = span - ell
    if near_twin and len(g) >= 6:
        drop = int(rng.integers(1, len(g) - 1))
        g2 = [x + T for i, x in enumerate(g) if i != drop]
    else:
        g2 = [x + T for x in g]
    pinned = list(g) + g2
    s = set(pinned)
    assert len(s) == len(pinned)
    interior = []
    while len(s) < n:
        v = int(rng.integers(0, span + 1))
        if v not in s:
            s.add(v)
            interior.append(v)
    return pinned + interior, len(pinned)


def fill_diverse_seeds(n, m, chains, rng, golomb_bank, elites=None, twin_frac=0.5):
    init_sets = np.empty((chains, n), dtype=np.int32)
    lock_counts = np.zeros(chains, dtype=np.int32)

    n_el = 0
    if elites:
        n_el = min(chains // 3, max(256, len(elites) * 64))
        for i in range(n_el):
            base = elites[i % len(elites)]
            s = set(base)
            # Kick 2..5 marks
            k_kick = int(rng.integers(2, 6))
            for x in rng.choice(list(s), size=k_kick, replace=False):
                s.remove(int(x))
            while len(s) < n:
                s.add(int(rng.integers(0, m + 1)))
            init_sets[i] = sorted(s)
            lock_counts[i] = 0

    rem = chains - n_el
    n_twin = int(rem * twin_frac) if golomb_bank else 0
    for i in range(n_el, n_el + n_twin):
        g = golomb_bank[int(rng.integers(0, len(golomb_bank)))]
        near = (i % 5 == 0)
        arr, lk = fill_twin_seed(n, m, g, rng, near_twin=near)
        init_sets[i] = arr
        # 70% keep twin locked for first 2 cycles, 30% free immediately
        lock_counts[i] = lk if (i % 10 < 7) else 0

    for i in range(n_el + n_twin, chains):
        mode = i % 3
        if mode == 0:
            # AP-middle (Wichmann-like) + end clusters
            ap_k = int(rng.integers(5, 9))
            step = int(rng.integers(6, 20))
            max_start = max(16, m - ap_k * step - 16)
            start = int(rng.integers(15, max_start + 1))
            s = {0, m} | {start + j * step for j in range(ap_k) if start + j * step < m}
            while len(s) < n:
                s.add(int(rng.integers(0, m + 1)))
            init_sets[i] = sorted(s)
        elif mode == 1:
            # End-clustered
            span = int(rng.integers(max(n, m - 8), m + 1))
            s = {0, span}
            lk = int(rng.integers(3, 8))
            rk = int(rng.integers(3, 8))
            while len(s) < lk + 1:
                s.add(int(rng.integers(1, min(span, 30))))
            while len(s) < lk + rk:
                s.add(int(rng.integers(max(1, span - 30), span)))
            while len(s) < n:
                s.add(int(rng.integers(1, span)))
            init_sets[i] = sorted(s)
        else:
            init_sets[i] = np.sort(rng.choice(m + 1, size=n, replace=False))
        lock_counts[i] = 0

    return init_sets, lock_counts


def hunt_one_n(n: int, pegg_lb: int, seconds: float, chains: int = 16384, steps: int = 180000, seed: int = 1000):
    m = n * (n - 1) // 2
    assert m <= 315, f"m={m} exceeds 315"
    t_start = time.time()
    golomb_bank = build_golomb_bank(n)
    print(f"\n================ HUNTING n={n} m={m} (Ed Pegg LB={pegg_lb}) budget={seconds:.0f}s golomb_bank={len(golomb_bank)} ================", flush=True)

    ok(cu.cuInit(0))
    dev = ok(cu.cuDeviceGet(0))
    ctx = ok(cu.cuDevicePrimaryCtxRetain(dev))
    ok(cu.cuCtxSetCurrent(ctx))

    prog = ok(nv.nvrtcCreateProgram(KERNEL_SRC.encode(), b"pegg_hunt.cu", 0, [], []))
    opts = [b"-arch=sm_120", b"--use_fast_math", f"-DN={n}".encode(), f"-DM={m}".encode()]
    ret = nv.nvrtcCompileProgram(prog, len(opts), opts)
    if int(ret[0]) != 0:
        sz = ok(nv.nvrtcGetProgramLogSize(prog))
        log = b" " * sz
        nv.nvrtcGetProgramLog(prog, log)
        raise RuntimeError(log.decode())
    sz = ok(nv.nvrtcGetCUBINSize(prog))
    cubin = b" " * sz
    ok(nv.nvrtcGetCUBIN(prog, cubin))
    mod = ok(cu.cuModuleLoadData(cubin))
    func = ok(cu.cuModuleGetFunction(mod, b"pegg_hunt_kernel"))

    rng = np.random.default_rng(seed + n * 97)
    out_sets = np.empty((chains, n), dtype=np.int32)
    out_best_d = np.empty(chains, dtype=np.int32)

    d_init = ok(cu.cuMemAlloc(out_sets.nbytes))
    d_lock = ok(cu.cuMemAlloc(chains * 4))
    d_out = ok(cu.cuMemAlloc(out_sets.nbytes))
    d_best = ok(cu.cuMemAlloc(out_best_d.nbytes))

    block = 128
    grid = (chains + block - 1) // block
    m_pad = ((m + 4) + 3) & ~3
    smem_bytes = block * m_pad

    global_best_d = 0
    global_witnesses = {}  # tuple(canonical_S) -> span
    elites = []
    rd = 0

    while (time.time() - t_start) < seconds:
        rd += 1
        # Alternate emphasis: early rounds heavy Twin-Golomb (0.75), later rounds balanced (0.45)
        twin_frac = 0.75 if rd <= 3 else (0.55 if (rd % 2 == 1) else 0.30)
        use_beta = 0 if (rd % 2 == 1) else 1
        t_max = 2.2 if (rd % 3 != 0) else 1.5
        t_min = 0.05 if (rd % 2 == 1) else 0.08

        init_sets, lock_counts = fill_diverse_seeds(n, m, chains, rng, golomb_bank, elites if elites else None, twin_frac)
        ok(cu.cuMemcpyHtoD(d_init, init_sets.ctypes.data, init_sets.nbytes))
        ok(cu.cuMemcpyHtoD(d_lock, lock_counts.ctypes.data, lock_counts.nbytes))

        rseed = (seed * 1000003 + n * 7919 + rd * 9176 + 17) & 0xFFFFFFFF
        vals = [
            C.c_uint64(int(d_init)),
            C.c_uint64(int(d_lock)),
            C.c_uint64(int(d_out)),
            C.c_uint64(int(d_best)),
            C.c_int(chains),
            C.c_int(steps),
            C.c_uint32(rseed),
            C.c_float(t_min),
            C.c_float(t_max),
            C.c_int(use_beta),
        ]
        params = (C.c_void_p * len(vals))(*[C.addressof(x) for x in vals])
        ok(cu.cuLaunchKernel(func, grid, 1, 1, block, 1, 1, smem_bytes, 0, C.addressof(params), 0))
        ok(cu.cuCtxSynchronize())
        ok(cu.cuMemcpyDtoH(out_sets.ctypes.data, d_out, out_sets.nbytes))
        ok(cu.cuMemcpyDtoH(out_best_d.ctypes.data, d_best, out_best_d.nbytes))

        rmax = int(out_best_d.max())
        cnt_max = int(np.sum(out_best_d == rmax))
        cnt_m1 = int(np.sum(out_best_d == rmax - 1))
        el = time.time() - t_start

        if rd <= 3 or rd % 5 == 0 or rmax >= global_best_d:
            print(
                f"  [n={n} rd={rd} el={el:.1f}s/{seconds:.0f}s] round_max={rmax} (hits={cnt_max}, -1={cnt_m1}) "
                f"global_best={max(global_best_d, rmax)} (vs Pegg {pegg_lb})",
                flush=True,
            )

        if rmax >= global_best_d:
            top_idx = np.where(out_best_d == rmax)[0]
            for idx in top_idx[:64]:
                d_val, canon = verify_exact(n, m, out_sets[idx])
                assert d_val == rmax
                key = tuple(canon)
                if d_val > global_best_d:
                    global_best_d = d_val
                    global_witnesses = {key: canon[-1]}
                    print(f"  *** NEW BEST n={n}: D={d_val} (+{d_val - pegg_lb} vs Pegg {pegg_lb}) span={canon[-1]} S={canon} ***", flush=True)
                elif key not in global_witnesses and len(global_witnesses) < 30:
                    global_witnesses[key] = canon[-1]

        # Maintain elite pool of top distinct sets
        order = np.argsort(-out_best_d)
        new_elites = list(global_witnesses.keys())
        seen = set(new_elites)
        for idx in order[:256]:
            if len(new_elites) >= 64:
                break
            _, canon = verify_exact(n, m, out_sets[idx])
            k = tuple(canon)
            if k not in seen:
                seen.add(k)
                new_elites.append(k)
        elites = [list(x) for x in new_elites]

    for p in (d_init, d_lock, d_out, d_best):
        ok(cu.cuMemFree(p))

    best_list = [list(k) for k in list(global_witnesses.keys())[:5]]
    el = time.time() - t_start
    print(
        f"RESULT n={n} m={m}: best_D={global_best_d} (Pegg={pegg_lb}, delta={global_best_d - pegg_lb:+d}) "
        f"rounds={rd} secs={el:.1f}s witnesses={len(global_witnesses)}",
        flush=True,
    )
    return {
        "n": n, "m": m, "pegg_lb": pegg_lb, "best_D": global_best_d,
        "delta_vs_pegg": global_best_d - pegg_lb, "rounds": rd,
        "secs": round(el, 2), "best_witnesses": best_list,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=str, default="19,20,21,22,23,24,25")
    ap.add_argument("--secs-each", type=float, default=600.0)
    ap.add_argument("--chains", type=int, default=16384)
    ap.add_argument("--steps", type=int, default=180000)
    ap.add_argument("--out", type=str, required=True)
    args = ap.parse_args()

    # Ed Pegg's OEIS comment lower bounds (a(16)..a(24); a(25) unlisted -> 0)
    pegg = {16: 103, 17: 116, 18: 129, 19: 143, 20: 159, 21: 175, 22: 193, 23: 211, 24: 229, 25: 0}
    ns = [int(x) for x in args.ns.split(",")]
    results = []
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    for n in ns:
        rec = hunt_one_n(n, pegg.get(n, 0), args.secs_each, args.chains, args.steps)
        results.append(rec)
        out_path.write_text(json.dumps(results, indent=2))

    print("\n=== SUMMARY TABLE ===", flush=True)
    for r in results:
        print(f"n={r['n']:2d} m={r['m']:3d} | Pegg={r['pegg_lb']:3d} -> Our={r['best_D']:3d} ({r['delta_vs_pegg']:+d}) | S={r['best_witnesses'][0]}", flush=True)


if __name__ == "__main__":
    main()
