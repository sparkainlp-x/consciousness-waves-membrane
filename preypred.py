# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""The prey-and-predator experiment — Consciousness Waves
Membrane v0.5.0.

Follows PREREG_PREYPRED.md (frozen 2026-12-08, BEFORE any
measurement except the disclosed strength pilot). Two rings
(M=48) in the membrane: a PREY ring and a PREDATOR ring.

- Prey: anchored toward its own target pattern (the flower it
  came from; the membrane's stored pattern, error 0) and
  REPELLED from the predator ring's mean phase — evasion:
  -kappa_e * sin(Phi_pred - e_i) on each prey oscillator.
- Predator: anchored toward its own target pattern and
  ATTRACTED to the prey ring's mean phase — pursuit (hunt):
  +kappa_h * sin(Phi_prey - e_i) on each predator oscillator.

Observables (all geometric overlaps, the same D language as
the membrane): D_prey and D_pred (time-mean mean-cos-error
per ring), T = tracking = time-mean cos(Phi_pred - Phi_prey)
(the predator's knowing of the prey), E = 1 - T (the evasion
gap), and the chase cycle: the autocorrelation of cos(Delta)
over the measure window, where Delta = Phi_pred - Phi_prey.

The ladder (same run, same machinery): L0 flower (anchor
only, no noise, no coupling), L1 tree (anchor + low noise),
L2 insect (anchor + high noise, erratic), L3 prey (anchor +
evasion, from the both-on run), L4 predator (anchor +
pursuit, from the both-on run). L5 animal (both evasion and
pursuit in one organism) and L6 human (calibrator loop +
projection) are NAMED as the next steps, NOT built here.

Reuses waves.py (System, frozen parameters) WITHOUT modifying
it: the prey/predator cross-couplings live in a subclass that
overrides step() only. Stdlib only (math, random, json).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
D is a geometric overlap measure (time-mean cosine overlap of
the membrane's phases with its stored pattern); prey, predator,
evasion, pursuit, tracking, and the chase cycle are named
coupling rules between rings of oscillators, not animal
behavior. No claim about real flowers, trees, insects,
animals, brains, or living organisms. The ladder is a
sequence of toy configurations, not an evolutionary claim
about nature.
"""

import json
import math

from waves import (
    KAPPA, KAPPA_P, MEASURE, SEEDS, SIGMA, TRANSIENT, System, wrap,
)

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG_PREYPRED.md). Do not edit after a run.
# The main strengths KAPPA_E / KAPPA_H were chosen by the disclosed
# pilot sweep (see the prereg) BEFORE the prereg was frozen.
# ---------------------------------------------------------------------------
M_RING = 48            # ring size, as in Exp 2 / v0.4.0 (M=48)
KAPPA_E = 0.15         # evasion strength (main condition)
KAPPA_H = 0.15         # pursuit (hunt) strength (main condition)
CONDITIONS = ("both", "evasion", "pursuit", "none")
# Frozen bars (PREREG_PREYPRED.md).
R1_BAR = 0.05          # evasion sustains D_prey under pursuit
R2_BAR = 0.10          # pursuit raises tracking T
R3_AMP_BAR = 0.30      # chase-cycle autocorrelation peak
R3_CTRL_BAR = 0.10     # no-cycle control ceiling
R4_STEP_BAR = 0.02     # ladder step (each of L0->L1->L2->L3->L4)
R5_BAR = 0.03          # pursuit costs the predator's D_pred
R6_BAR = 0.50          # no extinction: both D stay >= 0.50
CHASE_MIN_LAG = 10     # first local max searched at lag >= 10
CHASE_MAX_LAG = 750    # ... up to half the measure window


# ---------------------------------------------------------------------------
# The prey/predator system (subclass; waves.py untouched)
# ---------------------------------------------------------------------------
class PreyPredSystem(System):
    """System with prey/predator cross-couplings. Group 0 is the
    PREY ring, group 1 the PREDATOR ring. Phi_prey / Phi_pred are
    the groups' mean error-phasor directions, recomputed every
    tick (exactly as the per-group frame computes its direction).

    Prey oscillator i gets +kappa_e * sin(e_i - Phi_pred) =
    -kappa_e * sin(Phi_pred - e_i): repulsion from the
    predator's mean phase (stable at e_i = Phi_pred + pi).
    Predator oscillator i gets +kappa_h * sin(Phi_prey - e_i):
    attraction toward the prey's mean phase (stable at e_i =
    Phi_prey). The step below mirrors waves.System.step() line
    for line except for the cross term, which sits in the frame
    term's position; with kappa_e = kappa_h = 0 it must
    reproduce System bit-for-bit (see tests_preypred.py).
    kappa_f is forced to 0.00: there is no convergence frame
    here — the prey/predator interaction replaces it."""

    def __init__(self, groups, kappa_e=0.0, kappa_h=0.0,
                 kappa_p=KAPPA_P, sigma=SIGMA, seed=7, kappa=KAPPA,
                 sigma_omega=0.02):
        super().__init__(groups, kappa=kappa, kappa_f=0.00,
                         kappa_p=kappa_p, sigma=sigma, seed=seed,
                         frame_scope="per-group",
                         sigma_omega=sigma_omega)
        self.kappa_e = kappa_e
        self.kappa_h = kappa_h

    def step(self):
        per, (_gre, _gim) = self._phasors()
        # Mean error-phasor directions of the two rings.
        dirs = []
        for (re, im, _ce, _se) in per:
            mag = math.hypot(re, im)
            if mag < 1e-12:
                dirs.append((0.0, 1.0))  # (sin Phi, cos Phi) = (0, 1)
            else:
                dirs.append((im / mag, re / mag))
        (psin_prey, pcos_prey) = dirs[0]
        (psin_pred, pcos_pred) = dirs[1]
        kp = self.kappa_p
        sig = self.sigma
        rng = self.rng
        ke = self.kappa_e
        kh = self.kappa_h
        for g in range(self.ngroups):
            ce = per[g][2]
            se = per[g][3]
            errs = self.err[g]
            deltas = self.delta[g]
            adj_g = self.adj[g]
            if g == 0:
                # Prey: cross = +ke * sin(e - Phi_pred)
                #   = ke * (sin e * cos Phi_pred - cos e * sin Phi_pred).
                osin, ocos = psin_pred, pcos_pred
                sgn = 1.0
                kk = ke
            else:
                # Predator: cross = +kh * sin(Phi_prey - e)
                #   = kh * (sin Phi_prey * cos e - cos Phi_prey * sin e).
                osin, ocos = psin_prey, pcos_prey
                sgn = -1.0
                kk = kh
            for i in range(self.n[g]):
                s = 0.0
                for (g2, j, k) in adj_g[i]:
                    ce2 = per[g2][2]
                    se2 = per[g2][3]
                    s += k * (se2[j] * ce[i] - ce2[j] * se[i])
                e = errs[i]
                if sgn > 0.0:
                    cross = kk * (se[i] * ocos - ce[i] * osin)
                else:
                    cross = kk * (osin * ce[i] - ocos * se[i])
                e_new = (e + deltas[i] + s + cross
                         - kp * se[i]
                         + rng.gauss(0.0, sig))
                errs[i] = wrap(e_new)


def coupling_totals(sysm):
    """Per-oscillator total |coupling| = sum |adjacency
    strengths| + |cross-coupling| (the cross term is one
    coupling per oscillator, toward the other ring's mean
    phase). Returns (min_total, max_total) over all
    oscillators. Frozen: 0.30 ring + kappa_e/kappa_h per
    oscillator (0.30 + 0.15 = 0.45 in the both-on main
    condition; 0.30 with both couplings off)."""
    totals = []
    for g in range(sysm.ngroups):
        cross = sysm.kappa_e if g == 0 else sysm.kappa_h
        for i in range(sysm.n[g]):
            tot = cross
            for (_g2, _j, k) in sysm.adj[g][i]:
                tot += abs(k)
            totals.append(tot)
    return min(totals), max(totals)


# ---------------------------------------------------------------------------
# Chase cycle (autocorrelation of cos Delta)
# ---------------------------------------------------------------------------
def chase_cycle(delta_series, min_lag=CHASE_MIN_LAG,
                max_lag=CHASE_MAX_LAG):
    """Autocorrelation peak of cos(Delta(t)) over the measure
    window. x(t) = cos(Delta(t)); mean-removed, normalized by
    the variance; rho(tau) for tau = 1..max_lag. A peak counts
    ONLY if rho first dips to <= 0.0 (anti-correlation at
    half-period, the oscillation signature) at some lag
    d <= max_lag, and the peak is the FIRST POSITIVE local
    maximum (rho(tau) > 0, rho(tau) > rho(tau-1) and
    rho(tau) >= rho(tau+1)) at lag >= max(min_lag, d).
    Returns (amplitude, period, dip_lag)
    or (0.0, None, dip_lag_or_None) if there is no such peak.

    The dip requirement is load-bearing and was frozen after
    the disclosed pilot showed why: the no-coupling control's
    Delta wanders slowly, so its autocorrelation decays
    monotonically from 1.0 with small sampling wiggles, and
    the naive first-local-max rule misreads a wiggle at lag
    28 (amplitude 0.41, seed 7) as a cycle. A monotone decay
    never dips below 0, so it returns no peak under this
    rule; a genuine oscillation dips negative at half-period
    and then rises to a peak (pilot, both-on 0.30/0.30:
    rho dips to -0.69 at lag 9, rises to +0.41 at lag 19-20,
    dips again to -0.32 at lag 31, period ~20 ticks).
    A collapsed constant Delta has zero variance and returns
    (0.0, None, None). A perfect cycle of period P has peak
    amplitude (n - P)/n, not 1.0 (finite-window edge effect:
    the numerator sums n - tau terms against a denominator
    of n terms)."""
    n = len(delta_series)
    if n < max_lag + 2:
        raise ValueError("delta series too short for chase_cycle")
    xs = [math.cos(d) for d in delta_series]
    mean = sum(xs) / n
    xc = [x - mean for x in xs]
    var = sum(v * v for v in xc)
    if var < 1e-18:
        return 0.0, None, None
    rho = [0.0] * (max_lag + 1)
    for tau in range(1, max_lag + 1):
        s = 0.0
        for t in range(n - tau):
            s += xc[t] * xc[t + tau]
        rho[tau] = s / var
    dip = None
    for tau in range(1, max_lag + 1):
        if rho[tau] <= 0.0:
            dip = tau
            break
    if dip is None:
        return 0.0, None, None
    start = max(min_lag, dip)
    for tau in range(start, max_lag):
        if (rho[tau] > 0.0 and rho[tau] > rho[tau - 1]
                and rho[tau] >= rho[tau + 1]):
            return rho[tau], tau, dip
    return 0.0, None, dip


# ---------------------------------------------------------------------------
# Measurement
# ---------------------------------------------------------------------------
def measure_preypred(sysm, ticks):
    """Run `ticks` ticks, accumulating per-group D and r, the
    tracking T = time-mean cos(Delta), the evasion gap E = 1 -
    T, the mean |Delta| (circular, diagnostic), and the full
    Delta series (for the chase-cycle autocorrelation).
    Delta(t) = wrap(Phi_pred(t) - Phi_prey(t)). Returns a dict."""
    n_groups = sysm.ngroups
    d_sum = [0.0] * n_groups
    r_sum = [0.0] * n_groups
    t_sum = 0.0
    absd_sum = 0.0
    locked = 0
    anti = 0
    delta_series = []
    count = 0
    for _ in range(ticks):
        sysm.step()
        per, (_gre, _gim) = sysm._phasors()
        phis = []
        for g in range(n_groups):
            re, im, _c, _s = per[g]
            d_sum[g] += re
            r_sum[g] += math.hypot(re, im)
            mag = math.hypot(re, im)
            if mag < 1e-12:
                phis.append(0.0)
            else:
                phis.append(math.atan2(im, re))
        delta = wrap(phis[1] - phis[0])
        delta_series.append(delta)
        t_sum += math.cos(delta)
        absd_sum += abs(delta)
        if abs(delta) < 0.5:
            locked += 1
        if abs(delta) > 2.5:
            anti += 1
        count += 1
    amp, period, dip = chase_cycle(delta_series)
    out = {
        "D": [d_sum[g] / count for g in range(n_groups)],
        "r": [r_sum[g] / count for g in range(n_groups)],
        "T": t_sum / count,
        "E": 1.0 - t_sum / count,
        "abs_delta": absd_sum / count,
        "frac_locked": locked / count,
        "frac_anti": anti / count,
        "chase_amp": amp,
        "chase_period": period,
        "chase_dip_lag": dip,
        "delta_series": delta_series,
        "ticks": count,
    }
    return out


# ---------------------------------------------------------------------------
# Experiment drivers
# ---------------------------------------------------------------------------
def exp_preypred(seed, kappa_e=KAPPA_E, kappa_h=KAPPA_H,
                 sigma=SIGMA):
    """One seed: the four conditions at the frozen strengths.
    both (ke, kh), evasion (ke, 0), pursuit (0, kh), none
    (0, 0). Two rings M=48, frequency offsets (0.0, 0.0) — no
    built-in drift, so any chase cycle comes from the couplings
    alone (see PREREG_PREYPRED.md). TRANSIENT ticks, then
    MEASURE ticks of measurement. Returns {cond: measure}."""
    out = {}
    for cond, (ke, kh) in (
            ("both", (kappa_e, kappa_h)),
            ("evasion", (kappa_e, 0.0)),
            ("pursuit", (0.0, kappa_h)),
            ("none", (0.0, 0.0))):
        sysm = PreyPredSystem(
            [(M_RING, 0.0), (M_RING, 0.0)],
            kappa_e=ke, kappa_h=kh, kappa_p=KAPPA_P,
            sigma=sigma, seed=seed)
        lo, hi = coupling_totals(sysm)
        # Per-oscillator total: 0.30 ring + the ring's cross
        # coupling (ke for prey, kh for predator). The min/max
        # over all 96 oscillators therefore span
        # 0.30 + min(ke, kh) .. 0.30 + max(ke, kh).
        lo_expect = 0.30 + min(ke, kh)
        hi_expect = 0.30 + max(ke, kh)
        if abs(lo - lo_expect) > 1e-12 or abs(hi - hi_expect) > 1e-12:
            raise AssertionError(
                f"coupling totals not matched in {cond}: "
                f"min={lo}, max={hi}, expected {lo_expect}..{hi_expect}")
        sysm.run(TRANSIENT)
        out[cond] = measure_preypred(sysm, MEASURE)
    return out


def exp_ladder(seed, kappa_e=KAPPA_E, kappa_h=KAPPA_H,
               sigma=SIGMA):
    """The ladder L0->L4 for one seed (3-seed means are judged).
    L0 flower: single ring, anchor only, sigma = 0, no local
    coupling. L1 tree: single ring, anchor + low noise
    (sigma = 0.05). L2 insect: single ring, anchor + high noise
    (sigma = 0.30). L3 prey / L4 predator: D_prey / D_pred from
    the both-on two-ring run. All rings N = 48, kappa_p = 0.03.
    Returns {"L0": D, "L1": D, "L2": D, "L3": D, "L4": D}."""
    out = {}
    # L0 flower: anchor only (kappa = 0, kappa_f = 0, sigma = 0).
    s0 = System([(M_RING, 0.0)], kappa=0.00, kappa_f=0.00,
                kappa_p=KAPPA_P, sigma=0.00, seed=seed)
    s0.run(TRANSIENT)
    out["L0"] = s0.run(MEASURE, collect=True)["per_group"][0]["D"]
    # L1 tree: anchor + local coupling + low noise.
    s1 = System([(M_RING, 0.0)], kappa=KAPPA, kappa_f=0.00,
                kappa_p=KAPPA_P, sigma=0.05, seed=seed)
    s1.run(TRANSIENT)
    out["L1"] = s1.run(MEASURE, collect=True)["per_group"][0]["D"]
    # L2 insect: anchor + local coupling + high noise.
    s2 = System([(M_RING, 0.0)], kappa=KAPPA, kappa_f=0.00,
                kappa_p=KAPPA_P, sigma=SIGMA, seed=seed)
    s2.run(TRANSIENT)
    out["L2"] = s2.run(MEASURE, collect=True)["per_group"][0]["D"]
    # L3 prey / L4 predator: both-on two-ring run.
    sysm = PreyPredSystem(
        [(M_RING, 0.0), (M_RING, 0.0)],
        kappa_e=kappa_e, kappa_h=kappa_h, kappa_p=KAPPA_P,
        sigma=sigma, seed=seed)
    sysm.run(TRANSIENT)
    m = measure_preypred(sysm, MEASURE)
    out["L3"] = m["D"][0]
    out["L4"] = m["D"][1]
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG_PREYPRED.md)
# ---------------------------------------------------------------------------
def verdicts_preypred(results, ladder):
    """Judge the frozen claims R1-R6. results: {cond: [measure
    per seed]} (3 seeds). ladder: [{"L0":..,"L4":..} per seed].
    Judged on 3-seed means. Returns an ordered dict claim ->
    (passed, detail string)."""
    claims = {}

    def mean3(vals):
        return sum(vals) / len(vals)

    d_prey = {c: mean3([results[c][s]["D"][0] for s in range(3)])
              for c in CONDITIONS}
    d_pred = {c: mean3([results[c][s]["D"][1] for s in range(3)])
              for c in CONDITIONS}
    t_val = {c: mean3([results[c][s]["T"] for s in range(3)])
             for c in CONDITIONS}
    amp = {c: mean3([results[c][s]["chase_amp"] for s in range(3)])
           for c in CONDITIONS}
    per = {c: [results[c][s]["chase_period"] for s in range(3)]
           for c in CONDITIONS}

    claims["R1"] = (
        d_prey["both"] - d_prey["pursuit"] >= R1_BAR,
        f"evasion sustains D_prey under pursuit (3-seed means): "
        f"D_prey both={d_prey['both']:.4f} vs pursuit-only="
        f"{d_prey['pursuit']:.4f} (bar: both >= pursuit + "
        f"{R1_BAR}); gap={d_prey['both'] - d_prey['pursuit']:+.4f}; "
        f"per-seed D_prey both="
        f"{[round(results['both'][s]['D'][0], 4) for s in range(3)]}, "
        f"pursuit="
        f"{[round(results['pursuit'][s]['D'][0], 4) for s in range(3)]}",
    )
    claims["R2"] = (
        t_val["both"] - t_val["evasion"] >= R2_BAR,
        f"pursuit raises tracking T (3-seed means): T both="
        f"{t_val['both']:.4f} vs evasion-only="
        f"{t_val['evasion']:.4f} (bar: both >= evasion + "
        f"{R2_BAR}); gap={t_val['both'] - t_val['evasion']:+.4f}; "
        f"T none={t_val['none']:.4f}, T pursuit="
        f"{t_val['pursuit']:.4f} (diagnostics)",
    )
    claims["R3"] = (
        amp["both"] >= R3_AMP_BAR and amp["none"] < R3_CTRL_BAR,
        f"chase cycle (3-seed mean autocorrelation peak of "
        f"cos Delta): both amplitude={amp['both']:.4f} (bar >= "
        f"{R3_AMP_BAR}), none amplitude={amp['none']:.4f} (bar < "
        f"{R3_CTRL_BAR}); per-seed both amplitudes="
        f"{[round(results['both'][s]['chase_amp'], 4) for s in range(3)]}, "
        f"periods={per['both']}; per-seed none amplitudes="
        f"{[round(results['none'][s]['chase_amp'], 4) for s in range(3)]}, "
        f"periods={per['none']}",
    )
    lad = {lv: mean3([ladder[s][lv] for s in range(3)])
           for lv in ("L0", "L1", "L2", "L3", "L4")}
    steps = [lad["L1"] - lad["L0"], lad["L2"] - lad["L1"],
             lad["L3"] - lad["L2"], lad["L4"] - lad["L3"]]
    claims["R4"] = (
        all(st >= R4_STEP_BAR for st in steps),
        f"ladder D rises pro-rata with level (3-seed means): "
        f"L0={lad['L0']:.4f}, L1={lad['L1']:.4f}, L2={lad['L2']:.4f}, "
        f"L3={lad['L3']:.4f}, L4={lad['L4']:.4f}; steps="
        f"{[round(v, 4) for v in steps]} (bar: each >= "
        f"{R4_STEP_BAR})",
    )
    claims["R5"] = (
        d_pred["evasion"] - d_pred["both"] >= R5_BAR,
        f"pursuit costs the predator's self-knowing (3-seed "
        f"means): D_pred both={d_pred['both']:.4f} vs "
        f"evasion-only={d_pred['evasion']:.4f} (bar: both <= "
        f"evasion - {R5_BAR}); gap="
        f"{d_pred['both'] - d_pred['evasion']:+.4f}; "
        f"D_pred pursuit={d_pred['pursuit']:.4f}, none="
        f"{d_pred['none']:.4f} (diagnostics)",
    )
    claims["R6"] = (
        d_prey["both"] >= R6_BAR and d_pred["both"] >= R6_BAR,
        f"no extinction (3-seed means, both on): D_prey="
        f"{d_prey['both']:.4f}, D_pred={d_pred['both']:.4f} "
        f"(bar: both >= {R6_BAR}); per-seed D_prey both="
        f"{[round(results['both'][s]['D'][0], 4) for s in range(3)]}, "
        f"D_pred both="
        f"{[round(results['both'][s]['D'][1], 4) for s in range(3)]}",
    )
    return claims


def main():
    print("consciousness-waves-membrane v0.5.0 (the prey-and-"
          "predator experiment) — toy simulation of geometry, "
          "NOT consciousness.")
    print("Frozen prereg: PREREG_PREYPRED.md (2026-12-08). "
          "Seeds {7, 21, 42}. Main strengths kappa_e = "
          f"{KAPPA_E}, kappa_h = {KAPPA_H} (disclosed pilot).")
    print()
    results = {c: [] for c in CONDITIONS}
    ladder = []
    for s in SEEDS:
        print(f"--- seed {s} ---")
        res = exp_preypred(s)
        for c in CONDITIONS:
            results[c].append(res[c])
        print("  exp_preypred done")
        ladder.append(exp_ladder(s))
        print("  exp_ladder done")
    print()
    print("=" * 72)
    print("PREY/PREDATOR VERDICTS (frozen bars in "
          "PREREG_PREYPRED.md)")
    print("=" * 72)
    claims = verdicts_preypred(results, ladder)
    npass = 0
    for name, (passed, detail) in claims.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
        print(f"  {detail}")
        npass += int(passed)
    print()
    print(f"{npass}/{len(claims)} claims PASS.")
    print()
    print("Per-seed table (both-on):")
    for s in range(3):
        m = results["both"][s]
        print(f"  seed {SEEDS[s]}: D_prey={m['D'][0]:.4f}, "
              f"D_pred={m['D'][1]:.4f}, T={m['T']:.4f}, "
              f"E={m['E']:.4f}, chase_amp={m['chase_amp']:.4f}, "
              f"period={m['chase_period']}")
    print("Per-seed ladder:")
    for s in range(3):
        print(f"  seed {SEEDS[s]}: "
              + ", ".join(f"{lv}={ladder[s][lv]:.4f}"
                          for lv in ("L0", "L1", "L2", "L3", "L4")))
    print("END")
    data = {
        "seeds": list(SEEDS),
        "measure_ticks": MEASURE,
        "transient_ticks": TRANSIENT,
        "M_ring": M_RING,
        "kappa": KAPPA,
        "kappa_p_anchor": KAPPA_P,
        "kappa_e": KAPPA_E,
        "kappa_h": KAPPA_H,
        "sigma": SIGMA,
        "conditions": list(CONDITIONS),
        "results": results,
        "ladder": ladder,
        "claims": {k: (bool(v[0]), v[1]) for k, v in claims.items()},
    }
    with open("results_preypred_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_preypred_data.json")
    return claims


if __name__ == "__main__":
    main()
