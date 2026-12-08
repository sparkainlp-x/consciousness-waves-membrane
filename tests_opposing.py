# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the opposing-frame experiment (v0.4.0).

Plain asserts, runnable as `python3 tests_opposing.py`
(no pytest needed) or under pytest. Verdict tests use synthetic
measure dicts (no simulation). The one smoke test runs the real
driver on frozen seed 7 only, at one sigma, and asserts RANGES
only — no value the prereg's bars depend on.
"""

import math
import random

from opposing import (
    OpposingSystem, coupling_totals, exp_opposing, measure_opposing,
    r2_of, verdicts_opposing,
)
from waves import DELTA, KAPPA_F_ON, KAPPA_P, SIGMA, SEEDS, System


def _build(condition, seed=7, sigma=SIGMA):
    """Build the OpposingSystem for one condition (no run)."""
    if condition == "OFF":
        return OpposingSystem(
            [(48, DELTA), (48, -DELTA)], frame_sign=(1, 1),
            kappa_f=0.00, kappa_p=KAPPA_P, sigma=sigma, seed=seed)
    if condition == "CON":
        return OpposingSystem(
            [(48, DELTA), (48, -DELTA)], frame_sign=(1, 1),
            kappa_f=KAPPA_F_ON, kappa_p=KAPPA_P, sigma=sigma, seed=seed)
    return OpposingSystem(
        [(48, DELTA), (48, -DELTA)], frame_sign=(1, -1),
        kappa_f=KAPPA_F_ON, kappa_p=KAPPA_P, sigma=sigma, seed=seed)


def test_kappa_f_zero_reproduces_system():
    # With kappa_f = 0 the frame term vanishes, so the subclass
    # must reproduce waves.System bit-for-bit (same seed).
    groups = [(48, DELTA), (48, -DELTA)]
    base = System(groups, kappa_f=0.00, kappa_p=KAPPA_P, sigma=SIGMA,
                  seed=7, frame_scope="per-group")
    opp = OpposingSystem(groups, frame_sign=(1, -1), kappa_f=0.00,
                         kappa_p=KAPPA_P, sigma=SIGMA, seed=7)
    base.run(50)
    opp.run(50)
    for g in range(2):
        assert base.err[g] == opp.err[g]


def test_coupling_totals_matched():
    # Distribution check (min and max), not just the max:
    # 0.30 ring + 0.15 frame = 0.45 in OPP/CON, 0.30 in OFF.
    for cond, expect in (("OPP", 0.45), ("CON", 0.45), ("OFF", 0.30)):
        lo, hi = coupling_totals(_build(cond))
        assert abs(lo - expect) < 1e-12, (cond, lo)
        assert abs(hi - expect) < 1e-12, (cond, hi)


def test_r2_definition():
    # Perfect antiphase two-faction state -> R2 ~ 1.
    assert r2_of([0.0] * 48 + [math.pi] * 48) > 0.999
    # Perfect in-phase state -> R2 ~ 1 TOO: R2 cannot distinguish
    # antiphase from in-phase on its own (hence r_all co-primary).
    assert r2_of([0.0] * 96) > 0.999
    # Half at 0, half at pi/2 -> e^{2i theta} = +1 and -1 -> R2 ~ 0.
    assert r2_of([0.0] * 48 + [math.pi / 2.0] * 48) < 1e-9
    # Uniform random phases -> R2 near the disorder floor.
    rng = random.Random(1)
    phases = [rng.uniform(-math.pi, math.pi) for _ in range(96)]
    assert r2_of(phases) < 0.3


def test_frame_sign_identity_A():
    # Group A does not depend on group B at all (no cross-edge;
    # A's frame is A's own mean), so D_A and r_A must be
    # identical in OPP and CON for the same seed and sigma.
    con = _build("CON")
    opp = _build("OPP")
    con.run(50)
    opp.run(50)
    mc = measure_opposing(con, 50, frame_sign_b=1)
    mo = measure_opposing(opp, 50, frame_sign_b=-1)
    assert abs(mc["D"][0] - mo["D"][0]) < 1e-12
    assert abs(mc["r"][0] - mo["r"][0]) < 1e-12
    # ... while B differs (opposite frame sign).
    assert abs(mc["D"][1] - mo["D"][1]) > 0.05


def _fake_measure(d_a=0.8, d_b=0.8, r_a=0.9, r_b=0.9, r_all=0.9,
                  r2=0.9, disp=0.0003):
    return {"D": [d_a, d_b], "D_all": (d_a + d_b) / 2.0,
            "r": [r_a, r_b], "r_all": r_all, "R2": r2, "disp": disp,
            "disp_group": [disp, disp], "align_B": 0.9,
            "Phi_A_cos": 0.8, "ticks": 1500}


def _fake_results(opp, con, off):
    return {c: [[dict(m) for _ in range(13)] for _ in SEEDS]
            for c, m in (("OPP", opp), ("CON", con), ("OFF", off))}


def test_verdicts_all_pass_case():
    # Opposition sustains everything: D target-relative 0.8 vs
    # 0.8, R2 0.9, entrainment held, no falsifier.
    opp = _fake_measure(d_a=0.8, d_b=-0.8, r_all=0.1, r2=0.9)
    con = _fake_measure(d_a=0.8, d_b=0.8, r_all=0.9, r2=0.9)
    off = _fake_measure(d_a=0.5, d_b=0.5, r_all=0.4, r2=0.2)
    claims = verdicts_opposing(_fake_results(opp, con, off))
    assert set(claims) == {"O1", "O1b", "O2", "O2b", "O3", "O4",
                           "O5", "O6", "O7"}
    assert claims["O1"][0] is True
    assert claims["O1b"][0] is True
    assert claims["O2"][0] is True
    assert claims["O2b"][0] is True
    assert claims["O3"][0] is True
    assert claims["O4"][0] is False  # falsifier must NOT fire
    assert claims["O5"][0] is True
    assert claims["O6"][0] is True
    assert claims["O7"][0] is True


def test_verdicts_falsifier_case():
    # Opposition destroys D (0.55 vs 0.8) with no antiphase order
    # (R2 0.3): the falsifier must FIRE, O1/O1b/O2/O2b must fail.
    opp = _fake_measure(d_a=0.8, d_b=-0.3, r_all=0.1, r2=0.3)
    con = _fake_measure(d_a=0.8, d_b=0.8, r_all=0.9, r2=0.9)
    off = _fake_measure(d_a=0.5, d_b=0.5, r_all=0.4, r2=0.2)
    claims = verdicts_opposing(_fake_results(opp, con, off))
    assert claims["O1"][0] is False
    assert claims["O1b"][0] is False
    assert claims["O2"][0] is False
    assert claims["O2b"][0] is False
    assert claims["O4"][0] is True  # falsifier FIRED
    assert claims["O5"][0] is True
    assert claims["O6"][0] is True


def test_verdicts_intermediate_case():
    # The shape the design probe suggests: D reduced (0.58 vs
    # 0.67) but not collapsed, R2 = consensus (0.68) and above
    # OFF — O1/O2 fail, O2b passes, O4 does NOT fire.
    opp = _fake_measure(d_a=0.6, d_b=-0.56, r_a=0.92, r_b=0.91,
                        r_all=0.05, r2=0.68)
    con = _fake_measure(d_a=0.6, d_b=0.74, r_a=0.92, r_b=0.92,
                        r_all=0.91, r2=0.68)
    off = _fake_measure(d_a=0.38, d_b=0.52, r_a=0.69, r_b=0.69,
                        r_all=0.47, r2=0.14, disp=0.0057)
    claims = verdicts_opposing(_fake_results(opp, con, off))
    assert claims["O1"][0] is False
    assert claims["O1b"][0] is False
    assert claims["O2"][0] is False
    assert claims["O2b"][0] is True
    assert claims["O3"][0] is True
    assert claims["O4"][0] is False  # not a collapse, no falsifier
    assert claims["O5"][0] is True
    assert claims["O6"][0] is True
    assert claims["O7"][0] is True


def test_exp_opposing_smoke_seed7():
    # Frozen seed 7 only, one sigma, RANGES only.
    m = exp_opposing(7, "OPP", 0.30)
    assert m["ticks"] == 1500
    assert -1.0 <= m["D"][0] <= 1.0 and -1.0 <= m["D"][1] <= 1.0
    assert -1.0 <= m["D_all"] <= 1.0
    assert 0.0 <= m["r"][0] <= 1.0 and 0.0 <= m["r"][1] <= 1.0
    assert 0.0 <= m["r_all"] <= 1.0
    assert 0.0 <= m["R2"] <= 1.0
    assert m["disp"] >= 0.0
    assert m["align_B"] is not None
    assert -1.0 <= m["align_B"] <= 1.0
    assert -1.0 <= m["Phi_A_cos"] <= 1.0


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
