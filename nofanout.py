# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Superposition without the pre-locking fan-out — Consciousness
Waves Membrane v0.3.0.

Follows PREREG_NOFANOUT.md (frozen 2026-12-08, BEFORE any
measurement). Answers the v0.2.0 finding that the one genuine
merge happened in FIXED wiring, not superposition, because the
superposition cell's cross-level fan-out (48 edges L2<->L3 at
0.25*kappa, present from stage 0) pre-locks the levels (PLV
0.86-0.93 at stage 0), so the PLV can never rise across a jump.

The ONLY change vs v0.2.0 Experiment 5H: the superposition cell
("S2") is W1 (nearest-neighbour honeycomb, 0.5*kappa) + W2
(second-neighbour honeycomb, 0.25*kappa) WITHIN each patch, and
NOTHING ELSE at stage 0 — no cross-level fan-out. The cross-level
edges arrive only through the zip order, exactly as in the fixed
cell. Levels therefore start unaligned in BOTH wirings.

Reuses waves.py (System, honeycomb construction, frozen
parameters) and sustained.py (sustained-jump detector, concurrent
Q+PLV measurement, median/genuine/sync helpers) WITHOUT
modifying either. The cell construction below mirrors exp5h
(sustained.py) line for line except for the removed fan-out; the
(F,P) regression test in tests_nofanout.py proves the mirror is
faithful by reproducing v0.2.0's (F,P) seed-21 trajectory exactly.

