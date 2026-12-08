#!/usr/bin/env python3
"""
verify_all.py — Full verification suite for Consciousness Waves Membrane
=========================================================================
Implements the 7 ranked next experiments (§7.1–§7.7) from the outside-the-box
evaluation, aligned exactly with waves.py frozen parameters and dynamics.

Experiments:
  §7.1  Opposing-frame test (tests cI's core opposition mechanism)
  §7.2  Self-generated template (Hebbian local rule) + controls
  §7.3a Kuramoto all-to-all calibration vs Ott-Antonsen / theory
  §7.3b Hysteresis sweep (Ring 48 & Honeycomb 24, up/down κ)
  §7.4  Geometry-vs-degree control (degree-normalized 3κ=0.45)
  §7.5  Awareness A validation (shuffled null + flat-D control)
  §7.6  Erasure / reconstruction (honeycomb 96 vs ring 96)
  §7.7  Negative-κ yin-yang follow-up (r AND R₂ AND freq dispersion)

Usage:
    python verify_all.py

Outputs:
    output/verification_results.json
    output/evaluation_experiments.png
"""

import math
import random
import json
import os
import time
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG.md) — must match waves.py exactly
# ---------------------------------------------------------------------------
TWO_PI = 2.0 * math.pi
OMEGA = 0.06
SIGMA_OMEGA = 0.02
KAPPA = 0.15
KAPPA_P = 0.03
KAPPA_F_ON = 0.15
KAPPA_F_OFF = 0.00
KAPPA_X = 0.15
DELTA = 0.02
SIGMA = 0.30
SEEDS = (7, 21, 42)
TRANSIENT = 500
MEASURE = 1500
SIGMA_SWEEP = tuple(round(0.05 * k, 2) for k in range(13))  # 0.00..0.60

os.makedirs("output", exist_ok=True)
results = {}


# ---------------------------------------------------------------------------
# Core dynamics — vectorized, faithful to waves.py System.step()
# ---------------------------------------------------------------------------
def wrap(a):
    return (a + math.pi) % TWO_PI - math.pi


