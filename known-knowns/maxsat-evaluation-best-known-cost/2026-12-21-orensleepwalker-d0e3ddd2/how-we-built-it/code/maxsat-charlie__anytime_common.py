"""
Shared helpers for running 2024-2026 anytime MaxSAT solvers (SPB-MaxSAT, TT-Open-WBO-Inc,
and OR-Tools CP-SAT with optional warm-start hints) and strictly verifying full wins against
`wcnf_check.py` + `gbdc.wcnfhash`.
"""
import datetime
import glob
import hashlib
import json
import lzma
import os
import re
import resource
import subprocess
import time
import uuid

import gbdc

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
SCOUT_CODE = "WORKSPACE/scans/2026-12-03-maxsat-scout/code"
PY_BIN = "WORKSPACE/.venv-research/bin/python"
SPB_BIN = os.path.join(CHARLIE_DIR, "solvers", "SPB-MaxSAT", "SPB-MaxSAT")
TTWBO_BIN = os.path.join(CHARLIE_DIR, "solvers", "tt-open-wbo-inc", "code", "tt-open-wbo-inc-IntelSATSolver_release")
CPSAT_WORKER = os.path.join(CHARLIE_DIR, "maxsat_worker.py")
WINS_DIR = os.path.join(CHARLIE_DIR, "wins")
LOGS_DIR = os.path.join(CHARLIE_DIR, "logs")
os.makedirs(WINS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)


def now_s() -> str:
    return datetime.datetime.now().strftime("%H:%M:%S")


def resolve_ttwbo_bin() -> str | None:
    candidates = [
        TTWBO_BIN,
        os.path.join(CHARLIE_DIR, "solvers", "tt-open-wbo-inc", "code", "tt-open-wbo-inc-IntelSATSolver"),
        os.path.join(CHARLIE_DIR, "solvers", "tt-open-wbo-inc", "code", "tt-open-wbo-inc-Glucose4_1_release"),
        os.path.join(CHARLIE_DIR, "solvers", "tt-open-wbo-inc", "code", "tt-open-wbo-inc-Glucose4_1"),
    ]
    for p in candidates:
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


def wcnf_xz_to_old_wcnf(xz_path: str, out_path: str) -> dict:
    """
    2-pass streaming converter from old or new (h / w) .wcnf.xz to old `p wcnf <nv> <nc> <top>`
    format so Python memory stays < 50 MB even on 10M-clause instances.
    """
    header_nv = 0
    max_var = 0
    old_top = None
    nh = 0
    ns = 0
    wsum = 0

    with lzma.open(xz_path, "rt", errors="replace") as fi:
        for line in fi:
            s = line.strip()
            if not s or s[0] == "c":
                continue
            toks = s.split()
            if toks[0] == "p":
                if len(toks) >= 3:
                    header_nv = max(header_nv, int(toks[2]))
                if len(toks) >= 5:
                    old_top = int(toks[4])
                continue
            for x in toks[1:-1]:
                v = abs(int(x))
                if v > max_var:
                    max_var = v
            if toks[0] == "h":
                nh += 1
            else:
                w = int(toks[0])
                if old_top is not None and w >= old_top:
                    nh += 1
                else:
                    wsum += w
                    ns += 1

    nv = max(header_nv, max_var)
    nc = nh + ns
    top = wsum + 1
    if top >= (1 << 62):
        raise ValueError(f"top={top} >= 2^62 overflow risk for {xz_path}")

    top_s = str(top)
    with lzma.open(xz_path, "rt", errors="replace") as fi, open(out_path, "w") as fo:
        fo.write(f"p wcnf {nv} {nc} {top_s}\n")
        for line in fi:
            s = line.strip()
            if not s or s[0] == "c" or s[0] == "p":
                continue
            toks = s.split(None, 1)
            if toks[0] == "h":
                fo.write(f"{top_s} {toks[1]}\n")
            elif old_top is not None:
                w = int(toks[0])
                if w >= old_top:
                    fo.write(f"{top_s} {toks[1]}\n")
                else:
                    fo.write(f"{s}\n")
            else:
                fo.write(f"{s}\n")

    return {"nv": nv, "nc": nc, "top": top, "nh": nh, "ns": ns, "wsum": wsum}


