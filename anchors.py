# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Distinct anchor patterns — Consciousness Waves Membrane v0.6.0.

Follows prereg_v0.6.0.md (frozen 2026-12-09, BEFORE any
measurement; no pilot was run for this version). The ONLY
change from v0.5.0: each ring anchors toward its OWN
target pattern — prey toward tau = 0 (the membrane's
stored pattern, as before), predator toward tau = pi/2
(an ORTHOGONAL target). The cross-couplings, strengths,
seeds, and claim bars are frozen from v0.5.0.

- Prey: anchored toward its own target (0) and REPELLED
  from the predator ring's mean phase — evasion:
  -kappa_e * sin(Phi_pred - e_i) on each prey oscillator.
- Predator: anchored toward its own target (pi/2) and
  ATTRACTED to the prey ring's mean phase — pursuit (hunt):
  +kappa_h * sin(Phi_prey - e_i) on each predator
  oscillator.

Why this should matter: in v0.5.0 the anchor conflict was
head-on (evasion's target pi directly opposed the prey's
anchor 0; pursuit's target 0 directly aligned with the
predator's anchor 0). With distinct anchors the conflict
softens to 90 degrees: evasion's target (Phi_pred + pi
~= 3pi/2) sits 90 degrees from the prey's anchor, and
pursuit's target (Phi_prey ~= 0) sits 90 degrees from the
predator's anchor. Pursuit should now COST the predator
D (it pulls the predator off its own anchor), where in
v0.5.0 it helped (+0.143 over none). And the none control
should now be NEUTRAL (T ~= 0) instead of aligned
(T = 0.94) — claim R7 tests that premise directly.

Observables: D is measured against each ring's OWN
target — D_prey = time-mean mean cos(e_i) (target 0),
D_pred = time-mean mean cos(e_i - pi/2) = time-mean mean
sin(e_i) (target pi/2). r, T, E, mean |Delta|,
locked/antipode fractions, and the chase cycle are
computed in the shared error frame, unchanged from
v0.5.0.