def linfit(xs, ys):
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    mx, my = xs.mean(), ys.mean()
    sxx = np.sum((xs - mx) ** 2)
    if sxx == 0.0:
        return 0.0, float(my), 0.0
    b = float(np.sum((xs - mx) * (ys - my)) / sxx)
    a = float(my - b * mx)
    ss_tot = float(np.sum((ys - my) ** 2))
    ss_res = float(np.sum((ys - (a + b * xs)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0.0 else 0.0
    return b, a, r2


def run_ring_fast(N, kappa=KAPPA, kf=KAPPA_F_ON, kp=KAPPA_P, sigma=SIGMA,
                  sigma_omega=SIGMA_OMEGA, seed=7, transient=TRANSIENT, measure=MEASURE):
    """Vectorized ring membrane matching waves.py System.step() exactly."""
    rng = np.random.default_rng(seed)
    deltas = rng.normal(0.0, sigma_omega, size=N)
    errs = rng.normal(0.0, 0.1, size=N)
    idx_l = (np.arange(N) - 1) % N
    idx_r = (np.arange(N) + 1) % N
    for _ in range(transient):
        ce, se = np.cos(errs), np.sin(errs)
        re, im = ce.mean(), se.mean()
        mag = math.hypot(re, im)
        fsin, fcos = (im / mag, re / mag) if mag >= 1e-12 else (0.0, 0.0)
        s = kappa * ((se[idx_l] * ce - ce[idx_l] * se) + (se[idx_r] * ce - ce[idx_r] * se)) if N > 1 else 0.0
        errs = (errs + deltas + s + kf * (fsin * ce - fcos * se) - kp * se
                + rng.normal(0.0, sigma, size=N) + math.pi) % TWO_PI - math.pi
    err_hist = np.empty((measure, N))
    for t in range(measure):
        ce, se = np.cos(errs), np.sin(errs)
        re, im = ce.mean(), se.mean()
        mag = math.hypot(re, im)
        fsin, fcos = (im / mag, re / mag) if mag >= 1e-12 else (0.0, 0.0)
        s = kappa * ((se[idx_l] * ce - ce[idx_l] * se) + (se[idx_r] * ce - ce[idx_r] * se)) if N > 1 else 0.0
        errs = (errs + deltas + s + kf * (fsin * ce - fcos * se) - kp * se
                + rng.normal(0.0, sigma, size=N) + math.pi) % TWO_PI - math.pi
        err_hist[t] = errs
    return err_hist


def run_ring_fast_vel(N, kappa=KAPPA, kf=KAPPA_F_ON, kp=KAPPA_P, sigma=SIGMA,
                      sigma_omega=SIGMA_OMEGA, seed=7, transient=TRANSIENT, measure=MEASURE):
    """Like run_ring_fast but also records velocity (for freq dispersion)."""
    rng = np.random.default_rng(seed)
    deltas = rng.normal(0.0, sigma_omega, size=N)
    errs = rng.normal(0.0, 0.1, size=N)
    idx_l = (np.arange(N) - 1) % N
    idx_r = (np.arange(N) + 1) % N
    for _ in range(transient):
        ce, se = np.cos(errs), np.sin(errs)
        re, im = ce.mean(), se.mean()
        mag = math.hypot(re, im)
        fsin, fcos = (im / mag, re / mag) if mag >= 1e-12 else (0.0, 0.0)
        s = kappa * ((se[idx_l] * ce - ce[idx_l] * se) + (se[idx_r] * ce - ce[idx_r] * se)) if N > 1 else 0.0
        errs = (errs + deltas + s + kf * (fsin * ce - fcos * se) - kp * se
                + rng.normal(0.0, sigma, size=N) + math.pi) % TWO_PI - math.pi
    err_hist = np.empty((measure, N))
    vel_hist = np.empty((measure, N))
    for t in range(measure):
        ce, se = np.cos(errs), np.sin(errs)
        re, im = ce.mean(), se.mean()
        mag = math.hypot(re, im)
        fsin, fcos = (im / mag, re / mag) if mag >= 1e-12 else (0.0, 0.0)
        s = kappa * ((se[idx_l] * ce - ce[idx_l] * se) + (se[idx_r] * ce - ce[idx_r] * se)) if N > 1 else 0.0
        vel = deltas + s + kf * (fsin * ce - fcos * se) - kp * se + rng.normal(0.0, sigma, size=N)
        errs = (errs + vel + math.pi) % TWO_PI - math.pi
        err_hist[t] = errs
        vel_hist[t] = vel
    return err_hist, vel_hist


# ---------------------------------------------------------------------------
# Honeycomb graph utilities (mirrors waves.py honeycomb_patch)
# ---------------------------------------------------------------------------
def honeycomb_patch(radius):
    def hex_distance(a, b):
        dq, dr = a[0] - b[0], a[1] - b[1]
        return (abs(dq) + abs(dr) + abs(dq + dr)) // 2
    cells = [(q, r) for q in range(-radius, radius + 1)
             for r in range(-radius, radius + 1)
             if hex_distance((q, r), (0, 0)) <= radius]
    def key(pt):
        return (round(pt[0], 9), round(pt[1], 9))
    key_to_pt, edges = {}, set()
    for (q, r) in cells:
        cx, cy = math.sqrt(3.0) * (q + r / 2.0), 1.5 * r
        vs = [(cx + math.sin(math.radians(60 * k)), cy + math.cos(math.radians(60 * k))) for k in range(6)]
        for i in range(6):
            ka, kb = key(vs[i]), key(vs[(i + 1) % 6])
            key_to_pt[ka], key_to_pt[kb] = vs[i], vs[(i + 1) % 6]
            edges.add((min(ka, kb), max(ka, kb)))
    verts = sorted(key_to_pt.keys(), key=lambda k: (key_to_pt[k][1], key_to_pt[k][0]))
    idx = {k: i for i, k in enumerate(verts)}
    edge_idx = {(min(idx[a], idx[b]), max(idx[a], idx[b])) for (a, b) in edges}
    return len(verts), edge_idx


def adj_matrix_from_edges(n, edges, degree_norm=False):
    A = np.zeros((n, n))
    for i, j in edges:
        A[i, j] = 1.0
        A[j, i] = 1.0
    if degree_norm:
        deg = A.sum(axis=1, keepdims=True)
        deg[deg == 0] = 1.0
        A = A / deg
    return A


def random_regular_3(n, seed=101):
    rng = random.Random(seed)
    while True:
        stubs = [i for i in range(n) for _ in range(3)]
        rng.shuffle(stubs)
        edges = set()
        ok = True
        for i in range(0, len(stubs), 2):
            u, v = stubs[i], stubs[i + 1]
            if u == v or (min(u, v), max(u, v)) in edges:
                ok = False
                break
            edges.add((min(u, v), max(u, v)))
        if ok:
            return edges


def shuffle_edges(n, edges, seed=202):
    rng = random.Random(seed)
    perm = list(range(n))
    rng.shuffle(perm)
    return {(min(perm[u], perm[v]), max(perm[u], perm[v])) for (u, v) in edges}


# ===========================================================================
# §7.1 — Opposing-Frame Experiment (tests cI's core)
# ===========================================================================
def exp_71_opposing_frame():
    print("Running §7.1: Opposing-frame experiment (M=48, 2 rings, global frame)...")
    exp71 = {}
    for kp_val in (KAPPA_P, 0.00):
        res_kp = {}
        for cond, kfs in [("opposing", [KAPPA_F_ON, -KAPPA_F_ON]),
                          ("consensus", [KAPPA_F_ON, KAPPA_F_ON]),
                          ("no_frame", [0.0, 0.0])]:
            seed_res = []
            for seed in SEEDS:
                rng = np.random.default_rng(seed)
                N = 48
                deltas = rng.normal(DELTA, SIGMA_OMEGA, size=N)
                deltas2 = rng.normal(-DELTA, SIGMA_OMEGA, size=N)
                errs = np.concatenate([rng.normal(0.0, 0.1, size=N),
                                       rng.normal(0.0, 0.1, size=N)])
                idx_l = (np.arange(N) - 1) % N
                idx_r = (np.arange(N) + 1) % N
                for _ in range(TRANSIENT):
                    ce1, se1 = np.cos(errs[:N]), np.sin(errs[:N])
                    ce2, se2 = np.cos(errs[N:]), np.sin(errs[N:])
                    re1, im1 = ce1.mean(), se1.mean()
                    re2, im2 = ce2.mean(), se2.mean()
                    gre = (re1 * N + re2 * N) / (2 * N)
                    gim = (im1 * N + im2 * N) / (2 * N)
                    gmag = math.hypot(gre, gim)
                    gsin, gcos = (gim / gmag, gre / gmag) if gmag >= 1e-12 else (0.0, 0.0)
                    s1 = KAPPA * ((se1[idx_l] * ce1 - ce1[idx_l] * se1) + (se1[idx_r] * ce1 - ce1[idx_r] * se1))
                    s2 = KAPPA * ((se2[idx_l] * ce2 - ce2[idx_l] * se2) + (se2[idx_r] * ce2 - ce2[idx_r] * se2))
                    kf1, kf2 = kfs
                    e1 = errs[:N] + deltas + s1 + kf1 * (gsin * ce1 - gcos * se1) - kp_val * se1 + rng.normal(0.0, SIGMA, size=N)
                    e2 = errs[N:] + deltas2 + s2 + kf2 * (gsin * ce2 - gcos * se2) - kp_val * se2 + rng.normal(0.0, SIGMA, size=N)
                    errs = np.concatenate([(e1 + math.pi) % TWO_PI - math.pi,
                                           (e2 + math.pi) % TWO_PI - math.pi])
                d_sum, r_sum, r2_sum, fd_sum = 0.0, 0.0, 0.0, 0.0
                for _ in range(MEASURE):
                    ce1, se1 = np.cos(errs[:N]), np.sin(errs[:N])
                    ce2, se2 = np.cos(errs[N:]), np.sin(errs[N:])
                    re1, im1 = ce1.mean(), se1.mean()
                    re2, im2 = ce2.mean(), se2.mean()
                    gre = (re1 * N + re2 * N) / (2 * N)
                    gim = (im1 * N + im2 * N) / (2 * N)
                    gmag = math.hypot(gre, gim)
                    gsin, gcos = (gim / gmag, gre / gmag) if gmag >= 1e-12 else (0.0, 0.0)
                    s1 = KAPPA * ((se1[idx_l] * ce1 - ce1[idx_l] * se1) + (se1[idx_r] * ce1 - ce1[idx_r] * se1))
                    s2 = KAPPA * ((se2[idx_l] * ce2 - ce2[idx_l] * se2) + (se2[idx_r] * ce2 - ce2[idx_r] * se2))
                    kf1, kf2 = kfs
                    v1 = deltas + s1 + kf1 * (gsin * ce1 - gcos * se1) - kp_val * se1 + rng.normal(0.0, SIGMA, size=N)
                    v2 = deltas2 + s2 + kf2 * (gsin * ce2 - gcos * se2) - kp_val * se2 + rng.normal(0.0, SIGMA, size=N)
                    errs = np.concatenate([(errs[:N] + v1 + math.pi) % TWO_PI - math.pi,
                                           (errs[N:] + v2 + math.pi) % TWO_PI - math.pi])
                    d_sum += (np.cos(errs[:N]).mean() + np.cos(errs[N:]).mean()) / 2
                    r_sum += (math.hypot(re1, im1) + math.hypot(re2, im2)) / 2
                    c2 = np.cos(2 * errs).mean()
                    s2_ = np.sin(2 * errs).mean()
                    r2_sum += math.hypot(c2, s2_)
                    fd_sum += (np.std(v1) + np.std(v2)) / 2
                seed_res.append({"D": d_sum / MEASURE, "r": r_sum / MEASURE,
                                 "R2": r2_sum / MEASURE, "freq_disp": fd_sum / MEASURE})
            res_kp[cond] = {k: sum(m[k] for m in seed_res) / len(SEEDS) for k in seed_res[0]}
        exp71[f"kp={kp_val}"] = res_kp
    results["exp_71_opposing_frame"] = exp71


# ===========================================================================
# §7.2 — Self-Generated Template (Hebbian) + Controls
# ===========================================================================
def exp_72_self_template():
    print("Running §7.2: Self-generated template (Hebbian) + controls...")
    exp72 = {}
    for kp_val in (KAPPA_P, 0.00):
        res_n = {}
        for N in (48, 192):
            d_st_l, d_sc_l, d_wk_l, d_hb_l, modes_l = [], [], [], [], []
            phi_stored = TWO_PI * np.arange(N) / N
            phi_wrong = TWO_PI * 2.0 * np.arange(N) / N
            for seed in SEEDS:
                rng_c = np.random.default_rng(seed + 1000)
                phi_scram = rng_c.permutation(phi_stored)
                err_hist = run_ring_fast(N, kp=kp_val, seed=seed)
                psi = phi_stored[None, :] + err_hist
                h_cos, h_sin = np.zeros(N), np.zeros(N)
                lr = 0.01
                d_hb = 0.0
                for t in range(MEASURE):
                    rel = psi[t]
                    h_cos = (1.0 - lr) * h_cos + lr * np.cos(rel)
                    h_sin = (1.0 - lr) * h_sin + lr * np.sin(rel)
                    learned_ang = np.arctan2(h_sin, h_cos)
                    if t >= 500:
                        d_hb += float(np.cos(psi[t] - learned_ang).mean())
                d_st_l.append(float(np.cos(err_hist).mean()))
                d_sc_l.append(float(np.cos(psi - phi_scram[None, :]).mean()))
                d_wk_l.append(float(np.cos(psi - phi_wrong[None, :]).mean()))
                d_hb_l.append(d_hb / (MEASURE - 500))
                learned_ang = np.arctan2(h_sin, h_cos)
                ks = np.arange(N // 2)[:, None]
                amps = np.abs(np.mean(np.exp(1j * (learned_ang[None, :] - TWO_PI * ks * np.arange(N)[None, :] / N)), axis=1))
                modes_l.append(int(np.argmax(amps)))
            res_n[f"N={N}"] = {
                "D_stored": float(np.mean(d_st_l)),
                "D_hebbian": float(np.mean(d_hb_l)),
                "D_scrambled": float(np.mean(d_sc_l)),
                "D_wrong_k2": float(np.mean(d_wk_l)),
                "learned_modes": modes_l,
            }
        exp72[f"kp={kp_val}"] = res_n
    results["exp_72_self_template"] = exp72


# ===========================================================================
# §7.3a — Kuramoto All-to-All Calibration vs Ott-Antonsen / Theory
# ===========================================================================
def exp_73a_kuramoto_calibration():
    print("Running §7.3a: Kuramoto all-to-all calibration...")
    K_c_theory = math.sqrt(8.0 / math.pi) * SIGMA_OMEGA
    K_grid = np.linspace(0.005, 0.10, 20)
    sim_r_48, sim_r_192 = [], []
    for K in K_grid:
        for N, out_list in ((48, sim_r_48), (192, sim_r_192)):
            rs = []
            for seed in SEEDS:
                rng = np.random.default_rng(seed)
                deltas = rng.normal(0.0, SIGMA_OMEGA, size=N)
                th = rng.uniform(-math.pi, math.pi, size=N)
                for _ in range(1500):
                    z = np.mean(np.exp(1j * th))
                    th = (th + deltas + K * abs(z) * np.sin(np.angle(z) - th) + math.pi) % TWO_PI - math.pi
                r_acc = 0.0
                for _ in range(500):
                    z = np.mean(np.exp(1j * th))
                    r_acc += abs(z)
                    th = (th + deltas + K * abs(z) * np.sin(np.angle(z) - th) + math.pi) % TWO_PI - math.pi
                rs.append(r_acc / 500.0)
            out_list.append(float(np.mean(rs)))
    K_half_48 = float(np.interp(0.5, sim_r_48, K_grid))
    K_half_192 = float(np.interp(0.5, sim_r_192, K_grid))
    results["exp_73a_kuramoto_calibration"] = {
        "K_c_theory": K_c_theory, "K_half_48": K_half_48, "K_half_192": K_half_192,
        "K_grid": K_grid.tolist(), "r_48": sim_r_48, "r_192": sim_r_192,
    }


# ===========================================================================
# §7.3b — Hysteresis Sweep (Ring 48 & Honeycomb 24, up/down κ)
# ===========================================================================
def exp_73b_hysteresis():
    print("Running §7.3b: Hysteresis sweep (Ring 48 & Honeycomb 24)...")
    N_hc1, edges_hc1 = honeycomb_patch(1)
    k_hyst = np.linspace(0.00, 0.30, 16)
    ring48_edges = {(min(i, (i + 1) % 48), max(i, (i + 1) % 48)) for i in range(48)}
    A_ring48 = adj_matrix_from_edges(48, ring48_edges)
    A_hc1 = adj_matrix_from_edges(N_hc1, edges_hc1)

    def hysteresis_sweep(n, A_base, k_vals, sigma=0.05, seed=7):
        rng = np.random.default_rng(seed)
        deltas = rng.normal(0.0, SIGMA_OMEGA, size=n)
        th = rng.uniform(-math.pi, math.pi, size=n)
        r_up, r_dn = [], []
        for k in k_vals:
            A = k * A_base
            for _ in range(400):
                diff = th[None, :] - th[:, None]
                th = (th + deltas + np.sum(A * np.sin(diff), axis=1) + rng.normal(0.0, sigma, size=n) + math.pi) % TWO_PI - math.pi
            r_acc = 0.0
            for _ in range(300):
                diff = th[None, :] - th[:, None]
                th = (th + deltas + np.sum(A * np.sin(diff), axis=1) + rng.normal(0.0, sigma, size=n) + math.pi) % TWO_PI - math.pi
                r_acc += abs(np.mean(np.exp(1j * th)))
            r_up.append(r_acc / 300.0)
        for k in k_vals[::-1]:
            A = k * A_base
            for _ in range(400):
                diff = th[None, :] - th[:, None]
                th = (th + deltas + np.sum(A * np.sin(diff), axis=1) + rng.normal(0.0, sigma, size=n) + math.pi) % TWO_PI - math.pi
            r_acc = 0.0
            for _ in range(300):
                diff = th[None, :] - th[:, None]
                th = (th + deltas + np.sum(A * np.sin(diff), axis=1) + rng.normal(0.0, sigma, size=n) + math.pi) % TWO_PI - math.pi
                r_acc += abs(np.mean(np.exp(1j * th)))
            r_dn.append(r_acc / 300.0)
        r_dn = r_dn[::-1]
        hyst_area = float(np.trapz(np.abs(np.array(r_up) - np.array(r_dn)), k_vals))
        return r_up, r_dn, hyst_area

    hyst_ring = [hysteresis_sweep(48, A_ring48, k_hyst, seed=s) for s in SEEDS]
    hyst_hc1 = [hysteresis_sweep(N_hc1, A_hc1, k_hyst, seed=s) for s in SEEDS]
    results["exp_73b_hysteresis"] = {
        "k_grid": k_hyst.tolist(),
        "ring48_r_up": [float(np.mean([x[0][i] for x in hyst_ring])) for i in range(len(k_hyst))],
        "ring48_r_dn": [float(np.mean([x[1][i] for x in hyst_ring])) for i in range(len(k_hyst))],
        "hc24_r_up": [float(np.mean([x[0][i] for x in hyst_hc1])) for i in range(len(k_hyst))],
        "hc24_r_dn": [float(np.mean([x[1][i] for x in hyst_hc1])) for i in range(len(k_hyst))],
        "hyst_area_ring48": float(np.mean([x[2] for x in hyst_ring])),
        "hyst_area_hc24": float(np.mean([x[2] for x in hyst_hc1])),
    }


# ===========================================================================
# §7.4 — Geometry-vs-Degree Control (degree-normalized 3κ=0.45)
# ===========================================================================
def exp_74_geometry_vs_degree():
    print("Running §7.4: Geometry-vs-degree control (degree-normalized 3κ=0.45)...")
    N_hc1, edges_hc1 = honeycomb_patch(1)
    edges_rr = random_regular_3(N_hc1, seed=101)
    edges_shuf = shuffle_edges(N_hc1, edges_hc1, seed=202)
    exp74 = {}
    for name, ed in [("honeycomb", edges_hc1), ("shuffled_hc", edges_shuf), ("random_3reg", edges_rr)]:
        A_norm = 0.45 * adj_matrix_from_edges(N_hc1, ed, degree_norm=True)
        rs, ds = [], []
        for seed in SEEDS:
            rng = np.random.default_rng(seed)
            deltas = rng.normal(0.0, SIGMA_OMEGA, size=N_hc1)
            errs = rng.normal(0.0, 0.1, size=N_hc1)
            for _ in range(500):
                diff = errs[None, :] - errs[:, None]
                errs = (errs + deltas + np.sum(A_norm * np.sin(diff), axis=1) - KAPPA_P * np.sin(errs) + rng.normal(0.0, SIGMA, size=N_hc1) + math.pi) % TWO_PI - math.pi
            r_acc, d_acc = 0.0, 0.0
            for _ in range(1000):
                diff = errs[None, :] - errs[:, None]
                errs = (errs + deltas + np.sum(A_norm * np.sin(diff), axis=1) - KAPPA_P * np.sin(errs) + rng.normal(0.0, SIGMA, size=N_hc1) + math.pi) % TWO_PI - math.pi
                r_acc += abs(np.mean(np.exp(1j * errs)))
                d_acc += float(np.mean(np.cos(errs)))
            rs.append(r_acc / 1000.0)
            ds.append(d_acc / 1000.0)
        exp74[name] = {"r": float(np.mean(rs)), "D": float(np.mean(ds))}
    results["exp_74_geometry_vs_degree"] = exp74


# ===========================================================================
# §7.5 — Awareness A Validation (shuffled null + flat-D control)
# ===========================================================================
def exp_75_awareness_validation():
    print("Running §7.5: Awareness A validation (shuffled null + flat-D control)...")
    exp75 = {}
    for mode in ("true", "shuffled_null", "flat_D_kp0_so0"):
        res_lvl = {}
        for N in (1, 8, 48, 192):
            slopes, r2s, dranges = [], [], []
            for seed in SEEDS:
                ds, rs = [], []
                kp_use = 0.0 if mode == "flat_D_kp0_so0" else KAPPA_P
                so_use = 0.0 if mode == "flat_D_kp0_so0" else SIGMA_OMEGA
                for sig in SIGMA_SWEEP:
                    eh = run_ring_fast(N, kp=kp_use, sigma_omega=so_use, sigma=sig, seed=seed)
                    ds.append(float(np.cos(eh).mean()))
                    rs.append(float(np.abs(np.mean(np.exp(1j * eh), axis=1)).mean()))
                readings = [round(r * 7.0) / 7.0 for r in rs]
                if mode == "shuffled_null":
                    rng_s = random.Random(seed + 555)
                    readings = readings[:]
                    rng_s.shuffle(readings)
                b, a, r2 = linfit(ds, readings)
                slopes.append(b)
                r2s.append(r2)
                dranges.append(max(ds) - min(ds))
            res_lvl[f"N={N}"] = {
                "A_slope": float(np.mean(slopes)),
                "R2": float(np.mean(r2s)),
                "D_range": float(np.mean(dranges)),
            }
        exp75[mode] = res_lvl
    results["exp_75_awareness_validation"] = exp75


# ===========================================================================
# §7.6 — Erasure / Reconstruction (Honeycomb 96 vs Ring 96)
# ===========================================================================
def exp_76_erasure_reconstruction():
    print("Running §7.6: Erasure / reconstruction (honeycomb 96 vs ring 96)...")
    N_hc3, edges_hc3 = honeycomb_patch(3)
    ring96_edges = {(min(i, (i + 1) % 96), max(i, (i + 1) % 96)) for i in range(96)}

    def reconstruct_fidelity(n, edges, f_frac, mode="random", seed=7):
        rng = random.Random(seed)
        A = adj_matrix_from_edges(n, edges)
        np_rng = np.random.default_rng(seed)
        deltas = np_rng.normal(0.0, SIGMA_OMEGA, size=n)
        errs = np_rng.normal(0.0, 0.1, size=n)
        for _ in range(500):
            diff = errs[None, :] - errs[:, None]
            errs = (errs + deltas + 0.15 * np.sum(A * np.sin(diff), axis=1) - KAPPA_P * np.sin(errs) + np_rng.normal(0.0, 0.15, size=n) + math.pi) % TWO_PI - math.pi
        phi_true = TWO_PI * np.arange(n) / n + errs
        k_del = int(round(f_frac * n))
        if k_del == 0:
            return 1.0
        deg = A.sum(axis=1)
        if mode == "boundary":
            order = sorted(range(n), key=lambda i: (deg[i], rng.random()))
        else:
            order = list(range(n))
            rng.shuffle(order)
        deleted = set(order[:k_del])
        adj_list = [np.where(A[i] > 0)[0] for i in range(n)]
        est = phi_true.copy()
        active = np.array([i not in deleted for i in range(n)])
        est[~active] = 0.0
        for _ in range(25):
            new_est = est.copy()
            new_active = active.copy()
            for i in deleted:
                nbrs = [j for j in adj_list[i] if active[j]]
                if nbrs:
                    new_est[i] = math.atan2(sum(math.sin(est[j]) for j in nbrs), sum(math.cos(est[j]) for j in nbrs))
                    new_active[i] = True
            est, active = new_est, new_active
        del_idx = sorted(deleted)
        return float(np.mean(np.cos(est[del_idx] - phi_true[del_idx])))

    f_grid = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
    exp76 = {}
    for gname, n_g, ed_g in [("honeycomb_96", N_hc3, edges_hc3), ("ring_96", 96, ring96_edges)]:
        for mode in ("random", "boundary"):
            if gname == "ring_96" and mode == "boundary":
                continue
            fids = [float(np.mean([reconstruct_fidelity(n_g, ed_g, f, mode=mode, seed=s) for s in SEEDS])) for f in f_grid]
            exp76[f"{gname}_{mode}"] = fids
    results["exp_76_erasure_reconstruction"] = {"f_grid": f_grid, **exp76}


# ===========================================================================
# §7.7 — Negative-κ Yin-Yang Follow-Up (r AND R₂ AND freq dispersion)
# ===========================================================================
def exp_77_negative_kappa():
    print("Running §7.7: Negative-κ yin-yang follow-up (r AND R₂ AND freq dispersion)...")
    exp77 = {}
    for kx in (-0.45, -0.15, 0.15):
        seed_res = []
        for seed in SEEDS:
            rng = np.random.default_rng(seed)
            N = 48
            deltas = rng.normal(DELTA, SIGMA_OMEGA, size=N)
            deltas2 = rng.normal(-DELTA, SIGMA_OMEGA, size=N)
            errs = np.concatenate([rng.normal(0.0, 0.1, size=N),
                                   rng.normal(0.0, 0.1, size=N)])
            idx_l = (np.arange(N) - 1) % N
            idx_r = (np.arange(N) + 1) % N
            for _ in range(TRANSIENT):
                ce1, se1 = np.cos(errs[:N]), np.sin(errs[:N])
                ce2, se2 = np.cos(errs[N:]), np.sin(errs[N:])
                re1, im1 = ce1.mean(), se1.mean()
                re2, im2 = ce2.mean(), se2.mean()
                s1 = KAPPA * ((se1[idx_l] * ce1 - ce1[idx_l] * se1) + (se1[idx_r] * ce1 - ce1[idx_r] * se1))
                s2 = KAPPA * ((se2[idx_l] * ce2 - ce2[idx_l] * se2) + (se2[idx_r] * ce2 - ce2[idx_r] * se2))
                e1 = errs[:N] + deltas + s1 + kx * (se2 * ce1 - ce2 * se1) + rng.normal(0.0, SIGMA, size=N)
                e2 = errs[N:] + deltas2 + s2 + kx * (se1 * ce2 - ce1 * se2) + rng.normal(0.0, SIGMA, size=N)
                errs = np.concatenate([(e1 + math.pi) % TWO_PI - math.pi,
                                       (e2 + math.pi) % TWO_PI - math.pi])
            d_sum, r_sum, r2_sum, fd_sum = 0.0, 0.0, 0.0, 0.0
            for _ in range(MEASURE):
                ce1, se1 = np.cos(errs[:N]), np.sin(errs[:N])
                ce2, se2 = np.cos(errs[N:]), np.sin(errs[N:])
                re1, im1 = ce1.mean(), se1.mean()
                re2, im2 = ce2.mean(), se2.mean()
                s1 = KAPPA * ((se1[idx_l] * ce1 - ce1[idx_l] * se1) + (se1[idx_r] * ce1 - ce1[idx_r] * se1))
                s2 = KAPPA * ((se2[idx_l] * ce2 - ce2[idx_l] * se2) + (se2[idx_r] * ce2 - ce2[idx_r] * se2))
                v1 = deltas + s1 + kx * (se2 * ce1 - ce2 * se1) + rng.normal(0.0, SIGMA, size=N)
                v2 = deltas2 + s2 + kx * (se1 * ce2 - ce1 * se2) + rng.normal(0.0, SIGMA, size=N)
                errs = np.concatenate([(errs[:N] + v1 + math.pi) % TWO_PI - math.pi,
                                       (errs[N:] + v2 + math.pi) % TWO_PI - math.pi])
                d_sum += (np.cos(errs[:N]).mean() + np.cos(errs[N:]).mean()) / 2
                r_sum += (math.hypot(re1, im1) + math.hypot(re2, im2)) / 2
                c2 = np.cos(2 * errs).mean()
                s2_ = np.sin(2 * errs).mean()
                r2_sum += math.hypot(c2, s2_)
                fd_sum += (np.std(v1) + np.std(v2)) / 2
            seed_res.append({"D": d_sum / MEASURE, "r": r_sum / MEASURE,
                             "R2": r2_sum / MEASURE, "freq_disp": fd_sum / MEASURE})
        exp77[f"kx={kx}"] = {k: sum(m[k] for m in seed_res) / len(SEEDS) for k in seed_res[0]}
    results["exp_77_negative_kappa"] = exp77


# ===========================================================================
# Diagnostic figure (2×2)
# ===========================================================================
def make_figure():
    fig, axes = plt.subplots(2, 2, figsize=(11, 8.5), dpi=140)

    # Panel A: §7.3a Kuramoto All-to-All Calibration
    ax = axes[0, 0]
    r73 = results["exp_73a_kuramoto_calibration"]
    ax.plot(r73["K_grid"], r73["r_48"], "o-", label="All-to-All N=48")
    ax.plot(r73["K_grid"], r73["r_192"], "s-", label="All-to-All N=192")
    ax.axvline(r73["K_c_theory"], color="red", linestyle="--", label=f"Theory Kc={r73['K_c_theory']:.4f}")
    ax.axhline(0.5, color="gray", linestyle=":", alpha=0.7)
    ax.set_title("§7.3a Kuramoto All-to-All Calibration")
    ax.set_xlabel("Coupling K")
    ax.set_ylabel("Order parameter r")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # Panel B: §7.3b Hysteresis Sweep
    ax = axes[0, 1]
    r73b = results["exp_73b_hysteresis"]
    ax.plot(r73b["k_grid"], r73b["ring48_r_up"], "o-", color="C0", label="Ring 48 (Up)")
    ax.plot(r73b["k_grid"], r73b["ring48_r_dn"], "o--", color="C0", alpha=0.6, label="Ring 48 (Down)")
    ax.plot(r73b["k_grid"], r73b["hc24_r_up"], "s-", color="C1", label="Honeycomb 24 (Up)")
    ax.plot(r73b["k_grid"], r73b["hc24_r_dn"], "s--", color="C1", alpha=0.6, label="Honeycomb 24 (Down)")
    ax.set_title("§7.3b Hysteresis Check (sigma=0.05)")
    ax.set_xlabel("Coupling kappa")
    ax.set_ylabel("Order parameter r")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # Panel C: §7.4 Geometry vs Degree (Normalized 3k=0.45)
    ax = axes[1, 0]
    r74 = results["exp_74_geometry_vs_degree"]
    names = list(r74.keys())
    r_vals = [r74[k]["r"] for k in names]
    d_vals = [r74[k]["D"] for k in names]
    x = np.arange(len(names))
    ax.bar(x - 0.18, r_vals, 0.35, label="r")
    ax.bar(x + 0.18, d_vals, 0.35, label="D")
    ax.set_xticks(x)
    ax.set_xticklabels(["Honeycomb", "Shuffled HC", "Random 3-Reg"])
    ax.set_ylim(0, 1.05)
    ax.set_title("§7.4 Geometry vs Degree (Normalized 3k=0.45)")
    ax.set_ylabel("Mean value (3 seeds)")
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.3)

    # Panel D: §7.6 Erasure Reconstruction Fidelity
    ax = axes[1, 1]
    r76 = results["exp_76_erasure_reconstruction"]
    for label, vals in r76.items():
        if label == "f_grid":
            continue
        ax.plot(r76["f_grid"], vals, "o-", label=label)
    ax.axhline(0.90, color="red", linestyle="--", alpha=0.7, label="0.90 bar")
    ax.set_title("§7.6 Erasure Reconstruction Fidelity (N=96)")
    ax.set_xlabel("Deleted fraction f")
    ax.set_ylabel("Reconstruction fidelity")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("output/evaluation_experiments.png")
    plt.close()


# ===========================================================================
# Main
# ===========================================================================
if __name__ == "__main__":
    t0 = time.time()
    exp_71_opposing_frame()
    exp_72_self_template()
    exp_73a_kuramoto_calibration()
    exp_73b_hysteresis()
    exp_74_geometry_vs_degree()
    exp_75_awareness_validation()
    exp_76_erasure_reconstruction()
    exp_77_negative_kappa()
    make_figure()
    with open("output/verification_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nAll experiments complete in {time.time()-t0:.2f}s")
    print("Results saved to output/verification_results.json")
    print("Figure saved to output/evaluation_experiments.png")
