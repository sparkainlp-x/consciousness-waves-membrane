# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the distinct-anchor experiment (v0.6.0).

Plain asserts, runnable as `python3 tests_anchors.py`
(no pytest needed) or under pytest. Verdict tests use
synthetic measure dicts (no simulation). The smoke test
runs the real driver on frozen seed 7 only and asserts
RANGES only — no value the prereg's bars depend on, and
no exact both-on value (the both-on condition is chaotic
across interpreters; see prereg_v0.6.0.md).
"""

import json
import math

from anchors import (
    DistinctAnchorSystem, R7_BAR, TAU_PRED, exp_anchors,
    measure_anchors, own_target_d, verdicts_anchors,
)
from preypred import (
    PreyPredSystem, coupling_totals, measure_preypred,
)
from waves import (
    DELTA, KAPPA, KAPPA_P, MEASURE, SIGMA, TRANSIENT, System, wrap,
)

# Frozen v0.4.0 value (results_opposing_data.json): OFF
# condition, seed 7, sigma 0.30, group 0 (ring +DELTA).
FROZEN_V040_OFF_D0 = 0.3843339208622494


def _build(ke=0.15, kh=0.15, seed=7, sigma=SIGMA, groups=None,
           tau_pred=TAU_PRED, **kw):
    if groups is None:
        groups = [(48, 0.0), (48, 0.0)]
    return DistinctAnchorSystem(groups, kappa_e=ke, kappa_h=kh,
                                kappa_p=KAPPA_P, sigma=sigma,
                                seed=seed, tau_pred=tau_pred, **kw)


def test_tau_zero_reproduces_preypred():
    # Gate 1: with tau_pred = 0.0 and kappa_e = kappa_h = 0
    # the subclass must reproduce PreyPredSystem bit-for-bit
    # (same seed, same groups). Couplings OFF, so the dynamics
    # sit at stable fixed points — no chaos, bit-for-bit holds
    # on both interpreters (as in v0.5.0 gate 1).
    groups = [(48, 0.0), (48, 0.0)]
    pp = PreyPredSystem(groups, kappa_e=0.0, kappa_h=0.0,
                        kappa_p=KAPPA_P, sigma=SIGMA, seed=7)
    da = DistinctAnchorSystem(groups, kappa_e=0.0, kappa_h=0.0,
                              kappa_p=KAPPA_P, sigma=SIGMA, seed=7,
                              tau_pred=0.0)
    pp.run(50)
    da.run(50)
    for g in range(2):
        assert pp.err[g] == da.err[g]


def test_anchor_target_convergence():
    # Gate 2 (deterministic): with no ring coupling, no noise,
    # no frequency spread, and no cross-coupling, each ring
    # converges to its own anchor target. After TRANSIENT
    # ticks the predator's own-target D must exceed 0.999 and
    # its mean phase must sit within 0.01 of pi/2. A flipped
    # sign on the pi/2 anchor would converge to -pi/2 and
    # own-target D would be ~ -1 — this gate fails loudly.
    sysm = _build(ke=0.0, kh=0.0, seed=7, sigma=0.0, kappa=0.00,
                  sigma_omega=0.0)
    sysm.run(TRANSIENT)
    m = measure_anchors(sysm, MEASURE)
    assert m["D"][1] > 0.999, m["D"][1]
    assert m["D"][0] > 0.999, m["D"][0]
    per, (_gre, _gim) = sysm._phasors()
    phi_pred = math.atan2(per[1][1], per[1][0])
    assert abs(wrap(phi_pred - math.pi / 2)) < 0.01, phi_pred


def test_anchor_force_direction():
    # Synthetic check of the anchor's sign, no noise, no ring
    # coupling, no cross-coupling: a predator at e = 0.0 (its
    # target is pi/2) must move UP toward pi/2 in one step; a
    # prey at e = 0.5 (its target is 0) must move DOWN toward 0.
    sysm = _build(ke=0.0, kh=0.0, seed=7, sigma=0.0, kappa=0.00,
                  sigma_omega=0.0)
    sysm.err[0] = [0.5] * 48
    sysm.err[1] = [0.0] * 48
    sysm.step()
    assert all(e < 0.5 for e in sysm.err[0]), sysm.err[0][:3]
    assert all(e > 0.0 for e in sysm.err[1]), sysm.err[1][:3]
    # And the reverse: a predator past its target (e = 2.0)
    # must move back DOWN toward pi/2.
    sysm.err[1] = [2.0] * 48
    sysm.step()
    assert all(e < 2.0 for e in sysm.err[1]), sysm.err[1][:3]


def test_measure_own_target_d():
    # The own-target D must read the predator against pi/2,
    # not against 0: with all predator errors exactly at pi/2
    # (and all prey errors at 0), both own-target D's are 1.0
    # while the shared-frame mean cos for the predator is ~0.
    sysm = _build(ke=0.0, kh=0.0, seed=7, sigma=0.0, kappa=0.00,
                  sigma_omega=0.0)
    sysm.err[0] = [0.0] * 48
    sysm.err[1] = [math.pi / 2] * 48
    per, (_gre, _gim) = sysm._phasors()
    d = own_target_d(per, sysm.tau)
    assert abs(d[0] - 1.0) < 1e-12, d
    assert abs(d[1] - 1.0) < 1e-12, d
    # Shared-frame re for the predator is cos(pi/2) ~ 0.
    assert abs(per[1][0]) < 1e-12, per[1][0]
    # And through the real measure path (800 ticks — the
    # chase-cycle rule needs a series of at least 752; with
    # no noise and no coupling the rings stay locked at
    # their targets, so both own-target D's stay ~1.0).
    m = measure_anchors(sysm, 800)
    assert m["D"][0] > 0.999, m["D"]
    assert m["D"][1] > 0.999, m["D"]


def test_coupling_totals():
    # Gate 3: per-oscillator total: 0.30 ring + the ring's
    # cross coupling. The anchor targets change no coupling.
    for cond, (ke, kh) in (("both", (0.15, 0.15)),
                           ("evasion", (0.15, 0.0)),
                           ("pursuit", (0.0, 0.15)),
                           ("none", (0.0, 0.0))):
        lo, hi = coupling_totals(_build(ke, kh))
        assert abs(lo - (0.30 + min(ke, kh))) < 1e-12, (cond, lo)
        assert abs(hi - (0.30 + max(ke, kh))) < 1e-12, (cond, hi)


def test_frozen_v040_off():
    # Gate 4: with tau_pred = 0.0, both couplings off, and the
    # v0.4.0 groups (+/-DELTA), group 0's D reproduces the
    # frozen v0.4.0 OFF value for seed 7, sigma 0.30, within
    # 1e-12. (Group 0's target is 0, so the shared-frame D
    # from measure_preypred is the own-target D.)
    sysm = DistinctAnchorSystem(
        [(48, DELTA), (48, -DELTA)], kappa_e=0.0, kappa_h=0.0,
        kappa_p=KAPPA_P, sigma=SIGMA, seed=7, tau_pred=0.0)
    sysm.run(500)
    m = measure_preypred(sysm, 1500)
    assert abs(m["D"][0] - FROZEN_V040_OFF_D0) < 1e-12, m["D"][0]
    # Cross-check against the data file itself (not just the
    # hardcoded constant).
    with open("results_opposing_data.json") as fh:
        data = json.load(fh)
    filed = data["results"]["OFF"][0][6]["D"][0]
    assert abs(filed - FROZEN_V040_OFF_D0) < 1e-12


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
    # (-0.05), no extinction, and a neutral control (T = 0.00).
    both = _fake_measure(d_prey=0.70, d_pred=0.65, t=0.30,
                         amp=0.50, period=120)
    evasion = _fake_measure(d_prey=0.68, d_pred=0.75, t=-0.10,
                            amp=0.10)
    pursuit = _fake_measure(d_prey=0.62, d_pred=0.60, t=0.20,
                            amp=0.10)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.00,
                         amp=0.02)
    ladder = _fake_ladder(0.70, 0.76, 0.82, 0.88, 0.94)
    claims = verdicts_anchors(
        _fake_results(both, evasion, pursuit, none), ladder)
    assert set(claims) == {"R1", "R2", "R3", "R4", "R5", "R6",
                           "R7"}
    for name in ("R1", "R2", "R3", "R4", "R5", "R6", "R7"):
        assert claims[name][0] is True, name


def test_verdicts_falsifier_case():
    # Same falsifier shape as v0.5.0 (ladder breaks at
    # L2->L3, no chase cycle, pursuit does not raise T,
    # D_prey collapses below 0.50), PLUS a non-neutral
    # control (T = 0.50): R1/R2/R3/R4/R6/R7 fail, R5 passes
    # (pursuit still costs D_pred).
    both = _fake_measure(d_prey=0.40, d_pred=0.60, t=0.05,
                         amp=0.05, period=None)
    evasion = _fake_measure(d_prey=0.65, d_pred=0.75, t=0.00,
                            amp=0.05)
    pursuit = _fake_measure(d_prey=0.38, d_pred=0.62, t=0.10,
                            amp=0.05)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.50,
                         amp=0.02)
    ladder = _fake_ladder(0.74, 0.85, 0.65, 0.40, 0.60)
    claims = verdicts_anchors(
        _fake_results(both, evasion, pursuit, none), ladder)
    assert claims["R1"][0] is False
    assert claims["R2"][0] is False
    assert claims["R3"][0] is False
    assert claims["R4"][0] is False
    assert claims["R5"][0] is True
    assert claims["R6"][0] is False
    assert claims["R7"][0] is False


def test_exp_anchors_smoke_seed7():
    # Frozen seed 7 only, RANGES only. No exact both-on
    # value is asserted (chaotic across interpreters).
    res = exp_anchors(7)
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
