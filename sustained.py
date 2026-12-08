# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Sustained-jump eureka — Consciousness Waves Membrane v0.2.0.

Follows PREREG_SUSTAINED.md (frozen 2026-12-08, BEFORE any
measurement). Retests the v0.1.0 eureka with a sharper definition —
a SUSTAINED jump (dQ >= 0.10 at one edge AND the Q level stays
>= 0.10 above its pre-jump mean for the jump step and the next 5
edge counts) — and a 5x longer measurement window (500 ticks per
edge count instead of 100), to average out the early noise that
the v0.1.0 detector counted as events in the controls.

Reuses waves.py (System, honeycomb construction, frozen
parameters) without modifying it. Stdlib only (math, random).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
"""

import json
import math
import random

from waves import (
    DELTA, KAPPA, KAPPA_F_OFF, KAPPA_F_ON, KAPPA_X, N_BINS, SEEDS, SIGMA,
    TWO_PI, System, _patch_adjacency, entropy_normalized,
    honeycomb_patch, second_neighbors,
)

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG_SUSTAINED.md). Do not edit after a run.
# ---------------------------------------------------------------------------
MEASURE_SUSTAINED = 500   # measurement ticks per edge count (was 100)
EQUIL = 150               # equilibration ticks after each added edge
TRANSIENT = 500           # initial transient ticks
SUSTAINED_ABS = 0.10      # sustained-jump absolute bar on dQ
SUSTAINED_PRE = 5         # edge counts before the jump for the pre-mean
SUSTAINED_POST = 5        # edge counts after the jump that must stay up
PLV_BAR = 0.80            # genuine-merge / synchronization PLV bar
PLV_DELTA_BAR = 0.10      # genuine-merge PLV rise bar
SYNC_STAGE_BAR = 2        # synchronization: stages within +-2


# ---------------------------------------------------------------------------
# Sustained-jump detector
# ---------------------------------------------------------------------------
def sustained_events(q_series):
    """Detect sustained jumps in a Q series (one value per edge
    count, index 0 = baseline with no added edge).

    A sustained jump at k (SUSTAINED_PRE <= k <= len-1-SUSTAINED_POST)
    holds iff BOTH:
      (i)  dQ = Q[k] - Q[k-1] >= SUSTAINED_ABS, AND
      (ii) min(Q[k .. k+SUSTAINED_POST]) >= pre_mean + SUSTAINED_ABS,
           where pre_mean = mean(Q[k-SUSTAINED_PRE .. k-1]).
    Returns a list of dicts {"k", "dQ", "pre_mean", "follow"} where
    "follow" is the list Q[k .. k+SUSTAINED_POST]."""
    n = len(q_series)
    events = []
    for k in range(SUSTAINED_PRE, n - SUSTAINED_POST):
        dq = q_series[k] - q_series[k - 1]
        if dq < SUSTAINED_ABS:
            continue
        pre = q_series[k - SUSTAINED_PRE:k]
        pre_mean = sum(pre) / len(pre)
        follow = q_series[k:k + SUSTAINED_POST + 1]
        if min(follow) >= pre_mean + SUSTAINED_ABS:
            events.append({
                "k": k, "dQ": dq, "pre_mean": pre_mean,
                "follow": list(follow),
            })
    return events


def max_jump(q_series):
    """Largest single-step |dQ| in a Q series (0.0 for < 2 points)."""
    if len(q_series) < 2:
        return 0.0
    return max(abs(q_series[k] - q_series[k - 1])
               for k in range(1, len(q_series)))


# ---------------------------------------------------------------------------
# Measurement (Q + PLV concurrently, same ticks)
# ---------------------------------------------------------------------------
def _plv_accumulate(cos_sum, sin_sum, count, re0, im0, re1, im1):
    """Accumulate one tick of e^{i(a1 - a0)} into the PLV sums
    (same convention as waves.measure_plv; the magnitude is what
    matters). Returns the updated (cos_sum, sin_sum, count)."""
    m0 = math.hypot(re0, im0)
    m1 = math.hypot(re1, im1)
    if m0 < 1e-12 or m1 < 1e-12:
        return cos_sum, sin_sum, count
    cos_sum += (re0 * re1 + im0 * im1) / (m0 * m1)
    sin_sum += (re0 * im1 - im0 * re1) / (m0 * m1)
    return cos_sum, sin_sum, count + 1


def measure_rings_q_plv(sysm, ticks):
    """Step `ticks` ticks, accumulating the two-ring Q components
    (r_all, S_err_all, D_all) AND the inter-ring PLV over the SAME
    ticks. Returns {"r_all", "S_err_all", "D_all", "PLV"}."""
    r_all_sum = 0.0
    d_sum = [0.0, 0.0]
    hist_all = [0] * N_BINS
    cos_sum = 0.0
    sin_sum = 0.0
    plv_count = 0
    for _ in range(ticks):
        sysm.step()
        per, (gre, gim) = sysm._phasors()
        r_all_sum += math.hypot(gre, gim)
        (re0, im0, _c0, _s0), (re1, im1, _c1, _s1) = per[0], per[1]
        d_sum[0] += re0
        d_sum[1] += re1
        cos_sum, sin_sum, plv_count = _plv_accumulate(
            cos_sum, sin_sum, plv_count, re0, im0, re1, im1)
        for g in range(2):
            for e in sysm.err[g]:
                b = int((e + math.pi) / (TWO_PI / N_BINS))
                if b < 0:
                    b = 0
                elif b >= N_BINS:
                    b = N_BINS - 1
                hist_all[b] += 1
    t = float(ticks)
    d_all = (d_sum[0] * sysm.n[0] + d_sum[1] * sysm.n[1]) / (
        t * sysm.n_total)
    plv = (math.hypot(cos_sum / plv_count, sin_sum / plv_count)
           if plv_count else 0.0)
    return {
        "r_all": r_all_sum / t,
        "S_err_all": entropy_normalized(hist_all),
        "D_all": d_all,
        "PLV": plv,
    }


def measure_levels_plv(sysm, levels_groups, ticks):
    """Step `ticks` ticks, accumulating per-level r and S_err AND
    the PLV between the two levels' frame phases over the SAME
    ticks. levels_groups is a list of two lists of group indices.
    Returns (per_level, plv) with per_level = [{"r", "S_err"}]."""
    acc = []
    for gs in levels_groups:
        n_tot = sum(sysm.n[g] for g in gs)
        acc.append({"r_sum": 0.0, "hist": [0] * N_BINS,
                    "n": n_tot, "ticks": 0})
    cos_sum = 0.0
    sin_sum = 0.0
    plv_count = 0
    for _ in range(ticks):
        sysm.step()
        phasors = []
        for li, gs in enumerate(levels_groups):
            ce = 0.0
            se = 0.0
            for g in gs:
                for e in sysm.err[g]:
                    ce += math.cos(e)
                    se += math.sin(e)
                    b = int((e + math.pi) / (TWO_PI / N_BINS))
                    if b < 0:
                        b = 0
                    elif b >= N_BINS:
                        b = N_BINS - 1
                    acc[li]["hist"][b] += 1
            n = acc[li]["n"]
            phasors.append((ce / n, se / n))
            acc[li]["r_sum"] += math.hypot(ce / n, se / n)
            acc[li]["ticks"] += 1
        (re0, im0), (re1, im1) = phasors
        cos_sum, sin_sum, plv_count = _plv_accumulate(
            cos_sum, sin_sum, plv_count, re0, im0, re1, im1)
    out = []
    for a in acc:
        t = a["ticks"]
        out.append({"r": a["r_sum"] / t,
                    "S_err": entropy_normalized(a["hist"])})
    plv = (math.hypot(cos_sum / plv_count, sin_sum / plv_count)
           if plv_count else 0.0)
    return out, plv


# ---------------------------------------------------------------------------
# Experiment 5R — rings, sustained eureka (Experiment 2 machinery)
# ---------------------------------------------------------------------------
def exp5r(seed, frame_on=True, order="zip", m_values=(4, 24, 96)):
    """Two rings, sustained interconnection eureka.

    order: 'zip' (A_i,B_i in index order) or 'random' (same edge
    set, seeded permutation, seed 99). After each added edge:
    equilibrate EQUIL ticks, measure MEASURE_SUSTAINED ticks
    (Q + inter-ring PLV concurrently).
    Returns {M: {'Q': [...], 'PLV': [...], 'D_all': [...],
    'S_err': [...], 'events': [...], 'max_jump': float}}."""
    out = {}
    for m in m_values:
        edges = [(0, i, 1, i) for i in range(m)]
        if order == "random":
            rng = random.Random(99)
            edges = edges[:]
            rng.shuffle(edges)
        sysm = System(
            groups=[(m, DELTA), (m, -DELTA)],
            kappa_f=KAPPA_F_ON if frame_on else KAPPA_F_OFF,
            kappa_p=0.00, frame_scope="per-group", seed=seed,
        )
        sysm.run(TRANSIENT)
        qs, plvs, ds, ss = [], [], [], []
        mm = measure_rings_q_plv(sysm, MEASURE_SUSTAINED)
        qs.append(mm["r_all"] * (1.0 - mm["S_err_all"]))
        plvs.append(mm["PLV"])
        ds.append(mm["D_all"])
        ss.append(mm["S_err_all"])
        for (g1, i, g2, j) in edges:
            sysm.add_edge(g1, i, g2, j)
            sysm.run(EQUIL)
            mm = measure_rings_q_plv(sysm, MEASURE_SUSTAINED)
            qs.append(mm["r_all"] * (1.0 - mm["S_err_all"]))
            plvs.append(mm["PLV"])
            ds.append(mm["D_all"])
            ss.append(mm["S_err_all"])
        out[m] = {
            "Q": qs, "PLV": plvs, "D_all": ds, "S_err": ss,
            "events": sustained_events(qs),
            "max_jump": max_jump(qs),
        }
    return out


# ---------------------------------------------------------------------------
# Experiment 5H — honeycomb, sustained eureka (Experiment 4 machinery)
# ---------------------------------------------------------------------------
def exp5h(seed, wiring="superposition", frame="per-half",
          frame_on=True, order="zip"):
    """Honeycomb eureka, sustained, L2/L3.

    wiring: 'superposition' (W1 + W2) or 'fixed' (W1 only).
    frame: 'global' (one frame over all 240 oscillators) or
      'per-half' (each patch its own frame).
    frame_on: False sets kappa_f = 0.00 (frame OFF control).
    order: 'zip' or 'random' (seed 99 shuffles of the L2/L3 zip
      edge lists, added in lockstep by normalized fraction).
    24 stages: at stage s, L2 has s zip edges (of 24) and L3 has
    4s (of 96). After each stage: equilibrate EQUIL ticks, measure
    MEASURE_SUSTAINED ticks (per-level Q + level PLV concurrently).
    No separate end-PLV measurement: the stage-24 PLV is the
    post-merge PLV.
    Returns {'L2': {'Q', 'PLV', 'events', 'event_stage'}, 'L3':
    {...}, 'wiring', 'frame', 'frame_on', 'order'}."""
    _p1_pts, p1_edges = honeycomb_patch(1)   # 24 vertices
    _p3_pts, p3_edges = honeycomb_patch(3)   # 96 vertices
    sec1 = second_neighbors(p1_edges, 24)
    sec3 = second_neighbors(p3_edges, 96)
    adjacency = [
        _patch_adjacency(24, p1_edges, sec1, 0, wiring),
        _patch_adjacency(24, p1_edges, sec1, 1, wiring),
        _patch_adjacency(96, p3_edges, sec3, 2, wiring),
        _patch_adjacency(96, p3_edges, sec3, 3, wiring),
    ]
    extra_edges = []
    if wiring == "superposition":
        for i in range(24):
            extra_edges.append((0, i, 2, 4 * i, 0.25 * KAPPA))
            extra_edges.append((1, i, 3, 4 * i, 0.25 * KAPPA))
    sysm = System(
        groups=[(24, DELTA), (24, -DELTA), (96, DELTA), (96, -DELTA)],
        kappa_f=KAPPA_F_ON if frame_on else KAPPA_F_OFF,
        kappa_p=0.00,
        frame_scope="global" if frame == "global" else "per-group",
        seed=seed, adjacency=adjacency, extra_edges=extra_edges,
    )
    levels_groups = [[0, 1], [2, 3]]
    l2_edges = [(0, i, 1, i) for i in range(24)]
    l3_edges = [(2, k, 3, k) for k in range(96)]
    if order == "random":
        rng = random.Random(99)
        l2_edges = l2_edges[:]
        rng.shuffle(l2_edges)
        l3_edges = l3_edges[:]
        rng.shuffle(l3_edges)
    sysm.run(TRANSIENT)
    qs = [[], []]     # per level, stages 0..24
    plvs = []         # per stage, level PLV
    base, plv0 = measure_levels_plv(sysm, levels_groups,
                                    MEASURE_SUSTAINED)
    plvs.append(plv0)
    for li in range(2):
        qs[li].append(base[li]["r"] * (1.0 - base[li]["S_err"]))
    for s in range(1, 25):
        sysm.add_edge(*l2_edges[s - 1])
        for k in range(4 * s - 4, 4 * s):
            sysm.add_edge(*l3_edges[k])
        sysm.run(EQUIL)
        mm, plv = measure_levels_plv(sysm, levels_groups,
                                     MEASURE_SUSTAINED)
        plvs.append(plv)
        for li in range(2):
            qs[li].append(mm[li]["r"] * (1.0 - mm[li]["S_err"]))
    out = {"PLV_series": plvs, "PLV": plvs[-1],
           "wiring": wiring, "frame": frame,
           "frame_on": frame_on, "order": order}
    for li, name in enumerate(("L2", "L3")):
        events = sustained_events(qs[li])
        out[name] = {
            "Q": qs[li],
            "PLV": plvs,
            "events": events,
            "event_stage": events[0]["k"] if events else None,
            "max_jump": max_jump(qs[li]),
        }
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG_SUSTAINED.md)
# ---------------------------------------------------------------------------
def _median_count(results, m_or_level, key="events"):
    """Median sustained-event count over 3 seeds. results is a list
    per seed of exp5r output (m_or_level = M) or exp5h output
    (m_or_level = 'L2'/'L3')."""
    counts = sorted(len(r[m_or_level][key]) for r in results)
    return counts[1]


def _median_max_jump(results, m_or_level):
    vals = sorted(r[m_or_level]["max_jump"] for r in results)
    return vals[1]


def _genuine_seeds(results, level_key, plv_key="PLV"):
    """Seeds (indices) with at least one GENUINE sustained jump:
    PLV at k+5 >= PLV_BAR and PLV[k+5] - PLV[k-1] >= PLV_DELTA_BAR.
    results: list per seed of exp5r output (level_key = M) or exp5h
    output (level_key = 'L2'/'L3'). Returns (genuine_seed_idx,
    all_seed_idx_with_any_event, detail)."""
    genuine = []
    with_any = []
    detail = []
    for si, r in enumerate(results):
        evs = r[level_key]["events"]
        plv = r[level_key][plv_key]
        if evs:
            with_any.append(si)
        ok = False
        for ev in evs:
            k = ev["k"]
            plv_pre = plv[k - 1]
            plv_post = plv[k + SUSTAINED_POST]
            if (plv_post >= PLV_BAR
                    and plv_post - plv_pre >= PLV_DELTA_BAR):
                ok = True
                detail.append(
                    f"seed#{si} {level_key} k={k}: PLV {plv_pre:.3f} -> "
                    f"{plv_post:.3f}")
                break
        if ok:
            genuine.append(si)
    return genuine, with_any, detail


def _sync_seeds(results):
    """Seeds (indices) where sustained jumps at L2 and L3
    SYNCHRONIZE: both levels have an event, |k_L2 - k_L3| <=
    SYNC_STAGE_BAR, and the PLV (per-stage series) at stage
    max(k_L2, k_L3) >= PLV_BAR.
    results: list per seed of exp5h output. Returns
    (sync_seed_idx, both_seed_idx, detail)."""
    sync = []
    both = []
    detail = []
    for si, r in enumerate(results):
        e2 = r["L2"]["events"]
        e3 = r["L3"]["events"]
        if not e2 or not e3:
            continue
        both.append(si)
        k2 = e2[0]["k"]
        k3 = e3[0]["k"]
        plv = r["PLV_series"][max(k2, k3)]
        if abs(k2 - k3) <= SYNC_STAGE_BAR and plv >= PLV_BAR:
            sync.append(si)
            detail.append(f"seed#{si}: k_L2={k2}, k_L3={k3}, "
                          f"PLV@{max(k2, k3)}={plv:.3f}")
    return sync, both, detail


def verdicts_sustained(e5r_on, e5r_off, e5r_rand, e5h):
    """Judge the frozen claims S-R1..R4 and S-H0..H6.
    e5r_*: lists per seed of exp5r output. e5h: dict cell ->
    list per seed of exp5h output, with cells ("superposition",
    "global"), ("superposition", "per-half"), ("fixed",
    "per-half"), ("fixed", "global"), ("superposition",
    "per-half-off"), ("superposition", "per-half-rand").
    Returns an ordered dict claim -> (passed_or_None, detail).
    None = NOT TESTABLE (S-H5 only)."""
    claims = {}

    # --- Experiment 5R: rings ---
    r1_l2 = _median_count(e5r_on, 24)
    r1_l3 = _median_count(e5r_on, 96)
    claims["S-R1"] = (
        r1_l2 >= 1 and r1_l3 >= 1,
        f"sustained count, frame ON zip (median of 3 seeds): "
        f"L2(M=24)={r1_l2}, L3(M=96)={r1_l3} (bar >=1 each); "
        f"L1(M=4)={_median_count(e5r_on, 4)} (reported only; a "
        f"sustained jump is impossible there by construction)",
    )
    r2_l2 = _median_count(e5r_off, 24)
    r2_l3 = _median_count(e5r_off, 96)
    claims["S-R2"] = (
        r2_l2 == 0 and r2_l3 == 0,
        f"sustained count, frame OFF zip (median): L2={r2_l2}, "
        f"L3={r2_l3} (bar =0 each)",
    )
    r3_l2 = _median_count(e5r_rand, 24)
    r3_l3 = _median_count(e5r_rand, 96)
    claims["S-R3"] = (
        r3_l2 == 0 and r3_l3 == 0,
        f"sustained count, frame ON random order (median): L2={r3_l2}, "
        f"L3={r3_l3} (bar =0 each)",
    )
    g_l2, w_l2, d_l2 = _genuine_seeds(e5r_on, 24)
    g_l3, w_l3, d_l3 = _genuine_seeds(e5r_on, 96)
    genuine_seeds = sorted(set(g_l2) | set(g_l3))
    any_seeds = sorted(set(w_l2) | set(w_l3))
    claims["S-R4"] = (
        len(genuine_seeds) >= 2,
        f"genuine merge (rings, frame ON zip): {len(genuine_seeds)}/3 "
        f"seeds with a genuine sustained jump (bar >=2); seeds with "
        f"any sustained jump: {len(any_seeds)}/3"
        + (f"; {'; '.join(d_l2 + d_l3)}" if (d_l2 or d_l3) else "")
        + ("; fewer than 2 seeds have any sustained jump — no merge "
           "to check" if len(any_seeds) < 2 else ""),
    )

    # --- Experiment 5H: honeycomb ---
    sg = e5h[("superposition", "global")]
    sp = e5h[("superposition", "per-half")]
    sp_off = e5h[("superposition", "per-half-off")]
    sp_rand = e5h[("superposition", "per-half-rand")]
    h0_l2 = _median_count(sg, "L2")
    h0_l3 = _median_count(sg, "L3")
    mj_l2 = _median_max_jump(sg, "L2")
    mj_l3 = _median_max_jump(sg, "L3")
    claims["S-H0"] = (
        h0_l2 == 0 and h0_l3 == 0 and mj_l2 < 0.10 and mj_l3 < 0.10,
        f"global-frame saturation (S,G): median sustained count "
        f"L2={h0_l2}, L3={h0_l3} (bar =0 each); median max |dQ| "
        f"L2={mj_l2:.4f}, L3={mj_l3:.4f} (bar <0.10 each)",
    )
    h1_l2 = _median_count(sp, "L2")
    h1_l3 = _median_count(sp, "L3")
    claims["S-H1"] = (
        h1_l2 >= 1 and h1_l3 >= 1,
        f"sustained count, (S,P) (median): L2={h1_l2}, L3={h1_l3} "
        f"(bar >=1 each)",
    )
    h2_l2 = _median_count(sp_off, "L2")
    h2_l3 = _median_count(sp_off, "L3")
    claims["S-H2"] = (
        h2_l2 == 0 and h2_l3 == 0,
        f"sustained count, (S,P,OFF) (median): L2={h2_l2}, L3={h2_l3} "
        f"(bar =0 each)",
    )
    h3_l2 = _median_count(sp_rand, "L2")
    h3_l3 = _median_count(sp_rand, "L3")
    claims["S-H3"] = (
        h3_l2 == 0 and h3_l3 == 0,
        f"sustained count, (S,P,RAND) (median): L2={h3_l2}, L3={h3_l3} "
        f"(bar =0 each)",
    )
    hg_l2, hw_l2, hd_l2 = _genuine_seeds(sp, "L2")
    hg_l3, hw_l3, hd_l3 = _genuine_seeds(sp, "L3")
    hgenuine = sorted(set(hg_l2) | set(hg_l3))
    hany = sorted(set(hw_l2) | set(hw_l3))
    claims["S-H4"] = (
        len(hgenuine) >= 2,
        f"genuine merge (honeycomb, S,P): {len(hgenuine)}/3 seeds with "
        f"a genuine sustained jump (bar >=2); seeds with any "
        f"sustained jump: {len(hany)}/3"
        + (f"; {'; '.join(hd_l2 + hd_l3)}" if (hd_l2 or hd_l3) else "")
        + ("; fewer than 2 seeds have any sustained jump — no merge "
           "to check" if len(hany) < 2 else ""),
    )
    sync_sg, both_sg, det_sg = _sync_seeds(sg)
    if len(both_sg) < 2:
        claims["S-H5"] = (
            None,
            f"NOT TESTABLE: only {len(both_sg)}/3 seeds have a "
            f"sustained jump at BOTH L2 and L3 under (S,G) (bar: >=2 "
            f"needed); the v0.1.0 outcome (no events under the global "
            f"frame) replicates",
        )
    else:
        claims["S-H5"] = (
            len(sync_sg) >= 2,
            f"synchronization (S,G): {len(sync_sg)}/{len(both_sg)} "
            f"seeds with jumps at both levels synchronized (bar >=2); "
            + ("; ".join(det_sg) if det_sg else "no synchronized seeds"),
        )
    sync_sp, both_sp, det_sp = _sync_seeds(sp)
    claims["S-H6"] = (
        len(sync_sp) >= 2,
        f"synchronization (S,P): {len(sync_sp)}/3 seeds synchronized "
        f"(bar >=2); seeds with jumps at both levels: {len(both_sp)}/3"
        + ("; ".join(det_sp) if det_sp else "; no synchronized seeds"),
    )
    return claims


def diagnostics(e5r_on, e5r_off, e5r_rand, e5h):
    """Diagnostic (no-claim) cells: fixed-wiring honeycomb."""
    fp = e5h[("fixed", "per-half")]
    fg = e5h[("fixed", "global")]
    out = (
        "diagnostics (no claim): (F,P) median sustained count "
        f"L2={_median_count(fp, 'L2')}, L3={_median_count(fp, 'L3')}; "
        f"(F,G) median sustained count L2={_median_count(fg, 'L2')}, "
        f"L3={_median_count(fg, 'L3')}; (F,G) median max |dQ| "
        f"L2={_median_max_jump(fg, 'L2'):.4f}, "
        f"L3={_median_max_jump(fg, 'L3'):.4f}; "
        f"(F,P) median max |dQ| L2={_median_max_jump(fp, 'L2'):.4f}, "
        f"L3={_median_max_jump(fp, 'L3'):.4f}"
    )
    return out


def main():
    print("consciousness-waves-membrane v0.2.0 (sustained-jump eureka) "
          "— toy simulation of geometry, NOT consciousness.")
    print("Frozen prereg: PREREG_SUSTAINED.md (2026-12-08). "
          "Seeds {7, 21, 42}. 500 ticks per edge count.")
    print()
    e5r_on, e5r_off, e5r_rand = [], [], []
    e5h = {("superposition", "global"): [],
           ("superposition", "per-half"): [],
           ("fixed", "per-half"): [],
           ("fixed", "global"): [],
           ("superposition", "per-half-off"): [],
           ("superposition", "per-half-rand"): []}
    for s in SEEDS:
        print(f"--- seed {s} ---")
        e5r_on.append(exp5r(s, frame_on=True, order="zip"))
        print("  exp5r zip/on done")
        e5r_off.append(exp5r(s, frame_on=False, order="zip"))
        print("  exp5r zip/off done")
        e5r_rand.append(exp5r(s, frame_on=True, order="random"))
        print("  exp5r random/on done")
        e5h[("superposition", "global")].append(
            exp5h(s, wiring="superposition", frame="global"))
        print("  exp5h (S,G) done")
        e5h[("superposition", "per-half")].append(
            exp5h(s, wiring="superposition", frame="per-half"))
        print("  exp5h (S,P) done")
        e5h[("fixed", "per-half")].append(
            exp5h(s, wiring="fixed", frame="per-half"))
        print("  exp5h (F,P) done")
        e5h[("fixed", "global")].append(
            exp5h(s, wiring="fixed", frame="global"))
        print("  exp5h (F,G) done")
        e5h[("superposition", "per-half-off")].append(
            exp5h(s, wiring="superposition", frame="per-half",
                  frame_on=False))
        print("  exp5h (S,P,OFF) done")
        e5h[("superposition", "per-half-rand")].append(
            exp5h(s, wiring="superposition", frame="per-half",
                  order="random"))
        print("  exp5h (S,P,RAND) done")
    print()
    print("=" * 72)
    print("SUSTAINED VERDICTS (frozen bars in PREREG_SUSTAINED.md)")
    print("=" * 72)
    claims = verdicts_sustained(e5r_on, e5r_off, e5r_rand, e5h)
    npass = 0
    ntestable = 0
    for name, (passed, detail) in claims.items():
        if passed is None:
            print(f"{name}: NOT TESTABLE")
        else:
            print(f"{name}: {'PASS' if passed else 'FAIL'}")
            ntestable += 1
            npass += int(passed)
        print(f"  {detail}")
    print()
    print(f"{npass}/{ntestable} testable claims PASS "
          f"({len(claims) - ntestable} not testable).")
    print(f"  {diagnostics(e5r_on, e5r_off, e5r_rand, e5h)}")
    print("END")
    data = {
        "seeds": list(SEEDS),
        "measure_ticks": MEASURE_SUSTAINED,
        "equil_ticks": EQUIL,
        "e5r_on": e5r_on,
        "e5r_off": e5r_off,
        "e5r_rand": e5r_rand,
        "e5h": {f"{w}|{f}": v for (w, f), v in e5h.items()},
        "claims": {k: (None if v[0] is None else bool(v[0]), v[1])
                   for k, v in claims.items()},
    }
    with open("results_sustained_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_sustained_data.json")
    return claims


if __name__ == "__main__":
    main()
