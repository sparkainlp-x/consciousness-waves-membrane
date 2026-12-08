# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the sustained-jump eureka experiment (v0.2.0).

Plain asserts, runnable as `python3 tests_sustained.py`
(no pytest needed) or under pytest. The smoke tests run the real
experiment drivers on one seed and check structure, not values.
"""

from sustained import (
    exp5h, exp5r, measure_levels_plv, measure_rings_q_plv,
    sustained_events,
)
from waves import System


def test_sustained_events_clean_jump():
    # one clean sustained jump at k=6: +0.15, stays up
    qs = [0.20] * 6 + [0.35, 0.36, 0.35, 0.37, 0.36, 0.35,
                       0.36, 0.35, 0.36, 0.35, 0.36, 0.35]
    ev = sustained_events(qs)
    assert len(ev) == 1 and ev[0]["k"] == 6, ev
    assert abs(ev[0]["dQ"] - 0.15) < 1e-12
    assert abs(ev[0]["pre_mean"] - 0.20) < 1e-12


def test_sustained_events_transient_spike():
    # a spike that falls back within 5 steps is NOT sustained
    qs = [0.20] * 6 + [0.35, 0.21, 0.20, 0.21, 0.20, 0.21,
                       0.20, 0.21, 0.20, 0.21, 0.20, 0.21]
    assert sustained_events(qs) == []


def test_sustained_events_gradual_rise():
    # a gradual rise (0.004/step) has no sustained jump
    qs = [0.02 + 0.004 * k for k in range(97)]
    assert sustained_events(qs) == []


def test_sustained_events_early_and_late():
    # a jump at k=3 has too little pre-history: not counted
    qs = [0.20, 0.20, 0.20, 0.35] + [0.36] * 12
    assert sustained_events(qs) == []
    # a jump at k=5 with only 4 followers cannot be confirmed
    qs = [0.20] * 5 + [0.35, 0.36, 0.35, 0.36, 0.35]
    assert sustained_events(qs) == []
    # the same jump with 5 followers IS confirmed
    qs = [0.20] * 5 + [0.35, 0.36, 0.35, 0.36, 0.35, 0.36]
    ev = sustained_events(qs)
    assert len(ev) == 1 and ev[0]["k"] == 5, ev


def test_sustained_events_boundary():
    # exactly 0.10 counts (>=); 0.09 does not. Values chosen so the
    # float arithmetic is exact at the boundary (0.1 - 0.0 == 0.1;
    # note 0.30 - 0.20 is 0.09999999999999998 in float, so decimal
    # pairs like that do NOT sit on the boundary).
    qs = [0.0] * 6 + [0.1, 0.11, 0.1, 0.11, 0.1, 0.11,
                      0.1, 0.11, 0.1, 0.11, 0.1, 0.11]
    assert len(sustained_events(qs)) == 1
    qs = [0.0] * 6 + [0.09, 0.11, 0.09, 0.11, 0.09, 0.11,
                      0.09, 0.11, 0.09, 0.11, 0.09, 0.11]
    assert sustained_events(qs) == []


def test_sustained_events_dip_before_jump():
    # Q[k-1] dips below the pre-mean, so Q[k] itself is NOT
    # >= pre_mean + 0.10 even though dQ >= 0.10: not sustained
    qs = [0.20, 0.20, 0.20, 0.20, 0.20, 0.14, 0.24, 0.31, 0.30,
          0.31, 0.30, 0.31, 0.30, 0.31, 0.30, 0.31]
    # dQ at k=6 is 0.10, but pre_mean = mean(Q[1..5]) = 0.188, so
    # Q[6]=0.24 < pre_mean + 0.10 = 0.288: not sustained
    assert sustained_events(qs) == []


def test_measure_rings_q_plv_smoke():
    sysm = System(groups=[(8, 0.02), (8, -0.02)], kappa_p=0.0, seed=7)
    sysm.run(50)
    m = measure_rings_q_plv(sysm, 50)
    assert 0.0 <= m["r_all"] <= 1.0
    assert 0.0 <= m["S_err_all"] <= 1.0
    assert -1.0 <= m["D_all"] <= 1.0
    assert 0.0 <= m["PLV"] <= 1.0


def test_measure_levels_plv_smoke():
    sysm = System(groups=[(8, 0.02), (8, -0.02)], kappa_p=0.0, seed=7)
    sysm.run(50)
    out, plv = measure_levels_plv(sysm, [[0], [1]], 50)
    assert len(out) == 2
    for o in out:
        assert 0.0 <= o["r"] <= 1.0
        assert 0.0 <= o["S_err"] <= 1.0
    assert 0.0 <= plv <= 1.0


def test_exp5r_smoke():
    # M=(4, 24) only: exercises the driver without the slow M=96.
    out = exp5r(7, frame_on=True, order="zip", m_values=(4, 24))
    assert set(out.keys()) == {4, 24}
    for m, res in out.items():
        assert len(res["Q"]) == m + 1
        assert len(res["PLV"]) == m + 1
        assert len(res["D_all"]) == m + 1
        assert res["events"] == sustained_events(res["Q"])
        for ev in res["events"]:
            assert 5 <= ev["k"] <= m - 5
    # M=4 cannot have a sustained jump by construction (5 points)
    assert out[4]["events"] == []


def test_exp5h_smoke():
    out = exp5h(7, wiring="superposition", frame="per-half")
    assert len(out["L2"]["Q"]) == 25
    assert len(out["L3"]["Q"]) == 25
    assert len(out["PLV_series"]) == 25
    assert 0.0 <= out["PLV"] <= 1.0
    for lv in ("L2", "L3"):
        assert out[lv]["events"] == sustained_events(out[lv]["Q"])
        for ev in out[lv]["events"]:
            assert 5 <= ev["k"] <= 19


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