def wcnf_xz_decompress(xz_path: str, out_path: str) -> int:
    """Decompress .wcnf.xz verbatim (preserving original new/old WCNF format) and return nv."""
    nv = 0
    with lzma.open(xz_path, "rt", errors="replace") as fi, open(out_path, "w") as fo:
        for line in fi:
            fo.write(line)
            s = line.strip()
            if not s or s[0] == "c":
                continue
            toks = s.split()
            if toks[0] == "p":
                if len(toks) >= 3:
                    nv = max(nv, int(toks[2]))
                continue
            lits = toks[1:-1] if toks[0] in ("h",) or len(toks) >= 2 else []
            for x in lits:
                v = abs(int(x))
                if v > nv:
                    nv = v
    return nv


def parse_v_model_to_sol(stdout_text: str, nv: int, out_sol: str) -> int | None:
    """
    Parse the final `o <cost>` and `v <01-string or signed literals>` from solver output
    and normalize into `<signed literals>` written to `out_sol`.
    Returns reported_cost (or None if no `v ` line was found).
    """
    last_o = None
    v_tokens = []
    for line in stdout_text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("o "):
            parts = s.split()
            if len(parts) >= 2:
                try:
                    last_o = int(parts[1])
                except ValueError:
                    pass
        elif s == "v" or s.startswith("v "):
            rest = s[1:].strip()
            if rest:
                # Could be continuation across multiple v lines or single v 0101...
                v_tokens.append(rest)

    if not v_tokens:
        return None

    # Check if the last `v` line (or joined v lines) is a pure 01 binary string
    # SPB-MaxSAT prints one single line `v 010101...` of length num_vars
    # TT-Open-WBO-Inc may print `v 0101...` OR `v 1 -2 3 ...`
    last_line = v_tokens[-1]
    if len(last_line) >= 1 and set(last_line) <= {"0", "1"} and len(last_line) >= nv:
        bits = last_line[:nv]
        tmp = out_sol + ".tmp"
        with open(tmp, "w") as fo:
            fo.write(" ".join(str(i + 1 if ch == "1" else -(i + 1)) for i, ch in enumerate(bits)) + "\n")
        os.replace(tmp, out_sol)
        return last_o if last_o is not None else -1

    # Otherwise join all v tokens as signed literals (or concatenated 01 strings)
    joined = " ".join(v_tokens).strip()
    if joined and set(joined.replace(" ", "")) <= {"0", "1"}:
        bits = joined.replace(" ", "")
        if len(bits) >= nv:
            bits = bits[:nv]
            tmp = out_sol + ".tmp"
            with open(tmp, "w") as fo:
                fo.write(" ".join(str(i + 1 if ch == "1" else -(i + 1)) for i, ch in enumerate(bits)) + "\n")
            os.replace(tmp, out_sol)
            return last_o if last_o is not None else -1

    vals = {}
    for tok in joined.split():
        try:
            x = int(tok)
        except ValueError:
            continue
        if x != 0:
            vals[abs(x)] = (x > 0)
    if not vals:
        return None
    for v in range(1, nv + 1):
        vals.setdefault(v, False)
    tmp = out_sol + ".tmp"
    with open(tmp, "w") as fo:
        fo.write(" ".join(str(v if vals[v] else -v) for v in range(1, nv + 1)) + "\n")
    os.replace(tmp, out_sol)
    return last_o if last_o is not None else -1


def best_banked_cost(h: str) -> int | None:
    pat = os.path.join(WINS_DIR, f"WIN_*_{h[:10]}_*.sol")
    best = None
    for p in glob.glob(pat):
        m = re.search(r"_(\d+)\.sol$", os.path.basename(p))
        if m:
            c = int(m.group(1))
            if best is None or c < best:
                best = c
    return best


