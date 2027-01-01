#!/usr/bin/env python3
"""
JPL SBDB and MPC observation fetch helpers for asteroid precovery bundle builds.

Provides `fetch_sbdb_full_cov(pdes)` and `fetch_mpc_obs(pdes)` used by
`build_both_precovery_bundles.py` and `lov_ps1_short_arc_hunter.py`.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
import numpy as np

HERE_DIR = os.path.dirname(os.path.abspath(__file__))
VERIFY_DIR = os.path.join(os.path.dirname(HERE_DIR), "verify-it-yourself")
if VERIFY_DIR not in sys.path:
    sys.path.insert(0, VERIFY_DIR)

import nbody_precovery as nb

DEFAULT_USER_AGENT = "V3R1T4S-research-agent"
DEFAULT_MPC_GET_OBS_URL = "https://data.minorplanetcenter.net/api/get-obs"


def fetch_sbdb_full_cov(pdes, timeout=25, sbdb_url=None):
    """Fetch full-precision orbital elements and 6x6 covariance matrix from NASA/JPL SBDB."""
    if sbdb_url is None:
        env_url = os.environ.get("SBDB_API_URL")
        if env_url:
            sbdb_url = env_url
        else:
            sbdb_url = (
                "https://ssd-api.jpl.nasa.gov/sbdb.api?"
                f"sstr={urllib.parse.quote(pdes)}&cov=mat&full-prec=1"
            )
    req = urllib.request.Request(sbdb_url, headers={"User-Agent": DEFAULT_USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    orb = data.get("orbit") or {}
    cov_blk = orb.get("covariance")
    if not cov_blk or not cov_blk.get("data") or not cov_blk.get("elements"):
        raise RuntimeError(f"SBDB response for {pdes!r} is missing full orbit covariance")

    cov_mat = np.array([[float(x) for x in row] for row in cov_blk["data"]], dtype=np.float64)
    el_dict = {e["name"]: float(e["value"]) for e in cov_blk["elements"]}
    el_vec = np.array(
        [el_dict["e"], el_dict["q"], el_dict["tp"], el_dict["om"], el_dict["w"], el_dict["i"]],
        dtype=np.float64,
    )
    cov_epoch = float(cov_blk["epoch"])
    phys = {
        p["name"]: float(p["value"])
        for p in (data.get("phys_par") or [])
        if p.get("value") is not None
    }
    info = {
        "sbdb_url": sbdb_url,
        "el_vec": el_vec,
        "cov_mat": cov_mat,
        "cov_epoch": cov_epoch,
        "H": phys.get("H", 18.0),
        "G": phys.get("G", 0.15),
        "first_obs": orb.get("first_obs"),
        "last_obs": orb.get("last_obs"),
        "data_arc": float(orb["data_arc"]) if orb.get("data_arc") is not None else None,
        "n_obs_used": int(orb["n_obs_used"]),
        "condition_code": str(orb.get("condition_code")),
    }
    return data, info


def fetch_mpc_obs(pdes, timeout=25, mpc_url=None):
    """Fetch OBS80 astrometric observations from the Minor Planet Center get-obs API."""
    if mpc_url is None:
        mpc_url = os.environ.get("MPC_GET_OBS_URL", DEFAULT_MPC_GET_OBS_URL)
    payload = json.dumps({"desigs": [pdes], "output_format": ["OBS80"]}).encode("utf-8")
    req = urllib.request.Request(
        mpc_url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": DEFAULT_USER_AGENT,
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if not data:
        raise RuntimeError(f"MPC get-obs returned empty response for {pdes!r}")
    first = data[0]
    if isinstance(first, list):
        first = first[0]
    obs80_str = first.get("OBS80", "") if isinstance(first, dict) else ""
    if not obs80_str.strip():
        raise RuntimeError(f"MPC get-obs returned no OBS80 observations for {pdes!r}")

    mpc_obs = []
    for ln in obs80_str.splitlines():
        parsed = nb.parse_obs80_line(ln)
        if parsed is not None and parsed["obs_code"] in nb.MPC_OBS_COORDS:
            mpc_obs.append(parsed)
    return obs80_str, mpc_obs
