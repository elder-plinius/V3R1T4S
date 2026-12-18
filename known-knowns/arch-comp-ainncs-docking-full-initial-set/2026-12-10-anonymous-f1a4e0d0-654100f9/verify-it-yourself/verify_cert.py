#!/usr/bin/env python3
"""Standalone independent verifier for the 5-tier continuous-time (V-b) certificate
of ARCH-COMP AINNCS 2D Spacecraft Docking (arch-comp-ainncs-docking-full-initial-set).

Zero imports from the certificate builder. Uses only Python stdlib + numpy + mpmath.
Derives Clohessy-Wiltshire flow matrices directly from 80-digit mpmath.expm of the
augmented 6x6 ODE matrix, checks exact rational cover of X0, checks N(B) subseteq U_cert
via outward-rounded float64 CROWN (supports both parallel-slope and standard asymmetric
secant/tangent CROWN!), checks continuous-time property (14) on all 8 monotone slices
of [0, 1], and checks finite-induction transition closure min_k(child) <= min_k(parent) + 1.

Ends with terminal line "PASS" (exit 0) or "FAIL" (exit 1).
"""
import argparse
import gzip
import hashlib
import json
import math
import os
import sys
import time
from fractions import Fraction
import numpy as np
import mpmath as mp

MODEL_SHA256_EXPECTED = "cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7"
EPS = 2.0 ** -53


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


# ---------- Direct 80-digit mpmath.expm Clohessy-Wiltshire interval matrices ----------

def cw_expm_mp(tau_frac: Fraction, dps: int = 80):
    mp.mp.dps = dps
    n = mp.mpf("0.001027")
    m = mp.mpf("12")
    tau = mp.mpf(tau_frac.numerator) / mp.mpf(tau_frac.denominator)
    M = mp.zeros(6, 6)
    M[0, 2] = 1
    M[1, 3] = 1
    M[2, 0] = 3 * n * n
    M[2, 3] = 2 * n
    M[2, 4] = 1 / m
    M[3, 2] = -2 * n
    M[3, 5] = 1 / m
    E = mp.expm(M * tau)
    Phi = [[E[i, j] for j in range(4)] for i in range(4)]
    Gam = [[E[i, 4 + j] for j in range(2)] for i in range(4)]
    return Phi, Gam


def build_cw_slice_enclosures(M_slices: int):
    """Outward-rounded float64 interval enclosures of Phi([r/M, (r+1)/M]), Gamma([r/M, (r+1)/M])
    using strict monotonicity of every CW flow entry on [0, 1] (n*tau <= 0.001027).
    """
    pts = [cw_expm_mp(Fraction(r, M_slices), 80) for r in range(M_slices + 1)]
    Phi_lo = np.zeros((M_slices, 4, 4)); Phi_hi = np.zeros((M_slices, 4, 4))
    Gam_lo = np.zeros((M_slices, 4, 2)); Gam_hi = np.zeros((M_slices, 4, 2))
    for r in range(M_slices):
        Pa, Ga = pts[r]
        Pb, Gb = pts[r + 1]
        for i in range(4):
            for j in range(4):
                va, vb = float(Pa[i][j]), float(Pb[i][j])
                Phi_lo[r, i, j] = dn(min(va, vb), 2)
                Phi_hi[r, i, j] = up(max(va, vb), 2)
            for j in range(2):
                va, vb = float(Ga[i][j]), float(Gb[i][j])
                Gam_lo[r, i, j] = dn(min(va, vb), 2)
                Gam_hi[r, i, j] = up(max(va, vb), 2)
    P1, G1 = pts[-1]
    P1_lo = np.array([[dn(float(P1[i][j]), 2) for j in range(4)] for i in range(4)])
    P1_hi = np.array([[up(float(P1[i][j]), 2) for j in range(4)] for i in range(4)])
    G1_lo = np.array([[dn(float(G1[i][j]), 2) for j in range(2)] for i in range(4)])
    G1_hi = np.array([[up(float(G1[i][j]), 2) for j in range(2)] for i in range(4)])
    return Phi_lo, Phi_hi, Gam_lo, Gam_hi, P1_lo, P1_hi, G1_lo, G1_hi


# ---------- Standalone ONNX protobuf weight reader ----------

