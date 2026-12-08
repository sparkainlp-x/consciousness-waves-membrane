# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Consciousness waves membrane — preregistered classical simulation.

Multiple consciousness waves, levels of evolution inside a holographic
membrane: from a single atom (N=1) to multiple connections (living
organisms, N=192). Measures self-knowing (self-determination factor D),
the convergence frame, membrane entropy performance, eureka
(interconnection) events, and the awareness factor A.

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
D is a geometric overlap measure (time-mean cosine overlap of the
membrane's phases with its stored pattern). No claim about real atoms,
brains, or living organisms. See PREREG.md (frozen 2026-12-08) for the
frozen thresholds and claims; see README.md for the honest limits.

Stdlib only (math, random). No numpy.

Addendum (2026-12-08, PREREG_ADDENDUM_2026-12-08.md): honeycomb
connectomes in superposition (bee vertex graph, 60-degree rotation
superposition, cross-level fan-out), eureka synchronization across
levels (Experiment 4), and the awareness projection frame
(Experiment 3b, A*(L) = A(L) * C_L). The addendum's bars were
frozen before any addendum measurement; the original claims are
untouched.
"""

import math
import random

TWO_PI = 2.0 * math.pi

# ---------------------------------------------------------------------------
# Frozen parameters (PREREG.md). Do not edit after a run.
# ---------------------------------------------------------------------------
OMEGA = 0.06            # pattern rotation rate, rad/tick
SIGMA_OMEGA = 0.02      # natural-frequency spread
KAPPA = 0.15            # local error-coupling
KAPPA_P = 0.03          # pattern anchor (0.00 in Experiment 2)
KAPPA_F_ON = 0.15       # convergence-frame pull, ON
KAPPA_F_OFF = 0.00      # convergence-frame pull, OFF (control)
KAPPA_X = 0.15          # cross-edge coupling (Experiment 2)
DELTA = 0.02            # ring frequency offset, Experiment 2 (omega +/- DELTA)
SIGMA = 0.30            # per-tick angular noise (yin-yang baseline)
LEVELS = (1, 8, 48, 192)  # L0 atom, L1 cluster, L2 network, L3 organism-like
SEEDS = (7, 21, 42)
TRANSIENT = 500
MEASURE = 1500
N_BINS = 16             # error-histogram bins for S_err
EUREKA_ABS = 0.10       # eureka absolute jump bar on |dQ|
EUREKA_SIGMA = 2.0      # eureka bar: |dQ| > 2 * sigma_typ
SIGMA_SWEEP = tuple(round(0.05 * k, 2) for k in range(13))  # 0.00..0.60


# ---------------------------------------------------------------------------
# Small utilities
# ---------------------------------------------------------------------------
def wrap(a):
    """Wrap an angle to [-pi, pi)."""
    return (a + math.pi) % TWO_PI - math.pi


def entropy_normalized(counts):
    """Shannon entropy of histogram counts, normalized by log(n_bins)."""
    total = sum(counts)
    if total == 0:
        return 0.0
    s = 0.0
    for c in counts:
        if c > 0:
            p = c / total
            s -= p * math.log(p)
    return s / math.log(len(counts))


def linfit(xs, ys):
    """Least-squares y = a + b*x. Returns (slope b, intercept a, R^2)."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0.0:
        return 0.0, my, 0.0
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0.0 else 0.0
    return b, a, r2


def interp(x, xs, ys):
    """Linear interpolation of ys at x, xs sorted ascending, clamped."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    lo, hi = 0, len(xs) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if xs[mid] <= x:
            lo = mid
        else:
            hi = mid
    t = (x - xs[lo]) / (xs[hi] - xs[lo])
    return ys[lo] + t * (ys[hi] - ys[lo])


def blind_fraction(d_vals, readings, window=0.1, step=0.05, thresh=0.1):
    """Fraction of the D-grid where the smoothed local slope |A_local|
    < thresh (awareness-correction-sim convention). Grid restricted to
    the measured D range. Returns None if the range is too narrow."""
    pairs = sorted(zip(d_vals, readings))
    xs, ys = [], []
    for d, r in pairs:
        if xs and abs(d - xs[-1]) < 1e-12:
            ys[-1] = (ys[-1] + r) / 2.0  # average duplicate D values
        else:
            xs.append(d)
            ys.append(r)
    if len(xs) < 2 or xs[-1] - xs[0] < window:
        return None
    starts = []
    s = xs[0]
    while s + window <= xs[-1] + 1e-12:
        starts.append(s)
        s += step
    if not starts:
        return None
    blind = 0
    for s in starts:
        a_local = (interp(s + window, xs, ys) - interp(s, xs, ys)) / window
        if abs(a_local) < thresh:
            blind += 1
    return blind / len(starts)


def eureka_events(q_series):
    """Detect eureka events in a Q series (one value per edge count,
    index 0 = baseline with no added edge). An event at step k is
    |dQ| >= EUREKA_ABS AND |dQ| > EUREKA_SIGMA * sigma_typ, where
    sigma_typ is the population std of |dQ| over all steps.
    Returns a list of (step_index, dQ)."""
    if len(q_series) < 2:
        return []
    dq = [q_series[k] - q_series[k - 1] for k in range(1, len(q_series))]
    absdq = [abs(v) for v in dq]
    mean = sum(absdq) / len(absdq)
    var = sum((v - mean) ** 2 for v in absdq) / len(absdq)
    sigma_typ = math.sqrt(var)
    events = []
    for k, v in enumerate(dq, start=1):
        if abs(v) >= EUREKA_ABS and abs(v) > EUREKA_SIGMA * sigma_typ:
            events.append((k, v))
    return events


# ---------------------------------------------------------------------------
# Honeycomb connectome (addendum; reuses the bee geometry)
# ---------------------------------------------------------------------------
# Axial coordinates (q, r) for hex cells; the 6 neighbour offsets
# (bee honeycomb.py).
_HEX_OFFSETS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def hex_distance(a, b):
    """Shortest path length in edges between two axial cells."""
    dq = a[0] - b[0]
    dr = a[1] - b[1]
    return (abs(dq) + abs(dr) + abs(dq + dr)) // 2


def honeycomb_patch(radius):
    """Honeycomb VERTEX graph of a hex patch of radius `radius`
    (bee honeycomb.py vertex_patch, generalized).

    Cells with axial hex-distance <= radius from (0, 0); vertices are
    the 6 vertices of each cell's pointy-top hexagon (circumradius 1),
    deduplicated by rounded coordinates; edges are the cell edges,
    deduplicated. The vertex graph is the honeycomb: 3 edges meeting
    at 120 degrees each, bipartite A/B (graphene-like).

    Returns (pts, edges): pts = list of (x, y) sorted by (y, x)
    (raster order); edges = set of (i, j), i < j, indices into pts.
    Radius 1 -> 24 vertices, 30 edges; radius 3 -> 96 vertices.
    """
    cells = [(q, r) for q in range(-radius, radius + 1)
             for r in range(-radius, radius + 1)
             if hex_distance((q, r), (0, 0)) <= radius]

    def cell_center(q, r):
        return (math.sqrt(3.0) * (q + r / 2.0), 1.5 * r)

    def hex_vertices(cx, cy):
        return [(cx + math.sin(math.radians(60 * k)),
                 cy + math.cos(math.radians(60 * k))) for k in range(6)]

    def key(pt):
        return (round(pt[0], 9), round(pt[1], 9))

    key_to_pt = {}
    edges = set()
    for (q, r) in cells:
        cx, cy = cell_center(q, r)
        vs = hex_vertices(cx, cy)
        for i in range(6):
            a, b = vs[i], vs[(i + 1) % 6]
            ka, kb = key(a), key(b)
            key_to_pt[ka] = a
            key_to_pt[kb] = b
            edges.add((min(ka, kb), max(ka, kb)))
    verts = sorted(key_to_pt.keys(),
                   key=lambda k: (key_to_pt[k][1], key_to_pt[k][0]))
    idx = {k: i for i, k in enumerate(verts)}
    edge_idx = set()
    for (a, b) in edges:
        edge_idx.add((min(idx[a], idx[b]), max(idx[a], idx[b])))
    pts = [key_to_pt[k] for k in verts]
    return pts, edge_idx


def second_neighbors(edges, n):
    """Second-neighbour graph of a graph given by `edges` on n sites:
    the set of (i, j), i < j, where j is at graph distance exactly 2
    from i. On the honeycomb each interior site has 6 second
    neighbours (the triangular arrangement around it)."""
    adj = [set() for _ in range(n)]
    for (i, j) in edges:
        adj[i].add(j)
        adj[j].add(i)
    second = set()
    for i in range(n):
        for j in adj[i]:
            for k in adj[j]:
                if k != i and k not in adj[i]:
                    second.add((min(i, k), max(i, k)))
    return second


def rotate60_perm(pts):
    """Permutation of the patch vertices under a 60-degree rotation
    about the patch centre. Returns pi (list) with pi[i] = image of i.
    Raises ValueError if the rotation does not permute the patch
    (the patch is symmetric, so it must).

    NOTE (addendum correction, 2026-12-08, before any addendum
    measurement): the rotation is a symmetry of the patch, so the
    rotated WIRING is the same edge set as W1 — a rotation
    superposition would be a no-op. rotate60_perm is kept only as
    a geometric check; the superposition uses the second-neighbour
    wiring instead (see second_neighbors)."""
    def key(pt):
        return (round(pt[0], 9), round(pt[1], 9))

    idx = {key(p): i for i, p in enumerate(pts)}
    c, s = 0.5, math.sqrt(3.0) / 2.0
    pi = []
    for (x, y) in pts:
        rx, ry = c * x - s * y, s * x + c * y
        k = key((rx, ry))
        if k not in idx:
            raise ValueError("rotation does not permute the patch")
        pi.append(idx[k])
    return pi


# ---------------------------------------------------------------------------
# Membrane system
# ---------------------------------------------------------------------------
class System:
    """A membrane of one or more oscillator rings (groups).

    groups: list of (n, freq_offset). freq_offset is the mean of the
      natural-frequency offsets delta_i ~ N(freq_offset, SIGMA_OMEGA).
    frame_scope: 'global' (one frame over all groups) or 'per-group'.
    cross edges are added later with add_edge().
    """

    def __init__(self, groups, kappa=KAPPA, kappa_f=KAPPA_F_ON,
                 kappa_p=KAPPA_P, sigma=SIGMA, sigma_omega=SIGMA_OMEGA,
                 seed=7, frame_scope="per-group", kappa_x=KAPPA_X,
                 adjacency=None, extra_edges=None):
        """adjacency (addendum): if given, a list (per group) of
        per-oscillator neighbour lists [(g2, j, strength), ...]
        replacing the ring wiring (deep-copied). extra_edges: a list
        of (g1, i, g2, j, strength) added at construction (both
        directions)."""
        self.kappa = kappa
        self.kappa_f = kappa_f
        self.kappa_p = kappa_p
        self.sigma = sigma
        self.kappa_x = kappa_x
        self.frame_scope = frame_scope
        self.rng = random.Random(seed)
        self.ngroups = len(groups)
        # per-group state: errors, deltas, adjacency
        self.n = []
        self.err = []
        self.delta = []
        self.adj = []  # adj[g][i] = list of (g2, j, strength)
        for gi, (n, freq_offset) in enumerate(groups):
            self.n.append(n)
            self.delta.append(
                [self.rng.gauss(freq_offset, sigma_omega) for _ in range(n)]
            )
            self.err.append(
                [self.rng.gauss(0.0, 0.1) for _ in range(n)]
            )
            if adjacency is not None:
                adj_g = [[(g2, j, k) for (g2, j, k) in nbrs]
                         for nbrs in adjacency[gi]]
            else:
                adj_g = []
                for i in range(n):
                    nbrs = []
                    if n > 1:
                        nbrs.append((gi, (i - 1) % n, kappa))
                        nbrs.append((gi, (i + 1) % n, kappa))
                    adj_g.append(nbrs)
            self.adj.append(adj_g)
        if extra_edges:
            for (g1, i, g2, j, k) in extra_edges:
                self.adj[g1][i].append((g2, j, k))
                self.adj[g2][j].append((g1, i, k))
        self.n_total = sum(self.n)

    def add_edge(self, g1, i, g2, j):
        """Add a cross edge (both directions) with coupling kappa_x."""
        self.adj[g1][i].append((g2, j, self.kappa_x))
        self.adj[g2][j].append((g1, i, self.kappa_x))

    def _phasors(self):
        """Per-group mean error phasors (re, im) and the global one."""
        per = []
        gre, gim = 0.0, 0.0
        for g in range(self.ngroups):
            ce = [math.cos(e) for e in self.err[g]]
            se = [math.sin(e) for e in self.err[g]]
            re = sum(ce) / self.n[g]
            im = sum(se) / self.n[g]
            per.append((re, im, ce, se))
            gre += re * self.n[g]
            gim += im * self.n[g]
        gre /= self.n_total
        gim /= self.n_total
        return per, (gre, gim)

    def step(self):
        """One Euler tick on the errors."""
        per, (gre, gim) = self._phasors()
        if self.frame_scope == "global":
            gmag = math.hypot(gre, gim)
            if gmag < 1e-12:
                gsin, gcos = 0.0, 0.0
            else:
                gsin, gcos = gim / gmag, gre / gmag
            frame = [(gsin, gcos)] * self.ngroups
        else:  # per-group
            frame = []
            for (re, im, _ce, _se) in per:
                mag = math.hypot(re, im)
                if mag < 1e-12:
                    frame.append((0.0, 0.0))
                else:
                    frame.append((im / mag, re / mag))
        kf = self.kappa_f
        kp = self.kappa_p
        sig = self.sigma
        rng = self.rng
        for g in range(self.ngroups):
            ce = per[g][2]
            se = per[g][3]
            fsin, fcos = frame[g]
            errs = self.err[g]
            deltas = self.delta[g]
            adj_g = self.adj[g]
            for i in range(self.n[g]):
                s = 0.0
                for (g2, j, k) in adj_g[i]:
                    # sin(e_j - e_i) = sin e_j cos e_i - cos e_j sin e_i
                    ce2 = per[g2][2]
                    se2 = per[g2][3]
                    s += k * (se2[j] * ce[i] - ce2[j] * se[i])
                e = errs[i]
                # frame pull: kf * sin(Phi - e) = kf*(sinPhi*cos e - cosPhi*sin e)
                # anchor: kp * sin(-e) = -kp * sin e
                e_new = (e + deltas[i] + s
                         + kf * (fsin * ce[i] - fcos * se[i])
                         - kp * se[i]
                         + rng.gauss(0.0, sig))
                errs[i] = wrap(e_new)

    def run(self, ticks, collect=False):
        """Advance `ticks` ticks. If collect, accumulate measurements
        over those ticks and return them; otherwise return None.
        Measurements: per-group D (time-mean mean-cos-error), r
        (time-mean |mean phasor|), S_err (pooled-error entropy);
        combined D, r, S_err; and F (frame alignment) if the system
        has more than one group. Per group also C (time-mean
        cos(a_g - Phi_global), the projection factor of the
        addendum) and C_loo (same, with the global phasor computed
        excluding the group itself)."""
        if collect:
            acc = {
                "d_sum": [0.0] * self.ngroups,
                "r_sum": [0.0] * self.ngroups,
                "c_sum": [0.0] * self.ngroups,
                "c_loo_sum": [0.0] * self.ngroups,
                "hist": [[0] * N_BINS for _ in range(self.ngroups)],
                "hist_all": [0] * N_BINS,
                "f_sum": 0.0,
                "ticks": 0,
            }
        else:
            acc = None
        for _ in range(ticks):
            self.step()
            if collect:
                per, (gre, gim) = self._phasors()
                acc["ticks"] += 1
                gmag = math.hypot(gre, gim)
                f_re, f_im = 0.0, 0.0
                for g in range(self.ngroups):
                    re, im, _ce, _se = per[g]
                    acc["d_sum"][g] += re
                    mag = math.hypot(re, im)
                    acc["r_sum"][g] += mag
                    if mag < 1e-12 or gmag < 1e-12:
                        acc["c_sum"][g] += 0.0
                    else:
                        acc["c_sum"][g] += (re * gre + im * gim) / (mag * gmag)
                    if self.n_total - self.n[g] > 0:
                        lre = (gre * self.n_total - re * self.n[g]) / (
                            self.n_total - self.n[g])
                        lim = (gim * self.n_total - im * self.n[g]) / (
                            self.n_total - self.n[g])
                        lmag = math.hypot(lre, lim)
                        if mag < 1e-12 or lmag < 1e-12:
                            acc["c_loo_sum"][g] += 0.0
                        else:
                            acc["c_loo_sum"][g] += (
                                (re * lre + im * lim) / (mag * lmag))
                    else:
                        acc["c_loo_sum"][g] += 0.0
                    if mag < 1e-12:
                        a_re, a_im = 1.0, 0.0
                    else:
                        a_re, a_im = re / mag, im / mag
                    f_re += a_re
                    f_im += a_im
                    for e in self.err[g]:
                        b = int((e + math.pi) / (TWO_PI / N_BINS))
                        if b < 0:
                            b = 0
                        elif b >= N_BINS:
                            b = N_BINS - 1
                        acc["hist"][g][b] += 1
                        acc["hist_all"][b] += 1
                if self.ngroups > 1:
                    acc["f_sum"] += math.hypot(
                        f_re / self.ngroups, f_im / self.ngroups
                    )
        if not collect:
            return None
        t = acc["ticks"]
        out = {"per_group": [], "ticks": t}
        for g in range(self.ngroups):
            d = acc["d_sum"][g] / t
            r = acc["r_sum"][g] / t
            s = entropy_normalized(acc["hist"][g])
            out["per_group"].append({
                "D": d, "r": r, "S_err": s,
                "C": acc["c_sum"][g] / t,
                "C_loo": acc["c_loo_sum"][g] / t,
            })
        out["D_all"] = sum(
            acc["d_sum"][g] * self.n[g] for g in range(self.ngroups)
        ) / (t * self.n_total)
        out["S_err_all"] = entropy_normalized(acc["hist_all"])
        if self.ngroups > 1:
            out["F"] = acc["f_sum"] / t
        return out

    def run_with_global_r(self, ticks, collect=False):
        """Like run(), but also returns the time-mean GLOBAL phasor
        magnitude r_all (needed for Experiment 2's Q)."""
        if collect:
            acc = {
                "d_sum": [0.0] * self.ngroups,
                "r_sum": [0.0] * self.ngroups,
                "r_all_sum": 0.0,
                "hist": [[0] * N_BINS for _ in range(self.ngroups)],
                "hist_all": [0] * N_BINS,
                "f_sum": 0.0,
                "ticks": 0,
            }
        else:
            acc = None
        for _ in range(ticks):
            self.step()
            if collect:
                per, (gre, gim) = self._phasors()
                acc["ticks"] += 1
                acc["r_all_sum"] += math.hypot(gre, gim)
                f_re, f_im = 0.0, 0.0
                for g in range(self.ngroups):
                    re, im, _ce, _se = per[g]
                    acc["d_sum"][g] += re
                    acc["r_sum"][g] += math.hypot(re, im)
                    mag = math.hypot(re, im)
                    if mag < 1e-12:
                        a_re, a_im = 1.0, 0.0
                    else:
                        a_re, a_im = re / mag, im / mag
                    f_re += a_re
                    f_im += a_im
                    for e in self.err[g]:
                        b = int((e + math.pi) / (TWO_PI / N_BINS))
                        if b < 0:
                            b = 0
                        elif b >= N_BINS:
                            b = N_BINS - 1
                        acc["hist"][g][b] += 1
                        acc["hist_all"][b] += 1
                if self.ngroups > 1:
                    acc["f_sum"] += math.hypot(
                        f_re / self.ngroups, f_im / self.ngroups
                    )
        if not collect:
            return None
        t = acc["ticks"]
        out = {"per_group": [], "ticks": t}
        for g in range(self.ngroups):
            d = acc["d_sum"][g] / t
            r = acc["r_sum"][g] / t
            s = entropy_normalized(acc["hist"][g])
            out["per_group"].append({"D": d, "r": r, "S_err": s})
        out["D_all"] = sum(
            acc["d_sum"][g] * self.n[g] for g in range(self.ngroups)
        ) / (t * self.n_total)
        out["r_all"] = acc["r_all_sum"] / t
        out["S_err_all"] = entropy_normalized(acc["hist_all"])
        if self.ngroups > 1:
            out["F"] = acc["f_sum"] / t
        return out


# ---------------------------------------------------------------------------
# Experiment drivers
# ---------------------------------------------------------------------------
def exp1(seed):
    """Experiment 1: all levels in ONE membrane, cross-level frame.
    Returns {kappa_f: {level: {D, r, S_err, I}, F}}."""
    out = {}
    for kf in (KAPPA_F_ON, KAPPA_F_OFF):
        sysm = System(
            groups=[(n, 0.0) for n in LEVELS],
            kappa_f=kf, frame_scope="global", seed=seed,
        )
        sysm.run(TRANSIENT)
        m = sysm.run(MEASURE, collect=True)
        res = {"F": m.get("F")}
        for li, n in enumerate(LEVELS):
            pg = m["per_group"][li]
            e_count = n  # ring edges
            res[n] = {
                "D": pg["D"],
                "r": pg["r"],
                "S_err": pg["S_err"],
                "I": pg["D"] * (1.0 - pg["S_err"]),
                "S_per_edge": (pg["S_err"] / e_count) if e_count else None,
                "C": pg["C"],
                "C_loo": pg["C_loo"],
            }
        out[kf] = res
    return out


def exp1b(seed):
    """Experiment 1b: each level alone, per-level frame ON.
    Returns {level: {D, r, S_err, I}}."""
    out = {}
    for n in LEVELS:
        sysm = System(
            groups=[(n, 0.0)],
            kappa_f=KAPPA_F_ON, frame_scope="per-group", seed=seed,
        )
        sysm.run(TRANSIENT)
        m = sysm.run(MEASURE, collect=True)
        pg = m["per_group"][0]
        out[n] = {
            "D": pg["D"],
            "r": pg["r"],
            "S_err": pg["S_err"],
            "I": pg["D"] * (1.0 - pg["S_err"]),
            "S_per_edge": (pg["S_err"] / n) if n else None,
        }
    return out


def exp2(seed, frame_on=True, order="zip"):
    """Experiment 2: two rings, interconnection eureka.
    order: 'zip' (A_i,B_i in index order), 'random' (same edge set,
    seeded permutation, seed 99), 'random_pairs' (A_i,B_pi(i)).
    Returns {M: {'Q': [...], 'D_all': [...], 'S_err': [...],
    'events': [(step, dQ)], 'max_jump': float}} for M in (4, 24, 96)."""
    out = {}
    for m in (4, 24, 96):
        edges = [(0, i, 1, i) for i in range(m)]
        if order == "random":
            rng = random.Random(99)
            edges = edges[:]
            rng.shuffle(edges)
        elif order == "random_pairs":
            rng = random.Random(99)
            perm = list(range(m))
            rng.shuffle(perm)
            edges = [(0, i, 1, perm[i]) for i in range(m)]
        sysm = System(
            groups=[(m, DELTA), (m, -DELTA)],
            kappa_f=KAPPA_F_ON if frame_on else KAPPA_F_OFF,
            kappa_p=0.00, frame_scope="per-group", seed=seed,
        )
        sysm.run(TRANSIENT)
        qs, ds, ss = [], [], []
        mm = sysm.run_with_global_r(100, collect=True)
        qs.append(mm["r_all"] * (1.0 - mm["S_err_all"]))
        ds.append(mm["D_all"])
        ss.append(mm["S_err_all"])
        for (g1, i, g2, j) in edges:
            sysm.add_edge(g1, i, g2, j)
            sysm.run(150)
            mm = sysm.run_with_global_r(100, collect=True)
            qs.append(mm["r_all"] * (1.0 - mm["S_err_all"]))
            ds.append(mm["D_all"])
            ss.append(mm["S_err_all"])
        events = eureka_events(qs)
        max_jump = max(
            (abs(qs[k] - qs[k - 1]) for k in range(1, len(qs))),
            default=0.0,
        )
        out[m] = {
            "Q": qs, "D_all": ds, "S_err": ss,
            "events": events, "max_jump": max_jump,
        }
    return out


def exp3(seed):
    """Experiment 3: awareness A per level across the noise sweep.
    Returns {level: {'D': [...], 'r': [...], 'reading': [...]}} aligned
    with SIGMA_SWEEP."""
    out = {}
    for n in LEVELS:
        ds, rs = [], []
        for sig in SIGMA_SWEEP:
            sysm = System(
                groups=[(n, 0.0)],
                kappa_f=KAPPA_F_ON, frame_scope="per-group",
                sigma=sig, seed=seed,
            )
            sysm.run(TRANSIENT)
            m = sysm.run(MEASURE, collect=True)
            pg = m["per_group"][0]
            ds.append(pg["D"])
            rs.append(pg["r"])
        readings = [round(r * 7.0) / 7.0 for r in rs]
        out[n] = {"D": ds, "r": rs, "reading": readings}
    return out


# ---------------------------------------------------------------------------
# Addendum experiments (PREREG_ADDENDUM_2026-12-08.md)
# ---------------------------------------------------------------------------
def measure_levels(sysm, levels_groups, ticks):
    """Run `ticks` ticks, accumulating per-level r (magnitude of the
    mean error phasor over the level's oscillators) and S_err
    (pooled-error entropy). levels_groups is a list of lists of
    group indices (e.g. [[0, 1], [2, 3]]). Returns a list of dicts
    {"r": ..., "S_err": ...}, one per level."""
    acc = []
    for gs in levels_groups:
        n_tot = sum(sysm.n[g] for g in gs)
        acc.append({"r_sum": 0.0, "hist": [0] * N_BINS,
                    "n": n_tot, "ticks": 0})
    for _ in range(ticks):
        sysm.step()
        for li, gs in enumerate(levels_groups):
            ce = 0.0
            se = 0.0
            for g in gs:
                for e in sysm.err[g]:
                    ce += math.cos(e)
                    se += math.sin(e)
                    b = int((e + math.pi) / (TWO_PI / N_BINS))
                    if b < 0:
                        b = 0
                    elif b >= N_BINS:
                        b = N_BINS - 1
                    acc[li]["hist"][b] += 1
            n = acc[li]["n"]
            acc[li]["r_sum"] += math.hypot(ce / n, se / n)
            acc[li]["ticks"] += 1
    out = []
    for a in acc:
        t = a["ticks"]
        out.append({"r": a["r_sum"] / t,
                    "S_err": entropy_normalized(a["hist"])})
    return out


def measure_plv(sysm, levels_groups, ticks):
    """Phase-locking value between two levels' frame phases over
    `ticks` ticks (steps the system). levels_groups = [[...], [...]]
    (exactly two levels). Returns |mean_t e^{i(a_0(t) - a_1(t))}|,
    where a_L is level L's frame phase (arg of its mean error
    phasor)."""
    if len(levels_groups) != 2:
        raise ValueError("measure_plv needs exactly two levels")
    cos_sum = 0.0
    sin_sum = 0.0
    count = 0
    for _ in range(ticks):
        sysm.step()
        phasors = []
        for gs in levels_groups:
            ce = 0.0
            se = 0.0
            n = 0
            for g in gs:
                for e in sysm.err[g]:
                    ce += math.cos(e)
                    se += math.sin(e)
                n += sysm.n[g]
            phasors.append((ce / n, se / n))
        (re0, im0), (re1, im1) = phasors
        m0 = math.hypot(re0, im0)
        m1 = math.hypot(re1, im1)
        if m0 < 1e-12 or m1 < 1e-12:
            continue
        cos_sum += (re0 * re1 + im0 * im1) / (m0 * m1)
        sin_sum += (re0 * im1 - im0 * re1) / (m0 * m1)
        count += 1
    if count == 0:
        return 0.0
    return math.hypot(cos_sum / count, sin_sum / count)


def _patch_adjacency(n, edges, second_edges, g, wiring):
    """Neighbour lists for one honeycomb patch group: adj[i] =
    [(g, j, strength), ...]. Fixed: W1 at full kappa. Superposition:
    W1 at half kappa and the second-neighbour wiring at quarter
    kappa (each connectome contributes 1.5*kappa to the
    per-oscillator total, 3*kappa together — the same total as the
    fixed control)."""
    nbrs = [[] for _ in range(n)]
    if wiring == "fixed":
        for (i, j) in edges:
            nbrs[i].append((g, j, KAPPA))
            nbrs[j].append((g, i, KAPPA))
    else:  # superposition
        for (i, j) in edges:
            nbrs[i].append((g, j, 0.5 * KAPPA))
            nbrs[j].append((g, i, 0.5 * KAPPA))
        for (i, j) in second_edges:
            nbrs[i].append((g, j, 0.25 * KAPPA))
            nbrs[j].append((g, i, 0.25 * KAPPA))
    return nbrs


def exp4(seed, wiring="superposition", frame="global"):
    """Experiment 4 (addendum): honeycomb eureka, synchronized
    across levels L2 and L3.

    wiring: 'superposition' (W1 + W2)/2, W2 = second-neighbour
      honeycomb + 1-to-1 cross-level fan-out; or 'fixed' (W1 only).
    frame: 'global' (one frame over all 240 oscillators) or
      'per-half' (each patch its own frame; no cross-level frame).
    kappa_f = 0.15 in all cells; only the scope varies.

    24 stages: at stage s, L2 has s zip edges (of 24) and L3 has
    4s (of 96). After each stage: equilibrate 150 ticks, measure
    100 ticks (per-level Q). Returns {'L2': {'Q': [...], 'events':
    [...], 'event_stage': int|None}, 'L3': {...}, 'PLV': float,
    'wiring': ..., 'frame': ...}."""
    p1_pts, p1_edges = honeycomb_patch(1)   # 24 vertices
    p3_pts, p3_edges = honeycomb_patch(3)   # 96 vertices
    sec1 = second_neighbors(p1_edges, 24)
    sec3 = second_neighbors(p3_edges, 96)
    adjacency = [
        _patch_adjacency(24, p1_edges, sec1, 0, wiring),
        _patch_adjacency(24, p1_edges, sec1, 1, wiring),
        _patch_adjacency(96, p3_edges, sec3, 2, wiring),
        _patch_adjacency(96, p3_edges, sec3, 3, wiring),
    ]
    extra_edges = []
    if wiring == "superposition":
        for i in range(24):
            extra_edges.append((0, i, 2, 4 * i, 0.25 * KAPPA))
            extra_edges.append((1, i, 3, 4 * i, 0.25 * KAPPA))
    sysm = System(
        groups=[(24, DELTA), (24, -DELTA), (96, DELTA), (96, -DELTA)],
        kappa_f=KAPPA_F_ON,
        kappa_p=0.00,
        frame_scope="global" if frame == "global" else "per-group",
        seed=seed, adjacency=adjacency, extra_edges=extra_edges,
    )
    levels_groups = [[0, 1], [2, 3]]
    sysm.run(TRANSIENT)
    qs = [[], []]  # per level, stages 0..24
    base = measure_levels(sysm, levels_groups, 100)
    for li in range(2):
        qs[li].append(base[li]["r"] * (1.0 - base[li]["S_err"]))
    for s in range(1, 25):
        sysm.add_edge(0, s - 1, 1, s - 1)          # L2 zip edge s-1
        for k in range(4 * s - 4, 4 * s):          # L3 zip edges
            sysm.add_edge(2, k, 3, k)
        sysm.run(150)
        mm = measure_levels(sysm, levels_groups, 100)
        for li in range(2):
            qs[li].append(mm[li]["r"] * (1.0 - mm[li]["S_err"]))
    sysm.run(500)  # end equilibration
    plv = measure_plv(sysm, levels_groups, 500)
    out = {"PLV": plv, "wiring": wiring, "frame": frame}
    for li, name in enumerate(("L2", "L3")):
        events = eureka_events(qs[li])
        out[name] = {
            "Q": qs[li],
            "events": events,
            "event_stage": events[0][0] if events else None,
        }
    return out


def exp3b(seed):
    """Experiment 3b (addendum): awareness A per level in the
    COMBINED membrane, through the shared global frame, across the
    noise sweep. Returns {level: {'D': [...], 'r': [...],
    'reading': [...]}} aligned with SIGMA_SWEEP."""
    out = {n: {"D": [], "r": [], "reading": []} for n in LEVELS}
    for sig in SIGMA_SWEEP:
        sysm = System(
            groups=[(n, 0.0) for n in LEVELS],
            kappa_f=KAPPA_F_ON, frame_scope="global",
            sigma=sig, seed=seed,
        )
        sysm.run(TRANSIENT)
        m = sysm.run(MEASURE, collect=True)
        for li, n in enumerate(LEVELS):
            pg = m["per_group"][li]
            out[n]["D"].append(pg["D"])
            out[n]["r"].append(pg["r"])
    for n in LEVELS:
        out[n]["reading"] = [round(r * 7.0) / 7.0 for r in out[n]["r"]]
    return out


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG.md)
# ---------------------------------------------------------------------------
def verdicts(e1, e1b, e2_zip_on, e2_zip_off, e2_rand_on, e3):
    """Aggregate 3-seed means and judge every frozen claim.
    Each argument is a list (per seed) of the corresponding exp output.
    Returns an ordered dict of claim -> (passed, detail string)."""
    claims = {}

    def mean3(vals):
        return sum(vals) / len(vals)

    # --- Experiment 1: D(level) in the combined membrane ---
    d_on = [mean3([e1[s][KAPPA_F_ON][n]["D"] for s in range(3)])
            for n in LEVELS]
    d_off = [mean3([e1[s][KAPPA_F_OFF][n]["D"] for s in range(3)])
             for n in LEVELS]
    inv = sum(
        1 for a, b in zip(d_on, d_on[1:])
        if b < a - 1e-12
    )
    inv_size = max(
        [a - b for a, b in zip(d_on, d_on[1:]) if b < a] or [0.0]
    )
    mono = inv <= 1 and inv_size <= 0.03
    gap_on = d_on[-1] - d_on[0]
    gap_off = d_off[-1] - d_off[0]
    xs = [1.0 / math.sqrt(n) for n in LEVELS]
    slope, _icept, r2 = linfit(xs, d_on)
    p1 = mono and gap_on >= 0.15 and r2 >= 0.70 and slope < 0
    claims["P1"] = (
        p1,
        f"D(level) frame ON = {[round(v, 4) for v in d_on]}; "
        f"monotone={mono} (inversions={inv}, max size={inv_size:.4f}); "
        f"gap L3-L0={gap_on:.4f} (bar >=0.15); "
        f"fit on 1/sqrt(N): slope={slope:.4f} (bar <0), R2={r2:.4f} (bar >=0.70)",
    )
    p2 = gap_off < 0.15
    claims["P2"] = (
        p2,
        f"D(level) frame OFF = {[round(v, 4) for v in d_off]}; "
        f"gap L3-L0={gap_off:.4f} (bar <0.15 for 'no growth')",
    )
    f_on = mean3([e1[s][KAPPA_F_ON]["F"] for s in range(3)])
    f_off = mean3([e1[s][KAPPA_F_OFF]["F"] for s in range(3)])
    f1 = f_on >= 0.90 and f_off < 0.90
    claims["F1"] = (
        f1,
        f"F frame alignment: ON={f_on:.4f} (bar >=0.90), "
        f"OFF={f_off:.4f} (bar <0.90)",
    )
    f2 = gap_on < gap_off
    claims["F2"] = (
        f2,
        f"D-spread L3-L0: ON={gap_on:.4f} vs OFF={gap_off:.4f} "
        f"(bar: ON < OFF)",
    )

    # --- Experiment 1b: separate membranes ---
    d_sep = [mean3([e1b[s][n]["D"] for s in range(3)]) for n in LEVELS]
    gap_sep = d_sep[-1] - d_sep[0]
    s1 = gap_sep >= 0.15
    claims["S1"] = (
        s1,
        f"D(level) separate, frame ON = {[round(v, 4) for v in d_sep]}; "
        f"gap L3-L0={gap_sep:.4f} (bar >=0.15)",
    )

    # --- Experiment 2: eureka ---
    def med_count(e2, m):
        counts = sorted(len(e2[s][m]["events"]) for s in range(3))
        return counts[1]  # median of 3

    def med_maxjump(e2, m):
        vals = sorted(e2[s][m]["max_jump"] for s in range(3))
        return vals[1]

    e1_l2, e1_l3 = med_count(e2_zip_on, 24), med_count(e2_zip_on, 96)
    claims["E1"] = (
        e1_l2 >= 1 and e1_l3 >= 1,
        f"eureka count, frame ON zip (median of 3 seeds): "
        f"L2(M=24)={e1_l2}, L3(M=96)={e1_l3} (bar >=1 each); "
        f"L1(M=4)={med_count(e2_zip_on, 4)} (reported only); "
        f"median max |dQ|: L2={med_maxjump(e2_zip_on, 24):.4f}, "
        f"L3={med_maxjump(e2_zip_on, 96):.4f}",
    )
    e2_l2, e2_l3 = med_count(e2_zip_off, 24), med_count(e2_zip_off, 96)
    claims["E2"] = (
        e2_l2 == 0 and e2_l3 == 0,
        f"eureka count, frame OFF zip (median): L2={e2_l2}, L3={e2_l3} "
        f"(bar =0 each)",
    )
    e3_l2, e3_l3 = med_count(e2_rand_on, 24), med_count(e2_rand_on, 96)
    claims["E3"] = (
        e3_l2 == 0 and e3_l3 == 0,
        f"eureka count, frame ON random order (median): L2={e3_l2}, "
        f"L3={e3_l3} (bar =0 each); median max |dQ|: "
        f"L2={med_maxjump(e2_rand_on, 24):.4f}, "
        f"L3={med_maxjump(e2_rand_on, 96):.4f}",
    )

    # --- Experiment 3: awareness ---
    def awareness(level):
        d_mean = [
            mean3([e3[s][level]["D"][k] for s in range(3)])
            for k in range(len(SIGMA_SWEEP))
        ]
        r_mean = [
            mean3([e3[s][level]["reading"][k] for s in range(3)])
            for k in range(len(SIGMA_SWEEP))
        ]
        slope, _icept, _r2 = linfit(d_mean, r_mean)
        blind = blind_fraction(d_mean, r_mean)
        return slope, blind, d_mean, r_mean

    a_slopes = {}
    a_blinds = {}
    for n in LEVELS:
        slope, blind, _d, _r = awareness(n)
        a_slopes[n] = slope
        a_blinds[n] = blind
    slope2, blind2 = a_slopes[48], a_blinds[48]
    slope3, blind3 = a_slopes[192], a_blinds[192]
    a1 = (
        slope2 is not None and blind2 is not None
        and 0.8 <= slope2 <= 1.2 and blind2 <= 0.25
        and slope3 is not None and blind3 is not None
        and 0.8 <= slope3 <= 1.2 and blind3 <= 0.25
    )
    claims["A1"] = (
        a1,
        f"awareness tracking (coarse 3-bit reading on D): L2 slope="
        f"{slope2:.4f} (bar [0.8,1.2]), blind={blind2} (bar <=0.25); "
        f"L3 slope={slope3:.4f}, blind={blind3}",
    )
    a2 = a_slopes[192] >= a_slopes[1]
    claims["A2"] = (
        a2,
        f"A slopes by level: "
        + ", ".join(f"L{i}={a_slopes[n]:.4f}" for i, n in enumerate(LEVELS))
        + f" (bar: A(L3) >= A(L0))",
    )
    return claims


def _median(vals):
    """Median of a list of numbers (mean of the two middle for even)."""
    s = sorted(vals)
    n = len(s)
    if n == 0:
        return None
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


def verdicts_addendum(e1, e4, e3b):
    """Judge the addendum claims Y0/Y1/Y2/Z1/Z2/Z3 (frozen bars in
    PREREG_ADDENDUM_2026-12-08.md).
    e1: list per seed of exp1 output (for C_L).
    e4: dict (wiring, frame) -> list per seed of exp4 output.
    e3b: list per seed of exp3b output.
    Returns (claims, diag_string): claims is an ordered dict of
    claim -> (passed, detail string); diag_string reports the
    diagnostic (no-claim) cells."""
    claims = {}

    def mean3(vals):
        return sum(vals) / len(vals)

    # --- Experiment 4: synchronization ---
    def sync_seed(out):
        """Is one seed synchronized? Both levels have an event, the
        stages coincide within +-2, and PLV >= 0.80."""
        s2 = out["L2"]["event_stage"]
        s3 = out["L3"]["event_stage"]
        if s2 is None or s3 is None:
            return False
        return abs(s2 - s3) <= 2 and out["PLV"] >= 0.80

    sg = e4[("superposition", "global")]
    fp = e4[("fixed", "per-half")]
    fg = e4[("fixed", "global")]
    sp = e4[("superposition", "per-half")]
    n_sync_sg = sum(1 for s in range(3) if sync_seed(sg[s]))
    n_sync_fp = sum(1 for s in range(3) if sync_seed(fp[s]))
    y1 = n_sync_sg >= 2
    claims["Y1"] = (
        y1,
        f"synchronization (S,G): {n_sync_sg}/3 seeds synchronized "
        f"(bar >=2); per-seed L2 stage / L3 stage / PLV: "
        + "; ".join(
            f"{sg[s]['L2']['event_stage']}/{sg[s]['L3']['event_stage']}/"
            f"{sg[s]['PLV']:.3f}" for s in range(3)),
    )
    y2 = (3 - n_sync_fp) >= 2
    claims["Y2"] = (
        y2,
        f"control (F,P) NOT synchronized: {3 - n_sync_fp}/3 seeds "
        f"not synchronized (bar >=2); per-seed L2 stage / L3 stage / "
        f"PLV: "
        + "; ".join(
            f"{fp[s]['L2']['event_stage']}/{fp[s]['L3']['event_stage']}/"
            f"{fp[s]['PLV']:.3f}" for s in range(3)),
    )
    stages_sg = [sg[s]["L3"]["event_stage"] for s in range(3)
                 if sg[s]["L3"]["event_stage"] is not None]
    stages_fg = [fg[s]["L3"]["event_stage"] for s in range(3)
                 if fg[s]["L3"]["event_stage"] is not None]
    if len(stages_sg) < 2 or len(stages_fg) < 2:
        y0 = False
        y0_detail = ("no events to compare: L3 event stages (S,G)="
                     f"{stages_sg}, (F,G)={stages_fg} (bar: >=2 events each)")
    else:
        med_sg = _median(stages_sg)
        med_fg = _median(stages_fg)
        y0 = med_sg <= med_fg - 2
        y0_detail = (f"median L3 event stage: (S,G)={med_sg}, (F,G)={med_fg} "
                     f"(bar: (S,G) at least 2 stages earlier)")
    claims["Y0"] = (y0, y0_detail)
    diag = (
        "diagnostics (no claim): (F,G) synchronized "
        f"{sum(1 for s in range(3) if sync_seed(fg[s]))}/3 seeds; "
        "(S,P) synchronized "
        f"{sum(1 for s in range(3) if sync_seed(sp[s]))}/3 seeds; "
        "per-seed PLV (F,G): "
        + ", ".join(f"{fg[s]['PLV']:.3f}" for s in range(3))
        + "; (S,P): "
        + ", ".join(f"{sp[s]['PLV']:.3f}" for s in range(3))
        + "; (S,G): "
        + ", ".join(f"{sg[s]['PLV']:.3f}" for s in range(3))
        + "; (F,P): "
        + ", ".join(f"{fp[s]['PLV']:.3f}" for s in range(3))
    )

    # --- Experiment 3b + projection ---
    c_on = [mean3([e1[s][KAPPA_F_ON][n]["C"] for s in range(3)])
            for n in LEVELS]
    c_loo = [mean3([e1[s][KAPPA_F_ON][n]["C_loo"] for s in range(3)])
             for n in LEVELS]
    inv = [c_on[i + 1] - c_on[i] for i in range(3)]
    bad_inv = [v for v in inv if v < -0.05]
    z1 = (not bad_inv) and (c_on[-1] - c_on[0] >= 0.30)
    claims["Z1"] = (
        z1,
        f"projection factor C (frame ON, 3-seed means): "
        f"{[round(v, 4) for v in c_on]}; adjacent steps "
        f"{[round(v, 4) for v in inv]} (bar: no inversion < -0.05); "
        f"C_L3 - C_L0 = {c_on[-1] - c_on[0]:.4f} (bar >= 0.30); "
        f"leave-one-out C: {[round(v, 4) for v in c_loo]} (diagnostic)",
    )

    def awareness3b(level):
        d_mean = [mean3([e3b[s][level]["D"][k] for s in range(3)])
                  for k in range(len(SIGMA_SWEEP))]
        r_mean = [mean3([e3b[s][level]["reading"][k] for s in range(3)])
                  for k in range(len(SIGMA_SWEEP))]
        slope, _icept, _r2 = linfit(d_mean, r_mean)
        blind = blind_fraction(d_mean, r_mean)
        return slope, blind

    a_slopes = {}
    for n in LEVELS:
        slope, _blind = awareness3b(n)
        a_slopes[n] = slope
    a_star = {n: a_slopes[n] * c_on[i] for i, n in enumerate(LEVELS)}
    if a_slopes[192] is None or a_slopes[192] <= 0:
        z2 = False
        z2_detail = f"A(L3)={a_slopes[192]} (not positive; cannot judge Z2)"
    else:
        z2 = a_star[192] >= 0.80 * a_slopes[192]
        z2_detail = (f"A*(L3)={a_star[192]:.4f} vs 0.80*A(L3)="
                     f"{0.80 * a_slopes[192]:.4f} (bar: A*(L3) >= 0.80*A(L3))")
    claims["Z2"] = (z2, z2_detail)
    z3 = a_star[192] - a_star[1] >= 0.10
    claims["Z3"] = (
        z3,
        f"A*(L3) - A*(L0) = {a_star[192]:.4f} - {a_star[1]:.4f} = "
        f"{a_star[192] - a_star[1]:.4f} (bar >= 0.10); "
        f"A slopes (combined membrane): "
        + ", ".join(f"L{i}={a_slopes[n]:.4f}" for i, n in enumerate(LEVELS))
        + f"; A* by level: "
        + ", ".join(f"L{i}={a_star[n]:.4f}" for i, n in enumerate(LEVELS)),
    )
    return claims, diag


def main():
    print("consciousness-waves-membrane v0.1.0 — toy simulation of "
          "geometry, NOT consciousness.")
    print("Frozen prereg: PREREG.md (2026-12-08). Seeds {7, 21, 42}.")
    print()
    e1, e1b, e2_on, e2_off, e2_rand, e3 = [], [], [], [], [], []
    e4 = {("superposition", "global"): [],
          ("fixed", "per-half"): [],
          ("fixed", "global"): [],
          ("superposition", "per-half"): []}
    e3b = []
    for s in SEEDS:
        print(f"--- seed {s} ---")
        e1.append(exp1(s))
        print("  exp1 done")
        e1b.append(exp1b(s))
        print("  exp1b done")
        e2_on.append(exp2(s, frame_on=True, order="zip"))
        print("  exp2 zip/on done")
        e2_off.append(exp2(s, frame_on=False, order="zip"))
        print("  exp2 zip/off done")
        e2_rand.append(exp2(s, frame_on=True, order="random"))
        print("  exp2 random/on done")
        e3.append(exp3(s))
        print("  exp3 done")
        for key in e4:
            e4[key].append(exp4(s, wiring=key[0], frame=key[1]))
        print("  exp4 (4 cells) done")
        e3b.append(exp3b(s))
        print("  exp3b done")
    print()
    print("=" * 72)
    print("VERDICTS (against the frozen bars in PREREG.md)")
    print("=" * 72)
    claims = verdicts(e1, e1b, e2_on, e2_off, e2_rand, e3)
    npass = 0
    for name, (passed, detail) in claims.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
        print(f"  {detail}")
        npass += int(passed)
    print()
    print(f"{npass}/{len(claims)} claims PASS.")
    print()
    print("=" * 72)
    print("ADDENDUM VERDICTS (frozen bars in "
          "PREREG_ADDENDUM_2026-12-08.md)")
    print("=" * 72)
    aclaims, adiag = verdicts_addendum(e1, e4, e3b)
    napass = 0
    for name, (passed, detail) in aclaims.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
        print(f"  {detail}")
        napass += int(passed)
    print(f"  {adiag}")
    print()
    print(f"{napass}/{len(aclaims)} addendum claims PASS.")
    print("END")
    return claims, aclaims


if __name__ == "__main__":
    main()