def verify_and_bank(rec: dict, sol_path: str, solver_tag: str, dt: float) -> dict | None:
    inst_path = rec["path"]
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    try:
        actual_h = gbdc.wcnfhash(inst_path)
    except Exception as e:
        print(f"[{now_s()}] [HASH ERR] {fam} {h[:10]}: {e}", flush=True)
        return None
    if actual_h != h:
        print(f"[{now_s()}] [HASH MISMATCH] {fam} {h[:10]} != {actual_h}", flush=True)
        return None

    p = subprocess.run(
        [PY_BIN, os.path.join(SCOUT_CODE, "wcnf_check.py"), inst_path, sol_path],
        capture_output=True,
        text=True,
    )
    out = p.stdout.strip()
    if p.returncode != 0 or not out.startswith("valid "):
        print(f"[{now_s()}] [VERIFY FAIL] {fam} {h[:10]} ({solver_tag}): {out}", flush=True)
        return None

    cost = int(out.split()[1])
    res = {
        "hash": h,
        "family": fam,
        "bkc": bkc,
        "cost": cost,
        "margin": cost - bkc,
        "solver": solver_tag,
        "secs": round(dt, 2),
        "checker": out,
        "banked": False,
    }
    if cost < bkc:
        prev_best = best_banked_cost(h)
        if prev_best is not None and cost >= prev_best:
            res["note"] = f"already banked better/equal ({prev_best})"
            return res
        # Remove superseded win files for this hash if strictly improved
        for old_p in glob.glob(os.path.join(WINS_DIR, f"WIN_*_{h[:10]}_*.sol")):
            try:
                os.remove(old_p)
            except OSError:
                pass
        win_fn = f"WIN_{fam}_{h[:10]}_{cost}.sol"
        win_path = os.path.join(WINS_DIR, win_fn)
        with open(sol_path, "rb") as src, open(win_path, "wb") as dst:
            blob = src.read()
            dst.write(blob)
        sha = hashlib.sha256(blob).hexdigest()
        res["file"] = win_fn
        res["sha256"] = sha
        res["banked"] = True
        print(
            f"[{now_s()}] *** FULL WIN BANKED: {fam} {h[:10]} | cost={cost} < bkc={bkc} "
            f"(margin={cost - bkc:+d}) | {solver_tag} ({dt:.1f}s) | {out} | sha={sha[:16]} ***",
            flush=True,
        )
    return res


def _make_mem_preexec(mem_mb: int):
    def _pre():
        try:
            lim = mem_mb * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def run_spb(rec: dict, secs: int, seed: int, work_dir: str, keep_sol_path: str | None = None, mem_mb: int = 2200) -> dict:
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    tag = f"{h[:10]}_spb_{seed}_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    plain = os.path.join(work_dir, f"{tag}.wcnf")
    sol = keep_sol_path or os.path.join(work_dir, f"{tag}.sol")
    t0 = time.time()
    proc = None
    try:
        info = wcnf_xz_to_old_wcnf(rec["path"], plain)
        nv = info["nv"]
        cmd = [SPB_BIN, plain, "-seed", str(seed), "-cutoff", str(secs + 20)]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, preexec_fn=_make_mem_preexec(mem_mb))
        timed_out = False
        try:
            stdout, stderr = proc.communicate(timeout=secs)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.terminate()
            try:
                stdout, stderr = proc.communicate(timeout=12)
            except subprocess.TimeoutExpired:
                proc.kill()
                stdout, stderr = proc.communicate()
        dt = time.time() - t0
        rep = parse_v_model_to_sol(stdout, nv, sol)
        if rep is None or not os.path.exists(sol):
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": f"spb_{secs}s_s{seed}", "bkc": bkc, "cost": None, "margin": None, "status": "NO_MODEL", "secs": round(dt, 2), "rc": proc.returncode}
        ver = verify_and_bank(rec, sol, f"spb_{secs}s_s{seed}", dt)
        if ver is None:
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": f"spb_{secs}s_s{seed}", "bkc": bkc, "cost": None, "margin": None, "status": "INVALID", "secs": round(dt, 2), "rc": proc.returncode}
        ver["size_bucket"] = rec.get("size_bucket")
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        ver["timed_out"] = timed_out
        return ver
    except Exception as e:
        return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": f"spb_{secs}s_s{seed}", "bkc": bkc, "cost": None, "margin": None, "status": f"ERR:{e}", "secs": round(time.time() - t0, 2)}
    finally:
        if proc is not None and proc.poll() is None:
            proc.kill()
        if os.path.exists(plain):
            try:
                os.remove(plain)
            except OSError:
                pass
        if keep_sol_path is None and os.path.exists(sol):
            try:
                os.remove(sol)
            except OSError:
                pass


