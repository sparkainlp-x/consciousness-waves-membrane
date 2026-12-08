# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""The opposing-frame experiment — Consciousness Waves Membrane
v0.4.0.

Follows PREREG_OPPOSING.md (frozen 2026-12-08, BEFORE any
measurement). The first test of cI's central mechanism: the
OPPOSING observer. Two rings (M=48, frequency offsets +DELTA /
-DELTA, as in Exp 2) with opposing frame pulls: half A pulled
toward the shared frame Phi, half B pulled toward Phi + pi
(kappa_f = +0.15 vs -0.15), at matched total coupling.

Phi is the direction of group A's mean error phasor, recomputed
every tick (see PREREG_OPPOSING.md for why Phi is NOT the global
mean phasor, and why kappa_p = 0.03 instead of Exp 2's 0.00).
Group A's dynamics do not depend on group B at all, so D_A and
r_A are identical in OPP and CON by construction; the OPP/CON
comparison is a comparison of B alone, against the same A.

Measures (co-primary): D (same definition as waves.py),
R2 = |(1/N) sum e^{2i theta}| (antiphase order), and the
frequency dispersion (std across oscillators of their time-mean
per-tick phase advance). r (in-phase order) is secondary but
reported: antiphase order is (R2 high AND r_all low).

Reuses waves.py (System, frozen parameters) WITHOUT modifying
it: the opposing frame is a subclass that overrides step() only.
Stdlib only (math, random, json).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
D is a geometric overlap measure (time-mean cosine overlap of
the membrane's phases with its stored pattern); the evaluation
argues it is "template tracking" until a learned-template
control exists. No claim about real atoms, brains, or living
organisms.
"""

import json
import math

from waves import (
    DELTA, KAPPA, KAPPA_F_ON, KAPPA_P, MEASURE, SEEDS, SIGMA,
    SIGMA_SWEEP, TRANSIENT, System, wrap,
)

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG_OPPOSING.md). Do not edit after a run.
# ---------------------------------------------------------------------------
M_RING = 48           # ring size, as in Exp 2 (M=48)
KAPPA_F_OPP = 0.15    # frame pull magnitude, OPP and CON
CONDITIONS = ("OPP", "CON", "OFF")
# Frozen bars (PREREG_OPPOSING.md).
D_TOL = 0.05          # O1 / O1b tolerance vs consensus
R2_BAR = 0.80         # O2 absolute antiphase bar
R2_REL_TOL = 0.05     # O2b tolerance vs consensus R2
R2_OFF_MARGIN = 0.10  # O2b margin above the no-frame R2
DISP_TOL = 0.005      # O3 tolerance vs consensus dispersion
D_COLLAPSE = 0.15     # O4 falsifier collapse (3x the O1 tolerance)
R2_FALSIFIER = 0.50   # O4 falsifier: no antiphase order
D_OFF_MARGIN = 0.10   # O5 consensus-vs-off margin
R_ALL_OPP_BAR = 0.50  # O6: factions cancel in-phase
R_ALL_CON_BAR = 0.70  # O6: consensus aligns in-phase
R_GROUP_TOL = 0.10    # O7 tolerance vs consensus per-group r


# ---------------------------------------------------------------------------
# The opposing-frame system (subclass; waves.py untouched)
# ---------------------------------------------------------------------------
class OpposingSystem(System):
    """System with a per-group frame sign. Phi is the direction of
    group 0's mean error phasor (the reference half), recomputed
    every tick. Group g is pulled toward Phi with sign
    frame_sign[g] (+1 toward Phi, -1 toward Phi + pi). The step
    below mirrors waves.System.step() line for line except for
    the frame computation; with kappa_f = 0 it must reproduce
    System bit-for-bit (see tests_opposing.py)."""

    def __init__(self, groups, frame_sign=(1, 1), kappa_f=KAPPA_F_ON,
                 kappa_p=KAPPA_P, sigma=SIGMA, seed=7, kappa=KAPPA):
        super().__init__(groups, kappa=kappa, kappa_f=kappa_f,
                         kappa_p=kappa_p, sigma=sigma, seed=seed,
                         frame_scope="per-group")
        self.frame_sign = list(frame_sign)
        self.frame_mag = abs(kappa_f)

    def step(self):
        per, (_gre, _gim) = self._phasors()
        re0, im0, _ce, _se = per[0]
        mag0 = math.hypot(re0, im0)
        if mag0 < 1e-12:
            fsin, fcos = 0.0, 0.0
        else:
            fsin, fcos = im0 / mag0, re0 / mag0
        kf = self.kappa_f
        kp = self.kappa_p
        sig = self.sigma
        rng = self.rng
        for g in range(self.ngroups):
            ce = per[g][2]
            se = per[g][3]
            errs = self.err[g]
            deltas = self.delta[g]
            adj_g = self.adj[g]
            sgn = self.frame_sign[g]
            for i in range(self.n[g]):
                s = 0.0
                for (g2, j, k) in adj_g[i]:
                    ce2 = per[g2][2]
                    se2 = per[g2][3]
                    s += k * (se2[j] * ce[i] - ce2[j] * se[i])
                e = errs[i]
                e_new = (e + deltas[i] + s
                         + sgn * kf * (fsin * ce[i] - fcos * se[i])
                         - kp * se[i]
                         + rng.gauss(0.0, sig))
                errs[i] = wrap(e_new)


def coupling_totals(sysm):
    """Per-oscillator total |coupling| = sum |adjacency strengths|
    + |frame pull magnitude|. Returns (min_total, max_total) over
    all oscillators. The prereg freezes: 0.45 in OPP/CON (0.30
    ring + 0.15 frame), 0.30 in OFF."""
    totals = []
    for g in range(sysm.ngroups):
        for i in range(sysm.n[g]):
            tot = sysm.frame_mag
            for (_g2, _j, k) in sysm.adj[g][i]:
                tot += abs(k)
            totals.append(tot)
    return min(totals), max(totals)


def r2_of(phases):
    """Antiphase order parameter |(1/N) sum e^{2i theta}| for a list
    of phases. ~1 for a perfect antiphase two-faction state AND
    for a perfect in-phase state (both are 2-fold ordered); ~0 for
    disordered phases. It cannot distinguish antiphase from
    in-phase on its own — hence r_all as co-primary."""
    n = len(phases)
    if n == 0:
        return 0.0
    ce = 0.0
    se = 0.0
    for e in phases:
        ce += math.cos(2.0 * e)
        se += math.sin(2.0 * e)
    return math.hypot(ce / n, se / n)


# ---------------------------------------------------------------------------
# Measurement
# ---------------------------------------------------------------------------
def measure_opposing(sysm, ticks, frame_sign_b=None):
    """Run `ticks` ticks, accumulating per-group D and r, pooled
    R2 and r_all, pooled and per-group frequency dispersion, and
    the diagnostics align_B (B's alignment with its frame target)
    and Phi_A_cos (the frame reference's alignment with the
    pattern). frame_sign_b: +1 (CON), -1 (OPP), or None (OFF —
    no frame, so align_B is None). Returns a dict."""
    n_groups = sysm.ngroups
    n_total = sysm.n_total
    d_sum = [0.0] * n_groups
    r_sum = [0.0] * n_groups
    r2_sum = 0.0
    rall_sum = 0.0
    align_sum = 0.0
    phi_cos_sum = 0.0
    drift_sum = [[0.0] * n for n in sysm.n]
    count = 0
    for _ in range(ticks):
        old = [list(errs) for errs in sysm.err]
        sysm.step()
        for g in range(n_groups):
            for i in range(sysm.n[g]):
                drift_sum[g][i] += wrap(sysm.err[g][i] - old[g][i])
        per, (gre, gim) = sysm._phasors()
        rall_sum += math.hypot(gre, gim)
        # R2 from the snapshot cos/sin lists (cos 2e = c^2 - s^2,
        # sin 2e = 2 s c) — no new trig calls.
        ce2 = 0.0
        se2 = 0.0
        for g in range(n_groups):
            for c, s in zip(per[g][2], per[g][3]):
                ce2 += c * c - s * s
                se2 += 2.0 * s * c
        r2_sum += math.hypot(ce2 / n_total, se2 / n_total)
        # Frame phase Phi (group 0's mean phasor direction) and
        # group 1's mean phase, for the align_B diagnostic.
        re0, im0, _ce, _se = per[0]
        re1, im1, _ce1, _se1 = per[1]
        mag0 = math.hypot(re0, im0)
        mag1 = math.hypot(re1, im1)
        if mag0 < 1e-12 or mag1 < 1e-12:
            phi = 0.0
            b_phase = 0.0
        else:
            phi = math.atan2(im0, re0)
            b_phase = math.atan2(im1, re1)
        phi_cos_sum += math.cos(phi)
        if frame_sign_b is not None:
            target = phi + math.pi if frame_sign_b < 0 else phi
            align_sum += math.cos(b_phase - target)
        for g in range(n_groups):
            re, im, _c, _s = per[g]
            d_sum[g] += re
            r_sum[g] += math.hypot(re, im)
        count += 1
    means = []
    disp_g = []
    for g in range(n_groups):
        mg = [drift_sum[g][i] / count for i in range(sysm.n[g])]
        means.extend(mg)
        m = sum(mg) / len(mg)
        var = sum((v - m) ** 2 for v in mg) / len(mg)
        disp_g.append(math.sqrt(var))
    m = sum(means) / len(means)
    var = sum((v - m) ** 2 for v in means) / len(means)
    d = [d_sum[g] / count for g in range(n_groups)]
    out = {
        "D": d,
        "D_all": sum(d[g] * sysm.n[g] for g in range(n_groups)) / n_total,
        "r": [r_sum[g] / count for g in range(n_groups)],
        "r_all": rall_sum / count,
        "R2": r2_sum / count,
        "disp": math.sqrt(var),
        "disp_group": disp_g,
        "align_B": (align_sum / count if frame_sign_b is not None
                    else None),
        "Phi_A_cos": phi_cos_sum / count,
        "ticks": count,
    }
    return out


# ---------------------------------------------------------------------------
# Experiment driver
# ---------------------------------------------------------------------------
def exp_opposing(seed, condition, sigma):
    """One (condition, seed, sigma) run: two rings M=48, offsets
    +DELTA / -DELTA, kappa_p = 0.03, TRANSIENT ticks, then MEASURE
    ticks of measurement. condition: 'OPP' (+1/-1), 'CON'
    (+1/+1), 'OFF' (kappa_f = 0). Returns the measure dict."""
    if condition == "OFF":
        sysm = OpposingSystem(
            [(M_RING, DELTA), (M_RING, -DELTA)], frame_sign=(1, 1),
            kappa_f=0.00, kappa_p=KAPPA_P, sigma=sigma, seed=seed)
        sign_b = None
    elif condition == "CON":
        sysm = OpposingSystem(
            [(M_RING, DELTA), (M_RING, -DELTA)], frame_sign=(1, 1),
            kappa_f=KAPPA_F_ON, kappa_p=KAPPA_P, sigma=sigma, seed=seed)
        sign_b = 1
    elif condition == "OPP":
        sysm = OpposingSystem(
            [(M_RING, DELTA), (M_RING, -DELTA)], frame_sign=(1, -1),
            kappa_f=KAPPA_F_ON, kappa_p=KAPPA_P, sigma=sigma, seed=seed)
        sign_b = -1
    else:
        raise ValueError(f"unknown condition {condition!r}")
    lo, hi = coupling_totals(sysm)
    expect = 0.30 if condition == "OFF" else 0.45
    if abs(lo - expect) > 1e-12 or abs(hi - expect) > 1e-12:
        raise AssertionError(
            f"coupling totals not matched in {condition}: "
            f"min={lo}, max={hi}, expected {expect}")
    sysm.run(TRANSIENT)
    return measure_opposing(sysm, MEASURE, frame_sign_b=sign_b)


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG_OPPOSING.md)
# ---------------------------------------------------------------------------
def _sweep_mean(results, cond, key):
    """Mean over the 13 sigma values of the 3-seed mean of
    key(measure_dict). results: {cond: [[measure...] per seed]
    per sigma]} — i.e. results[cond][seed_idx][sigma_idx]."""
    per_sigma = []
    for si in range(len(SIGMA_SWEEP)):
        vals = [key(results[cond][s][si]) for s in range(len(SEEDS))]
        per_sigma.append(sum(vals) / len(vals))
    return sum(per_sigma) / len(per_sigma)


def _d_target(m, cond):
    """Target-relative D: (D_A + D^target_B) / 2, with D^target_B
    = -D_B in OPP (antiphase pattern) and D_B otherwise."""
    if cond == "OPP":
        return (m["D"][0] - m["D"][1]) / 2.0
    return (m["D"][0] + m["D"][1]) / 2.0


def _d_b_target(m, cond):
    """B's overlap with its target: -D_B in OPP, D_B otherwise."""
    return -m["D"][1] if cond == "OPP" else m["D"][1]


def verdicts_opposing(results):
    """Judge the frozen claims O1, O1b, O2, O2b, O3, O4, O5, O6,
    O7. results: {cond: [[measure...] per seed] per sigma]}.
    Returns an ordered dict claim -> (passed, detail string)."""
    claims = {}

    d_opp = _sweep_mean(results, "OPP", lambda m: _d_target(m, "OPP"))
    d_con = _sweep_mean(results, "CON", lambda m: _d_target(m, "CON"))
    d_off = _sweep_mean(results, "OFF", lambda m: _d_target(m, "OFF"))
    db_opp = _sweep_mean(results, "OPP", lambda m: _d_b_target(m, "OPP"))
    db_con = _sweep_mean(results, "CON", lambda m: _d_b_target(m, "CON"))
    r2_opp = _sweep_mean(results, "OPP", lambda m: m["R2"])
    r2_con = _sweep_mean(results, "CON", lambda m: m["R2"])
    r2_off = _sweep_mean(results, "OFF", lambda m: m["R2"])
    disp_opp = _sweep_mean(results, "OPP", lambda m: m["disp"])
    disp_con = _sweep_mean(results, "CON", lambda m: m["disp"])
    rall_opp = _sweep_mean(results, "OPP", lambda m: m["r_all"])
    rall_con = _sweep_mean(results, "CON", lambda m: m["r_all"])
    ra_opp = _sweep_mean(results, "OPP", lambda m: m["r"][0])
    ra_con = _sweep_mean(results, "CON", lambda m: m["r"][0])
    rb_opp = _sweep_mean(results, "OPP", lambda m: m["r"][1])
    rb_con = _sweep_mean(results, "CON", lambda m: m["r"][1])

    claims["O1"] = (
        d_opp >= d_con - D_TOL,
        f"D sustained (target-relative, sweep means): D_opp={d_opp:.4f} "
        f"vs D_cons={d_con:.4f} (bar: D_opp >= D_cons - {D_TOL}); "
        f"gap={d_opp - d_con:+.4f}",
    )
    claims["O1b"] = (
        db_opp >= db_con - D_TOL,
        f"opposing half alone: D^opp_B={db_opp:.4f} vs "
        f"D^cons_B={db_con:.4f} (bar: >= D^cons_B - {D_TOL}); "
        f"gap={db_opp - db_con:+.4f}",
    )
    claims["O2"] = (
        r2_opp >= R2_BAR,
        f"antiphase order, absolute (sweep mean): R2_opp={r2_opp:.4f} "
        f"(bar >= {R2_BAR}); R2_cons={r2_con:.4f}, R2_off={r2_off:.4f}",
    )
    claims["O2b"] = (
        r2_opp >= r2_con - R2_REL_TOL and r2_opp >= r2_off + R2_OFF_MARGIN,
        f"antiphase order, relative (sweep means): R2_opp={r2_opp:.4f} "
        f"vs R2_cons={r2_con:.4f} (bar: >= R2_cons - {R2_REL_TOL}) "
        f"and R2_off={r2_off:.4f} (bar: >= R2_off + {R2_OFF_MARGIN})",
    )
    claims["O3"] = (
        disp_opp <= disp_con + DISP_TOL,
        f"frequency entrainment held (sweep means): disp_opp="
        f"{disp_opp:.4f} vs disp_cons={disp_con:.4f} (bar: <= "
        f"disp_cons + {DISP_TOL}); disp_off={_sweep_mean(results, 'OFF', lambda m: m['disp']):.4f}",
    )
    claims["O4"] = (
        d_opp < d_con - D_COLLAPSE and r2_opp < R2_FALSIFIER,
        f"FALSIFIER — opposition destroys (sweep means): D_opp="
        f"{d_opp:.4f} vs D_cons={d_con:.4f} (fires iff D_opp < "
        f"D_cons - {D_COLLAPSE}); R2_opp={r2_opp:.4f} (fires iff < "
        f"{R2_FALSIFIER}). PASS means the falsifier FIRED.",
    )
    claims["O5"] = (
        d_con >= d_off + D_OFF_MARGIN,
        f"consensus sanity (sweep means): D_cons={d_con:.4f} vs "
        f"D_off={d_off:.4f} (bar: >= D_off + {D_OFF_MARGIN}); "
        f"gap={d_con - d_off:+.4f}",
    )
    claims["O6"] = (
        rall_opp <= R_ALL_OPP_BAR and rall_con >= R_ALL_CON_BAR,
        f"in-phase cancellation / alignment (sweep means): "
        f"r_all_opp={rall_opp:.4f} (bar <= {R_ALL_OPP_BAR}), "
        f"r_all_cons={rall_con:.4f} (bar >= {R_ALL_CON_BAR})",
    )
    claims["O7"] = (
        ra_opp >= ra_con - R_GROUP_TOL and rb_opp >= rb_con - R_GROUP_TOL,
        f"within-group coherence survives (sweep means): r_A opp="
        f"{ra_opp:.4f} vs cons={ra_con:.4f} (bar: >= cons - "
        f"{R_GROUP_TOL}); r_B opp={rb_opp:.4f} vs cons={rb_con:.4f}",
    )
    return claims


def per_sigma_table(results, cond, key):
    """3-seed means per sigma for one measure key."""
    out = []
    for si in range(len(SIGMA_SWEEP)):
        vals = [key(results[cond][s][si]) for s in range(len(SEEDS))]
        out.append(sum(vals) / len(vals))
    return out


def main():
    print("consciousness-waves-membrane v0.4.0 (the opposing-frame "
          "experiment) — toy simulation of geometry, NOT consciousness.")
    print("Frozen prereg: PREREG_OPPOSING.md (2026-12-08). "
          "Seeds {7, 21, 42}. Sigma sweep 0.00..0.60.")
    print()
    results = {c: [] for c in CONDITIONS}
    for s in SEEDS:
        print(f"--- seed {s} ---")
        for cond in CONDITIONS:
            per_sigma = []
            for sig in SIGMA_SWEEP:
                per_sigma.append(exp_opposing(s, cond, sig))
            results[cond].append(per_sigma)
            print(f"  {cond} done")
    print()
    print("=" * 72)
    print("OPPOSING VERDICTS (frozen bars in PREREG_OPPOSING.md)")
    print("=" * 72)
    claims = verdicts_opposing(results)
    npass = 0
    for name, (passed, detail) in claims.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
        print(f"  {detail}")
        npass += int(passed)
    print()
    print(f"{npass}/{len(claims)} claims PASS.")
    print()
    print("Per-sigma tables (3-seed means):")
    for cond in CONDITIONS:
        print(f"  {cond} D (target-relative): "
              + ", ".join(f"{v:.3f}" for v in per_sigma_table(
                  results, cond, lambda m: _d_target(m, cond))))
        print(f"  {cond} R2: "
              + ", ".join(f"{v:.3f}" for v in per_sigma_table(
                  results, cond, lambda m: m["R2"])))
        print(f"  {cond} r_all: "
              + ", ".join(f"{v:.3f}" for v in per_sigma_table(
                  results, cond, lambda m: m["r_all"])))
        print(f"  {cond} disp: "
              + ", ".join(f"{v:.4f}" for v in per_sigma_table(
                  results, cond, lambda m: m["disp"])))
    print("END")
    data = {
        "seeds": list(SEEDS),
        "sigma_sweep": list(SIGMA_SWEEP),
        "measure_ticks": MEASURE,
        "transient_ticks": TRANSIENT,
        "M_ring": M_RING,
        "kappa": KAPPA,
        "kappa_f": KAPPA_F_ON,
        "kappa_p": KAPPA_P,
        "delta": DELTA,
        "conditions": list(CONDITIONS),
        "results": results,
        "claims": {k: (bool(v[0]), v[1]) for k, v in claims.items()},
    }
    with open("results_opposing_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_opposing_data.json")
    return claims


if __name__ == "__main__":
    main()