Stdlib only (math, random, json).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
"""

import json
import random

from sustained import (
    EQUIL, MEASURE_SUSTAINED, PLV_BAR, PLV_DELTA_BAR, SYNC_STAGE_BAR,
    TRANSIENT, _genuine_seeds, _median_count, _sync_seeds,
    max_jump, measure_levels_plv, sustained_events,
)
from waves import (
    DELTA, KAPPA, KAPPA_F_OFF, KAPPA_F_ON, SEEDS, System,
    _patch_adjacency, honeycomb_patch, second_neighbors,
)

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG_NOFANOUT.md). Do not edit after a run.
# ---------------------------------------------------------------------------
PLV_LOCK_BAR = 0.80    # locking stage: PLV >= 0.80 ...
LOCK_SUSTAIN = 5       # ... sustained for 5 consecutive stages
LOCK_LEAD = 3          # "locking first": locking stage >= 3 stages
                       # before the jump stage


# ---------------------------------------------------------------------------
# Locking stage (frozen diagnostic)
# ---------------------------------------------------------------------------
def locking_stage(plv_series):
    """First stage s (0 <= s <= len-5) with PLV[s..s+4] ALL >=
    PLV_LOCK_BAR; else None. The PLV series is per cell (one series
    for the (L2, L3) pair), so the locking stage is per cell."""
    n = len(plv_series)
    for s in range(0, n - LOCK_SUSTAIN + 1):
        if all(v >= PLV_LOCK_BAR for v in plv_series[s:s + LOCK_SUSTAIN]):
            return s
    return None


def classify_locking_jump(l_star, k_star):
    """Classify one (cell, level) pair by its locking stage L* and
    its first sustained-jump stage k* (either may be None)."""
    if l_star is None and k_star is None:
        return "neither"
    if l_star is not None and k_star is None:
        return "locking only"
    if l_star is None and k_star is not None:
        return "jump only"
    if l_star <= k_star - LOCK_LEAD:
        return "locking first"
    if k_star <= l_star - LOCK_LEAD:
        return "jump first"
    return "coincident"


# ---------------------------------------------------------------------------
# Cell construction (mirrors exp5h, minus the fan-out)
# ---------------------------------------------------------------------------
def build_cell(seed, wiring, frame, frame_on=True):
    """Construct the honeycomb membrane System for one cell.

    wiring: 'superposition' (W1 at 0.5*kappa + W2 second-neighbour
      at 0.25*kappa within each patch) or 'fixed' (W1 at full kappa).
    frame: 'global' (one frame over all 240 oscillators) or
      'per-half' (each group its own frame).
    frame_on: False sets kappa_f = 0.00 (frame OFF control).

    NO cross-level fan-out is ever added: that is the v0.3.0
    change (PREREG_NOFANOUT.md). Returns the System."""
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
    # Deliberately NO extra_edges: the cross-level fan-out of
    # v0.2.0 (48 edges L2<->L3 at 0.25*kappa from stage 0) is gone.
    sysm = System(
        groups=[(24, DELTA), (24, -DELTA), (96, DELTA), (96, -DELTA)],
        kappa_f=KAPPA_F_ON if frame_on else KAPPA_F_OFF,
        kappa_p=0.00,
        frame_scope="global" if frame == "global" else "per-group",
        seed=seed, adjacency=adjacency, extra_edges=None,
    )
    return sysm


def cross_group_edges(sysm):
    """Count adjacency entries that cross between the L2 groups
    {0, 1} and the L3 groups {2, 3}. Must be 0 in every v0.3.0
    cell: the fan-out is gone and the zip edges are within-level."""
    n = 0
    for g in range(4):
        for nbrs in sysm.adj[g]:
            for (g2, _j, _k) in nbrs:
                if (g < 2) != (g2 < 2):
                    n += 1
    return n


# ---------------------------------------------------------------------------
# Experiment 6H — honeycomb, superposition without fan-out
# ---------------------------------------------------------------------------
def exp6h(seed, wiring="superposition", frame="per-half",
          frame_on=True, order="zip"):
    """Honeycomb eureka, sustained, L2/L3, no fan-out.

    wiring: 'superposition' (W1 + W2 within each patch, no fan-out)
      or 'fixed' (W1 only).
    frame: 'global' or 'per-half'. frame_on: False sets kappa_f =
      0.00 (frame OFF control). order: 'zip' or 'random' (seed 99
      shuffles of the L2/L3 zip edge lists, added in lockstep by
      normalized fraction).
    24 stages: at stage s, L2 has s zip edges (of 24) and L3 has
    4s (of 96). After each stage: equilibrate EQUIL ticks, measure
    MEASURE_SUSTAINED ticks (per-level Q + level PLV concurrently).
    Returns {'L2': {'Q', 'PLV', 'events', 'event_stage',
    'jump_stage', 'lock_class', 'max_jump'}, 'L3': {...},
    'PLV_series': [...], 'PLV': float, 'locking_stage': int|None,
    'wiring', 'frame', 'frame_on', 'order'}."""
    sysm = build_cell(seed, wiring, frame, frame_on)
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
    l_star = locking_stage(plvs)
    out = {"PLV_series": plvs, "PLV": plvs[-1],
           "locking_stage": l_star,
           "wiring": wiring, "frame": frame,
           "frame_on": frame_on, "order": order}
    for li, name in enumerate(("L2", "L3")):
        events = sustained_events(qs[li])
        k_star = events[0]["k"] if events else None
        out[name] = {
            "Q": qs[li],
            "PLV": plvs,
            "events": events,
            "event_stage": k_star,
            "jump_stage": k_star,
            "lock_class": classify_locking_jump(l_star, k_star),
            "max_jump": max_jump(qs[li]),
        }
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG_NOFANOUT.md)
# ---------------------------------------------------------------------------
def _first_genuine_stages(results):
    """Per-seed first genuine sustained-jump stage (earlier of L2/L3
    if both), or None. results: list per seed of exp6h output.
    Returns {seed_index: stage} for seeds with a genuine jump."""
    out = {}
    for si, r in enumerate(results):
        best = None
        for level in ("L2", "L3"):
            plv = r[level]["PLV"]
            for ev in r[level]["events"]:
                k = ev["k"]
                plv_pre = plv[k - 1]
                plv_post = plv[k + 5]
                if (plv_post >= PLV_BAR
                        and plv_post - plv_pre >= PLV_DELTA_BAR):
                    if best is None or k < best:
                        best = k
                    break
        if best is not None:
            out[si] = best
    return out


def _median(vals):
    """Median (mean of the two middle for even counts)."""
    s = sorted(vals)
    n = len(s)
    if n == 0:
        return None
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


def _locking_first_seeds(results):
    """Seeds (indices) where at least one level has BOTH a locking
    stage and a sustained jump with locking first (L* <= k* - 3).
    results: list per seed of exp6h output."""
    seeds = []
    detail = []
    for si, r in enumerate(results):
        l_star = r["locking_stage"]
        ok = False
        for level in ("L2", "L3"):
            k_star = r[level]["jump_stage"]
            if (l_star is not None and k_star is not None
                    and l_star <= k_star - LOCK_LEAD):
                ok = True
                detail.append(
                    f"seed#{si} {level}: L*={l_star}, k*={k_star}")
                break
        if ok:
            seeds.append(si)
    return seeds, detail


def _lock_class_table(results):
    """Locking/jump classification per (seed, level): returns a list
    of (seed_index, level, locking_stage, jump_stage, class)."""
    rows = []
    for si, r in enumerate(results):
        for level in ("L2", "L3"):
            rows.append((si, level, r["locking_stage"],
                         r[level]["jump_stage"],
                         r[level]["lock_class"]))
    return rows


def verdicts_nofanout(e6h):
    """Judge the frozen claims N-H0..N-H8 and N-L1.
    e6h: dict cell -> list per seed of exp6h output, with cells
    ("S2", "P"), ("S2", "G"), ("F", "P"), ("F", "G"),
    ("S2", "P-OFF"), ("S2", "P-RAND").
    Returns an ordered dict claim -> (passed_or_None, detail).
    None = NOT TESTABLE (N-H5, N-H8 only)."""
    claims = {}

    sp = e6h[("S2", "P")]
    sg = e6h[("S2", "G")]
    fp = e6h[("F", "P")]
    sp_off = e6h[("S2", "P-OFF")]
    sp_rand = e6h[("S2", "P-RAND")]

    # --- N-H0: global-frame saturation replicates ---
    h0_l2 = _median_count(sg, "L2")
    h0_l3 = _median_count(sg, "L3")
    mj_l2 = sorted(r["L2"]["max_jump"] for r in sg)[1]
    mj_l3 = sorted(r["L3"]["max_jump"] for r in sg)[1]
    claims["N-H0"] = (
        h0_l2 == 0 and h0_l3 == 0 and mj_l2 < 0.10 and mj_l3 < 0.10,
        f"global-frame saturation (S2,G): median sustained count "
        f"L2={h0_l2}, L3={h0_l3} (bar =0 each); median max |dQ| "
        f"L2={mj_l2:.4f}, L3={mj_l3:.4f} (bar <0.10 each)",
    )

    # --- N-H1: sustained jump exists, (S2,P) ---
    h1_l2 = _median_count(sp, "L2")
    h1_l3 = _median_count(sp, "L3")
    claims["N-H1"] = (
        h1_l2 >= 1 and h1_l3 >= 1,
        f"sustained count, (S2,P) (median): L2={h1_l2}, L3={h1_l3} "
        f"(bar >=1 each)",
    )

    # --- N-H2: none, frame OFF ---
    h2_l2 = _median_count(sp_off, "L2")
    h2_l3 = _median_count(sp_off, "L3")
    claims["N-H2"] = (
        h2_l2 == 0 and h2_l3 == 0,
        f"sustained count, (S2,P,OFF) (median): L2={h2_l2}, L3={h2_l3} "
        f"(bar =0 each)",
    )

    # --- N-H3: none, random order ---
    h3_l2 = _median_count(sp_rand, "L2")
    h3_l3 = _median_count(sp_rand, "L3")
    claims["N-H3"] = (
        h3_l2 == 0 and h3_l3 == 0,
        f"sustained count, (S2,P,RAND) (median): L2={h3_l2}, L3={h3_l3} "
        f"(bar =0 each)",
    )

    # --- N-H4: genuine merge, (S2,P) ---
    hg_l2, hw_l2, hd_l2 = _genuine_seeds(sp, "L2")
    hg_l3, hw_l3, hd_l3 = _genuine_seeds(sp, "L3")
    hgenuine = sorted(set(hg_l2) | set(hg_l3))
    hany = sorted(set(hw_l2) | set(hw_l3))
    claims["N-H4"] = (
        len(hgenuine) >= 2,
        f"genuine merge (superposition-no-fanout, S2,P): "
        f"{len(hgenuine)}/3 seeds with a genuine sustained jump "
        f"(bar >=2); seeds with any sustained jump: {len(hany)}/3"
        + (f"; {'; '.join(hd_l2 + hd_l3)}" if (hd_l2 or hd_l3) else "")
        + ("; fewer than 2 seeds have any sustained jump — no merge "
           "to check" if len(hany) < 2 else ""),
    )

    # --- N-H5: synchronization, global frame (CONDITIONAL) ---
    sync_sg, both_sg, det_sg = _sync_seeds(sg)
    if len(both_sg) < 2:
        claims["N-H5"] = (
            None,
            f"NOT TESTABLE: only {len(both_sg)}/3 seeds have a "
            f"sustained jump at BOTH L2 and L3 under (S2,G) (bar: >=2 "
            f"needed)",
        )
    else:
        claims["N-H5"] = (
            len(sync_sg) >= 2,
            f"synchronization (S2,G): {len(sync_sg)}/{len(both_sg)} "
            f"seeds with jumps at both levels synchronized (bar >=2); "
            + ("; ".join(det_sg) if det_sg else "no synchronized seeds"),
        )

    # --- N-H6: synchronization, per-half frame ---
    sync_sp, both_sp, det_sp = _sync_seeds(sp)
    claims["N-H6"] = (
        len(sync_sp) >= 2,
        f"synchronization (S2,P): {len(sync_sp)}/3 seeds synchronized "
        f"(bar >=2); seeds with jumps at both levels: {len(both_sp)}/3"
        + ("; ".join(det_sp) if det_sp else "; no synchronized seeds"),
    )

    # --- N-H7: fixed control replicates v0.2.0 ---
    fg_l2, fw_l2, fd_l2 = _genuine_seeds(fp, "L2")
    fg_l3, fw_l3, fd_l3 = _genuine_seeds(fp, "L3")
    fgenuine = sorted(set(fg_l2) | set(fg_l3))
    fany = sorted(set(fw_l2) | set(fw_l3))
    claims["N-H7"] = (
        len(fgenuine) >= 1,
        f"fixed control replicates (F,P): {len(fgenuine)}/3 seeds with "
        f"a genuine sustained jump (bar >=1; v0.2.0 showed exactly 1: "
        f"seed 21, L3, k=5); seeds with any sustained jump: "
        f"{len(fany)}/3"
        + (f"; {'; '.join(fd_l2 + fd_l3)}" if (fd_l2 or fd_l3) else ""),
    )

    # --- N-H8: comparison, earlier / later / not at all ---
    g_s = _first_genuine_stages(sp)
    g_f = _first_genuine_stages(fp)
    if not g_s and not g_f:
        claims["N-H8"] = (
            None,
            "NOT TESTABLE (both none): no genuine sustained jump under "
            "either (S2,P) or (F,P)",
        )
    elif not g_s:
        claims["N-H8"] = (
            False,
            f"not at all: (S2,P) has no genuine sustained jump in any "
            f"seed, while (F,P) has {len(g_f)}/3 seeds with one "
            f"(first-genuine stages {sorted(g_f.values())})",
        )
    else:
        m_s = _median(list(g_s.values()))
        if not g_f:
            claims["N-H8"] = (
                True,
                f"earlier (fixed has none): (S2,P) has a genuine "
                f"sustained jump in {len(g_s)}/3 seeds (first-genuine "
                f"stages {sorted(g_s.values())}, median {m_s}); (F,P) "
                f"has none",
            )
        else:
            m_f = _median(list(g_f.values()))
            label = "earlier" if m_s < m_f else "later-or-equal"
            claims["N-H8"] = (
                m_s < m_f,
                f"{label}: median first-genuine-jump stage (S2,P)={m_s} "
                f"(seeds {sorted(g_s.items())}) vs (F,P)={m_f} (seeds "
                f"{sorted(g_f.items())}) (bar: S2,P strictly earlier)",
            )

    # --- N-L1: two-stage merge ---
    lf_seeds, lf_detail = _locking_first_seeds(sp)
    claims["N-L1"] = (
        len(lf_seeds) >= 2,
        f"two-stage merge (S2,P): {len(lf_seeds)}/3 seeds have at "
        f"least one level with locking stage >= 3 stages before its "
        f"first sustained jump (bar >=2)"
        + (f"; {'; '.join(lf_detail)}" if lf_detail else "")
        + ("; fewer than 2 seeds have both a locking stage and a "
           "jump at any level" if len(lf_seeds) < 2 else ""),
    )
    return claims


def diagnostics(e6h):
    """Diagnostic (no-claim) cells: fixed-wiring global frame, and
    the locking/jump classification table for all cells."""
    fg = e6h[("F", "G")]
    out = (
        "diagnostics (no claim): (F,G) median sustained count "
        f"L2={_median_count(fg, 'L2')}, L3={_median_count(fg, 'L3')}; "
        f"(F,G) median max |dQ| "
        f"L2={sorted(r['L2']['max_jump'] for r in fg)[1]:.4f}, "
        f"L3={sorted(r['L3']['max_jump'] for r in fg)[1]:.4f}"
    )
    lines = [out, "locking/jump classification (seed, cell, level, "
             "L*, k*, class):"]
    for cell, results in e6h.items():
        for (si, level, l_star, k_star, cls) in _lock_class_table(results):
            lines.append(
                f"  {cell} seed#{si} {level}: L*={l_star}, k*={k_star}, "
                f"{cls}")
    return "\n".join(lines)


def main():
    print("consciousness-waves-membrane v0.3.0 (superposition without "
          "the pre-locking fan-out) — toy simulation of geometry, "
          "NOT consciousness.")
    print("Frozen prereg: PREREG_NOFANOUT.md (2026-12-08). "
          "Seeds {7, 21, 42}. 500 ticks per stage.")
    print()
    e6h = {("S2", "P"): [], ("S2", "G"): [], ("F", "P"): [],
           ("F", "G"): [], ("S2", "P-OFF"): [], ("S2", "P-RAND"): []}
    for s in SEEDS:
        print(f"--- seed {s} ---")
        e6h[("S2", "P")].append(
            exp6h(s, wiring="superposition", frame="per-half"))
        print("  exp6h (S2,P) done")
        e6h[("S2", "G")].append(
            exp6h(s, wiring="superposition", frame="global"))
        print("  exp6h (S2,G) done")
        e6h[("F", "P")].append(
            exp6h(s, wiring="fixed", frame="per-half"))
        print("  exp6h (F,P) done")
        e6h[("F", "G")].append(
            exp6h(s, wiring="fixed", frame="global"))
        print("  exp6h (F,G) done")
        e6h[("S2", "P-OFF")].append(
            exp6h(s, wiring="superposition", frame="per-half",
                  frame_on=False))
        print("  exp6h (S2,P,OFF) done")
        e6h[("S2", "P-RAND")].append(
            exp6h(s, wiring="superposition", frame="per-half",
                  order="random"))
        print("  exp6h (S2,P,RAND) done")
    print()
    print("=" * 72)
    print("NO-FANOUT VERDICTS (frozen bars in PREREG_NOFANOUT.md)")
    print("=" * 72)
    claims = verdicts_nofanout(e6h)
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
    print(diagnostics(e6h))
    print("END")
    data = {
        "seeds": list(SEEDS),
        "measure_ticks": MEASURE_SUSTAINED,
        "equil_ticks": EQUIL,
        "e6h": {f"{w}|{f}": v for (w, f), v in e6h.items()},
        "claims": {k: (None if v[0] is None else bool(v[0]), v[1])
                   for k, v in claims.items()},
    }
    with open("results_nofanout_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_nofanout_data.json")
    return claims


if __name__ == "__main__":
    main()
