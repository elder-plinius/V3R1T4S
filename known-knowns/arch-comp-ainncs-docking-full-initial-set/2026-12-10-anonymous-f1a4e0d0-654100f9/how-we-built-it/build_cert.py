#!/usr/bin/env python3
"""Standalone builder for the 5-tier continuous-time (V-b) certificate of
ARCH-COMP AINNCS 2D Spacecraft Docking (arch-comp-ainncs-docking-full-initial-set).

Self-contained: uses only Python stdlib + numpy + mpmath.
Example:
  OMP_NUM_THREADS=4 python3 how-we-built-it/build_cert.py --model model.onnx --out-dir rebuilt_cert
"""
import argparse
import gzip
import hashlib
import json
import math
import os
import shutil
import time
from fractions import Fraction
import numpy as np
import mpmath as mp

MODEL_SHA256_EXPECTED = "cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7"
EPS = 2.0 ** -53
TIERS = [
    (2, 1, 1, 25),   # tier 0: ds=2, dv=0.04
    (2, 1, 1, 50),   # tier 1: ds=2, dv=0.02
    (2, 1, 1, 100),  # tier 2: ds=2, dv=0.01
    (1, 1, 1, 100),  # tier 3: ds=1, dv=0.01
    (1, 1, 1, 200),  # tier 4: ds=1, dv=0.005
]
MAX_TIER = 4


def gamma_bound(n_terms: int) -> float:
    nu = n_terms * EPS
    return 2.0 * (nu / (1.0 - nu))


G6 = gamma_bound(6)
G256 = gamma_bound(258)


def dn(x: float, steps: int = 1) -> float:
    x = float(x)
    for _ in range(steps):
        x = math.nextafter(x, -math.inf)
    return x


def up(x: float, steps: int = 1) -> float:
    x = float(x)
    for _ in range(steps):
        x = math.nextafter(x, math.inf)
    return x


def cw_expm_mp(tau_frac: Fraction, dps: int = 80):
    mp.mp.dps = dps
    n = mp.mpf("0.001027")
    m = mp.mpf("12")
    tau = mp.mpf(tau_frac.numerator) / mp.mpf(tau_frac.denominator)
    M = mp.zeros(6, 6)
    M[0, 2] = 1; M[1, 3] = 1
    M[2, 0] = 3 * n * n; M[2, 3] = 2 * n; M[2, 4] = 1 / m
    M[3, 2] = -2 * n; M[3, 5] = 1 / m
    E = mp.expm(M * tau)
    return [[E[i, j] for j in range(4)] for i in range(4)], [[E[i, 4 + j] for j in range(2)] for i in range(4)]


def precompute_tau_slices(M_slices: int = 8):
    pts = [cw_expm_mp(Fraction(r, M_slices), 80) for r in range(M_slices + 1)]
    Phi_lo = np.zeros((M_slices, 4, 4)); Phi_hi = np.zeros((M_slices, 4, 4))
    Gam_lo = np.zeros((M_slices, 4, 2)); Gam_hi = np.zeros((M_slices, 4, 2))
    for r in range(M_slices):
        Pa, Ga = pts[r]; Pb, Gb = pts[r + 1]
        for i in range(4):
            for j in range(4):
                va, vb = float(Pa[i][j]), float(Pb[i][j])
                Phi_lo[r, i, j] = dn(min(va, vb), 2); Phi_hi[r, i, j] = up(max(va, vb), 2)
            for j in range(2):
                va, vb = float(Ga[i][j]), float(Gb[i][j])
                Gam_lo[r, i, j] = dn(min(va, vb), 2); Gam_hi[r, i, j] = up(max(va, vb), 2)
    P1, G1 = pts[-1]
    P1_lo = np.array([[dn(float(P1[i][j]), 2) for j in range(4)] for i in range(4)])
    P1_hi = np.array([[up(float(P1[i][j]), 2) for j in range(4)] for i in range(4)])
    G1_lo = np.array([[dn(float(G1[i][j]), 2) for j in range(2)] for i in range(4)])
    G1_hi = np.array([[up(float(G1[i][j]), 2) for j in range(2)] for i in range(4)])
    return Phi_lo, Phi_hi, Gam_lo, Gam_hi, P1_lo, P1_hi, G1_lo, G1_hi