def load_onnx_weights(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()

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

    top = pm(raw)
    g = pm([v for f, w, v in top if f == 7][0])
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


# ---------- Unconditionally sound 3-point tanh relaxation intercepts ----------

def exact_tanh_intercepts(l, u, alpha):
    """For ANY alpha in [0, 1], sound outward-rounded bL, bU with alpha*z + bL <= tanh(z) <= alpha*z + bU on [l, u]."""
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


class IndependentCrown:
    """Supports both 'parallel' (secant aL=aU) and 'asymmetric' (standard secant/tangent aL!=aU) float64 CROWN."""
    def __init__(self, w, method="asymmetric"):
        self.method = method
        self.wpre_diag = np.diag(w["W_pre"]).copy()
        assert np.all(w["W_pre"] == np.diag(self.wpre_diag)) and np.all(self.wpre_diag > 0)
        self.W1 = w["W1"]; self.b1 = w["b1"]
        self.W2 = w["W2"]; self.b2 = w["b2"]
        # Verify W_post is exact 0/1 column selector [0, 2]
        assert np.array_equal(w["W_post"], np.array([[1., 0.], [0., 0.], [0., 1.], [0., 0.]]))
        self.W3p = w["W3"][:, [0, 2]].copy()
        self.b3p = w["b3"][[0, 2]].copy()
        self.abs_W1 = np.abs(self.W1); self.abs_W2 = np.abs(self.W2); self.abs_W3p = np.abs(self.W3p)
        self.W1_pos = np.maximum(self.W1, 0.0); self.W1_neg = np.minimum(self.W1, 0.0)
        self.W2_pos = np.maximum(self.W2, 0.0); self.W2_neg = np.minimum(self.W2, 0.0)
        self.W3p_pos = np.maximum(self.W3p, 0.0); self.W3p_neg = np.minimum(self.W3p, 0.0)
        self.W2T = np.ascontiguousarray(self.W2.T); self.abs_W2T = np.ascontiguousarray(self.abs_W2.T)
        self.W1T = np.ascontiguousarray(self.W1.T); self.abs_W1T = np.ascontiguousarray(self.abs_W1.T)
        self.abs_b1 = np.abs(self.b1); self.abs_b2 = np.abs(self.b2); self.abs_b3p = np.abs(self.b3p)

    def _slopes(self, l, u):
        tl, tu = np.tanh(l), np.tanh(u)
        mid = 0.5 * (l + u)
        dtmid = 1.0 - np.tanh(mid) ** 2
        span = u - l
        sec = np.clip(np.where(span > 1e-12, (tu - tl) / np.where(span > 1e-12, span, 1.0), dtmid), 0.0, 1.0)
        if self.method == "parallel":
            bL, bU = exact_tanh_intercepts(l, u, sec)
            return sec, bL, sec, bU
        # Standard asymmetric secant vs midpoint-tangent slopes
        aL = np.clip(np.where(l >= 0.0, sec, np.where(u <= 0.0, dtmid, sec)), 0.0, 1.0)
        aU = np.clip(np.where(l >= 0.0, dtmid, np.where(u <= 0.0, sec, sec)), 0.0, 1.0)
        bL, _ = exact_tanh_intercepts(l, u, aL)
        _, bU = exact_tanh_intercepts(l, u, aU)
        return aL, bL, aU, bU

    def bounds(self, X_lo, X_hi, batch_size=1024):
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

            a1L, b1L, a1U, b1U = self._slopes(z1_lo, z1_hi)

            # Layer 2 bounds:
            if self.method == "parallel":
                Wa1 = (self.W1[None, :, :] * a1L[:, None, :]).reshape(B * 4, 256)
                C2L = C2U = (Wa1 @ self.W2).reshape(B, 4, 256)
                abs_Wa1 = (self.abs_W1[None, :, :] * a1L[:, None, :]).reshape(B * 4, 256)
                C2L_err = C2U_err = (G256 + 4.0 * EPS) * (abs_Wa1 @ self.abs_W2).reshape(B, 4, 256)
                const2L = const2U = (self.b1[None, :] * a1L) @ self.W2 + self.b2
                const2L_err = const2U_err = (G256 + 8.0 * EPS) * ((self.abs_b1[None, :] * a1L) @ self.abs_W2 + self.abs_b2 + 1e-300)
            else:
                # Asymmetric: M2L = a1L*W2+ + a1U*W2-, M2U = a1U*W2+ + a1L*W2-
                # Compute via two BLAS matmuls: (W1*a1L)@W2+ + (W1*a1U)@W2-
                Wa1L = (self.W1[None, :, :] * a1L[:, None, :]).reshape(B * 4, 256)
                Wa1U = (self.W1[None, :, :] * a1U[:, None, :]).reshape(B * 4, 256)
                C2L = (Wa1L @ self.W2_pos + Wa1U @ self.W2_neg).reshape(B, 4, 256)
                C2U = (Wa1U @ self.W2_pos + Wa1L @ self.W2_neg).reshape(B, 4, 256)
                a1_max = np.maximum(a1L, a1U)
                abs_Wa1 = (self.abs_W1[None, :, :] * a1_max[:, None, :]).reshape(B * 4, 256)
                C2L_err = C2U_err = (G256 + 4.0 * EPS) * (abs_Wa1 @ self.abs_W2).reshape(B, 4, 256)
                const2L = (self.b1[None, :] * a1L) @ self.W2_pos + (self.b1[None, :] * a1U) @ self.W2_neg + self.b2
                const2U = (self.b1[None, :] * a1U) @ self.W2_pos + (self.b1[None, :] * a1L) @ self.W2_neg + self.b2
                const2L_err = const2U_err = (G256 + 8.0 * EPS) * ((self.abs_b1[None, :] * a1_max) @ self.abs_W2 + self.abs_b2 + 1e-300)

            C2Lp = np.maximum(C2L, 0.0); C2Ln = np.minimum(C2L, 0.0)
            C2Up = np.maximum(C2U, 0.0); C2Un = np.minimum(C2U, 0.0)
            z2_lin_lo = (h0_lo[:, None, :] @ C2Lp + h0_hi[:, None, :] @ C2Ln)[:, 0, :]
            z2_lin_hi = (h0_hi[:, None, :] @ C2Up + h0_lo[:, None, :] @ C2Un)[:, 0, :]
            z2_lin_lo_err = (abs_h0[:, None, :] @ (G6 * np.abs(C2L) + C2L_err))[:, 0, :]
            z2_lin_hi_err = (abs_h0[:, None, :] @ (G6 * np.abs(C2U) + C2U_err))[:, 0, :]

            abs_b1_iv = np.maximum(np.abs(b1L), np.abs(b1U))
            rem1_err = G256 * (abs_b1_iv @ self.abs_W2) + 1e-300
            rem1_lo = b1L @ self.W2_pos + b1U @ self.W2_neg - rem1_err
            rem1_hi = b1U @ self.W2_pos + b1L @ self.W2_neg + rem1_err

            z2_lo = z2_lin_lo - z2_lin_lo_err + rem1_lo + const2L - const2L_err - 8.0 * EPS * (np.abs(z2_lin_lo) + np.abs(rem1_lo) + np.abs(const2L) + 1.0)
            z2_hi = z2_lin_hi + z2_lin_hi_err + rem1_hi + const2U + const2U_err + 8.0 * EPS * (np.abs(z2_lin_hi) + np.abs(rem1_hi) + np.abs(const2U) + 1.0)

            a2L, b2L, a2U, b2U = self._slopes(z2_lo, z2_hi)

            # Backward pass for 2 outputs
            W3pT_pos = np.maximum(self.W3p.T, 0.0); W3pT_neg = np.minimum(self.W3p.T, 0.0)
            Lz2 = a2L[:, None, :] * W3pT_pos[None, :, :] + a2U[:, None, :] * W3pT_neg[None, :, :]
            Uz2 = a2U[:, None, :] * W3pT_pos[None, :, :] + a2L[:, None, :] * W3pT_neg[None, :, :]
            Lz2_2d = Lz2.reshape(B * 2, 256); Uz2_2d = Uz2.reshape(B * 2, 256)
            La1 = (Lz2_2d @ self.W2T).reshape(B, 2, 256)
            Ua1 = (Uz2_2d @ self.W2T).reshape(B, 2, 256)
            La1_err = (G256 + 4.0 * EPS) * (np.abs(Lz2_2d) @ self.abs_W2T).reshape(B, 2, 256)
            Ua1_err = (G256 + 4.0 * EPS) * (np.abs(Uz2_2d) @ self.abs_W2T).reshape(B, 2, 256)

            La1p = np.maximum(La1, 0.0); La1n = np.minimum(La1, 0.0)
            Ua1p = np.maximum(Ua1, 0.0); Ua1n = np.minimum(Ua1, 0.0)
            Lz1 = La1p * a1L[:, None, :] + La1n * a1U[:, None, :]
            Uz1 = Ua1p * a1U[:, None, :] + Ua1n * a1L[:, None, :]

            Lz1_2d = Lz1.reshape(B * 2, 256); Uz1_2d = Uz1.reshape(B * 2, 256)
            AL = (Lz1_2d @ self.W1T).reshape(B, 2, 4)
            AU = (Uz1_2d @ self.W1T).reshape(B, 2, 4)
            AL_err = (G256 + 4.0 * EPS) * (np.abs(Lz1_2d) @ self.abs_W1T).reshape(B, 2, 4)
            AU_err = (G256 + 4.0 * EPS) * (np.abs(Uz1_2d) @ self.abs_W1T).reshape(B, 2, 4)

            ALp = np.maximum(AL, 0.0); ALn = np.minimum(AL, 0.0)
            AUp = np.maximum(AU, 0.0); AUn = np.minimum(AU, 0.0)
            z4_lin_lo = np.sum(ALp * h0_lo[:, None, :] + ALn * h0_hi[:, None, :], axis=2)
            z4_lin_hi = np.sum(AUp * h0_hi[:, None, :] + AUn * h0_lo[:, None, :], axis=2)
            z4_lin_lo_err = np.sum((G6 * np.abs(AL) + AL_err) * abs_h0[:, None, :], axis=2)
            z4_lin_hi_err = np.sum((G6 * np.abs(AU) + AU_err) * abs_h0[:, None, :], axis=2)

            r1_lo = np.sum(La1p * b1L[:, None, :] + La1n * b1U[:, None, :], axis=2)
            r1_hi = np.sum(Ua1p * b1U[:, None, :] + Ua1n * b1L[:, None, :], axis=2)
            r1_lo_err = G256 * np.sum(np.abs(La1) * abs_b1_iv[:, None, :], axis=2) + 1e-300
            r1_hi_err = G256 * np.sum(np.abs(Ua1) * abs_b1_iv[:, None, :], axis=2) + 1e-300

            abs_b2_iv = np.maximum(np.abs(b2L), np.abs(b2U))
            r2_err = G256 * (abs_b2_iv @ self.abs_W3p) + 1e-300
            r2_lo = b2L @ self.W3p_pos + b2U @ self.W3p_neg - r2_err
            r2_hi = b2U @ self.W3p_pos + b2L @ self.W3p_neg + r2_err

            cL = np.sum(Lz1 * self.b1[None, None, :], axis=2) + np.sum(Lz2 * self.b2[None, None, :], axis=2) + self.b3p[None, :]
            cU = np.sum(Uz1 * self.b1[None, None, :], axis=2) + np.sum(Uz2 * self.b2[None, None, :], axis=2) + self.b3p[None, :]
            cL_err = (G256 + 8.0 * EPS) * (
                np.sum(np.abs(Lz1) * self.abs_b1[None, None, :], axis=2) +
                np.sum(np.abs(Lz2) * self.abs_b2[None, None, :], axis=2) +
                self.abs_b3p[None, :] + 1e-300
            ) + np.sum(La1_err, axis=2)
            cU_err = (G256 + 8.0 * EPS) * (
                np.sum(np.abs(Uz1) * self.abs_b1[None, None, :], axis=2) +
                np.sum(np.abs(Uz2) * self.abs_b2[None, None, :], axis=2) +
                self.abs_b3p[None, :] + 1e-300
            ) + np.sum(Ua1_err, axis=2)

            z4_lo = z4_lin_lo - z4_lin_lo_err + (r1_lo - r1_lo_err) + r2_lo + cL - cL_err - 16.0 * EPS * (np.abs(z4_lin_lo) + np.abs(r1_lo) + np.abs(r2_lo) + np.abs(cL) + 1.0)
            z4_hi = z4_lin_hi + z4_lin_hi_err + (r1_hi + r1_hi_err) + r2_hi + cU + cU_err + 16.0 * EPS * (np.abs(z4_lin_hi) + np.abs(r1_hi) + np.abs(r2_hi) + np.abs(cU) + 1.0)
            U_lo[st:st+B] = np.maximum(-1.0, np.tanh(z4_lo) - 8.0 * EPS)
            U_hi[st:st+B] = np.minimum(1.0, np.tanh(z4_hi) + 8.0 * EPS)
        return U_lo, U_hi


def iv_matvec(M_lo, M_hi, X_lo, X_hi):
    d = X_lo.shape[1]
    p1 = M_lo[None, :, :] * X_lo[:, None, :]
    p2 = M_lo[None, :, :] * X_hi[:, None, :]
    p3 = M_hi[None, :, :] * X_lo[:, None, :]
    p4 = M_hi[None, :, :] * X_hi[:, None, :]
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
    two_n_lo = dn(2.0 * 0.001027, 2)
    c02_lo = dn(0.2, 2)
    lim_lo = (c02_lo + two_n_lo * dist_lo) * (1.0 - 8.0 * EPS)
    return (speed_hi - lim_lo) + 8.0 * EPS * (speed_hi + np.abs(lim_lo) + 1.0)


def verify_certificate(cert_dir, model_path, method="asymmetric"):
    t0 = time.time()
    try:
        sha, w = load_onnx_weights(model_path)
        if sha != MODEL_SHA256_EXPECTED:
            print(f"ERROR: model.onnx sha256 mismatch: {sha}")
            print("FAIL"); return 1

        mpath = os.path.join(cert_dir, "manifest.json")
        manifest = json.load(open(mpath, "r", encoding="utf-8"))
        if manifest.get("model_sha256") != MODEL_SHA256_EXPECTED:
            print("ERROR: manifest model_sha256 mismatch"); print("FAIL"); return 1
        if manifest.get("horizon_steps") != 40:
            print("ERROR: horizon_steps != 40"); print("FAIL"); return 1

        tiers = [(int(t["ds_num"]), int(t["ds_den"]), int(t["dv_num"]), int(t["dv_den"])) for t in manifest["tiers"]]
        max_tier = len(tiers) - 1
        u_scale = int(manifest["u_quant_scale"])
        M_slices = int(manifest["tau_slices"])
        if not tiers or u_scale <= 0 or M_slices <= 0:
            print("ERROR: invalid tiers/u_quant_scale/tau_slices"); print("FAIL"); return 1
        for ti, (sn, sd, vn, vd) in enumerate(tiers):
            if sn <= 0 or sd <= 0 or vn <= 0 or vd <= 0:
                print(f"ERROR: non-positive rational grid step at tier {ti}"); print("FAIL"); return 1

        # Verify exact rational refinement structure between consecutive tiers
        ref_kind = []
        for ti in range(max_tier):
            ds0 = Fraction(tiers[ti][0], tiers[ti][1]); dv0 = Fraction(tiers[ti][2], tiers[ti][3])
            ds1 = Fraction(tiers[ti+1][0], tiers[ti+1][1]); dv1 = Fraction(tiers[ti+1][2], tiers[ti+1][3])
            if ds0 == ds1 and dv0 == 2 * dv1:
                ref_kind.append("v")
            elif ds0 == 2 * ds1 and dv0 == dv1:
                ref_kind.append("s")
            else:
                print(f"ERROR: unsupported tier refinement {ti}->{ti+1}"); print("FAIL"); return 1

        # Verify exact rational X0 bounds align to tier 0
        ds0 = Fraction(tiers[0][0], tiers[0][1]); dv0 = Fraction(tiers[0][2], tiers[0][3])
        x0_rat = [(Fraction(70), Fraction(106)), (Fraction(70), Fraction(106)),
                  (Fraction("-0.28"), Fraction("0.28")), (Fraction("-0.28"), Fraction("0.28"))]
        ix_a, ix_b = x0_rat[0][0] / ds0, x0_rat[0][1] / ds0
        iy_a, iy_b = x0_rat[1][0] / ds0, x0_rat[1][1] / ds0
        vx_a, vx_b = x0_rat[2][0] / dv0, x0_rat[2][1] / dv0
        vy_a, vy_b = x0_rat[3][0] / dv0, x0_rat[3][1] / dv0
        for r in (ix_a, ix_b, iy_a, iy_b, vx_a, vx_b, vy_a, vy_b):
            if r.denominator != 1:
                print(f"ERROR: X0 bound not exact integer on tier 0: {r}"); print("FAIL"); return 1

        # Verify chunk hashes & load all cells
        cert_min_k = {}
        rows_by_tier = {ti: [] for ti in range(len(tiers))}
        total_rows = 0
        for ch in manifest["chunks"]:
            fp = os.path.join(cert_dir, ch["file"])
            raw = open(fp, "rb").read()
            if "bytes" in ch and len(raw) != int(ch["bytes"]):
                print(f"ERROR: byte size mismatch on {ch['file']}: {len(raw)} vs {ch['bytes']}"); print("FAIL"); return 1
            if hashlib.sha256(raw).hexdigest() != ch["sha256"]:
                print(f"ERROR: sha256 mismatch on {ch['file']}"); print("FAIL"); return 1
            rc = 0
            with gzip.open(fp, "rt", encoding="utf-8") as f:
                hdr = f.readline().strip()
                if hdr != "tier,ix,iy,ivx,ivy,min_k,t_next,q0_lo,q0_hi,q1_lo,q1_hi":
                    print(f"ERROR: bad header in {ch['file']}: {hdr}"); print("FAIL"); return 1
                for line in f:
                    parts = line.strip().split(",")
                    ti, ix, iy, ivx, ivy, mk, tn, q0l, q0h, q1l, q1h = (int(x) for x in parts)
                    if not (0 <= ti <= max_tier and 0 <= mk <= 40):
                        print(f"ERROR: invalid tier/min_k: {ti},{mk}"); print("FAIL"); return 1
                    key = (ti, ix, iy, ivx, ivy)
                    if key in cert_min_k:
                        print(f"ERROR: duplicate cell {key}"); print("FAIL"); return 1
                    cert_min_k[key] = mk
                    rows_by_tier[ti].append((ix, iy, ivx, ivy, mk, tn, q0l, q0h, q1l, q1h))
                    rc += 1
            if rc != ch["rows"]:
                print(f"ERROR: row count mismatch in {ch['file']}"); print("FAIL"); return 1
            total_rows += rc
        if total_rows != manifest["total_cells"]:
            print(f"ERROR: total_cells mismatch: {total_rows} vs {manifest['total_cells']}"); print("FAIL"); return 1
        if "cells_by_tier" in manifest and [len(rows_by_tier[ti]) for ti in range(len(tiers))] != manifest["cells_by_tier"]:
            print("ERROR: cells_by_tier mismatch against manifest"); print("FAIL"); return 1
        print(f"Loaded {total_rows} unique certified cells across {len(manifest['chunks'])} verified chunks ({time.time()-t0:.2f}s)")

        # Exact recursive cover predicate: is_covered(ti, ix, iy, ivx, ivy, max_k)
        # Memoized on (ti, ix, iy, ivx, ivy) -> minimum covering max_k (or 999 if uncovered)!
        cover_k_cache = {}

        def min_cover_k(ti, ix, iy, ivx, ivy):
            key = (ti, ix, iy, ivx, ivy)
            v = cover_k_cache.get(key)
            if v is not None:
                return v
            mk = cert_min_k.get(key)
            if mk is not None:
                cover_k_cache[key] = mk
                return mk
            if ti == max_tier:
                cover_k_cache[key] = 999
                return 999
            rk = ref_kind[ti]
            if rk == "v":
                m = max(
                    min_cover_k(ti + 1, ix, iy, 2 * ivx, 2 * ivy),
                    min_cover_k(ti + 1, ix, iy, 2 * ivx, 2 * ivy + 1),
                    min_cover_k(ti + 1, ix, iy, 2 * ivx + 1, 2 * ivy),
                    min_cover_k(ti + 1, ix, iy, 2 * ivx + 1, 2 * ivy + 1),
                )
            else:
                m = max(
                    min_cover_k(ti + 1, 2 * ix, 2 * iy, ivx, ivy),
                    min_cover_k(ti + 1, 2 * ix, 2 * iy + 1, ivx, ivy),
                    min_cover_k(ti + 1, 2 * ix + 1, 2 * iy, ivx, ivy),
                    min_cover_k(ti + 1, 2 * ix + 1, 2 * iy + 1, ivx, ivy),
                )
            cover_k_cache[key] = m
            return m

        # 1. Exact rational cover of X0 at min_k == 0
        for ix in range(int(ix_a), int(ix_b)):
            for iy in range(int(iy_a), int(iy_b)):
                for ivx in range(int(vx_a), int(vx_b)):
                    for ivy in range(int(vy_a), int(vy_b)):
                        if min_cover_k(0, ix, iy, ivx, ivy) > 0:
                            print(f"ERROR: X0 gap at tier-0 cell ({ix},{iy},{ivx},{ivy})!")
                            print("FAIL"); return 1
        print(f"  [OK] Exact rational cover of X0 = [70,106]^2 x [-0.28,0.28]^2 at min_k=0 verified (0 gaps).")

        # 2. Precompute direct 80-digit mpmath.expm CW enclosures
        Phi_lo, Phi_hi, Gam_lo, Gam_hi, P1_lo, P1_hi, G1_lo, G1_hi = build_cw_slice_enclosures(M_slices)
        crown = IndependentCrown(w, method=method)

        global_max_g = -1e9
        min_u_slack = 1e9
        checked_nonterm = 0
        checked_term = 0

        for ti in range(len(tiers)):
            rows = rows_by_tier[ti]
            if not rows:
                continue
            sn, sd, vn, vd = tiers[ti]
            ds = sn / sd
            arr = np.array(rows, dtype=np.int64)
            # Separate terminal (mk==40) and non-terminal (mk<40)
            term_mask = arr[:, 4] == 40
            if np.any(term_mask):
                ta = arr[term_mask]
                B = ta.shape[0]
                sx_lo = (ta[:, 0] * sn) / sd; sx_hi = ((ta[:, 0] + 1) * sn) / sd
                sy_lo = (ta[:, 1] * sn) / sd; sy_hi = ((ta[:, 1] + 1) * sn) / sd
                s_pad_lo = 0.0 if sd == 1 else 4 * EPS * (np.abs(sx_lo) + 1)
                s_pad_hi = 0.0 if sd == 1 else 4 * EPS * (np.abs(sx_hi) + 1)
                sy_pad_lo = 0.0 if sd == 1 else 4 * EPS * (np.abs(sy_lo) + 1)
                sy_pad_hi = 0.0 if sd == 1 else 4 * EPS * (np.abs(sy_hi) + 1)
                vx_lo = (ta[:, 2] * vn) / vd; vx_hi = ((ta[:, 2] + 1) * vn) / vd
                vy_lo = (ta[:, 3] * vn) / vd; vy_hi = ((ta[:, 3] + 1) * vn) / vd
                X_lo = np.column_stack([sx_lo - s_pad_lo, sy_lo - sy_pad_lo, vx_lo - 4*EPS*(np.abs(vx_lo)+1), vy_lo - 4*EPS*(np.abs(vy_lo)+1)])
                X_hi = np.column_stack([sx_hi + s_pad_hi, sy_hi + sy_pad_hi, vx_hi + 4*EPS*(np.abs(vx_hi)+1), vy_hi + 4*EPS*(np.abs(vy_hi)+1)])
                gt = g_upper(X_lo, X_hi)
                gm = float(gt.max())
                global_max_g = max(global_max_g, gm)
                if gm > 0.0:
                    print(f"ERROR: terminal k=40 tier {ti} unsafe: g={gm}")
                    print("FAIL"); return 1
                checked_term += B

            nt = arr[~term_mask]
            N_nt = nt.shape[0]
            if N_nt == 0:
                continue
            checked_nonterm += N_nt

            # Process in batches of 8192 for tiny memory footprint
            for st in range(0, N_nt, 8192):
                sub = nt[st:st+8192]
                B = sub.shape[0]
                sx_lo = (sub[:, 0] * sn) / sd; sx_hi = ((sub[:, 0] + 1) * sn) / sd
                sy_lo = (sub[:, 1] * sn) / sd; sy_hi = ((sub[:, 1] + 1) * sn) / sd
                s_pad_lo = 0.0 if sd == 1 else 4 * EPS * (np.abs(sx_lo) + 1)
                s_pad_hi = 0.0 if sd == 1 else 4 * EPS * (np.abs(sx_hi) + 1)
                sy_pad_lo = 0.0 if sd == 1 else 4 * EPS * (np.abs(sy_lo) + 1)
                sy_pad_hi = 0.0 if sd == 1 else 4 * EPS * (np.abs(sy_hi) + 1)
                vx_lo = (sub[:, 2] * vn) / vd; vx_hi = ((sub[:, 2] + 1) * vn) / vd
                vy_lo = (sub[:, 3] * vn) / vd; vy_hi = ((sub[:, 3] + 1) * vn) / vd
                X_lo = np.column_stack([sx_lo - s_pad_lo, sy_lo - sy_pad_lo, vx_lo - 4*EPS*(np.abs(vx_lo)+1), vy_lo - 4*EPS*(np.abs(vy_lo)+1)])
                X_hi = np.column_stack([sx_hi + s_pad_hi, sy_hi + sy_pad_hi, vx_hi + 4*EPS*(np.abs(vx_hi)+1), vy_hi + 4*EPS*(np.abs(vy_hi)+1)])

                # (a) Independent CROWN check: N(B) subseteq U_cert
                u_lo_chk, u_hi_chk = crown.bounds(X_lo, X_hi, batch_size=1024)
                U_cert_lo = np.column_stack([sub[:, 6], sub[:, 8]]) / float(u_scale)
                U_cert_hi = np.column_stack([sub[:, 7], sub[:, 9]]) / float(u_scale)
                # Strict exact-rational check: N(B) subseteq [q_lo/u_scale, q_hi/u_scale]
                # (exact at +/-1.0 where tanh is strictly bounded; >= 4*EPS outward for non-dyadic decimals)
                req_lo = np.where(U_cert_lo > -1.0, 4.0 * EPS, 0.0)
                req_hi = np.where(U_cert_hi < 1.0, 4.0 * EPS, 0.0)
                sl_lo = float(np.min((u_lo_chk - U_cert_lo) - req_lo))
                sl_hi = float(np.min((U_cert_hi - u_hi_chk) - req_hi))
                min_u_slack = min(min_u_slack, sl_lo, sl_hi)
                if sl_lo < 0.0 or sl_hi < 0.0:
                    print(f"ERROR: CROWN ({method}) bound exceeds U_cert at tier {ti}: sl_lo={sl_lo:.3e}, sl_hi={sl_hi:.3e}")
                    print("FAIL"); return 1

                # Outward-rounded U_cert for dynamics propagation
                U_lo = U_cert_lo - 4.0 * EPS * (np.abs(U_cert_lo) + 1.0)
                U_hi = U_cert_hi + 4.0 * EPS * (np.abs(U_cert_hi) + 1.0)

                # (b) Continuous-time property (14) on all M_slices monotone slices of [0, 1]
                for r in range(M_slices):
                    px_lo, px_hi = iv_matvec(Phi_lo[r], Phi_hi[r], X_lo, X_hi)
                    gu_lo, gu_hi = iv_matvec(Gam_lo[r], Gam_hi[r], U_lo, U_hi)
                    s_lo = px_lo + gu_lo - 4.0 * EPS * (np.abs(px_lo) + np.abs(gu_lo) + 1.0)
                    s_hi = px_hi + gu_hi + 4.0 * EPS * (np.abs(px_hi) + np.abs(gu_hi) + 1.0)
                    gr = g_upper(s_lo, s_hi)
                    gm = float(gr.max())
                    global_max_g = max(global_max_g, gm)
                    if gm > 0.0:
                        print(f"ERROR: continuous-time violation at tier {ti} slice {r}: g={gm}")
                        print("FAIL"); return 1

                # (c) Step-1 image containment in certified union with min_k(child) <= min_k(parent) + 1
                px_lo, px_hi = iv_matvec(P1_lo, P1_hi, X_lo, X_hi)
                gu_lo, gu_hi = iv_matvec(G1_lo, G1_hi, U_lo, U_hi)
                N_lo = px_lo + gu_lo - 4.0 * EPS * (np.abs(px_lo) + np.abs(gu_lo) + 1.0)
                N_hi = px_hi + gu_hi + 4.0 * EPS * (np.abs(px_hi) + np.abs(gu_hi) + 1.0)

                # Group by t_next (usually 1 value per tier, handle general case cleanly!)
                for tn in np.unique(sub[:, 5]):
                    tn = int(tn)
                    if not (0 <= tn <= max_tier):
                        print(f"ERROR: invalid t_next={tn}"); print("FAIL"); return 1
                    tsn, tsd, tvn, tvd = tiers[tn]
                    idxs = np.where(sub[:, 5] == tn)[0]
                    nl = N_lo[idxs]; nh = N_hi[idxs]
                    # Compute exact integer grid ranges covering [nl, nh] outward
                    ix0 = np.floor(nl[:, 0] * (tsd / tsn) - 1e-11).astype(np.int64)
                    ix1 = np.ceil(nh[:, 0] * (tsd / tsn) + 1e-11).astype(np.int64)
                    iy0 = np.floor(nl[:, 1] * (tsd / tsn) - 1e-11).astype(np.int64)
                    iy1 = np.ceil(nh[:, 1] * (tsd / tsn) + 1e-11).astype(np.int64)
                    vx0 = np.floor(nl[:, 2] * (tvd / tvn) - 1e-11).astype(np.int64)
                    vx1 = np.ceil(nh[:, 2] * (tvd / tvn) + 1e-11).astype(np.int64)
                    vy0 = np.floor(nl[:, 3] * (tvd / tvn) - 1e-11).astype(np.int64)
                    vy1 = np.ceil(nh[:, 3] * (tvd / tvn) + 1e-11).astype(np.int64)
                    # Explicitly assert STRICT outward containment of [nl, nh] inside the exact rational integer grid box!
                    ds_t = tsn / tsd; dv_t = tvn / tvd
                    vx0_hi = (vx0 * tvn) / tvd + 4.0 * EPS * (np.abs(vx0 * dv_t) + 1.0)
                    vx1_lo = (vx1 * tvn) / tvd - 4.0 * EPS * (np.abs(vx1 * dv_t) + 1.0)
                    vy0_hi = (vy0 * tvn) / tvd + 4.0 * EPS * (np.abs(vy0 * dv_t) + 1.0)
                    vy1_lo = (vy1 * tvn) / tvd - 4.0 * EPS * (np.abs(vy1 * dv_t) + 1.0)
                    sx0_hi = (ix0 * tsn) / tsd + (0.0 if tsd == 1 else 4.0 * EPS * (np.abs(ix0 * ds_t) + 1.0))
                    sx1_lo = (ix1 * tsn) / tsd - (0.0 if tsd == 1 else 4.0 * EPS * (np.abs(ix1 * ds_t) + 1.0))
                    sy0_hi = (iy0 * tsn) / tsd + (0.0 if tsd == 1 else 4.0 * EPS * (np.abs(iy0 * ds_t) + 1.0))
                    sy1_lo = (iy1 * tsn) / tsd - (0.0 if tsd == 1 else 4.0 * EPS * (np.abs(iy1 * ds_t) + 1.0))
                    if not (np.all(sx0_hi <= nl[:, 0]) and np.all(sx1_lo >= nh[:, 0]) and
                            np.all(sy0_hi <= nl[:, 1]) and np.all(sy1_lo >= nh[:, 1]) and
                            np.all(vx0_hi <= nl[:, 2]) and np.all(vx1_lo >= nh[:, 2]) and
                            np.all(vy0_hi <= nl[:, 3]) and np.all(vy1_lo >= nh[:, 3])):
                        print("ERROR: snapped box failed strict outward containment!"); print("FAIL"); return 1
                    mks = sub[idxs, 4]
                    for j in range(len(idxs)):
                        allow_k = int(mks[j]) + 1
                        for ix in range(int(ix0[j]), int(ix1[j])):
                            for iy in range(int(iy0[j]), int(iy1[j])):
                                for ivx in range(int(vx0[j]), int(vx1[j])):
                                    for ivy in range(int(vy0[j]), int(vy1[j])):
                                        if min_cover_k(tn, ix, iy, ivx, ivy) > allow_k:
                                            print(f"ERROR: uncovered child ({tn},{ix},{iy},{ivx},{ivy}) req_k<={allow_k}")
                                            print("FAIL"); return 1
            print(f"  [OK] Tier {ti}: verified {N_nt} non-terminal + {int(np.sum(term_mask))} terminal cells ({time.time()-t0:.2f}s)")

        if "terminal_k40_cells" in manifest and checked_term != int(manifest["terminal_k40_cells"]):
            print(f"ERROR: terminal_k40_cells mismatch: {checked_term} vs {manifest['terminal_k40_cells']}"); print("FAIL"); return 1
        print(f"Verified ALL {checked_nonterm} non-terminal + {checked_term} terminal = {checked_nonterm+checked_term} cells!")
        print(f"  CROWN method: {method}")
        print(f"  Min U_cert slack (N(B) inside U_cert): {min_u_slack:+.6e}")
        print(f"  Global max continuous-time g(t in [0,40]): {global_max_g:+.8f} <= 0")
        print(f"  Elapsed: {time.time()-t0:.2f} s")
        print("PASS")
        return 0
    except Exception as e:
        print(f"ERROR: {e}")
        print("FAIL")
        return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cert-dir", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--method", choices=["parallel", "asymmetric"], default="asymmetric")
    args = ap.parse_args()
    sys.exit(verify_certificate(args.cert_dir, args.model, args.method))


if __name__ == "__main__":
    main()