Reuses waves.py and preypred.py WITHOUT modifying either:
the distinct anchors live in a subclass of
PreyPredSystem overriding step() only, and the own-target
D lives in measure_anchors(). Stdlib only (math, json).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
D is a geometric overlap measure (time-mean cosine overlap
of the membrane's phases with each ring's own target
pattern); prey, predator, evasion, pursuit, tracking, and
the chase cycle are named coupling rules between rings of
oscillators, not animal behavior. No claim about real
flowers, trees, insects, animals, brains, or living
organisms. The ladder is a sequence of toy
configurations, not an evolutionary claim about nature.
The distinct anchor is a phase offset (pi/2) on a toy
cylinder, not a different stored pattern in any physical
sense.
"""

import json
import math

from preypred import (
    CONDITIONS, KAPPA_E, KAPPA_H, M_RING, PreyPredSystem, chase_cycle,
    coupling_totals, verdicts_preypred,
)
from waves import (
    DELTA, KAPPA, KAPPA_P, MEASURE, SEEDS, SIGMA, TRANSIENT, System,
    wrap,
)

# ---------------------------------------------------------------------------
# Frozen parameters (prereg_v0.6.0.md). Do not edit after a run.
# Strengths, seeds, and bars are carried over from v0.5.0 unchanged.
# ---------------------------------------------------------------------------
TAU_PREY = 0.0            # prey anchor target (stored pattern)
TAU_PRED = math.pi / 2    # predator anchor target (orthogonal)
R7_BAR = 0.20             # neutral control: |T(none)| <= 0.20 (NEW)


# ---------------------------------------------------------------------------
# The distinct-anchor system (subclass; preypred.py untouched)
# ---------------------------------------------------------------------------
class DistinctAnchorSystem(PreyPredSystem):
    """PreyPredSystem with per-group anchor targets. Group 0 is
    the PREY ring (target tau = 0, unchanged); group 1 is the
    PREDATOR ring (target tau = pi/2). The anchor term for group
    g is -kappa_p * sin(e_i - tau_g) = -kp*(sin e_i cos tau_g
    - cos e_i sin tau_g): prey -kp * sin(e_i) (unchanged),
    predator +kp * cos(e_i).

    The step below mirrors PreyPredSystem.step() line for line
    except for the generalized anchor term; with tau_pred = 0.0
    it must reproduce PreyPredSystem bit-for-bit (see
    tests_anchors.py, gate 1). The tau == 0.0 branch computes
    the anchor EXACTLY as PreyPredSystem does (-kp * se[i]),
    so the bit-for-bit gate does not depend on floating-point
    identities like x*1.0 - y*0.0 == x (which can differ in
    the sign of zero). kappa_f is forced to 0.00 (inherited):
    there is no convergence frame here — the prey/predator
    interaction replaces it."""

    def __init__(self, groups, kappa_e=0.0, kappa_h=0.0,
                 kappa_p=KAPPA_P, sigma=SIGMA, seed=7, kappa=KAPPA,
                 sigma_omega=0.02, tau_pred=TAU_PRED):
        super().__init__(groups, kappa_e=kappa_e, kappa_h=kappa_h,
                         kappa_p=kappa_p, sigma=sigma, seed=seed,
                         kappa=kappa, sigma_omega=sigma_omega)
        self.tau = (TAU_PREY, tau_pred)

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
        taus = self.tau
        for g in range(self.ngroups):
            ce = per[g][2]
            se = per[g][3]
            errs = self.err[g]
            deltas = self.delta[g]
            adj_g = self.adj[g]
            tau = taus[g]
            if tau == 0.0:
                ctau, stau = 1.0, 0.0
            else:
                ctau, stau = math.cos(tau), math.sin(tau)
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
                if tau == 0.0:
                    # Bit-identical to PreyPredSystem's anchor.
                    anchor = -kp * se[i]
                else:
                    # -kp * sin(e - tau)
                    #   = -kp * (sin e cos tau - cos e sin tau).
                    anchor = -kp * (se[i] * ctau - ce[i] * stau)
                e_new = (e + deltas[i] + s + cross + anchor
                         + rng.gauss(0.0, sig))
                errs[i] = wrap(e_new)


def own_target_d(per, taus):
    """Per-group D against each ring's own anchor target:
    D[g] = mean cos(e_i - tau_g) = re*cos(tau) + im*sin(tau).
    per: _phasors() output (re, im, ce, se) per group."""
    out = []
    for g in range(len(per)):
        re, im, _ce, _se = per[g]
        tau = taus[g]
        out.append(re * math.cos(tau) + im * math.sin(tau))
    return out


# ---------------------------------------------------------------------------
# Measurement (own-target D; everything else shared-frame)
# ---------------------------------------------------------------------------
def measure_anchors(sysm, ticks):
    """Run `ticks` ticks, accumulating per-group own-target D
    and r, the tracking T = time-mean cos(Delta), the evasion
    gap E = 1 - T, the mean |Delta| (circular, diagnostic),
    and the full Delta series (for the chase-cycle
    autocorrelation). Delta(t) = wrap(Phi_pred(t) -
    Phi_prey(t)) in the shared error frame. Returns a dict
    with the same keys as preypred.measure_preypred, so the
    frozen v0.5.0 verdicts R1-R6 apply unchanged."""
    n_groups = sysm.ngroups
    taus = sysm.tau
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
            d_sum[g] += (re * math.cos(taus[g])
                         + im * math.sin(taus[g]))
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
def exp_anchors(seed, kappa_e=KAPPA_E, kappa_h=KAPPA_H,
                sigma=SIGMA, tau_pred=TAU_PRED):
    """One seed: the four conditions at the frozen strengths.
    both (ke, kh), evasion (ke, 0), pursuit (0, kh), none
    (0, 0). Two rings M=48, frequency offsets (0.0, 0.0) —
    no built-in drift, so any chase cycle comes from the
    couplings alone. TRANSIENT ticks, then MEASURE ticks of
    measurement. Returns {cond: measure}."""
    out = {}
    for cond, (ke, kh) in (
            ("both", (kappa_e, kappa_h)),
            ("evasion", (kappa_e, 0.0)),
            ("pursuit", (0.0, kappa_h)),
            ("none", (0.0, 0.0))):
        sysm = DistinctAnchorSystem(
            [(M_RING, 0.0), (M_RING, 0.0)],
            kappa_e=ke, kappa_h=kh, kappa_p=KAPPA_P,
            sigma=sigma, seed=seed, tau_pred=tau_pred)
        lo, hi = coupling_totals(sysm)
        lo_expect = 0.30 + min(ke, kh)
        hi_expect = 0.30 + max(ke, kh)
        if abs(lo - lo_expect) > 1e-12 or abs(hi - hi_expect) > 1e-12:
            raise AssertionError(
                f"coupling totals not matched in {cond}: "
                f"min={lo}, max={hi}, expected {lo_expect}..{hi_expect}")
        sysm.run(TRANSIENT)
        out[cond] = measure_anchors(sysm, MEASURE)
    return out


def exp_ladder_anchors(seed, kappa_e=KAPPA_E, kappa_h=KAPPA_H,
                       sigma=SIGMA, tau_pred=TAU_PRED):
    """The ladder L0->L4 for one seed (3-seed means are
    judged). L0 flower: single ring, anchor only, sigma = 0,
    no local coupling. L1 tree: single ring, anchor + low
    noise (sigma = 0.05). L2 insect: single ring, anchor +
    high noise (sigma = 0.30). L3 prey / L4 predator:
    D_prey / D_pred (own-target) from the both-on
    two-ring run with distinct anchors. All rings N = 48,
    kappa_p = 0.03. Returns {"L0": D, ..., "L4": D}."""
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
    # L3 prey / L4 predator: both-on two-ring run, distinct anchors.
    sysm = DistinctAnchorSystem(
        [(M_RING, 0.0), (M_RING, 0.0)],
        kappa_e=kappa_e, kappa_h=kappa_h, kappa_p=KAPPA_P,
        sigma=sigma, seed=seed, tau_pred=tau_pred)
    sysm.run(TRANSIENT)
    m = measure_anchors(sysm, MEASURE)
    out["L3"] = m["D"][0]
    out["L4"] = m["D"][1]
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen v0.5.0 bars for R1-R6; R7 is new in v0.6.0)
# ---------------------------------------------------------------------------
def verdicts_anchors(results, ladder):
    """Judge the frozen claims R1-R7. results: {cond: [measure
    per seed]} (3 seeds). ladder: [{"L0":..,"L4":..} per seed].
    Judged on 3-seed means. R1-R6 are the v0.5.0 verdicts
    (verdicts_preypred, bars unchanged); R7 is the new
    neutral-control claim. Returns an ordered dict claim ->
    (passed, detail string)."""
    claims = verdicts_preypred(results, ladder)

    def mean3(vals):
        return sum(vals) / len(vals)

    t_none = mean3([results["none"][s]["T"] for s in range(3)])
    t_pursuit = mean3([results["pursuit"][s]["T"] for s in range(3)])
    claims["R7"] = (
        abs(t_none) <= R7_BAR,
        f"neutral control (3-seed mean): T with no coupling = "
        f"{t_none:+.4f} (bar: |T| <= {R7_BAR}); v0.5.0 shared "
        f"pattern gave T(none) = 0.9445. Clean pursuit gain "
        f"T(pursuit-only) - T(none) = "
        f"{t_pursuit - t_none:+.4f} (T pursuit-only = "
        f"{t_pursuit:+.4f}); per-seed T none = "
        f"{[round(results['none'][s]['T'], 4) for s in range(3)]}",
    )
    return claims


def main():
    print("consciousness-waves-membrane v0.6.0 (distinct anchor "
          "patterns) — toy simulation of geometry, NOT "
          "consciousness.")
    print("Frozen prereg: prereg_v0.6.0.md (2026-12-09). "
          "Seeds {7, 21, 42}. Main strengths kappa_e = "
          f"{KAPPA_E}, kappa_h = {KAPPA_H} (frozen from "
          "v0.5.0). Anchor targets: prey 0, predator pi/2.")
    print()
    results = {c: [] for c in CONDITIONS}
    ladder = []
    for s in SEEDS:
        print(f"--- seed {s} ---")
        res = exp_anchors(s)
        for c in CONDITIONS:
            results[c].append(res[c])
        print("  exp_anchors done")
        ladder.append(exp_ladder_anchors(s))
        print("  exp_ladder_anchors done")
    print()
    print("=" * 72)
    print("DISTINCT-ANCHOR VERDICTS (frozen bars in "
          "prereg_v0.6.0.md)")
    print("=" * 72)
    claims = verdicts_anchors(results, ladder)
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
    print()
    print("v0.5.0-vs-v0.6.0 diagnostics (3-seed means):")
    mean3 = lambda vals: sum(vals) / len(vals)  # noqa: E731
    d_prey = {c: mean3([results[c][s]["D"][0] for s in range(3)])
              for c in CONDITIONS}
    d_pred = {c: mean3([results[c][s]["D"][1] for s in range(3)])
              for c in CONDITIONS}
    t_val = {c: mean3([results[c][s]["T"] for s in range(3)])
             for c in CONDITIONS}
    print(f"  D_prey loss (pursuit-only minus both-on) = "
          f"{d_prey['pursuit'] - d_prey['both']:.4f} "
          f"(v0.5.0: 0.8553)")
    print(f"  Clean pursuit cost D_pred(pursuit) - D_pred(none) = "
          f"{d_pred['pursuit'] - d_pred['none']:+.4f} "
          f"(v0.5.0: +0.1431 — pursuit HELPED)")
    print(f"  Clean pursuit gain T(pursuit) - T(none) = "
          f"{t_val['pursuit'] - t_val['none']:+.4f} "
          f"(v0.5.0: +0.0486)")
    print(f"  T(none) = {t_val['none']:+.4f} (v0.5.0: 0.9445)")
    print("END")
    data = {
        "version": "0.6.0",
        "seeds": list(SEEDS),
        "measure_ticks": MEASURE,
        "transient_ticks": TRANSIENT,
        "M_ring": M_RING,
        "kappa": KAPPA,
        "kappa_p_anchor": KAPPA_P,
        "kappa_e": KAPPA_E,
        "kappa_h": KAPPA_H,
        "sigma": SIGMA,
        "tau_prey": TAU_PREY,
        "tau_pred": TAU_PRED,
        "conditions": list(CONDITIONS),
        "results": results,
        "ladder": ladder,
        "claims": {k: (bool(v[0]), v[1]) for k, v in claims.items()},
    }
    with open("results_anchors_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_anchors_data.json")
    return claims


if __name__ == "__main__":
    main()
