#!/usr/bin/env python3
"""Parallel batch runner for dna_phylo_v3 across all 10 DNA bin rows (<= 6 workers, < 500 MB RAM)."""
import concurrent.futures, json, os, subprocess, sys, time

BASE = "WORKSPACE/scans/2026-12-14-charlie-xai-dna"
BIN = f"{BASE}/tools/dna_phylo_v3"
PY = "WORKSPACE/.venv-research/bin/python"

ROWS = [
    ("525bb7b659", 90),
    ("2d655dead8", 90),
    ("3e7323d788", 90),
    ("719f76d24f", 90),
    ("a14e900d27", 90),
    ("af8c165964", 90),
    ("b772801028", 90),
    ("26cbedb22d", 180),
    ("4a7a9159c6", 180),
    ("df6db306ef", 180),
]

def run_seed(args):
    h10, secs, seed, prob_path, out_path, scratch = args
    p = subprocess.run([BIN, prob_path, out_path, str(secs), str(seed), str(scratch)], capture_output=True, text=True)
    cost = int(open(out_path).read().splitlines()[0].strip()) if os.path.exists(out_path) else None
    return (h10, seed, cost, out_path, p.returncode)

def main():
    t0 = time.time()
    meta = {h: json.load(open(f"{BASE}/tools/dna_{h}_meta.json")) for h, _ in ROWS}

    # Pass 1: 2 scratch seeds per row, 6 parallel C++ workers
    jobs1 = []
    for idx, (h, secs) in enumerate(ROWS):
        for s_off in (101, 202):
            out = f"{BASE}/work/p1_{h}_s{s_off}.txt"
            jobs1.append((h, secs, 1000 + idx * 10 + s_off, f"{BASE}/tools/dna_{h}.txt", out, 1))

    print(f"=== PASS 1: {len(jobs1)} jobs across 10 DNA rows (6 workers) ===", flush=True)
    best_by_row = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for h, seed, cost, out_p, rc in ex.map(run_seed, jobs1):
            bar = meta[h]["bar"]
            print(f"  [P1 {h} s{seed}] cost={cost} bar={bar} ({cost - bar:+d}) rc={rc}", flush=True)
            if cost is not None and (h not in best_by_row or cost < best_by_row[h][0]):
                best_by_row[h] = (cost, out_p)

    # Verify and bank all Pass 1 bests (sequentially/2x cleanly)
    print("\n=== PASS 1 VERIFICATION & BANKING ===", flush=True)
    misses = []
    for h, _ in ROWS:
        cost, out_p = best_by_row[h]
        bar = meta[h]["bar"]
        r = subprocess.run([PY, f"{BASE}/tools/dna_bank_new.py", h, out_p], capture_output=True, text=True)
        print(r.stdout.strip(), flush=True)
        if r.returncode != 0:
            print("  ERR:", r.stderr.strip(), flush=True)
        if cost >= bar:
            misses.append(h)

    if not misses:
        print(f"\nALL 10 DNA ROWS WON IN PASS 1! ({time.time()-t0:.1f}s)", flush=True)
        return

    # Pass 2: 6 seeds each for any misses (mixing warm from Pass 1 best + scratch, 240s or 300s)
    print(f"\n=== PASS 2: {len(misses)} un-won rows ({misses}) ===", flush=True)
    for h in misses:
        N, M = meta[h]["N"], meta[h]["M"]
        secs = 300 if M == 300 else 240
        bar = meta[h]["bar"]
        # Create warm input file from Pass 1 best tree!
        _, p1_out = best_by_row[h]
        p1_lines = open(p1_out).read().splitlines()
        warm_prob = f"{BASE}/work/warm_{h}.txt"
        orig_lines = open(f"{BASE}/tools/dna_{h}.txt").read().splitlines()
        with open(warm_prob, "w") as wf:
            wf.write(orig_lines[0] + "\n" + p1_lines[1] + "\n" + "\n".join(orig_lines[2:]) + "\n")

        jobs2 = []
        for s_idx in range(6):
            use_scratch = 0 if s_idx < 3 else 1
            prob = warm_prob if use_scratch == 0 else f"{BASE}/tools/dna_{h}.txt"
            out = f"{BASE}/work/p2_{h}_s{s_idx}.txt"
            jobs2.append((h, secs, 5000 + s_idx * 77, prob, out, use_scratch))

        print(f"  Running 6 seeds x {secs}s on {h} (start={best_by_row[h][0]}, bar={bar})...", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            for _, seed, cost, out_p, rc in ex.map(run_seed, jobs2):
                print(f"    [P2 {h} s{seed}] cost={cost} bar={bar} ({cost - bar:+d})", flush=True)
                if cost is not None and cost < best_by_row[h][0]:
                    best_by_row[h] = (cost, out_p)

        r = subprocess.run([PY, f"{BASE}/tools/dna_bank_new.py", h, best_by_row[h][1]], capture_output=True, text=True)
        print(r.stdout.strip(), flush=True)

    print(f"\n=== DNA BIN SWEEP COMPLETE ({time.time()-t0:.1f}s) ===", flush=True)

if __name__ == "__main__":
    main()
PY
