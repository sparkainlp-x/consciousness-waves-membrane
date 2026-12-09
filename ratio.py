# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""The ratio hypothesis — Consciousness Waves Membrane v0.7.0.

Follows prereg_v0.7.0.md (frozen 2026-12-09, BEFORE any
measurement; no pilot was run for this version). v0.6.0
tested whether the prey/predator wall was the shared
pattern (distinct anchors, prey toward 0, predator
toward pi/2) and the wall HELD — but the results file's
hypothesis was that each cross term (kappa = 0.15) is
FIVE times its anchor (kappa_p = 0.03), so once both
couplings are on, neither ring can hold a phase. This
version tests the RATIO from BOTH sides, at the same
distinct anchors, each arm changing ONE thing relative
to the v0.6.0 baseline:

- Arm A "WEAK" (weaker cross-couplings): kappa_e =
  kappa_h = 0.05, kappa_p = 0.03 (ratio ~1.67).
- Arm B "STRONG" (stronger anchor): kappa_p = 0.10,
  kappa_e = kappa_h = 0.15 (ratio 1.5).

If a sustained chase now exists with D preserved on
both rings in an arm, the wall was the ratio — from
that side. If both arms still collapse, the wall is
deeper than the ratio too.

Reuses anchors.py WITHOUT modifying it (the ratio
experiment lives in this module, calling
DistinctAnchorSystem / measure_anchors /
verdicts_anchors). Stdlib only (math, json).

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
sense. The ratio kappa_cross/kappa_p is a toy parameter
ratio, not a physical constant.
"""

import json
import math

from anchors import (
    DistinctAnchorSystem, TAU_PRED, measure_anchors,
    verdicts_anchors,
)
from preypred import CONDITIONS, M_RING, coupling_totals
from waves import (
    KAPPA, KAPPA_P, MEASURE, SEEDS, SIGMA, TRANSIENT, System,
)

# ---------------------------------------------------------------------------
# Frozen parameters (prereg_v0.7.0.md). Do not edit after a run.
# v0.6.0 baseline: kappa_e = kappa_h = 0.15, kappa_p = 0.03
# (ratio 5.0). Each arm changes ONE thing.
# ---------------------------------------------------------------------------
ARMS = {
    "weak": {
        "label": "WEAK — weaker cross-couplings",
        "kappa_e": 0.05,
        "kappa_h": 0.05,
        "kappa_p": 0.03,
    },
    "strong": {
        "label": "STRONG — stronger anchor",
        "kappa_e": 0.15,
        "kappa_h": 0.15,
        "kappa_p": 0.10,
    },
}


def arm_ratio(arm):
    """kappa_cross / kappa_p for an arm (kappa_e == kappa_h
    in this version, as in v0.5.0/v0.6.0)."""
    return arm["kappa_e"] / arm["kappa_p"]


# ---------------------------------------------------------------------------
# Experiment drivers (per arm)
# ---------------------------------------------------------------------------
def exp_ratio(seed, kappa_e, kappa_h, kappa_p,
              tau_pred=TAU_PRED):
    """One seed, one arm: the four conditions at the arm's
    strengths. both (ke, kh), evasion (ke, 0), pursuit
    (0, kh), none (0, 0). Two rings M=48, frequency offsets
    (0.0, 0.0) — no built-in drift, so any chase cycle
    comes from the couplings alone. TRANSIENT ticks, then
    MEASURE ticks of measurement. Returns {cond: measure}."""
    out = {}
    for cond, (ke, kh) in (
            ("both", (kappa_e, kappa_h)),
            ("evasion", (kappa_e, 0.0)),
            ("pursuit", (0.0, kappa_h)),
            ("none", (0.0, 0.0))):
        sysm = DistinctAnchorSystem(
            [(M_RING, 0.0), (M_RING, 0.0)],
            kappa_e=ke, kappa_h=kh, kappa_p=kappa_p,
            sigma=SIGMA, seed=seed, tau_pred=tau_pred)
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


def exp_ladder_ratio(seed, kappa_e, kappa_h, kappa_p,
                     tau_pred=TAU_PRED):
    """The ladder L0->L4 for one seed in one arm (3-seed
    means are judged). FROZEN DESIGN CHOICE (prereg): L0–L2
    are single-ring configurations — the membrane's
    baseline, not the arm's intervention — so they are
    IDENTICAL across arms at kappa_p = 0.03, exactly as in
    v0.5.0/v0.6.0. Only L3/L4 come from the arm's own
    both-on two-ring run (with that arm's kappa_p). Returns
    {"L0": D, ..., "L4": D}."""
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
    # L3 prey / L4 predator: both-on two-ring run, distinct
    # anchors, THIS arm's strengths.
    sysm = DistinctAnchorSystem(
        [(M_RING, 0.0), (M_RING, 0.0)],
        kappa_e=kappa_e, kappa_h=kappa_h, kappa_p=kappa_p,
        sigma=SIGMA, seed=seed, tau_pred=tau_pred)
    sysm.run(TRANSIENT)
    m = measure_anchors(sysm, MEASURE)
    out["L3"] = m["D"][0]
    out["L4"] = m["D"][1]
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen v0.6.0 bars for R1-R7, per arm; R8 cross-arm)
# ---------------------------------------------------------------------------
def verdicts_ratio(arm_results, arm_ladders):
    """Judge the frozen claims. arm_results: {arm: {cond:
    [measure per seed]}}; arm_ladders: {arm: [{...} per
    seed]}. R1-R7 are the v0.6.0 verdicts, judged
    SEPARATELY in each arm. R8 is the new cross-arm
    headline: at least one arm passes R6. Returns
    {arm: claims dict} plus key "R8" -> (passed, detail).
    Judged on 3-seed means."""
    out = {}
    for arm in ("weak", "strong"):
        out[arm] = verdicts_anchors(arm_results[arm],
                                     arm_ladders[arm])
    r6 = {arm: bool(out[arm]["R6"][0]) for arm in ("weak", "strong")}

    def mean3(vals):
        return sum(vals) / len(vals)

    d_both = {}
    for arm in ("weak", "strong"):
        res = arm_results[arm]["both"]
        d_both[arm] = (mean3([res[s]["D"][0] for s in range(3)]),
                       mean3([res[s]["D"][1] for s in range(3)]))
    passed = r6["weak"] or r6["strong"]
    if r6["weak"] and r6["strong"]:
        side = "BOTH arms pass R6 — both levers break the wall."
    elif r6["weak"]:
        side = "Only the WEAK arm passes R6 — the wall breaks " \
               "from the weaker-cross side."
    elif r6["strong"]:
        side = "Only the STRONG arm passes R6 — the wall breaks " \
               "from the stronger-anchor side."
    else:
        side = "Neither arm passes R6 — the wall is deeper " \
               "than the ratio too."
    out["R8"] = (
        passed,
        f"ratio headline (cross-arm): at least one arm passes "
        f"R6 (both D >= 0.50 in the both-on run). WEAK R6 = "
        f"{r6['weak']} (D_prey={d_both['weak'][0]:.4f}, "
        f"D_pred={d_both['weak'][1]:.4f}); STRONG R6 = "
        f"{r6['strong']} (D_prey={d_both['strong'][0]:.4f}, "
        f"D_pred={d_both['strong'][1]:.4f}). {side}",
    )
    return out


def _clamp01(x):
    return max(-1.0, min(1.0, x))


def main():
    print("consciousness-waves-membrane v0.7.0 (the ratio "
          "hypothesis) — toy simulation of geometry, NOT "
          "consciousness.")
    print("Frozen prereg: prereg_v0.7.0.md (2026-12-09). "
          "Seeds {7, 21, 42}. Distinct anchors: prey 0, "
          "predator pi/2. v0.6.0 baseline ratio 5.0 "
          "(kappa 0.15 / kappa_p 0.03).")
    print("  Arm WEAK: kappa_e = kappa_h = 0.05, kappa_p = 0.03 "
          "(ratio ~1.67).")
    print("  Arm STRONG: kappa_e = kappa_h = 0.15, kappa_p = "
          "0.10 (ratio 1.5).")
    print()
    arm_results = {}
    arm_ladders = {}
    for name, arm in ARMS.items():
        print(f"--- arm {name.upper()} ({arm['label']}) ---")
        results = {c: [] for c in CONDITIONS}
        ladder = []
        for s in SEEDS:
            print(f"  --- seed {s} ---")
            res = exp_ratio(s, arm["kappa_e"], arm["kappa_h"],
                            arm["kappa_p"])
            for c in CONDITIONS:
                results[c].append(res[c])
            print("    exp_ratio done")
            ladder.append(exp_ladder_ratio(
                s, arm["kappa_e"], arm["kappa_h"], arm["kappa_p"]))
            print("    exp_ladder_ratio done")
        arm_results[name] = results
        arm_ladders[name] = ladder
    print()
    print("=" * 72)
    print("RATIO VERDICTS (frozen bars in prereg_v0.7.0.md)")
    print("=" * 72)
    claims = verdicts_ratio(arm_results, arm_ladders)
    for name in ("weak", "strong"):
        npass = sum(1 for v in claims[name].values() if v[0])
        print(f"--- arm {name.upper()}: {npass}/7 claims PASS ---")
        for cname, (passed, detail) in claims[name].items():
            print(f"{cname}: {'PASS' if passed else 'FAIL'}")
            print(f"  {detail}")
        print()
    r8_passed, r8_detail = claims["R8"]
    print(f"R8: {'PASS' if r8_passed else 'FAIL'}")
    print(f"  {r8_detail}")
    print()
    print("Per-seed table (both-on, per arm):")
    for name in ("weak", "strong"):
        for s in range(3):
            m = arm_results[name]["both"][s]
            print(f"  {name} seed {SEEDS[s]}: "
                  f"D_prey={m['D'][0]:.4f}, "
                  f"D_pred={m['D'][1]:.4f}, T={m['T']:.4f}, "
                  f"E={m['E']:.4f}, chase_amp={m['chase_amp']:.4f}, "
                  f"period={m['chase_period']}")
    print("Per-seed ladder (per arm):")
    for name in ("weak", "strong"):
        for s in range(3):
            print(f"  {name} seed {SEEDS[s]}: "
                  + ", ".join(f"{lv}={arm_ladders[name][s][lv]:.4f}"
                              for lv in ("L0", "L1", "L2", "L3", "L4")))
    print()
    print("Per-arm diagnostics vs v0.6.0 (3-seed means):")
    mean3 = lambda vals: sum(vals) / len(vals)  # noqa: E731
    for name in ("weak", "strong"):
        res = arm_results[name]
        d_prey = {c: mean3([res[c][s]["D"][0] for s in range(3)])
                  for c in CONDITIONS}
        d_pred = {c: mean3([res[c][s]["D"][1] for s in range(3)])
                  for c in CONDITIONS}
        t_val = {c: mean3([res[c][s]["T"] for s in range(3)])
                 for c in CONDITIONS}
        ang_e = math.degrees(math.acos(
            _clamp01(d_prey["evasion"])))
        ang_h = math.degrees(math.acos(
            _clamp01(d_pred["pursuit"])))
        print(f"  [{name}] D_prey loss (pursuit-only minus "
              f"both-on) = {d_prey['pursuit'] - d_prey['both']:.4f} "
              f"(v0.6.0: 0.7646)")
        print(f"  [{name}] Clean pursuit cost D_pred(pursuit) - "
              f"D_pred(none) = "
              f"{d_pred['pursuit'] - d_pred['none']:+.4f} "
              f"(v0.6.0: -0.5346)")
        print(f"  [{name}] Clean pursuit gain T(pursuit) - "
              f"T(none) = {t_val['pursuit'] - t_val['none']:+.4f} "
              f"(v0.6.0: +1.0583)")
        print(f"  [{name}] T(none) = {t_val['none']:+.4f} "
              f"(v0.6.0: -0.0887)")
        print(f"  [{name}] Single-arm compromise angles: evasion "
              f"D_prey {d_prey['evasion']:.4f} -> {ang_e:.1f} deg "
              f"from target (v0.6.0: 0.2920 -> 73 deg); pursuit "
              f"D_pred {d_pred['pursuit']:.4f} -> {ang_h:.1f} deg "
              f"from target (v0.6.0: 0.2302 -> 77 deg)")
    print("END")
    data = {
        "version": "0.7.0",
        "seeds": list(SEEDS),
        "measure_ticks": MEASURE,
        "transient_ticks": TRANSIENT,
        "M_ring": M_RING,
        "kappa": KAPPA,
        "sigma": SIGMA,
        "tau_prey": 0.0,
        "tau_pred": TAU_PRED,
        "conditions": list(CONDITIONS),
        "arms": {
            name: {
                "kappa_e": arm["kappa_e"],
                "kappa_h": arm["kappa_h"],
                "kappa_p": arm["kappa_p"],
                "ratio": arm_ratio(arm),
                "results": arm_results[name],
                "ladder": arm_ladders[name],
                "claims": {k: (bool(v[0]), v[1])
                           for k, v in claims[name].items()},
            }
            for name, arm in ARMS.items()
        },
        "R8": (bool(r8_passed), r8_detail),
    }
    with open("results_ratio_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_ratio_data.json")
    return claims


if __name__ == "__main__":
    main()