def load_onnx_weights(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == MODEL_SHA256_EXPECTED, f"model.onnx sha256 mismatch: {sha}"

    def rv(buf, i):
        s = v = 0
        while True:
            b = buf[i]; i += 1
            v |= (b & 0x7F) << s
            if not (b & 0x80):
                return v, i
            s += 7

    def pm(buf):
        out = []; i = 0; n = len(buf)
        while i < n:
            tag, i = rv(buf, i)
            fn, wt = tag >> 3, tag & 7
            if wt == 0: val, i = rv(buf, i)
            elif wt == 1: val = buf[i:i+8]; i += 8
            elif wt == 2: l, i = rv(buf, i); val = buf[i:i+l]; i += l
            elif wt == 5: val = buf[i:i+4]; i += 4
            else: raise ValueError(f"wire type {wt}")
            out.append((fn, wt, val))
        return out

    g = pm([v for f, w, v in pm(raw) if f == 7][0])
    t = {}
    for init in [v for f, w, v in g if f == 5]:
        tf = pm(init)
        dims = [v for f, w, v in tf if f == 1]
        name = [v.decode() for f, w, v in tf if f == 8][0]
        data = [v for f, w, v in tf if f == 9][0]
        t[name] = np.frombuffer(data, dtype="<f4").reshape(dims).copy()
    return sha, {
        "W_pre": t["model/preprocess_norm_scale/MatMul/ReadVariableOp:0"].astype(np.float64),
        "W1": t["model/model/fc_1/MatMul/ReadVariableOp:0"].astype(np.float64),
        "b1": t["model/model/fc_1/BiasAdd/ReadVariableOp:0"].astype(np.float64),
        "W2": t["model/model/fc_2/MatMul/ReadVariableOp:0"].astype(np.float64),
        "b2": t["model/model/fc_2/BiasAdd/ReadVariableOp:0"].astype(np.float64),
        "W3": t["model/model/fc_out/MatMul/ReadVariableOp:0"].astype(np.float64),
        "b3": t["model/model/fc_out/BiasAdd/ReadVariableOp:0"].astype(np.float64),
        "W_post": t["model/postprocess_filter_std_clip/MatMul/ReadVariableOp:0"].astype(np.float64),
    }


def exact_tanh_intercepts(l, u, alpha):
    alpha = np.clip(alpha, 0.0, 1.0)
    tl, tu = np.tanh(l), np.tanh(u)
    pad_l = 8.0 * EPS * (1.0 + np.abs(alpha * l))
    pad_u = 8.0 * EPS * (1.0 + np.abs(alpha * u))
    bU = np.maximum((tl - alpha * l) + pad_l, (tu - alpha * u) + pad_u)
    bL = np.minimum((tl - alpha * l) - pad_l, (tu - alpha * u) - pad_u)
    mid_a = (alpha > 1e-14) & (alpha < 1.0)
    tiny_a = (alpha > 0.0) & (alpha <= 1e-14)
    r_hi = np.sqrt(np.clip(1.0 - alpha + 2.0 * EPS, 0.0, 1.0))
    r_lo = np.sqrt(np.clip(1.0 - alpha - 2.0 * EPS, 0.0, 1.0))
    z_lo = np.where(mid_a, np.arctanh(np.minimum(r_lo, 1.0 - 1e-15)) - 8.0 * EPS, 0.0)
    z_hi = np.where(mid_a, np.arctanh(np.minimum(r_hi, 1.0 - 1e-15)) + 8.0 * EPS, 0.0)
    v_s_hi = (r_hi - alpha * np.maximum(0.0, z_lo)) + 16.0 * EPS * (1.0 + np.abs(alpha * z_hi))
    ov_pos = mid_a & (z_hi >= l) & (z_lo <= u)
    bU = np.where(ov_pos, np.maximum(bU, v_s_hi), bU)
    ov_neg = mid_a & (-z_lo >= l) & (-z_hi <= u)
    bL = np.where(ov_neg, np.minimum(bL, -v_s_hi), bL)
    bU = np.where(tiny_a & (u >= 16.0), np.maximum(bU, 1.0 - alpha * np.maximum(16.0, l) + 8.0 * EPS), bU)
    bL = np.where(tiny_a & (l <= -16.0), np.minimum(bL, -1.0 - alpha * np.minimum(-16.0, u) - 8.0 * EPS), bL)
    return bL, bU


class FastCrown:
    def __init__(self, w):
        self.wpre_diag = np.diag(w["W_pre"]).copy()
        self.W1 = w["W1"]; self.b1 = w["b1"]
        self.W2 = w["W2"]; self.b2 = w["b2"]
        self.W3p = w["W3"][:, [0, 2]].copy()
        self.b3p = w["b3"][[0, 2]].copy()
        self.abs_W1 = np.abs(self.W1); self.abs_W2 = np.abs(self.W2); self.abs_W3p = np.abs(self.W3p)
        self.W1_pos = np.maximum(self.W1, 0.0); self.W1_neg = np.minimum(self.W1, 0.0)
        self.W2_pos = np.maximum(self.W2, 0.0); self.W2_neg = np.minimum(self.W2, 0.0)
        self.W3p_pos = np.maximum(self.W3p, 0.0); self.W3p_neg = np.minimum(self.W3p, 0.0)
        self.W2T = np.ascontiguousarray(self.W2.T); self.abs_W2T = np.ascontiguousarray(self.abs_W2.T)
        self.W1T = np.ascontiguousarray(self.W1.T); self.abs_W1T = np.ascontiguousarray(self.abs_W1.T)
        self.abs_b1 = np.abs(self.b1); self.abs_b2 = np.abs(self.b2); self.abs_b3p = np.abs(self.b3p)

    def bounds(self, X_lo, X_hi, u_pad=1e-3, batch_size=1024):
        N = X_lo.shape[0]
        U_lo = np.empty((N, 2), dtype=np.float64)
        U_hi = np.empty((N, 2), dtype=np.float64)
        for st in range(0, N, batch_size):
            xl = X_lo[st:st+batch_size]; xh = X_hi[st:st+batch_size]
            B = xl.shape[0]
            h0_lo = xl * self.wpre_diag - 2.0 * EPS * np.abs(xl * self.wpre_diag)
            h0_hi = xh * self.wpre_diag + 2.0 * EPS * np.abs(xh * self.wpre_diag)
            abs_h0 = np.maximum(np.abs(h0_lo), np.abs(h0_hi))
            z1_lo = h0_lo @ self.W1_pos + h0_hi @ self.W1_neg
            z1_hi = h0_hi @ self.W1_pos + h0_lo @ self.W1_neg
            e1 = G6 * (abs_h0 @ self.abs_W1) + 1e-300
            z1_lo = (z1_lo - e1) + self.b1 - 4.0 * EPS * (np.abs(z1_lo) + self.abs_b1 + 1e-300)
            z1_hi = (z1_hi + e1) + self.b1 + 4.0 * EPS * (np.abs(z1_hi) + self.abs_b1 + 1e-300)

            span1 = z1_hi - z1_lo
            a1 = np.clip(np.where(span1 > 1e-12, (np.tanh(z1_hi) - np.tanh(z1_lo)) / np.where(span1 > 1e-12, span1, 1.0),
                                  1.0 - np.tanh(0.5 * (z1_lo + z1_hi)) ** 2), 0.0, 1.0)
            b1L, b1U = exact_tanh_intercepts(z1_lo, z1_hi, a1)

            Wa1 = (self.W1[None, :, :] * a1[:, None, :]).reshape(B * 4, 256)
            C2 = (Wa1 @ self.W2).reshape(B, 4, 256)
            abs_Wa1 = (self.abs_W1[None, :, :] * a1[:, None, :]).reshape(B * 4, 256)
            C2_err = (G256 + 4.0 * EPS) * (abs_Wa1 @ self.abs_W2).reshape(B, 4, 256)
            C2p = np.maximum(C2, 0.0); C2n = np.minimum(C2, 0.0)
            z2_lin_lo = (h0_lo[:, None, :] @ C2p + h0_hi[:, None, :] @ C2n)[:, 0, :]
            z2_lin_hi = (h0_hi[:, None, :] @ C2p + h0_lo[:, None, :] @ C2n)[:, 0, :]
            z2_lin_err = (abs_h0[:, None, :] @ (G6 * np.abs(C2) + C2_err))[:, 0, :]
            const2 = (self.b1[None, :] * a1) @ self.W2 + self.b2
            const2_err = (G256 + 8.0 * EPS) * ((self.abs_b1[None, :] * a1) @ self.abs_W2 + self.abs_b2 + 1e-300)
            abs_b1_iv = np.maximum(np.abs(b1L), np.abs(b1U))
            rem1_err = G256 * (abs_b1_iv @ self.abs_W2) + 1e-300
            rem1_lo = b1L @ self.W2_pos + b1U @ self.W2_neg - rem1_err
            rem1_hi = b1U @ self.W2_pos + b1L @ self.W2_neg + rem1_err
            z2_lo = z2_lin_lo - z2_lin_err + rem1_lo + const2 - const2_err - 8.0 * EPS * (np.abs(z2_lin_lo) + np.abs(rem1_lo) + np.abs(const2) + 1.0)
            z2_hi = z2_lin_hi + z2_lin_err + rem1_hi + const2 + const2_err + 8.0 * EPS * (np.abs(z2_lin_hi) + np.abs(rem1_hi) + np.abs(const2) + 1.0)

            span2 = z2_hi - z2_lo
            a2 = np.clip(np.where(span2 > 1e-12, (np.tanh(z2_hi) - np.tanh(z2_lo)) / np.where(span2 > 1e-12, span2, 1.0),
                                  1.0 - np.tanh(0.5 * (z2_lo + z2_hi)) ** 2), 0.0, 1.0)
            b2L, b2U = exact_tanh_intercepts(z2_lo, z2_hi, a2)

            Lz2 = (a2[:, None, :] * self.W3p.T[None, :, :]).reshape(B * 2, 256)
            La1 = (Lz2 @ self.W2T).reshape(B, 2, 256)
            La1_err = (G256 + 4.0 * EPS) * (np.abs(Lz2) @ self.abs_W2T).reshape(B, 2, 256)
            Lz1 = (La1 * a1[:, None, :]).reshape(B * 2, 256)
            A = (Lz1 @ self.W1T).reshape(B, 2, 4)
            A_err = (G256 + 4.0 * EPS) * (np.abs(Lz1) @ self.abs_W1T).reshape(B, 2, 4)

            Ap = np.maximum(A, 0.0); An = np.minimum(A, 0.0)
            z4_lin_lo = np.sum(Ap * h0_lo[:, None, :] + An * h0_hi[:, None, :], axis=2)
            z4_lin_hi = np.sum(Ap * h0_hi[:, None, :] + An * h0_lo[:, None, :], axis=2)
            z4_lin_err = np.sum((G6 * np.abs(A) + A_err) * abs_h0[:, None, :], axis=2)

            La1p = np.maximum(La1, 0.0); La1n = np.minimum(La1, 0.0)
            r1_lo = np.sum(La1p * b1L[:, None, :] + La1n * b1U[:, None, :], axis=2)
            r1_hi = np.sum(La1p * b1U[:, None, :] + La1n * b1L[:, None, :], axis=2)
            r1_err = G256 * np.sum(np.abs(La1) * abs_b1_iv[:, None, :], axis=2) + 1e-300
            abs_b2_iv = np.maximum(np.abs(b2L), np.abs(b2U))
            r2_err = G256 * (abs_b2_iv @ self.abs_W3p) + 1e-300
            r2_lo = b2L @ self.W3p_pos + b2U @ self.W3p_neg - r2_err
            r2_hi = b2U @ self.W3p_pos + b2L @ self.W3p_neg + r2_err

            Lz1_3d = Lz1.reshape(B, 2, 256); Lz2_3d = Lz2.reshape(B, 2, 256)
            c = np.sum(Lz1_3d * self.b1[None, None, :], axis=2) + np.sum(Lz2_3d * self.b2[None, None, :], axis=2) + self.b3p[None, :]
            c_err = (G256 + 8.0 * EPS) * (
                np.sum(np.abs(Lz1_3d) * self.abs_b1[None, None, :], axis=2) +
                np.sum(np.abs(Lz2_3d) * self.abs_b2[None, None, :], axis=2) +
                self.abs_b3p[None, :] + 1e-300
            ) + np.sum(La1_err, axis=2)

            z4_lo = z4_lin_lo - z4_lin_err + (r1_lo - r1_err) + r2_lo + c - c_err - 16.0 * EPS * (np.abs(z4_lin_lo) + np.abs(r1_lo) + np.abs(r2_lo) + np.abs(c) + 1.0)
            z4_hi = z4_lin_hi + z4_lin_err + (r1_hi + r1_err) + r2_hi + c + c_err + 16.0 * EPS * (np.abs(z4_lin_hi) + np.abs(r1_hi) + np.abs(r2_hi) + np.abs(c) + 1.0)
            U_lo[st:st+B] = np.maximum(-1.0, np.tanh(z4_lo) - 8.0 * EPS - u_pad)
            U_hi[st:st+B] = np.minimum(1.0, np.tanh(z4_hi) + 8.0 * EPS + u_pad)
        return U_lo, U_hi


def iv_matvec(M_lo, M_hi, X_lo, X_hi):
    d = X_lo.shape[1]
    p1 = M_lo[None, :, :] * X_lo[:, None, :]; p2 = M_lo[None, :, :] * X_hi[:, None, :]
    p3 = M_hi[None, :, :] * X_lo[:, None, :]; p4 = M_hi[None, :, :] * X_hi[:, None, :]
    lo_t = np.minimum(np.minimum(p1, p2), np.minimum(p3, p4))
    hi_t = np.maximum(np.maximum(p1, p2), np.maximum(p3, p4))
    lo = np.sum(lo_t, axis=2); hi = np.sum(hi_t, axis=2)
    abs_sum = np.sum(np.maximum(np.abs(lo_t), np.abs(hi_t)), axis=2)
    err = gamma_bound(d + 2) * abs_sum + 1e-300
    return lo - err, hi + err


def g_upper(X_lo, X_hi):
    vx_abs = np.maximum(np.abs(X_lo[:, 2]), np.abs(X_hi[:, 2]))
    vy_abs = np.maximum(np.abs(X_lo[:, 3]), np.abs(X_hi[:, 3]))
    v_sq_hi = (vx_abs * vx_abs + vy_abs * vy_abs) * (1.0 + 8.0 * EPS) + 1e-300
    speed_hi = np.sqrt(v_sq_hi) * (1.0 + 4.0 * EPS) + 1e-300
    sx_min = np.where((X_lo[:, 0] <= 0.0) & (X_hi[:, 0] >= 0.0), 0.0, np.minimum(np.abs(X_lo[:, 0]), np.abs(X_hi[:, 0])))
    sy_min = np.where((X_lo[:, 1] <= 0.0) & (X_hi[:, 1] >= 0.0), 0.0, np.minimum(np.abs(X_lo[:, 1]), np.abs(X_hi[:, 1])))
    s_sq_lo = np.maximum(0.0, (sx_min * sx_min + sy_min * sy_min) * (1.0 - 8.0 * EPS) - 1e-300)
    dist_lo = np.maximum(0.0, np.sqrt(s_sq_lo) * (1.0 - 4.0 * EPS) - 1e-300)
    lim_lo = (dn(0.2, 2) + dn(2.0 * 0.001027, 2) * dist_lo) * (1.0 - 8.0 * EPS)
    return (speed_hi - lim_lo) + 8.0 * EPS * (speed_hi + np.abs(lim_lo) + 1.0)


def cells_to_boxes_outward(cells_arr, tier):
    sn, sd, vn, vd = TIERS[tier]
    ds = sn / sd
    vx_lo = (cells_arr[:, 2] * vn) / vd; vx_hi = ((cells_arr[:, 2] + 1.0) * vn) / vd
    vy_lo = (cells_arr[:, 3] * vn) / vd; vy_hi = ((cells_arr[:, 3] + 1.0) * vn) / vd
    return (
        np.column_stack([cells_arr[:, 0] * ds, cells_arr[:, 1] * ds, vx_lo - 4*EPS*(np.abs(vx_lo)+1), vy_lo - 4*EPS*(np.abs(vy_lo)+1)]),
        np.column_stack([(cells_arr[:, 0] + 1.0) * ds, (cells_arr[:, 1] + 1.0) * ds, vx_hi + 4*EPS*(np.abs(vx_hi)+1), vy_hi + 4*EPS*(np.abs(vy_hi)+1)]),
    )


def snap_images_to_tier(N_lo, N_hi, target_tier):
    sn, sd, vn, vd = TIERS[target_tier]
    return (
        np.floor(N_lo[:, 0] * (sd / sn) - 1e-11).astype(np.int64),
        np.ceil(N_hi[:, 0] * (sd / sn) + 1e-11).astype(np.int64),
        np.floor(N_lo[:, 1] * (sd / sn) - 1e-11).astype(np.int64),
        np.ceil(N_hi[:, 1] * (sd / sn) + 1e-11).astype(np.int64),
        np.floor(N_lo[:, 2] * (vd / vn) - 1e-11).astype(np.int64),
        np.ceil(N_hi[:, 2] * (vd / vn) + 1e-11).astype(np.int64),
        np.floor(N_lo[:, 3] * (vd / vn) - 1e-11).astype(np.int64),
        np.ceil(N_hi[:, 3] * (vd / vn) + 1e-11).astype(np.int64),
    )


def refine_children(cell, tier):
    ix, iy, ivx, ivy = cell
    if tier in (0, 1, 3):
        return [(ix, iy, 2 * ivx + a, 2 * ivy + b) for a in (0, 1) for b in (0, 1)]
    elif tier == 2:
        return [(2 * ix + a, 2 * iy + b, ivx, ivy) for a in (0, 1) for b in (0, 1)]
    raise ValueError("Cannot refine past MAX_TIER")


def build_and_save(model_path, cert_dir):
    t0 = time.time()
    sha, w = load_onnx_weights(model_path)
    fc = FastCrown(w)
    Phi_lo, Phi_hi, Gam_lo, Gam_hi, P1_lo, P1_hi, G1_lo, G1_hi = precompute_tau_slices(8)
    target_sched = [1, 1, 1, 1, 2, 2, 2] + [4] * 35

    cur_by_tier = {
        0: [(ix, iy, ivx, ivy)
            for ix in range(35, 53) for iy in range(35, 53)
            for ivx in range(-7, 7) for ivy in range(-7, 7)],
        1: [], 2: [], 3: [], 4: [],
    }
    cert = {}
    refined = set()
    overall_max_g = -1e9

    for k in range(40):
        t_next_def = target_sched[k]
        nxt_by_tier = {t: set() for t in range(5)}
        step_evals = 0; step_max_g = -1e9

        for tier in range(5):
            raw_list = cur_by_tier[tier]
            if not raw_list:
                continue
            clist = [c for c in sorted(set(raw_list)) if (tier, c) not in cert and (tier, c) not in refined]
            if not clist:
                continue
            arr = np.array(clist, dtype=np.float64)
            X_lo, X_hi = cells_to_boxes_outward(arr, tier)
            U_lo_raw, U_hi_raw = fc.bounds(X_lo, X_hi, u_pad=1e-3, batch_size=1024)
            q_lo = np.maximum(-10000, np.floor(U_lo_raw * 10000).astype(np.int64))
            q_hi = np.minimum(10000, np.ceil(U_hi_raw * 10000).astype(np.int64))
            U_lo = q_lo / 10000.0 - 4.0 * EPS; U_hi = q_hi / 10000.0 + 4.0 * EPS

            g_up = np.full(len(clist), -1e9, dtype=np.float64)
            for r in range(8):
                px_lo, px_hi = iv_matvec(Phi_lo[r], Phi_hi[r], X_lo, X_hi)
                gu_lo, gu_hi = iv_matvec(Gam_lo[r], Gam_hi[r], U_lo, U_hi)
                s_lo = px_lo + gu_lo - 4.0 * EPS * (np.abs(px_lo) + np.abs(gu_lo) + 1.0)
                s_hi = px_hi + gu_hi + 4.0 * EPS * (np.abs(px_hi) + np.abs(gu_hi) + 1.0)
                g_up = np.maximum(g_up, g_upper(s_lo, s_hi))

            px_lo, px_hi = iv_matvec(P1_lo, P1_hi, X_lo, X_hi)
            gu_lo, gu_hi = iv_matvec(G1_lo, G1_hi, U_lo, U_hi)
            N_lo = px_lo + gu_lo - 4.0 * EPS * (np.abs(px_lo) + np.abs(gu_lo) + 1.0)
            N_hi = px_hi + gu_hi + 4.0 * EPS * (np.abs(px_hi) + np.abs(gu_hi) + 1.0)

            t_tgt = max(tier, t_next_def)
            sn, sd, vn, vd = TIERS[t_tgt]
            ix0, ix1, iy0, iy1, vx0, vx1, vy0, vy1 = snap_images_to_tier(N_lo, N_hi, t_tgt)

            if tier < MAX_TIER:
                snap_lo = np.column_stack([ix0 * (sn/sd), iy0 * (sn/sd), vx0 * (vn/vd) - 1e-13, vy0 * (vn/vd) - 1e-13])
                snap_hi = np.column_stack([ix1 * (sn/sd), iy1 * (sn/sd), vx1 * (vn/vd) + 1e-13, vy1 * (vn/vd) + 1e-13])
                g_snap = g_upper(snap_lo, snap_hi)
                img_thr = -0.015 if tier <= 1 else -0.008
                ok_mask = (g_up <= -1e-4) & (g_snap <= img_thr)
            else:
                ok_mask = (g_up <= 0.0)

            n_ok = int(np.sum(ok_mask))
            if n_ok < len(clist):
                if tier == MAX_TIER:
                    raise RuntimeError(f"FAIL at k={k} tier 4")
                ref_children = []
                for i in np.where(~ok_mask)[0]:
                    refined.add((tier, clist[i]))
                    ref_children.extend(refine_children(clist[i], tier))
                cur_by_tier[tier + 1].extend(ref_children)

            if n_ok == 0:
                continue
            ok_idx = np.where(ok_mask)[0]
            step_evals += n_ok
            gm = float(g_up[ok_idx].max())
            step_max_g = max(step_max_g, gm); overall_max_g = max(overall_max_g, gm)
            for i in ok_idx:
                c = clist[i]
                cert[(tier, c)] = (k, t_tgt, int(q_lo[i, 0]), int(q_hi[i, 0]), int(q_lo[i, 1]), int(q_hi[i, 1]))
                for ix in range(int(ix0[i]), int(ix1[i])):
                    for iy in range(int(iy0[i]), int(iy1[i])):
                        for ivx in range(int(vx0[i]), int(vx1[i])):
                            for ivy in range(int(vy0[i]), int(vy1[i])):
                                ch = (ix, iy, ivx, ivy)
                                if (t_tgt, ch) not in cert and (t_tgt, ch) not in refined:
                                    nxt_by_tier[t_tgt].add(ch)

        if k <= 10 or k % 5 == 0 or k == 39:
            print(f"  k={k:2d}: evals={step_evals:7d} tot={len(cert):7d} g_max={step_max_g:+.6f} ({time.time()-t0:.2f}s)")
        cur_by_tier = {t: list(nxt_by_tier[t]) for t in range(5)}

    term_cnt = 0
    for tier in range(5):
        clist = [c for c in sorted(set(cur_by_tier[tier])) if (tier, c) not in cert and (tier, c) not in refined]
        if not clist:
            continue
        arr = np.array(clist, dtype=np.float64)
        X_lo, X_hi = cells_to_boxes_outward(arr, tier)
        gm = float(g_upper(X_lo, X_hi).max())
        overall_max_g = max(overall_max_g, gm)
        assert gm <= 0.0
        for c in clist:
            cert[(tier, c)] = (40, -1, 0, 0, 0, 0)
        term_cnt += len(clist)

    by_t = [0] * 5
    for (t, _) in cert:
        by_t[t] += 1
    dt = time.time() - t0
    if os.path.exists(cert_dir):
        shutil.rmtree(cert_dir)
    os.makedirs(cert_dir, exist_ok=True)
    items = sorted(cert.items(), key=lambda kv: (kv[1][0], kv[0][0], kv[0][1]))
    chunk_files = []
    for ci in range(0, len(items), 50000):
        sub = items[ci:ci + 50000]
        fname = f"cells_{ci // 50000:02d}.csv.gz"
        fpath = os.path.join(cert_dir, fname)
        with gzip.open(fpath, "wt", encoding="utf-8", compresslevel=9) as f:
            f.write("tier,ix,iy,ivx,ivy,min_k,t_next,q0_lo,q0_hi,q1_lo,q1_hi\n")
            for (tier, (ix, iy, ivx, ivy)), (mk, tn, q0l, q0h, q1l, q1h) in sub:
                f.write(f"{tier},{ix},{iy},{ivx},{ivy},{mk},{tn},{q0l},{q0h},{q1l},{q1h}\n")
        sz = os.path.getsize(fpath)
        h = hashlib.sha256(open(fpath, "rb").read()).hexdigest()
        chunk_files.append({"file": fname, "rows": len(sub), "bytes": sz, "sha256": h})

    manifest = {
        "target_id": "arch-comp-ainncs-docking-full-initial-set",
        "model_sha256": sha,
        "x0_rational": [["70", "106"], ["70", "106"], ["-0.28", "0.28"], ["-0.28", "0.28"]],
        "horizon_steps": 40,
        "tau_slices": 8,
        "u_quant_scale": 10000,
        "u_pad_used": 1e-3,
        "tiers": [{"tier": i, "ds_num": sn, "ds_den": sd, "dv_num": vn, "dv_den": vd}
                  for i, (sn, sd, vn, vd) in enumerate(TIERS)],
        "total_cells": len(cert),
        "cells_by_tier": by_t,
        "terminal_k40_cells": term_cnt,
        "global_max_continuous_g": overall_max_g,
        "build_seconds": round(dt, 2),
        "chunks": chunk_files,
    }
    json.dump(manifest, open(os.path.join(cert_dir, "manifest.json"), "w"), indent=2)
    print(f"BUILT {len(cert)} cells (by tier {by_t}, term={term_cnt}), max_g={overall_max_g:+.8f}, time={dt:.2f}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    build_and_save(args.model, args.out_dir)


if __name__ == "__main__":
    main()
