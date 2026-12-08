# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the 10-seed replication (v0.3.1).

Plain asserts, runnable as `python3 tests_replication10.py`
(no pytest needed) or under pytest. Verdict tests use synthetic
exp6h-shaped outputs (no simulation); the one smoke test runs the
real driver on frozen seed 7 only — no fresh seed is measured in
the tests, so nothing here can leak into the frozen run.
"""

from nofanout import classify_locking_jump, exp6h
from replication10 import (
    FRESH_SEEDS, FROZEN_SEEDS, REPLICATION_SEEDS,
    _fraction_with_events, _median_count10, verdicts_replication,
)
from sustained import sustained_events


def _fake_output(events_l2=(), events_l3=(), locking_stage=None,
                 plv_base=0.30, plv_post=0.85):
    """Minimal exp6h-shaped output. events_l2/l3: lists of stages
    k (5..19). The PLV series is flat at plv_base except stages
    k+5 of each event, set to plv_post — so every listed event is
    genuine by the frozen definition (rise >= 0.10, post >= 0.80)
    when plv_base <= 0.70. jump_stage/lock_class are derived the
    same way exp6h derives them."""
    plv = [plv_base] * 25
    for k in list(events_l2) + list(events_l3):
        plv[k + 5] = plv_post
    if events_l2 and events_l3:
        # The sync check reads PLV at stage max(k_L2, k_L3); make
        # the first-event sync stage high, as in a real locking
        # cell. This index is neither a k-1 nor a k+5 for either
        # event (k2=5, k3=6 -> stage 6; pre indices 4,5; post 10,
        # 11), so genuineness is unaffected.
        plv[max(events_l2[0], events_l3[0])] = plv_post
    out = {"PLV_series": list(plv), "PLV": plv,
           "locking_stage": locking_stage,
           "wiring": "superposition", "frame": "per-half",
           "frame_on": True, "order": "zip"}
    for name, evs in (("L2", events_l2), ("L3", events_l3)):
        ev_dicts = [{"k": k, "dQ": 0.11, "pre_mean": 0.0,
                     "follow": [0.11] * 6} for k in evs]
        k_star = evs[0] if evs else None
        out[name] = {
            "Q": [0.0] * 25, "PLV": plv, "events": ev_dicts,
            "event_stage": k_star, "jump_stage": k_star,
            "lock_class": classify_locking_jump(locking_stage,
                                                k_star),
            "max_jump": 0.0,
        }
    return out


def _fake_cells(sp_events, fp_events, locking_sp=None,
                locking_fp=None):
    """Build (sp, fp) lists of fake outputs. sp_events/fp_events:
    per-seed-index dicts {index: (events_l2, events_l3)}.
    locking_sp/fp: per-seed-index locking stages (default None)."""
    sp, fp = [], []
    for i in range(10):
        e2, e3 = sp_events.get(i, ((), ()))
        ls = (locking_sp or {}).get(i)
        sp.append(_fake_output(e2, e3, locking_stage=ls))
        e2, e3 = fp_events.get(i, ((), ()))
        lf = (locking_fp or {}).get(i)
        fp.append(_fake_output(e2, e3, locking_stage=lf))
    return sp, fp


def test_seed_set_frozen():
    assert REPLICATION_SEEDS == (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
    assert FROZEN_SEEDS == (7, 21, 42)
    assert FRESH_SEEDS == (3, 11, 13, 17, 23, 29, 31)
    assert len(set(REPLICATION_SEEDS)) == 10
    assert len(REPLICATION_SEEDS) == 10


def test_fresh_seeds_not_used_before():
    # Fresh seeds must not collide with any seed used anywhere in
    # this package before: the run seeds {7, 21, 42} and the
    # random-order shuffle seed 99.
    used_before = {7, 21, 42, 99}
    assert not (set(FRESH_SEEDS) & used_before)
    assert not (set(FRESH_SEEDS) & set(FROZEN_SEEDS))


def test_median_count10():
    def counts(vals):
        outs = []
        for v in vals:
            outs.append({"L2": {"events": [{}] * v}, "L3": {"events": []}})
        return _median_count10(outs, "L2")
    assert counts([0, 0, 0, 0, 0, 1, 1, 2, 2, 3]) == 0.5
    assert counts([1] * 10) == 1.0
    assert counts([0] * 10) == 0.0


def test_fraction_with_events():
    outs = [_fake_output((5,), ()) if i < 4 else _fake_output()
            for i in range(10)]
    c, seeds = _fraction_with_events(outs, "L2")
    assert c == 4 and seeds == [7, 21, 42, 3]
    c, seeds = _fraction_with_events(outs, "L3")
    assert c == 0 and seeds == []


def test_verdicts_all_pass_case():
    # (S2,P): seeds idx 0,1 (frozen) and 3,4 (fresh) have genuine
    # events at BOTH levels (L2 k=5, L3 k=6, locking at 2);
    # (F,P): seed 21 (idx 1) reproduces L3 k=5, idx 5,6 genuine
    # at L3 k=7. Locking stages agree everywhere.
    sp_ev = {i: ((5,), (6,)) for i in (0, 1, 3, 4)}
    fp_ev = {1: ((), (5,)), 5: ((), (7,)), 6: ((), (7,))}
    lock = {i: 2 for i in (0, 1, 3, 4)}
    lock.update({i: 8 for i in (2, 5, 6, 7, 8, 9)})
    sp, fp = _fake_cells(sp_ev, fp_ev, locking_sp=lock,
                         locking_fp=dict(lock))
    claims = verdicts_replication(sp, fp)
    assert set(claims) == {"R-H1", "R-H4", "R-H6", "R-H7", "R-H8",
                           "R-L1", "R-L2", "R-FLUKE"}
    assert claims["R-H1"][0] is True
    assert claims["R-H4"][0] is True
    assert claims["R-H6"][0] is True
    assert claims["R-H7"][0] is True
    assert claims["R-H8"][0] is True  # median 5 vs 7: earlier
    assert "earlier" in claims["R-H8"][1]
    assert claims["R-L1"][0] is True
    assert claims["R-L2"][0] is True
    assert claims["R-FLUKE"][0] is True  # fresh genuine: idx 3, 4


def test_verdicts_all_fail_case():
    # Nothing anywhere; locking never happens in either cell.
    sp, fp = _fake_cells({}, {})
    claims = verdicts_replication(sp, fp)
    assert claims["R-H1"][0] is False
    assert claims["R-H4"][0] is False
    assert claims["R-H6"][0] is False
    assert claims["R-H7"][0] is False
    assert claims["R-H8"][0] is None  # NOT TESTABLE, both none
    assert claims["R-L1"][0] is False
    assert claims["R-L2"][0] is True  # None == None counts as agree
    assert claims["R-FLUKE"][0] is False


def test_fluke_uses_fresh_only():
    # Only frozen seed 21 (idx 1) is genuine under (S2,P): the
    # rate claim counts it, but the fluke claim must not.
    sp_ev = {1: ((5,), ())}
    sp, fp = _fake_cells(sp_ev, {})
    claims = verdicts_replication(sp, fp)
    assert claims["R-H4"][0] is False  # 1/10 < 3/10
    assert claims["R-FLUKE"][0] is False  # 0/7 fresh genuine
    assert "0/7" in claims["R-FLUKE"][1]


def test_rh8_not_at_all_and_fixed_none():
    # (S2,P) empty, (F,P) has one genuine -> "not at all", FAIL.
    sp, fp = _fake_cells({}, {5: ((), (7,))})
    claims = verdicts_replication(sp, fp)
    assert claims["R-H8"][0] is False
    assert "not at all" in claims["R-H8"][1]
    # (S2,P) has one genuine, (F,P) empty -> "earlier", PASS.
    sp, fp = _fake_cells({0: ((5,), ())}, {})
    claims = verdicts_replication(sp, fp)
    assert claims["R-H8"][0] is True
    assert "fixed has none" in claims["R-H8"][1]


def test_exp6h_smoke_seed7():
    # Frozen seed 7 only — no fresh seed is measured in tests.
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


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
