# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the superposition-without-fan-out experiment (v0.3.0).

Plain asserts, runnable as `python3 tests_nofanout.py`
(no pytest needed) or under pytest. The smoke/regression tests
run the real experiment driver on one seed and check structure
and v0.2.0 reproduction, not new values.
"""

import json

from nofanout import (
    build_cell, classify_locking_jump, cross_group_edges, exp6h,
    locking_stage,
)
from sustained import sustained_events
from waves import KAPPA


def test_locking_stage_found_at_zero():
    # PLV >= 0.80 from the start: locking stage 0
    plv = [0.85] * 25
    assert locking_stage(plv) == 0


def test_locking_stage_never():
    # PLV never reaches 0.80: no locking stage
    plv = [0.50] * 25
    assert locking_stage(plv) is None


def test_locking_stage_late_rise():
    # PLV rises at stage 10 and stays: locking stage 10
    plv = [0.50] * 10 + [0.90] * 15
    assert locking_stage(plv) == 10


def test_locking_stage_run_too_short():
    # a run of 4 stages >= 0.80, then a dip, then a run of 5:
    # only the 5-run counts (locking stage 11, not 6)
    plv = [0.50] * 6 + [0.90] * 4 + [0.50] + [0.90] * 14
    assert locking_stage(plv) == 11
    # a run of 4 at the very end cannot confirm 5 stages
    plv = [0.50] * 21 + [0.90] * 4
    assert locking_stage(plv) is None


def test_locking_stage_boundary():
    # exactly 5 stages >= 0.80 at the very end (stages 20..24)
    plv = [0.50] * 20 + [0.90] * 5
    assert locking_stage(plv) == 20
    # 4 stages at the end is not enough
    plv = [0.50] * 21 + [0.90] * 4
    assert locking_stage(plv) is None


def test_classify_locking_jump():
    assert classify_locking_jump(None, None) == "neither"
    assert classify_locking_jump(3, None) == "locking only"
    assert classify_locking_jump(None, 7) == "jump only"
    assert classify_locking_jump(2, 9) == "locking first"
    assert classify_locking_jump(9, 2) == "jump first"
    assert classify_locking_jump(5, 6) == "coincident"
    assert classify_locking_jump(6, 5) == "coincident"
    # exactly 3 stages apart counts as locking/jump first (<= k*-3)
    assert classify_locking_jump(2, 5) == "locking first"
    assert classify_locking_jump(5, 2) == "jump first"
    # 2 stages apart is coincident, not first
    assert classify_locking_jump(3, 5) == "coincident"


def test_no_fanout_structure():
    # No adjacency entry crosses between the L2 groups {0, 1} and
    # the L3 groups {2, 3} in either wiring: the fan-out is gone.
    for wiring in ("superposition", "fixed"):
        for frame in ("per-half", "global"):
            sysm = build_cell(7, wiring, frame)
            assert cross_group_edges(sysm) == 0, (wiring, frame)
    # Per-interior-oscillator coupling total is 3*kappa in BOTH
    # wirings: fixed 3 x kappa; superposition 3 x 0.5*kappa +
    # 6 x 0.25*kappa. Find an interior vertex of the R=1 patch
    # (3 first neighbours, 6 second neighbours) in group 0.
    for wiring, expect_w1, expect_w2 in (
            ("fixed", 3, 0), ("superposition", 3, 6)):
        sysm = build_cell(7, wiring, "per-half")
        found = False
        for i, nbrs in enumerate(sysm.adj[0]):
            w1 = sum(1 for (_g, _j, k) in nbrs
                     if abs(k - 0.5 * KAPPA) < 1e-12
                     or abs(k - KAPPA) < 1e-12)
            w2 = sum(1 for (_g, _j, k) in nbrs
                     if abs(k - 0.25 * KAPPA) < 1e-12)
            total = sum(k for (_g, _j, k) in nbrs)
            if w1 == expect_w1 and w2 == expect_w2:
                assert abs(total - 3.0 * KAPPA) < 1e-12, (
                    wiring, i, total)
                found = True
                break
        assert found, f"no interior vertex found for {wiring}"


def test_exp6h_smoke():
    out = exp6h(7, wiring="superposition", frame="per-half")
    assert len(out["L2"]["Q"]) == 25
    assert len(out["L3"]["Q"]) == 25
    assert len(out["PLV_series"]) == 25
    assert 0.0 <= out["PLV"] <= 1.0
    assert out["locking_stage"] is None or 0 <= out["locking_stage"] <= 20
    for lv in ("L2", "L3"):
        assert out[lv]["events"] == sustained_events(out[lv]["Q"])
        for ev in out[lv]["events"]:
            assert 5 <= ev["k"] <= 19
        assert out[lv]["lock_class"] in (
            "neither", "locking only", "jump only", "locking first",
            "coincident", "jump first")
        assert out[lv]["jump_stage"] == (
            out[lv]["events"][0]["k"] if out[lv]["events"] else None)


def test_fp_replicates_v020():
    # The (F,P) setup is bit-identical to v0.2.0's exp5h, so the
    # seed-21 trajectory must reproduce exactly. This proves the
    # nofanout cell construction mirrors exp5h faithfully.
    with open("results_sustained_data.json") as fh:
        data = json.load(fh)
    ref = data["e5h"]["fixed|per-half"][1]  # seed 21
    out = exp6h(21, wiring="fixed", frame="per-half")
    for lv in ("L2", "L3"):
        q_ref = ref[lv]["Q"]
        q_new = out[lv]["Q"]
        assert len(q_new) == len(q_ref) == 25
        for a, b in zip(q_new, q_ref):
            assert abs(a - b) < 1e-12, (lv, a, b)
        ev_ref = [e["k"] for e in ref[lv]["events"]]
        ev_new = [e["k"] for e in out[lv]["events"]]
        assert ev_new == ev_ref, (lv, ev_new, ev_ref)
    # v0.2.0's one genuine merge must reproduce: seed 21, L3, k=5
    assert out["L3"]["events"] and out["L3"]["events"][0]["k"] == 5
    plv = out["L3"]["PLV"]
    assert plv[4] < 0.80 and plv[10] >= 0.80


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
