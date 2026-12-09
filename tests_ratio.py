# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the ratio experiment (v0.7.0).

Plain asserts, runnable as `python3 tests_ratio.py`
(no pytest needed) or under pytest. Verdict tests use
synthetic measure dicts (no simulation). The smoke test
runs the real driver on frozen seed 7 only and asserts
RANGES only — no value the prereg's bars depend on, and
no exact both-on value (the both-on condition is chaotic
across interpreters; see prereg_v0.7.0.md).
"""

import json
import math

from anchors import (
    DistinctAnchorSystem, TAU_PRED, exp_anchors,
    measure_anchors, verdicts_anchors,
)
from preypred import (
    PreyPredSystem, coupling_totals, measure_preypred,
)
from ratio import (
    ARMS, arm_ratio, exp_ladder_ratio, exp_ratio,
    verdicts_ratio,
)
from waves import (
    DELTA, KAPPA, KAPPA_P, MEASURE, SIGMA, TRANSIENT, System, wrap,
)

# Frozen v0.4.0 value (results_opposing_data.json): OFF
# condition, seed 7, sigma 0.30, group 0 (ring +DELTA).
FROZEN_V040_OFF_D0 = 0.3843339208622494


def _build(ke=0.15, kh=0.15, kp=KAPPA_P, seed=7, sigma=SIGMA,
           groups=None, tau_pred=TAU_PRED, **kw):
    if groups is None:
        groups = [(48, 0.0), (48, 0.0)]
    return DistinctAnchorSystem(groups, kappa_e=ke, kappa_h=kh,
                                kappa_p=kp, sigma=sigma,
                                seed=seed, tau_pred=tau_pred, **kw)


def test_ratio_baseline_reproduces_anchors():
    # Gate 1: the ratio module at baseline parameters
    # (kappa_e = kappa_h = 0.15, kappa_p = 0.03) must
    # reproduce v0.6.0 exp_anchors bit-for-bit for seed 7,
    # all four conditions — including both-on, where the
    # dynamics sit at the same fixed point under identical
    # parameters and seeds, so bit-for-bit holds. This gate
    # proves the new driver changes nothing at baseline.
    base = exp_anchors(7)
    new = exp_ratio(7, 0.15, 0.15, 0.03)
    for cond in ("both", "evasion", "pursuit", "none"):
        assert new[cond]["D"] == base[cond]["D"], cond
        assert new[cond]["r"] == base[cond]["r"], cond
        assert new[cond]["T"] == base[cond]["T"], cond
        assert new[cond]["chase_amp"] == base[cond]["chase_amp"], \
            cond
        assert new[cond]["delta_series"] == \
            base[cond]["delta_series"], cond


def test_arm_a_none_reproduces_v060():
    # Gate 2: arm A none condition (couplings off, kappa_p =
    # 0.03) reproduces v0.6.0's none condition for seed 7.
    # Two comparisons, because the filed v0.6.0 data differs
    # by ONE float ulp from a fresh run on this interpreter
    # (D_prey ...337 filed vs ...338 fresh; T likewise) —
    # the filed data was written by the Python 3.12 run and
    # _phasors() uses sum(), which is compensated on 3.12
    # and naive on 3.11. So: (a) bit-for-bit against
    # exp_anchors on THIS interpreter (the same code path,
    # the real "no accidental change" check), and (b)
    # within 1e-12 of the filed v0.6.0 values.
    base = exp_anchors(7)["none"]
    new = exp_ratio(7, 0.05, 0.05, 0.03)["none"]
    assert new["D"] == base["D"]
    assert new["r"] == base["r"]
    assert new["T"] == base["T"]
    assert new["chase_amp"] == base["chase_amp"]
    assert new["delta_series"] == base["delta_series"]
    with open("results_anchors_data.json") as fh:
        filed = json.load(fh)
    filed_none = filed["results"]["none"][0]  # seed 7
    for g in range(2):
        assert abs(new["D"][g] - filed_none["D"][g]) < 1e-12
        assert abs(new["r"][g] - filed_none["r"][g]) < 1e-12
    assert abs(new["T"] - filed_none["T"]) < 1e-12
    assert abs(new["chase_amp"] - filed_none["chase_amp"]) < 1e-6


def test_coupling_totals_per_arm():
    # Gate 3: per-oscillator total: 0.30 ring + the ring's
    # cross coupling. Arm A 0.35 both-on, arm B 0.45
    # both-on (0.30 with both off in both arms).
    for name, (ke, kh) in (("weak", (0.05, 0.05)),
                           ("strong", (0.15, 0.15))):
        for cond, (cke, ckh) in (("both", (ke, kh)),
                                 ("evasion", (ke, 0.0)),
                                 ("pursuit", (0.0, kh)),
                                 ("none", (0.0, 0.0))):
            lo, hi = coupling_totals(_build(cke, ckh,
                                            kp=ARMS[name]["kappa_p"]))
            assert abs(lo - (0.30 + min(cke, ckh))) < 1e-12, \
                (name, cond, lo)
            assert abs(hi - (0.30 + max(cke, ckh))) < 1e-12, \
                (name, cond, hi)


def test_strong_anchor_convergence():
    # Gate 4 (deterministic): with the STRONGER anchor
    # (kappa_p = 0.10, arm B), no ring coupling, no noise,
    # no frequency spread, and no cross-coupling, each ring
    # converges to its own anchor target. After TRANSIENT
    # ticks the predator's own-target D must exceed 0.999
    # and its mean phase must sit within 0.01 of pi/2.
    sysm = _build(ke=0.0, kh=0.0, kp=0.10, seed=7, sigma=0.0,
                  kappa=0.00, sigma_omega=0.0)
    sysm.run(TRANSIENT)
    m = measure_anchors(sysm, MEASURE)
    assert m["D"][1] > 0.999, m["D"][1]
    assert m["D"][0] > 0.999, m["D"][0]
    per, (_gre, _gim) = sysm._phasors()
    phi_pred = math.atan2(per[1][1], per[1][0])
    assert abs(wrap(phi_pred - math.pi / 2)) < 0.01, phi_pred


def test_frozen_v040_off():
    # Gate 5: with tau_pred = 0.0, both couplings off, and
    # the v0.4.0 groups (+/-DELTA), group 0's D reproduces
    # the frozen v0.4.0 OFF value for seed 7, sigma 0.30,
    # within 1e-12 (through the ratio module's system
    # class, DistinctAnchorSystem).
    sysm = DistinctAnchorSystem(
        [(48, DELTA), (48, -DELTA)], kappa_e=0.0, kappa_h=0.0,
        kappa_p=KAPPA_P, sigma=SIGMA, seed=7, tau_pred=0.0)
    sysm.run(500)
    m = measure_preypred(sysm, 1500)
    assert abs(m["D"][0] - FROZEN_V040_OFF_D0) < 1e-12, m["D"][0]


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


def _fake_arm_all_pass():
    both = _fake_measure(d_prey=0.70, d_pred=0.65, t=0.30,
                         amp=0.50, period=120)
    evasion = _fake_measure(d_prey=0.68, d_pred=0.75, t=-0.10,
                            amp=0.10)
    pursuit = _fake_measure(d_prey=0.62, d_pred=0.60, t=0.20,
                            amp=0.10)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.00,
                         amp=0.02)
    return (_fake_results(both, evasion, pursuit, none),
            _fake_ladder(0.70, 0.76, 0.82, 0.88, 0.94))


def _fake_arm_falsifier():
    both = _fake_measure(d_prey=0.40, d_pred=0.60, t=0.05,
                         amp=0.05, period=None)
    evasion = _fake_measure(d_prey=0.65, d_pred=0.75, t=0.00,
                            amp=0.05)
    pursuit = _fake_measure(d_prey=0.38, d_pred=0.62, t=0.10,
                            amp=0.05)
    none = _fake_measure(d_prey=0.70, d_pred=0.70, t=0.50,
                         amp=0.02)
    return (_fake_results(both, evasion, pursuit, none),
            _fake_ladder(0.74, 0.85, 0.65, 0.40, 0.60))


def test_verdicts_all_pass_case():
    # Synthetic all-pass arm: R1-R7 all pass (same shape as
    # v0.6.0's all-pass case, through verdicts_anchors).
    res, lad = _fake_arm_all_pass()
    claims = verdicts_anchors(res, lad)
    assert set(claims) == {"R1", "R2", "R3", "R4", "R5", "R6",
                           "R7"}
    for name in ("R1", "R2", "R3", "R4", "R5", "R6", "R7"):
        assert claims[name][0] is True, name


def test_verdicts_falsifier_case():
    # Synthetic falsifier arm: R1/R2/R3/R4/R6/R7 fail, R5
    # passes (same shape as v0.6.0's falsifier case).
    res, lad = _fake_arm_falsifier()
    claims = verdicts_anchors(res, lad)
    assert claims["R1"][0] is False
    assert claims["R2"][0] is False
    assert claims["R3"][0] is False
    assert claims["R4"][0] is False
    assert claims["R5"][0] is True
    assert claims["R6"][0] is False
    assert claims["R7"][0] is False


def test_verdicts_r8_one_side():
    # R8 passes when exactly one arm's synthetic R6 passes
    # (here the WEAK arm passes, the STRONG arm fails).
    res_pass, lad_pass = _fake_arm_all_pass()
    res_fail, lad_fail = _fake_arm_falsifier()
    claims = verdicts_ratio(
        {"weak": res_pass, "strong": res_fail},
        {"weak": lad_pass, "strong": lad_fail})
    assert claims["weak"]["R6"][0] is True
    assert claims["strong"]["R6"][0] is False
    assert claims["R8"][0] is True
    assert "WEAK" in claims["R8"][1]


def test_verdicts_r8_neither():
    # R8 fails when neither arm's synthetic R6 passes.
    res_fail, lad_fail = _fake_arm_falsifier()
    claims = verdicts_ratio(
        {"weak": res_fail, "strong": res_fail},
        {"weak": lad_fail, "strong": lad_fail})
    assert claims["weak"]["R6"][0] is False
    assert claims["strong"]["R6"][0] is False
    assert claims["R8"][0] is False
    assert "deeper" in claims["R8"][1]


def test_verdicts_r8_both():
    # R8 passes when both arms' synthetic R6 pass.
    res_pass, lad_pass = _fake_arm_all_pass()
    claims = verdicts_ratio(
        {"weak": res_pass, "strong": res_pass},
        {"weak": lad_pass, "strong": lad_pass})
    assert claims["R8"][0] is True
    assert "BOTH" in claims["R8"][1]


def test_ladder_lower_rungs_frozen_across_arms():
    # Frozen design choice: L0-L2 are the membrane's
    # baseline (kappa_p = 0.03), identical across arms.
    # Seed 7 only; bit-for-bit, since the parameters are
    # identical.
    lad_a = exp_ladder_ratio(7, 0.05, 0.05, 0.03)
    lad_b = exp_ladder_ratio(7, 0.15, 0.15, 0.10)
    for lv in ("L0", "L1", "L2"):
        assert lad_a[lv] == lad_b[lv], (lv, lad_a[lv], lad_b[lv])


def test_exp_ratio_smoke_seed7():
    # Frozen seed 7 only, per arm, RANGES only. No exact
    # both-on value is asserted (chaotic across
    # interpreters).
    for name, arm in ARMS.items():
        res = exp_ratio(7, arm["kappa_e"], arm["kappa_h"],
                        arm["kappa_p"])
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
        lad = exp_ladder_ratio(7, arm["kappa_e"], arm["kappa_h"],
                               arm["kappa_p"])
        for lv in ("L0", "L1", "L2", "L3", "L4"):
            assert -1.0 <= lad[lv] <= 1.0, (name, lv)


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
