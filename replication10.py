# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""10-seed replication of the two main cells — Consciousness
Waves Membrane v0.3.1.

Follows PREREG_REPLICATION10.md (frozen 2026-12-08, BEFORE any
measurement). Reruns ONLY (S2,P) superposition-no-fan-out +
per-half frames and (F,P) fixed + per-half frames, with 10 seeds:
the frozen {7, 21, 42} plus 7 fresh seeds {3, 11, 13, 17, 23, 29,
31}, frozen in the prereg before any measurement on them.

The v0.3.0 comparison rests on a single coincident data point
(one genuine merge per wiring, both in seed 21 at stage 5). This
run turns it into a distribution and gives synchronization ten
chances instead of three. Claims are rate-framed: every rate bar
is set at the v0.3.0 observed rate (1/3), rounded down to a count
out of 10 (≥ 3/10).

Reuses `exp6h` from nofanout.py and the detector/helpers from
sustained.py WITHOUT modifying either. Stdlib only (math, json).

THIS IS A TOY SIMULATION OF GEOMETRY, NOT CONSCIOUSNESS.
"""

import json

from nofanout import (
    LOCK_LEAD, _first_genuine_stages, _lock_class_table,
    _locking_first_seeds, _median, exp6h,
)
from sustained import (
    PLV_BAR, PLV_DELTA_BAR, _genuine_seeds, _sync_seeds,
)

# ---------------------------------------------------------------------------
# Frozen seed set (PREREG_REPLICATION10.md). Do not edit after a run.
# ---------------------------------------------------------------------------
FROZEN_SEEDS = (7, 21, 42)
FRESH_SEEDS = (3, 11, 13, 17, 23, 29, 31)
REPLICATION_SEEDS = FROZEN_SEEDS + FRESH_SEEDS  # 10 seeds
N_SEEDS = len(REPLICATION_SEEDS)

# Rate bars (frozen): v0.3.0 observed rate 1/3, rounded down to a
# count out of 10. R-L2 uses the v0.3.0 observed 3/3 agreement rate.
RATE_BAR = 3        # >= 3 of 10 seeds
LOCK_AGREE_BAR = 7  # >= 7 of 10 seeds


# ---------------------------------------------------------------------------
# Rate helpers (seed values, not indices)
# ---------------------------------------------------------------------------
def _fraction_with_events(results, level):
    """Fraction of seeds with >= 1 sustained jump at `level`.
    Returns (count, [seed values])."""
    seeds = [REPLICATION_SEEDS[i] for i, r in enumerate(results)
             if r[level]["events"]]
    return len(seeds), seeds


def _median_count10(results, level):
    """Median sustained-event count over the 10 seeds (mean of the
    two middle values for an even count)."""
    counts = sorted(len(r[level]["events"]) for r in results)
    return _median(counts)


def _genuine_seed_values(results, level):
    """Seed VALUES with at least one genuine sustained jump at
    `level`. Returns (genuine_values, with_any_values, detail)."""
    genuine_idx, with_any_idx, detail = _genuine_seeds(results, level)
    genuine = [REPLICATION_SEEDS[i] for i in genuine_idx]
    with_any = [REPLICATION_SEEDS[i] for i in with_any_idx]
    return genuine, with_any, detail


def _first_genuine_by_seed(results):
    """{seed value: first genuine jump stage} for seeds with a
    genuine sustained jump (earlier of L2/L3 if both)."""
    stages = _first_genuine_stages(results)
    return {REPLICATION_SEEDS[i]: k for i, k in stages.items()}


def _locking_first_seed_values(results):
    """Seed VALUES where at least one level is locking-first
    (L* <= k* - 3)."""
    idx, detail = _locking_first_seeds(results)
    return [REPLICATION_SEEDS[i] for i in idx], detail


def _lock_class_table_seeds(results_sp, results_fp):
    """Locking/jump classification per (seed value, cell, level)."""
    rows = []
    for cell, results in (("(S2,P)", results_sp), ("(F,P)", results_fp)):
        for (si, level, l_star, k_star, cls) in _lock_class_table(results):
            rows.append((REPLICATION_SEEDS[si], cell, level,
                         l_star, k_star, cls))
    return rows


# ---------------------------------------------------------------------------
# Verdicts (frozen bars from PREREG_REPLICATION10.md)
# ---------------------------------------------------------------------------
def verdicts_replication(sp, fp):
    """Judge the frozen claims R-H1, R-H4, R-H6, R-H7, R-H8, R-L1,
    R-L2, R-FLUKE. sp: list per seed of exp6h output for (S2,P);
    fp: same for (F,P). Both lists are in REPLICATION_SEEDS order.
    Returns an ordered dict claim -> (passed_or_None, detail).
    None = NOT TESTABLE (R-H8 only)."""
    claims = {}

    # --- R-H1: sustained jump exists, (S2,P), as a rate ---
    c_l2, s_l2 = _fraction_with_events(sp, "L2")
    c_l3, s_l3 = _fraction_with_events(sp, "L3")
    m_l2 = _median_count10(sp, "L2")
    m_l3 = _median_count10(sp, "L3")
    claims["R-H1"] = (
        c_l2 >= RATE_BAR and c_l3 >= RATE_BAR,
        f"sustained jump exists, (S2,P): {c_l2}/10 seeds with >= 1 "
        f"sustained jump at L2 (seeds {s_l2}) and {c_l3}/10 at L3 "
        f"(seeds {s_l3}) (bar >= {RATE_BAR}/10 each); medians "
        f"L2={m_l2}, L3={m_l3}",
    )

    # --- R-H4: genuine merge, (S2,P), as a rate ---
    g_l2, w_l2, d_l2 = _genuine_seed_values(sp, "L2")
    g_l3, w_l3, d_l3 = _genuine_seed_values(sp, "L3")
    genuine = sorted(set(g_l2) | set(g_l3))
    with_any = sorted(set(w_l2) | set(w_l3))
    claims["R-H4"] = (
        len(genuine) >= RATE_BAR,
        f"genuine merge (S2,P): {len(genuine)}/10 seeds with a "
        f"genuine sustained jump (bar >= {RATE_BAR}/10); seeds with "
        f"any sustained jump: {len(with_any)}/10 (seeds {with_any})"
        + (f"; {'; '.join(d_l2 + d_l3)}" if (d_l2 or d_l3) else "")
        + ("; fewer than 3 seeds have any sustained jump — no merge "
           "to check" if len(with_any) < RATE_BAR else ""),
    )

    # --- R-H6: synchronization, (S2,P), as a rate ---
    sync_idx, both_idx, det = _sync_seeds(sp)
    sync = [REPLICATION_SEEDS[i] for i in sync_idx]
    both = [REPLICATION_SEEDS[i] for i in both_idx]
    if len(both) < RATE_BAR:
        claims["R-H6"] = (
            False,
            f"synchronization (S2,P): {len(sync)}/10 seeds "
            f"synchronized (bar >= {RATE_BAR}/10); only {len(both)}/10 "
            f"seeds have jumps at BOTH levels (seeds {both}) — fewer "
            f"than {RATE_BAR}, so the claim FAILs (same rule as N-H6, "
            f"scaled)"
            + ("; ".join(det) if det else "; no synchronized seeds"),
        )
    else:
        claims["R-H6"] = (
            len(sync) >= RATE_BAR,
            f"synchronization (S2,P): {len(sync)}/10 seeds "
            f"synchronized (bar >= {RATE_BAR}/10); seeds with jumps "
            f"at both levels: {len(both)}/10 (seeds {both})"
            + ("; ".join(det) if det else "; no synchronized seeds"),
        )

    # --- R-H7: fixed control replicates ---
    fg_l2, fw_l2, fd_l2 = _genuine_seed_values(fp, "L2")
    fg_l3, fw_l3, fd_l3 = _genuine_seed_values(fp, "L3")
    fgenuine = sorted(set(fg_l2) | set(fg_l3))
    fany = sorted(set(fw_l2) | set(fw_l3))
    # Seed 21 is index 1: its (F,P) L3 merge must reproduce
    # exactly (first event k = 5, genuine by the frozen definition).
    fp21 = fp[REPLICATION_SEEDS.index(21)]
    ev21 = fp21["L3"]["events"]
    rep21 = False
    rep_detail = ""
    if ev21 and ev21[0]["k"] == 5:
        k = 5
        plv = fp21["L3"]["PLV"]
        if (plv[k + 5] >= PLV_BAR
                and plv[k + 5] - plv[k - 1] >= PLV_DELTA_BAR):
            rep21 = True
            rep_detail = (f"seed 21 reproduces exactly: (F,P) L3 "
                          f"k=5, PLV {plv[k-1]:.3f} -> "
                          f"{plv[k+5]:.3f}")
    if not rep21:
        rep_detail = ("seed 21 does NOT reproduce its v0.2.0/v0.3.0 "
                      "merge (L3 k=5) — setup error if so")
    claims["R-H7"] = (
        len(fgenuine) >= RATE_BAR and rep21,
        f"fixed control replicates (F,P): {len(fgenuine)}/10 seeds "
        f"with a genuine sustained jump (bar >= {RATE_BAR}/10); "
        f"seeds with any sustained jump: {len(fany)}/10 (seeds "
        f"{fany})"
        + (f"; {'; '.join(fd_l2 + fd_l3)}" if (fd_l2 or fd_l3) else "")
        + f"; {rep_detail}",
    )

    # --- R-H8: comparison, earlier / later / not at all ---
    g_s = _first_genuine_by_seed(sp)
    g_f = _first_genuine_by_seed(fp)
    if not g_s and not g_f:
        claims["R-H8"] = (
            None,
            "NOT TESTABLE (both none): no genuine sustained jump "
            "under either (S2,P) or (F,P)",
        )
    elif not g_s:
        claims["R-H8"] = (
            False,
            f"not at all: (S2,P) has no genuine sustained jump in "
            f"any seed, while (F,P) has {len(g_f)}/10 seeds with one "
            f"(first-genuine stages "
            f"{sorted(g_f.items(), key=lambda kv: kv[1])})",
        )
    else:
        m_s = _median(list(g_s.values()))
        if not g_f:
            claims["R-H8"] = (
                True,
                f"earlier (fixed has none): (S2,P) has a genuine "
                f"sustained jump in {len(g_s)}/10 seeds "
                f"(first-genuine stages "
                f"{sorted(g_s.items(), key=lambda kv: kv[1])}, median "
                f"{m_s}); (F,P) has none",
            )
        else:
            m_f = _median(list(g_f.values()))
            label = "earlier" if m_s < m_f else "later-or-equal"
            claims["R-H8"] = (
                m_s < m_f,
                f"{label}: median first-genuine-jump stage (S2,P)={m_s} "
                f"(seeds {sorted(g_s.items(), key=lambda kv: kv[1])}) "
                f"vs (F,P)={m_f} (seeds "
                f"{sorted(g_f.items(), key=lambda kv: kv[1])}) (bar: "
                f"S2,P strictly earlier)",
            )

    # --- R-L1: two-stage merge, as a rate ---
    # NOTE (correction 2026-12-08, after the run, before the
    # results file was written): the first version of this detail
    # appended "; fewer than 3 seeds have both a locking stage and
    # a jump" whenever fewer than 3 seeds were locking-first — but
    # that is only true when fewer than 3 seeds have both. The
    # verdict rule itself (len(lf_seeds) >= 3) was and is correct;
    # only the explanatory suffix was wrong. The suffix now always
    # reports the both-count, so the reason is accurate in every
    # case. The raw console output of the run still carries the
    # old suffix on the R-L1 line; results_replication10.md is
    # authoritative and notes this.
    lf_seeds, lf_detail = _locking_first_seed_values(sp)
    both_count = sum(
        1 for r in sp
        if r["locking_stage"] is not None
        and (r["L2"]["jump_stage"] is not None
             or r["L3"]["jump_stage"] is not None))
    claims["R-L1"] = (
        len(lf_seeds) >= RATE_BAR,
        f"two-stage merge (S2,P): {len(lf_seeds)}/10 seeds are "
        f"locking-first (bar >= {RATE_BAR}/10); {both_count}/10 "
        f"seeds have both a locking stage and a jump at any level"
        + (f"; {'; '.join(lf_detail)}" if lf_detail else ""),
    )

    # --- R-L2: locking stage agrees across wirings ---
    agree = []
    for i, s in enumerate(REPLICATION_SEEDS):
        if sp[i]["locking_stage"] == fp[i]["locking_stage"]:
            agree.append(s)
    lstar_sp = {s: sp[i]["locking_stage"]
                for i, s in enumerate(REPLICATION_SEEDS)}
    lstar_fp = {s: fp[i]["locking_stage"]
                for i, s in enumerate(REPLICATION_SEEDS)}
    claims["R-L2"] = (
        len(agree) >= LOCK_AGREE_BAR,
        f"locking stage agrees across wirings: {len(agree)}/10 seeds "
        f"(bar >= {LOCK_AGREE_BAR}/10); agreeing seeds {agree}; "
        f"L* (S2,P) = {lstar_sp}; L* (F,P) = {lstar_fp}",
    )

    # --- R-FLUKE: seed 21 is not a fluke (fresh seeds only) ---
    fresh_idx = [REPLICATION_SEEDS.index(s) for s in FRESH_SEEDS]
    fresh_sp = [sp[i] for i in fresh_idx]
    # NOTE: _genuine_seed_values maps list positions through
    # REPLICATION_SEEDS, so it must NOT be called on the fresh
    # sublist (positions 0..6 there are not seeds 7/21/42/...).
    # Use _genuine_seeds directly and map through FRESH_SEEDS.
    from sustained import _genuine_seeds as _gs
    g2_idx, _a, _d = _gs(fresh_sp, "L2")
    g3_idx, _a, _d = _gs(fresh_sp, "L3")
    fresh_genuine = sorted({FRESH_SEEDS[i] for i in g2_idx}
                           | {FRESH_SEEDS[i] for i in g3_idx})
    claims["R-FLUKE"] = (
        len(fresh_genuine) >= 2,
        f"seed 21 is not a fluke (fresh seeds only): "
        f"{len(fresh_genuine)}/7 fresh seeds have a genuine "
        f"sustained jump under (S2,P) (bar >= 2/7; v0.3.0 point "
        f"rate 1/3 expects ~2.3 of 7); genuine fresh seeds "
        f"{fresh_genuine}",
    )
    return claims


def diagnostics(sp, fp):
    """Diagnostic (no-claim) summaries: per-seed event counts and
    first-genuine stages for both cells, and the full locking/jump
    classification table."""
    lines = ["diagnostics (no claim): per-seed sustained counts and "
             "first-genuine stages:"]
    for cell, results in (("(S2,P)", sp), ("(F,P)", fp)):
        for i, s in enumerate(REPLICATION_SEEDS):
            r = results[i]
            lines.append(
                f"  {cell} seed {s}: L2 events "
                f"{[e['k'] for e in r['L2']['events']]}, L3 events "
                f"{[e['k'] for e in r['L3']['events']]}, "
                f"L*={r['locking_stage']}")
    lines.append("locking/jump classification (seed, cell, level, "
                 "L*, k*, class):")
    for (s, cell, level, l_star, k_star, cls) in _lock_class_table_seeds(
            sp, fp):
        lines.append(
            f"  seed {s} {cell} {level}: L*={l_star}, k*={k_star}, "
            f"{cls}")
    return "\n".join(lines)


def main():
    print("consciousness-waves-membrane v0.3.1 (10-seed replication "
          "of the two main cells) — toy simulation of geometry, "
          "NOT consciousness.")
    print("Frozen prereg: PREREG_REPLICATION10.md (2026-12-08). "
          f"Seeds {list(REPLICATION_SEEDS)}. 500 ticks per stage.")
    print()
    sp, fp = [], []
    for s in REPLICATION_SEEDS:
        print(f"--- seed {s} ---")
        sp.append(exp6h(s, wiring="superposition", frame="per-half"))
        print("  exp6h (S2,P) done")
        fp.append(exp6h(s, wiring="fixed", frame="per-half"))
        print("  exp6h (F,P) done")
    print()
    print("=" * 72)
    print("REPLICATION VERDICTS (frozen bars in "
          "PREREG_REPLICATION10.md)")
    print("=" * 72)
    claims = verdicts_replication(sp, fp)
    npass = 0
    ntestable = 0
    for name, (passed, detail) in claims.items():
        if passed is None:
            print(f"{name}: NOT TESTABLE")
        else:
            print(f"{name}: {'PASS' if passed else 'FAIL'}")
            ntestable += 1
            npass += int(passed)
        print(f"  {detail}")
    print()
    print(f"{npass}/{ntestable} testable claims PASS "
          f"({len(claims) - ntestable} not testable).")
    print(diagnostics(sp, fp))
    print("END")
    data = {
        "seeds": list(REPLICATION_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "measure_ticks": 500,
        "equil_ticks": 150,
        "sp": sp,
        "fp": fp,
        "claims": {k: (None if v[0] is None else bool(v[0]), v[1])
                   for k, v in claims.items()},
    }
    with open("results_replication10_data.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
    print("data also written to results_replication10_data.json")
    return claims


if __name__ == "__main__":
    main()