def run_ttwbo(rec: dict, secs: int, work_dir: str, extra_args: list[str] | None = None, keep_sol_path: str | None = None, solver_label: str | None = None, mem_mb: int = 2200) -> dict:
    bin_path = resolve_ttwbo_bin()
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    label = solver_label or f"ttwbo_{secs}s"
    if not bin_path:
        return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": "NO_BINARY", "secs": 0.0}
    tag = f"{h[:10]}_ttwbo_{int(time.time()*1000)%100000}_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    plain = os.path.join(work_dir, f"{tag}.wcnf")
    sol = keep_sol_path or os.path.join(work_dir, f"{tag}.sol")
    t0 = time.time()
    proc = None
    try:
        nv = wcnf_xz_decompress(rec["path"], plain)
        cmd = [bin_path] + (extra_args or []) + [plain]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, preexec_fn=_make_mem_preexec(mem_mb))
        timed_out = False
        try:
            stdout, stderr = proc.communicate(timeout=secs)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.terminate()
            try:
                stdout, stderr = proc.communicate(timeout=12)
            except subprocess.TimeoutExpired:
                proc.kill()
                stdout, stderr = proc.communicate()
        dt = time.time() - t0
        rep = parse_v_model_to_sol(stdout, nv, sol)
        if rep is None or not os.path.exists(sol):
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": "NO_MODEL", "secs": round(dt, 2), "rc": proc.returncode}
        ver = verify_and_bank(rec, sol, label, dt)
        if ver is None:
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": "INVALID", "secs": round(dt, 2), "rc": proc.returncode}
        ver["size_bucket"] = rec.get("size_bucket")
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        ver["timed_out"] = timed_out
        return ver
    except Exception as e:
        return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": f"ERR:{e}", "secs": round(time.time() - t0, 2)}
    finally:
        if proc is not None and proc.poll() is None:
            proc.kill()
        if os.path.exists(plain):
            try:
                os.remove(plain)
            except OSError:
                pass
        if keep_sol_path is None and os.path.exists(sol):
            try:
                os.remove(sol)
            except OSError:
                pass


def run_cpsat(rec: dict, secs: int, threads: int, work_dir: str, hint_sol: str | None = None, solver_label: str | None = None) -> dict:
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    label = solver_label or f"cpsat_{threads}w_{secs}s" + ("_hint" if hint_sol else "")
    sol = os.path.join(work_dir, f"{h[:10]}_cpsat_{threads}w_{int(time.time()*1000)%100000}_{uuid.uuid4().hex[:6]}.sol")
    cmd = [PY_BIN, CPSAT_WORKER, rec["path"], "cpsat", str(secs), sol, str(threads)]
    if hint_sol and os.path.exists(hint_sol):
        cmd.append(hint_sol)
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=secs + 180)
        dt = time.time() - t0
        out = p.stdout.strip()
        if not os.path.exists(sol):
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": f"NO_MODEL({out})", "secs": round(dt, 2), "rc": p.returncode}
        ver = verify_and_bank(rec, sol, label, dt)
        if ver is None:
            return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": "INVALID", "secs": round(dt, 2), "rc": p.returncode}
        ver["size_bucket"] = rec.get("size_bucket")
        m_lb = re.search(r"\blb=(-?\d+)", out)
        if m_lb:
            ver["lb"] = int(m_lb.group(1))
        m_li = re.search(r"\blast_impr=([0-9.]+)", out)
        if m_li:
            ver["last_impr_secs"] = float(m_li.group(1))
        is_opt = "OPTIMUM" in out
        ver["proven_opt"] = is_opt
        ver["status"] = "WIN" if ver["cost"] < bkc else ("OPT_TIE" if is_opt else ("TIE" if ver["cost"] == bkc else "FEAS"))
        return ver
    except Exception as e:
        return {"hash": h, "family": fam, "size_bucket": rec.get("size_bucket"), "solver": label, "bkc": bkc, "cost": None, "margin": None, "status": f"ERR:{e}", "secs": round(time.time() - t0, 2)}
    finally:
        if os.path.exists(sol):
            try:
                os.remove(sol)
            except OSError:
                pass
