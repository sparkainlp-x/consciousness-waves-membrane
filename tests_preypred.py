# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the prey-and-predator experiment (v0.5.0).

Plain asserts, runnable as `python3 tests_preypred.py`
(no pytest needed) or under pytest. Verdict tests use
synthetic measure dicts (no simulation). The smoke test runs
the real driver on frozen seed 7 only and asserts RANGES
only — no value the prereg's bars depend on.
"""

import json
import math
import random

from preypred import (
    PreyPredSystem, chase_cycle, coupling_totals, exp_preypred,
    measure_preypred, verdicts_preypred,
)
from waves import DELTA, KAPPA, KAPPA_P, MEASURE, SEEDS, SIGMA, System

# Frozen v0.4.0 value (results_opposing_data.json): OFF
# condition, seed 7, sigma 0.30, group 0 (ring +DELTA).
FROZEN_V040_OFF_D0 = 0.3843339208622494


def _build(ke=0.15, kh=0.15, seed=7, sigma=SIGMA, groups=None):
    if groups is None:
        groups = [(48, 0.0), (48, 0.0)]
    return PreyPredSystem(groups, kappa_e=ke, kappa_h=kh,
                          kappa_p=KAPPA_P, sigma=sigma, seed=seed)


def test_couplings_off_reproduce_system():
    # With kappa_e = kappa_h = 0 the cross terms vanish, so
    # the subclass must reproduce waves.System bit-for-bit
    # (same seed, same groups).
    groups = [(48, 0.0), (48, 0.0)]
    base = System(groups, kappa_f=0.00, kappa_p=KAPPA_P, sigma=SIGMA,
                  seed=7, frame_scope="per-group")
    pp = PreyPredSystem(groups, kappa_e=0.0, kappa_h=0.0,
                        kappa_p=KAPPA_P, sigma=SIGMA, seed=7)
    base.run(50)
    pp.run(50)
    for g in range(2):
        assert base.err[g] == pp.err[g]


def test_both_off_matches_frozen_v040():
    # Regression gate: with both couplings off and the v0.4.0
    # groups (+/-DELTA), group 0's D must reproduce the frozen
    # v0.4.0 OFF value for seed 7, sigma 0.30, within 1e-12.
    sysm = PreyPredSystem(
        [(48, DELTA), (48, -DELTA)], kappa_e=0.0, kappa_h=0.0,
        kappa_p=KAPPA_P, sigma=SIGMA, seed=7)
    sysm.run(500)
    m = measure_preypred(sysm, 1500)
    assert abs(m["D"][0] - FROZEN_V040_OFF_D0) < 1e-12, m["D"][0]
    # Cross-check against the data file itself (not just the
    # hardcoded constant).
    with open("results_opposing_data.json") as fh:
        data = json.load(fh)
    filed = data["results"]["OFF"][0][6]["D"][0]
    assert abs(filed - FROZEN_V040_OFF_D0) < 1e-12


def test_coupling_totals():
    # Per-oscillator total: 0.30 ring + the ring's cross
    # coupling. both: prey 0.45, predator 0.45. evasion:
    # prey 0.45, predator 0.30. pursuit: prey 0.30,
    # predator 0.45. none: 0.30 both.
    for cond, (ke, kh) in (("both", (0.15, 0.15)),
                           ("evasion", (0.15, 0.0)),
                           ("pursuit", (0.0, 0.15)),
                           ("none", (0.0, 0.0))):
        lo, hi = coupling_totals(_build(ke, kh))
        assert abs(lo - (0.30 + min(ke, kh))) < 1e-12, (cond, lo)
        assert abs(hi - (0.30 + max(ke, kh))) < 1e-12, (cond, hi)


def test_evasion_repels_and_pursuit_attracts():
    # Deterministic synthetic check (sigma = 0, delta = 0,
    # no ring coupling, no anchor): the cross term alone.
    # Prey at e = +0.1 with the predator's mean phase at 0
    # must move AWAY from 0 (error grows); a predator at
    # e = -0.1 with the prey's mean phase at 0 must move
    # TOWARD 0 (error grows toward 0, i.e. increases).
    sysm = PreyPredSystem(
        [(48, 0.0), (48, 0.0)], kappa_e=0.15, kappa_h=0.15,
        kappa_p=0.00, sigma=0.00, seed=7, kappa=0.00,
        sigma_omega=0.0)
    sysm.err[0] = [0.1] * 48
    sysm.err[1] = [0.0] * 48
    sysm.step()
    assert all(e > 0.1 for e in sysm.err[0]), sysm.err[0][:3]
    # Predator: prey mean phase 0, predator at -0.1 -> moves up.
    sysm.err[0] = [0.0] * 48
    sysm.err[1] = [-0.1] * 48
    sysm.step()
    assert all(e > -0.1 for e in sysm.err[1]), sysm.err[1][:3]
    # And the reverse sign: a prey at e = -0.1 flees downward.
    sysm.err[0] = [-0.1] * 48
    sysm.err[1] = [0.0] * 48
    sysm.step()
    assert all(e < -0.1 for e in sysm.err[0]), sysm.err[0][:3]


def test_chase_cycle_definitions():
    # Constant Delta (collapsed chase): no variance -> (0, None, None).
    assert chase_cycle([0.5] * 1500) == (0.0, None, None)
    # Perfectly periodic Delta, period 50 ticks: cos Delta has
    # period 50, autocorrelation peaks at lag 50. The peak is
    # (n - tau)/n = 1450/1500 = 0.9667, not 1.0, because the
    # numerator sums n - tau terms against a denominator of n
    # terms (finite-window edge effect, documented in the
    # prereg).
    series = [(2.0 * math.pi * t / 50.0) for t in range(1500)]
    amp, period, dip = chase_cycle(series)
    assert period == 50, period
    # rho(tau) ~ cos(2*pi*tau/50): first <= 0 at tau = 13
    # (quarter-period), minimum at tau = 25 (half-period).
    assert dip == 13, dip
    assert abs(amp - 1450.0 / 1500.0) < 1e-9, amp
    # White-noise Delta: no local maximum of any size (the
    # autocorrelation is sampling noise ~ 1/sqrt(1500)).
    rng = random.Random(3)
    noisy = [rng.uniform(-math.pi, math.pi) for _ in range(1500)]
    amp, _period, _dip = chase_cycle(noisy)
    assert amp < 0.20, amp
    # Slowly wandering Delta (random walk, small steps):
    # mimics the no-coupling control's wandering Delta. Its
    # autocorrelation decays monotonically from 1.0 and never
    # goes negative inside the window, so the naive
    # first-local-max rule would misread a sampling wiggle as
    # a cycle (pilot: 0.41 at lag 28, seed 7). Under the dip
    # rule it returns no peak.
    rng = random.Random(11)
    drift = [0.0]
    for _ in range(1499):
        drift.append(drift[-1] + rng.gauss(0.0, 0.02))
    amp, period, dip = chase_cycle(drift)
    # No positive peak follows the dip (here dip = 340): the
    # autocorrelation decays to zero and stays there. What
    # matters is amp == 0.0 and period is None.
    assert amp == 0.0 and period is None, (amp, period, dip)


def _fake_measure(d_prey=0.7, d_pred=0.7, t=0.0, amp=0.0,
                  period=None):
    return {"D": [d_prey, d_pred], "r": [0.9, 0.9], "T": t,
            "E": 1.0 - t, "abs_delta": 1.0, "chase_amp": amp,
            "chase_period": period, "delta_series": [],
            "ticks": 1500}


def _fake_results(both, evasion, pursuit, none):
    return {c: [dict(m) for _ in range(3)]
            for c, m in (("both", both), ("evasion", evasion),
                         ("pursuit", pursuit), ("none", none))}


def _fake_ladder(l0, l1, l2, l3, l4):
    return [{"L0": l0, "L1": l1, "L2": l2, "L3": l3, "L4": l4}
            for _ in range(3)]


def test_verdicts_all_pass_case():
    # Evasion sustains D_prey (+0.08), pursuit raises T
    # (+0.40), a clean chase cycle (amp 0.50, control 0.02),
    # a rising ladder (+0.05 each step), pursuit costs D_pred
    # (-0.05), no extinction.
    both = _fake_measure(d_prey=0.70, d_pred=0.65, t=0.30,
                         amp=0.50, period=120)
    evasion = _fake_measure(d_prey=0.68, d_pred=0.75, t=-0.10,
                            amp=0.10)
    pursuit = _fake_measure(d_prey=0.62, d_pred=0.60, t=0.20,
                            amp=0.10)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.00,
                         amp=0.02)
    ladder = _fake_ladder(0.70, 0.76, 0.82, 0.88, 0.94)
    claims = verdicts_preypred(
        _fake_results(both, evasion, pursuit, none), ladder)
    assert set(claims) == {"R1", "R2", "R3", "R4", "R5", "R6"}
    for name in ("R1", "R2", "R3", "R4", "R5", "R6"):
        assert claims[name][0] is True, name


def test_verdicts_falsifier_case():
    # The prey is pulled off its pattern by fleeing (ladder
    # breaks at L2->L3), no chase cycle, pursuit does not
    # raise T, and the predator catches the prey (D_prey
    # collapses below 0.50): R1/R2/R3/R4/R6 fail, R5 passes
    # (pursuit still costs D_pred).
    both = _fake_measure(d_prey=0.40, d_pred=0.60, t=0.05,
                         amp=0.05, period=None)
    evasion = _fake_measure(d_prey=0.65, d_pred=0.75, t=0.00,
                            amp=0.05)
    pursuit = _fake_measure(d_prey=0.38, d_pred=0.62, t=0.10,
                            amp=0.05)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.00,
                         amp=0.02)
    ladder = _fake_ladder(0.74, 0.85, 0.65, 0.40, 0.60)
    claims = verdicts_preypred(
        _fake_results(both, evasion, pursuit, none), ladder)
    assert claims["R1"][0] is False
    assert claims["R2"][0] is False
    assert claims["R3"][0] is False
    assert claims["R4"][0] is False
    assert claims["R5"][0] is True
    assert claims["R6"][0] is False


def test_exp_preypred_smoke_seed7():
    # Frozen seed 7 only, RANGES only.
    res = exp_preypred(7)
    for cond in ("both", "evasion", "pursuit", "none"):
        m = res[cond]
        assert m["ticks"] == 1500
        assert -1.0 <= m["D"][0] <= 1.0
        assert -1.0 <= m["D"][1] <= 1.0
        assert 0.0 <= m["r"][0] <= 1.0
        assert 0.0 <= m["r"][1] <= 1.0
        assert -1.0 <= m["T"] <= 1.0
        assert 0.0 <= m["E"] <= 2.0
        assert 0.0 <= m["chase_amp"] <= 1.0
        assert len(m["delta_series"]) == 1500


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
