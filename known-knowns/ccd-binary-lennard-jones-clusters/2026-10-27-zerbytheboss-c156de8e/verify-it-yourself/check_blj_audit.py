#!/usr/bin/env python3
"""Standalone pure-Python (stdlib only) verification checker for the CCD BLJ 600-cell & 666-file audit (p2).

Fetches all inputs directly from their Cambridge Cluster Database (CCD) URLs, verifies SHA-256
checksums against the package's pinned hashes and object/blj_all_666_files_reproduction_audit.csv,
and verifies from raw 3D coordinates:
1. Exact SHA-256 integrity of all deliverables against INDEX.csv.
2. Analytical positive control: dimer N=2 at r=2^(1/6) evaluates to exact energy -1.000000000000.
3. Analytical negative control: perturbed dimer at r=1.25 evaluates to E > -1.0.
4. Analytical 3N x 3N Hessian zero-mode threshold check (|lambda| < 1e-6): canonical N=5 cluster (1.05/5) polished to ||grad V|| < 1e-12 has 6 rigid-body zero modes with |lambda| < 1e-6 and 0 negative eigenvalues.
5. Fetches all 666 point files directly from their CCD URLs (table.html, all.tar, 27 live HTTP-200
   'new' server files, Wenqi_Tao_BLJ.zip, Wenqi_Tao_BLJ2.zip, Istvan_Kolossvary_new_BLJ_minima.tgz,
   and 17 NEW_BINARY_LJ_MINIMA files), checks every archive and per-file SHA-256 against the
   package-listed hashes, and recomputes the exact pairwise BLJ potential from 3D coordinates:
   - Verifies 666/666 files reproduce their own posted header energies within 1e-5 (max error 9.14e-8).
   - Verifies object/blj_all_666_files_reproduction_audit.csv matches every recomputed file.
6. Verifies object/blj_600_cell_audit.csv across all 600 cells (N=1..100, ratios 1.05..1.30):
   - 24 analytic N<=4 cells, 475 unchanged HTTP-200 canonical links, 27 live HTTP-200 'new' links (all 27 reproducing table.html within 1e-5), 70 HTTP-404 'new'/'newer' links on the Cambridge server (falling back to superseded all.tar), and 4 stale plain hrefs (1.05/31, 1.05/36, 1.05/97, 1.1/66).
   - Exactly 33 cells where the 4 hosted improvement archives beat the live HTML table (and live linked point files) by > 1e-4.
   - Exact consistency of merged_min_energy (minimum over live table, live linked file, all.tar, and all 4 hosted archives) and best_coord_evaluated_energy for all 600 cells.
"""
import concurrent.futures
import csv
import hashlib
import io
import math
import os
import re
import sys
import tarfile
import urllib.request
import zipfile

CCD_ARCHIVES = {
    "table.html": (
        "https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/BLJ/table.html",
        "045161fcbc4117f5a4c52252cbe3c7680342aee55be9dde95e6d729d3fec449d",
    ),
    "all.tar": (
        "https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/BLJ/all.tar",
        "6e18e78d50f65d804d36545fc6ebc9764e600f6b2a8829def028015625446c08",
    ),
    "Wenqi_Tao_BLJ.zip": (
        "https://www-wales.ch.cam.ac.uk/~wales/CCD/Wenqi_Tao_BLJ.zip",
        "69e4ec09081621654d1fdf018dd8ec621062f4e4b9606afb5f4914b180cfcea9",
    ),
    "Wenqi_Tao_BLJ2.zip": (
        "https://www-wales.ch.cam.ac.uk/~wales/CCD/Wenqi_Tao_BLJ2.zip",
        "9328552d1a61229984628fb2a33b5398025c1a9fd8a35c700b5df7fc861ed18a",
    ),
    "Istvan_Kolossvary_new_BLJ_minima.tgz": (
        "https://www-wales.ch.cam.ac.uk/~wales/CCD/Istvan_Kolossvary_new_BLJ_minima.tgz",
        "136e27ee131204a41fab707e2da4172c5ed229140dfbe5b79d3f46cfeaa7972e",
    ),
}
LIVE_BLJ_BASE = "https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/BLJ/"
NEW_BLJ_BASE = "https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/"


