import json, math, hashlib, pathlib

ws = pathlib.Path("/workspace/v3r1t4s-hunt-dec28/ccd-sutton-chen-clusters")
tables = json.loads((ws / "baselines/ccd_tables.json").read_text())

PARAMS = {
    "12-6": (12, 6, 144.41),
    "9-6":  (9,  6, 39.432),
    "10-8": (10, 8, 34.408),
}

def sc_energy(coords, n, m, c):
    N = len(coords)
    rho = [0.0] * N
    e_rep = 0.0
    for i in range(N):
        xi, yi, zi = coords[i]
        for j in range(i + 1, N):
            dx = xi - coords[j][0]
            dy = yi - coords[j][1]
            dz = zi - coords[j][2]
            r2 = dx*dx + dy*dy + dz*dz
            inv_r2 = 1.0 / r2
            rm = inv_r2 ** (m / 2.0)
            rn = inv_r2 ** (n / 2.0)
            e_rep += rn
            rho[i] += rm
            rho[j] += rm
    return e_rep - c * sum(math.sqrt(r) for r in rho)

print("=== TAR SHA-256 ===")
for v in ["12-6", "9-6", "10-8"]:
    h = hashlib.sha256((ws / f"baselines/all_{v}.tar").read_bytes()).hexdigest()
    print(f"  all_{v}.tar: {h}")

print("\n=== INDEPENDENT PYTHON AUDIT: 2 FAILING FILES PLUS 1 FORMAT DEFECT ===")
for v, N in [("9-6", 23), ("10-8", 12), ("10-8", 21)]:
    p = ws / f"baselines/points_{v}/points/{N}"
    lines = [ln.strip() for ln in p.read_text().splitlines() if ln.strip()]
    e_tab = next(r["energy"] for r in tables[v] if r["N"] == N)
    hdr1 = [float(x) for x in lines[0].split()]
    coords1 = [[float(x) for x in ln.split()] for ln in lines[1:1+N]]
    n_true, m_true, c_true = PARAMS[v]
    e_hdr1 = sc_energy(coords1, hdr1[3], hdr1[4], hdr1[1])
    e_true1 = sc_energy(coords1, n_true, m_true, c_true)
    print(f"\n[{v} N={N}] lines={len(lines)} (expected {N+1}), E_table={e_tab:.4f}")
    print(f"  Block 1 header: eps={hdr1[0]} c={hdr1[1]} a={hdr1[2]} n={hdr1[3]} m={hdr1[4]}")
    print(f"  Block 1 E(header params) = {e_hdr1:.6f} (diff vs table = {e_hdr1 - e_tab:+.4f})")
    print(f"  Block 1 E(true {v} params) = {e_true1:.6f} (diff vs table = {e_true1 - e_tab:+.4f})")
    if len(lines) >= 2 * (N + 1):
        hdr2 = [float(x) for x in lines[N+1].split()]
        coords2 = [[float(x) for x in ln.split()] for ln in lines[N+2:2*N+2]]
        e_true2 = sc_energy(coords2, n_true, m_true, c_true)
        print(f"  Block 2 header: eps={hdr2[0]} c={hdr2[1]} a={hdr2[2]} n={hdr2[3]} m={hdr2[4]}")
        print(f"  Block 2 E(true {v} params) = {e_true2:.6f} (diff vs table = {e_true2 - e_tab:+.6f})")
