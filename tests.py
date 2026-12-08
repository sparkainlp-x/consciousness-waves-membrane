# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the consciousness-waves-membrane package.

Plain asserts, runnable as `python3 tests.py` (no pytest needed)
or under pytest. The smoke tests run the real experiment drivers
on one seed and check structure, not values.
"""

import math

from waves import (
    KAPPA, LEVELS, SIGMA_SWEEP, System, blind_fraction, entropy_normalized,
    eureka_events, exp3b, exp4, hex_distance, honeycomb_patch, linfit,
    measure_levels, measure_plv, rotate60_perm, second_neighbors, wrap,
)


def _bipartite(edges, n):
    """2-colour the graph; return True if bipartite (no conflict)."""
    adj = [[] for _ in range(n)]
    for (i, j) in edges:
        adj[i].append(j)
        adj[j].append(i)
    color = {}
    for start in range(n):
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    stack.append(w)
                elif color[w] == color[u]:
                    return False
    return True


def test_wrap():
    for a in (-10.0, -3.2, -3.14159265, 0.0, 3.14159265, 3.2, 10.0):
        w = wrap(a)
        assert -math.pi <= w < math.pi, (a, w)
    assert abs(wrap(0.5) - 0.5) < 1e-12


def test_entropy_normalized():
    assert abs(entropy_normalized([1] * 16) - 1.0) < 1e-12
    assert abs(entropy_normalized([16] + [0] * 15) - 0.0) < 1e-12
    assert abs(entropy_normalized([8, 8] + [0] * 14) - 0.25) < 1e-12


def test_linfit():
    b, a, r2 = linfit([0.0, 1.0, 2.0], [1.0, 3.0, 5.0])
    assert abs(b - 2.0) < 1e-12 and abs(a - 1.0) < 1e-12
    assert abs(r2 - 1.0) < 1e-12
    b, _a, r2 = linfit([1.0, 1.0, 1.0], [2.0, 3.0, 4.0])
    assert b == 0.0 and r2 == 0.0


def test_eureka_events():
    # one big jump, rest tiny: exactly one event
    qs = [0.50, 0.51, 0.52, 0.90, 0.91, 0.92]
    ev = eureka_events(qs)
    assert len(ev) == 1 and ev[0][0] == 3, ev
    # no big jump: no events
    qs = [0.50 + 0.01 * k for k in range(6)]
    assert eureka_events(qs) == []
    # empty / singleton series: no events
    assert eureka_events([]) == []
    assert eureka_events([0.5]) == []


def test_hex_distance():
    assert hex_distance((0, 0), (0, 0)) == 0
    assert hex_distance((0, 0), (1, 0)) == 1
    assert hex_distance((0, 0), (1, 1)) == 2
    assert hex_distance((0, 0), (2, -1)) == 2


def test_honeycomb_patch_r1():
    pts, edges = honeycomb_patch(1)
    assert len(pts) == 24, len(pts)
    assert len(edges) == 30, len(edges)
    assert _bipartite(edges, len(pts))
    # every vertex has degree 2 or 3 (boundary 2, interior 3)
    deg = [0] * len(pts)
    for (i, j) in edges:
        deg[i] += 1
        deg[j] += 1
    assert set(deg) <= {2, 3}, sorted(set(deg))
    assert deg.count(3) > 0


def test_honeycomb_patch_r3():
    pts, edges = honeycomb_patch(3)
    assert len(pts) == 96, len(pts)
    assert _bipartite(edges, len(pts))
    deg = [0] * len(pts)
    for (i, j) in edges:
        deg[i] += 1
        deg[j] += 1
    assert set(deg) <= {2, 3}, sorted(set(deg))
    # edge count: sum of degrees / 2
    assert len(edges) == sum(deg) // 2


def test_rotate60_perm():
    for radius, n in ((1, 24), (3, 96)):
        pts, _edges = honeycomb_patch(radius)
        pi = rotate60_perm(pts)
        assert len(pi) == n
        assert sorted(pi) == list(range(n)), "not a permutation"
        # order 6: pi^6 = identity
        cur = list(range(n))
        for _ in range(6):
            cur = [pi[i] for i in cur]
        assert cur == list(range(n)), "rotation is not order 6"
        # a 60-degree rotation moves every vertex (no fixed point)
        assert all(pi[i] != i for i in range(n))


def test_superposition_weights():
    # W1 and the second-neighbour wiring are disjoint edge sets
    # (so no pair carries a double weight), and the per-oscillator
    # within-level coupling never exceeds the fixed total 3*kappa
    # (interior sites attain it: 3*0.5*kappa + 6*0.25*kappa).
    for radius, n in ((1, 24), (3, 96)):
        pts, edges = honeycomb_patch(radius)
        sec = second_neighbors(edges, n)
        assert edges.isdisjoint(sec), "W1 and W2 share an edge"
        tot = [0.0] * n
        for (i, j) in edges:
            tot[i] += 0.5 * KAPPA
            tot[j] += 0.5 * KAPPA
        for (i, j) in sec:
            tot[i] += 0.25 * KAPPA
            tot[j] += 0.25 * KAPPA
        assert max(tot) <= 3.0 * KAPPA + 1e-9, tot
        assert abs(max(tot) - 3.0 * KAPPA) < 1e-9, tot
        # fixed wiring: interior sites (degree 3) total 3*kappa
        tot_f = [0.0] * n
        for (i, j) in edges:
            tot_f[i] += KAPPA
            tot_f[j] += KAPPA
        assert abs(max(tot_f) - 3.0 * KAPPA) < 1e-9, tot_f


def test_system_ring_smoke():
    sysm = System(groups=[(8, 0.0)], kappa_f=0.15, seed=7)
    sysm.run(50)
    m = sysm.run(100, collect=True)
    pg = m["per_group"][0]
    assert -1.0 <= pg["D"] <= 1.0
    assert 0.0 <= pg["r"] <= 1.0
    assert 0.0 <= pg["S_err"] <= 1.0
    assert -1.0 <= pg["C"] <= 1.0
    assert -1.0 <= pg["C_loo"] <= 1.0


def test_measure_levels_and_plv():
    sysm = System(groups=[(8, 0.02), (8, -0.02)], kappa_p=0.0, seed=7)
    sysm.run(50)
    out = measure_levels(sysm, [[0], [1]], 50)
    assert len(out) == 2
    for o in out:
        assert 0.0 <= o["r"] <= 1.0
        assert 0.0 <= o["S_err"] <= 1.0
    plv = measure_plv(sysm, [[0], [1]], 50)
    assert 0.0 <= plv <= 1.0


def test_exp4_smoke():
    out = exp4(7, wiring="superposition", frame="global")
    assert len(out["L2"]["Q"]) == 25
    assert len(out["L3"]["Q"]) == 25
    assert 0.0 <= out["PLV"] <= 1.0
    for lv in ("L2", "L3"):
        for (step, dq) in out[lv]["events"]:
            assert 1 <= step <= 24
            assert abs(dq) >= 0.10
    out2 = exp4(7, wiring="fixed", frame="per-half")
    assert len(out2["L2"]["Q"]) == 25
    assert 0.0 <= out2["PLV"] <= 1.0


def test_exp3b_smoke():
    out = exp3b(7)
    assert set(out.keys()) == set(LEVELS)
    for n in LEVELS:
        assert len(out[n]["D"]) == len(SIGMA_SWEEP) == 13
        assert len(out[n]["r"]) == 13
        assert len(out[n]["reading"]) == 13
        for d in out[n]["D"]:
            assert -1.0 <= d <= 1.0


def test_blind_fraction():
    # perfect tracking: no blind windows
    d = [0.1 * k for k in range(11)]
    r = [0.1 * k for k in range(11)]
    assert blind_fraction(d, r) == 0.0
    # flat reading: all windows blind
    r = [0.5] * 11
    assert blind_fraction(d, r) == 1.0
    # too narrow a range: None
    assert blind_fraction([0.5, 0.55], [0.5, 0.5]) is None


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print(f"ok {t.__name__}")
    print(f"{len(tests)}/{len(tests)} tests passed")