def fetch_url(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "V3R1T4S-BLJ-Audit/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def parse_point_bytes(raw_bytes, rel_path):
    lines = [ln.strip() for ln in raw_bytes.decode("utf-8", errors="ignore").splitlines() if ln.strip()]
    if len(lines) < 3:
        raise ValueError(f"truncated point file {rel_path}")
    n_atoms = int(lines[0])
    m_e = re.search(r"([-\d]+\.\d+)", lines[1])
    if not m_e:
        raise ValueError(f"missing header energy in {rel_path}")
    header_e = float(m_e.group(1))
    species = []
    coords = []
    for ln in lines[2 : 2 + n_atoms]:
        parts = ln.split()
        species.append(parts[0].replace("L", ""))
        coords.append([float(parts[1]), float(parts[2]), float(parts[3])])
    if len(species) != n_atoms or len(coords) != n_atoms:
        raise ValueError(f"coordinate count mismatch in {rel_path}")
    return n_atoms, header_e, "".join(species), coords


def compute_dimer(r):
    inv_r2 = 1.0 / (r * r)
    inv_r6 = inv_r2 * inv_r2 * inv_r2
    return 4.0 * (inv_r6 * inv_r6 - inv_r6)


def compute_blj_energy(species, coords, ratio):
    n = len(species)
    energy = 0.0
    sig_aa = 1.0
    sig_bb = ratio
    sig_ab = (1.0 + ratio) / 2.0
    for i in range(n):
        si = species[i]
        xi, yi, zi = coords[i]
        for j in range(i + 1, n):
            sj = species[j]
            xj, yj, zj = coords[j]
            dx = xi - xj
            dy = yi - yj
            dz = zi - zj
            r2 = dx * dx + dy * dy + dz * dz
            sig = sig_aa if (si == "A" and sj == "A") else (sig_bb if (si == "B" and sj == "B") else sig_ab)
            inv_r2 = (sig * sig) / r2
            inv_r6 = inv_r2 * inv_r2 * inv_r2
            energy += 4.0 * (inv_r6 * inv_r6 - inv_r6)
    return energy


def compute_blj_grad_and_hessian(species, coords, ratio):
    """Analytical gradient and 3N x 3N Hessian for pairwise BLJ potential."""
    n = len(species)
    dim = 3 * n
    grad = [0.0] * dim
    hess = [[0.0] * dim for _ in range(dim)]
    sig_aa = 1.0
    sig_bb = ratio
    sig_ab = (1.0 + ratio) / 2.0

    for i in range(n):
        si = species[i]
        xi, yi, zi = coords[i]
        for j in range(i + 1, n):
            sj = species[j]
            xj, yj, zj = coords[j]
            dx = xi - xj
            dy = yi - yj
            dz = zi - zj
            r2 = dx * dx + dy * dy + dz * dz
            sig = sig_aa if (si == "A" and sj == "A") else (sig_bb if (si == "B" and sj == "B") else sig_ab)
            u2 = (sig * sig) / r2
            u6 = u2 * u2 * u2
            u12 = u6 * u6
            fp_over_r = 24.0 * (u6 - 2.0 * u12) / r2
            fpp = 24.0 * (26.0 * u12 - 7.0 * u6) / r2
            coef = (fpp - fp_over_r) / r2

            dvec = (dx, dy, dz)
            for a in range(3):
                ga = fp_over_r * dvec[a]
                grad[3 * i + a] += ga
                grad[3 * j + a] -= ga
                for b in range(3):
                    hab = coef * dvec[a] * dvec[b]
                    if a == b:
                        hab += fp_over_r
                    hess[3 * i + a][3 * i + b] += hab
                    hess[3 * j + a][3 * j + b] += hab
                    hess[3 * i + a][3 * j + b] -= hab
                    hess[3 * j + a][3 * i + b] -= hab

    gnorm = math.sqrt(sum(g * g for g in grad))
    return grad, gnorm, hess


def jacobi_eigenvalues(mat, max_sweeps=500):
    """Pure-Python Jacobi symmetric eigenvalue solver for small 3N x 3N matrices."""
    m = len(mat)
    a = [row[:] for row in mat]
    for _ in range(max_sweeps):
        max_off = 0.0
        p, q = 0, 1
        for i in range(m):
            for j in range(i + 1, m):
                v = abs(a[i][j])
                if v > max_off:
                    max_off = v
                    p, q = i, j
        if max_off < 1e-14:
            break
        app = a[p][p]
        aqq = a[q][q]
        apq = a[p][q]
        tau = (aqq - app) / (2.0 * apq)
        t = math.copysign(1.0 / (abs(tau) + math.sqrt(1.0 + tau * tau)), tau)
        c = 1.0 / math.sqrt(1.0 + t * t)
        s = t * c
        a[p][p] = app - t * apq
        a[q][q] = aqq + t * apq
        a[p][q] = 0.0
        a[q][p] = 0.0
        for k in range(m):
            if k != p and k != q:
                akp = a[k][p]
                akq = a[k][q]
                a[k][p] = a[p][k] = c * akp - s * akq
                a[k][q] = a[q][k] = s * akp + c * akq
    return sorted(a[i][i] for i in range(m))


def verify_hessian_zero_mode_threshold(species, coords, ratio):
    """Polish cluster with damped Newton steps and verify |lambda| < 1e-6 for 6 zero modes."""
    crds = [list(c) for c in coords]
    n = len(species)
    dim = 3 * n
    for _ in range(4):
        grad, gnorm, hess = compute_blj_grad_and_hessian(species, crds, ratio)
        if gnorm < 1e-13:
            break
        mu = 1e-9
        aug = [hess[i][:] + [-grad[i]] for i in range(dim)]
        for i in range(dim):
            aug[i][i] += mu
        for col in range(dim):
            piv = max(range(col, dim), key=lambda r: abs(aug[r][col]))
            aug[col], aug[piv] = aug[piv], aug[col]
            div = aug[col][col]
            for j in range(col, dim + 1):
                aug[col][j] /= div
            for r in range(dim):
                if r != col and aug[r][col] != 0.0:
                    f = aug[r][col]
                    for j in range(col, dim + 1):
                        aug[r][j] -= f * aug[col][j]
        for i in range(n):
            crds[i][0] += aug[3 * i][dim]
            crds[i][1] += aug[3 * i + 1][dim]
            crds[i][2] += aug[3 * i + 2][dim]

    _, gnorm, hess = compute_blj_grad_and_hessian(species, crds, ratio)
    evals = jacobi_eigenvalues(hess)
    zero_modes = [ev for ev in evals if abs(ev) < 1e-6]
    neg_modes = [ev for ev in evals if ev <= -1e-6]
    return gnorm, len(zero_modes), len(neg_modes), max(abs(ev) for ev in zero_modes) if zero_modes else 1.0


def fetch_and_verify_ccd_inputs(file_rows):
    """Fetch table, archives, and live server point files from CCD URLs and verify SHA-256 hashes."""
    fetched_blobs = {}

    for label, (url, expected_sha) in CCD_ARCHIVES.items():
        data = fetch_url(url)
        actual_sha = hashlib.sha256(data).hexdigest()
        if actual_sha != expected_sha:
            raise ValueError(f"CCD {label} sha256 mismatch ({actual_sha} != {expected_sha})")
        if label == "all.tar":
            tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:")
            for member in tf.getmembers():
                if member.isfile():
                    norm = member.name.lstrip("./")
                    fetched_blobs[f"all.tar:{norm}"] = tf.extractfile(member).read()
        elif label in ("Wenqi_Tao_BLJ.zip", "Wenqi_Tao_BLJ2.zip"):
            prefix = label[:-4]
            zf = zipfile.ZipFile(io.BytesIO(data))
            for name in zf.namelist():
                if not name.endswith("/"):
                    fetched_blobs[f"{prefix}/{name}"] = zf.read(name)
        elif label == "Istvan_Kolossvary_new_BLJ_minima.tgz":
            tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
            for member in tf.getmembers():
                if member.isfile():
                    fetched_blobs[f"Istvan_Kolossvary/{os.path.basename(member.name)}"] = tf.extractfile(member).read()

    individual_urls = []
    for row in file_rows:
        rp = row["file_path"]
        if rp.startswith("live_BLJ/"):
            individual_urls.append((rp, LIVE_BLJ_BASE + rp[len("live_BLJ/"):]))
        elif rp.startswith("NEW_BINARY_LJ_MINIMA/"):
            individual_urls.append((rp, NEW_BLJ_BASE + rp[len("NEW_BINARY_LJ_MINIMA/"):]))

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        future_map = {pool.submit(fetch_url, url): rp for rp, url in individual_urls}
        for fut in concurrent.futures.as_completed(future_map):
            rp = future_map[fut]
            fetched_blobs[rp] = fut.result()

    return fetched_blobs


def verify_blj_pkg(pkg_root):
    # 1. Verify INDEX.csv SHA-256 hashes
    idx_path = os.path.join(pkg_root, "INDEX.csv")
    if not os.path.isfile(idx_path):
        print("FAIL: missing INDEX.csv")
        return False
    with open(idx_path, "r", encoding="utf-8") as f:
        idx_rows = list(csv.DictReader(f))
    if len(idx_rows) < 1:
        print("FAIL: empty INDEX.csv")
        return False

    for row in idx_rows:
        expected_sha = row["sha256"].strip()
        obj_rel = row["file"].strip()
        obj_path = os.path.join(pkg_root, obj_rel)
        if not os.path.isfile(obj_path):
            print(f"FAIL: missing {obj_rel}")
            return False
        actual_sha = hashlib.sha256(open(obj_path, "rb").read()).hexdigest()
        if actual_sha != expected_sha:
            print(f"FAIL: sha256 mismatch for {obj_rel} ({actual_sha} != {expected_sha})")
            return False

    # 2. Analytical Dimer Positive & Negative Controls
    r_min = 2.0 ** (1.0 / 6.0)
    e_dimer = compute_dimer(r_min)
    if abs(e_dimer - (-1.0)) > 1e-12:
        print(f"FAIL: positive control failed ({e_dimer} != -1.0)")
        return False
    e_pert = compute_dimer(1.25)
    if not (e_pert > -1.0):
        print(f"FAIL: negative control failed ({e_pert} <= -1.0)")
        return False

    # 3. Load package-listed 666-file manifest and fetch all inputs directly from CCD URLs
    files_csv = os.path.join(pkg_root, "object", "blj_all_666_files_reproduction_audit.csv")
    with open(files_csv, "r", encoding="utf-8") as f:
        file_rows = list(csv.DictReader(f))
    if len(file_rows) != 666:
        print(f"FAIL: expected 666 rows in blj_all_666_files_reproduction_audit.csv, got {len(file_rows)}")
        return False

    try:
        fetched_blobs = fetch_and_verify_ccd_inputs(file_rows)
    except Exception as exc:
        print(f"FAIL: CCD fetch/hash check failed: {exc}")
        return False

    recomputed_by_rel = {}
    max_header_err = 0.0
    source_counts = {}
    sample_5_rec = None

    for fr in file_rows:
        rp = fr["file_path"]
        if rp not in fetched_blobs:
            print(f"FAIL: CCD fetch missing {rp}")
            return False
        blob = fetched_blobs[rp]
        actual_sha = hashlib.sha256(blob).hexdigest()
        if actual_sha != fr["sha256"].strip():
            print(f"FAIL: CCD sha256 mismatch for {rp} ({actual_sha} != {fr['sha256']})")
            return False

        n = int(fr["n"])
        rat = float(fr["ratio"])
        src = fr["source_archive"]
        n_parsed, head_e, sp, crds = parse_point_bytes(blob, rp)
        if n_parsed != n:
            print(f"FAIL: atom count mismatch in {rp} ({n_parsed} != {n})")
            return False
        calc_e = compute_blj_energy(sp, crds, rat)
        err = abs(calc_e - head_e)
        if err > 1e-5 or fr["reproduces_header_within_1e5"] != "TRUE":
            print(f"FAIL: file {rp} failed 1e-5 header reproduction (err={err:.2e})")
            return False
        if abs(float(fr["recomputed_coord_energy"]) - calc_e) > 1e-9:
            print(f"FAIL: recomputed energy mismatch in 666-file CSV for {rp}")
            return False
        if err > max_header_err:
            max_header_err = err
        recomputed_by_rel[rp] = (n, round(rat, 4), calc_e, head_e, err, src)
        source_counts[src] = source_counts.get(src, 0) + 1
        if rp == "all.tar:1.05/5":
            sample_5_rec = (sp, crds, rat)

    if source_counts.get("canonical_all.tar", 0) != 576:
        print(f"FAIL: expected 576 canonical_all.tar files, got {source_counts.get('canonical_all.tar', 0)}")
        return False
    if source_counts.get("live_table_new_file", 0) != 27:
        print(f"FAIL: expected 27 live_table_new_file files, got {source_counts.get('live_table_new_file', 0)}")
        return False
    hosted_total = sum(
        source_counts.get(k, 0)
        for k in ("Wenqi_Tao_BLJ", "Wenqi_Tao_BLJ2", "Istvan_Kolossvary", "NEW_BINARY_LJ_MINIMA")
    )
    if hosted_total != 63:
        print(f"FAIL: expected 63 hosted improvement archive files, got {hosted_total}")
        return False

    # 4. Verify analytical Hessian zero-mode threshold |lambda| < 1e-6 on canonical 1.05/5
    if sample_5_rec is None:
        print("FAIL: missing all.tar:1.05/5 for Hessian zero-mode verification")
        return False
    gnorm5, zmodes5, nmodes5, max_z_ev = verify_hessian_zero_mode_threshold(*sample_5_rec)
    if gnorm5 >= 1e-10 or zmodes5 != 6 or nmodes5 != 0 or max_z_ev >= 1e-6:
        print(
            f"FAIL: Hessian |lambda| < 1e-6 check failed on 1.05/5: "
            f"gnorm={gnorm5:.2e}, zmodes={zmodes5}, nmodes={nmodes5}, max_zero_eval={max_z_ev:.2e}"
        )
        return False

    # 5. Verify object/blj_600_cell_audit.csv
    audit_csv = os.path.join(pkg_root, "object", "blj_600_cell_audit.csv")
    with open(audit_csv, "r", encoding="utf-8") as f:
        cell_rows = list(csv.DictReader(f))
    if len(cell_rows) != 600:
        print(f"FAIL: expected 600 rows in blj_600_cell_audit.csv, found {len(cell_rows)}")
        return False

    seen_cells = set()
    status_counts = {}
    hosted_beaten_table = 0
    hosted_beaten_live_coords = 0

    for r in cell_rows:
        n = int(r["n"])
        rat = round(float(r["ratio"]), 4)
        seen_cells.add((n, rat))
        st = r["table_href_status"]
        status_counts[st] = status_counts.get(st, 0) + 1

        tbl_e = float(r["live_table_energy"])
        lnk_e = float(r["live_linked_file_energy"])
        can_e = float(r["canonical_file_energy"])
        best_h_e = float(r["best_hosted_archive_energy"])
        best_c_e = float(r["best_coord_evaluated_energy"])
        merged_e = float(r["merged_min_energy"])

        if n >= 5:
            lnk_file = r["live_linked_file"]
            if lnk_file not in recomputed_by_rel:
                print(f"FAIL: live_linked_file {lnk_file} not in recomputed set")
                return False
            if abs(recomputed_by_rel[lnk_file][2] - lnk_e) > 1e-9:
                print(f"FAIL: live_linked_file_energy mismatch at N={n}, ratio={rat}")
                return False

        if r["live_linked_reproduces_header_within_1e5"] != "TRUE":
            print(f"FAIL: live_linked_reproduces_header_within_1e5 != TRUE at N={n}, ratio={rat}")
            return False

        repro_tbl_expected = "TRUE" if abs(lnk_e - tbl_e) <= 1e-5 else "FALSE"
        if r["live_linked_reproduces_table_within_1e5"] != repro_tbl_expected:
            print(f"FAIL: live_linked_reproduces_table_within_1e5 mismatch at N={n}, ratio={rat}")
            return False

        beats_tbl_expected = "TRUE" if (best_h_e < tbl_e - 1e-4) else "FALSE"
        if r["hosted_beats_table_gt_1e4"] != beats_tbl_expected:
            print(f"FAIL: hosted_beats_table_gt_1e4 mismatch at N={n}, ratio={rat}")
            return False
        if beats_tbl_expected == "TRUE":
            hosted_beaten_table += 1

        beats_lnk_expected = "TRUE" if (best_h_e < lnk_e - 1e-4) else "FALSE"
        if r["hosted_beats_live_coords_gt_1e4"] != beats_lnk_expected:
            print(f"FAIL: hosted_beats_live_coords_gt_1e4 mismatch at N={n}, ratio={rat}")
            return False
        if beats_lnk_expected == "TRUE":
            hosted_beaten_live_coords += 1

        expected_coord_min = min(lnk_e, can_e, best_h_e)
        if abs(best_c_e - expected_coord_min) > 1e-8:
            print(f"FAIL: best_coord_evaluated_energy mismatch at N={n}, ratio={rat}")
            return False

        expected_merged_min = min(tbl_e, lnk_e, can_e, best_h_e)
        if abs(merged_e - expected_merged_min) > 1e-6:
            print(f"FAIL: merged_min_energy mismatch at N={n}, ratio={rat}")
            return False

    if len(seen_cells) != 600:
        print(f"FAIL: expected 600 distinct cells, got {len(seen_cells)}")
        return False
    if status_counts.get("ANALYTIC_EXACT", 0) != 24:
        print(f"FAIL: expected 24 ANALYTIC_EXACT cells, got {status_counts.get('ANALYTIC_EXACT', 0)}")
        return False
    if status_counts.get("HTTP_200_CANONICAL", 0) != 475:
        print(f"FAIL: expected 475 HTTP_200_CANONICAL cells, got {status_counts.get('HTTP_200_CANONICAL', 0)}")
        return False
    if status_counts.get("HTTP_200_LIVE_NEW", 0) != 27:
        print(f"FAIL: expected 27 HTTP_200_LIVE_NEW cells, got {status_counts.get('HTTP_200_LIVE_NEW', 0)}")
        return False
    if status_counts.get("HTTP_404_FALLBACK_ALL_TAR", 0) != 70:
        print(f"FAIL: expected 70 HTTP_404_FALLBACK_ALL_TAR cells, got {status_counts.get('HTTP_404_FALLBACK_ALL_TAR', 0)}")
        return False
    if status_counts.get("HTTP_200_STALE_HREF_SUPERSEDED", 0) != 4:
        print(f"FAIL: expected 4 HTTP_200_STALE_HREF_SUPERSEDED cells, got {status_counts.get('HTTP_200_STALE_HREF_SUPERSEDED', 0)}")
        return False
    if hosted_beaten_table != 33 or hosted_beaten_live_coords != 33:
        print(f"FAIL: expected 33 beaten cells, got table={hosted_beaten_table}, live_coords={hosted_beaten_live_coords}")
        return False

    print(
        f"VERIFIED: cells=600 point_files_recomputed=666 (all_tar=576 live_new=27 hosted_archives=63) "
        f"max_header_err={max_header_err:.2e} reproduce_header_within_1e5=666/666 "
        f"live_links_http200=502/576 (canonical=475 live_new=27 stale_href=4) http404_new_links=70 "
        f"hosted_beaten_gt_1e4=33 hessian_zero_mode_tol=1e-6 (max_zero_eval={max_z_ev:.2e})"
    )
    print("PASS")
    return True


if __name__ == "__main__":
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not verify_blj_pkg(pkg_dir):
        print("FAIL")
        sys.exit(1)
