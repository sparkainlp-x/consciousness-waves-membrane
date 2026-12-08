# PREREGISTRATION — Superposition without the pre-locking fan-out
# (Consciousness Waves Membrane v0.3.0)

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may not
move. This document does NOT change, move, or reinterpret any claim in
PREREG.md (v0.1.0), PREREG_ADDENDUM_2026-12-08.md, or
PREREG_SUSTAINED.md (v0.2.0) — those stay exactly as frozen there.

## Why (the problem it answers)

In v0.2.0 the one genuine merge in the whole experiment happened in
the FIXED-wiring diagnostic, not in superposition: (F,P), seed 21,
L3, k = 5 — levels starting unaligned (PLV 0.287) and locking
exactly as Q jumps (PLV 0.949, ΔPLV 0.560). It cannot happen in the
superposition cells because the superposition wiring carries a
cross-level fan-out (48 edges L2↔L3 at 0.25κ) present from stage 0,
which PRE-LOCKS the levels (level PLV 0.862–0.926 already at stage
0, ~0.98 throughout), so the PLV can never rise across a jump and
the ΔPLV ≥ 0.10 bar can never be met. The superposition does not
create the merge; it bypasses it. Synchronization is still
unanswered (S-H5 not testable, S-H6 failed: no seed had jumps at
both levels).

This experiment removes the confound: rebuild the superposition
cell with W2 as second-neighbour wiring ONLY (no cross-level
fan-out at stage 0); the cross-level edges arrive only through the
zip order, exactly as in the fixed cell. Then the levels start
unaligned in BOTH wirings, and the question becomes clean: does
superposition produce a genuine merge where fixed wiring does,
earlier, later, or not at all?

## The change (exactly one)

- The superposition cell ("S2") is W1 (nearest-neighbour
  honeycomb, 0.5κ) + W2 (second-neighbour honeycomb, 0.25κ) WITHIN
  each patch, and NOTHING ELSE at stage 0: no cross-level fan-out
  edges. The fixed cell ("F") is W1 at full κ, as before. Within a
  level, both wirings total 3κ per interior oscillator (fixed:
  3 × κ; superposition: 3 × 0.5κ + 6 × 0.25κ).
- Everything else is identical to Experiment 5H (v0.2.0): same
  patches (R = 1 → 24 vertices, R = 3 → 96 vertices), same zip
  edge sets and orderings (seed 99 for random), same stages
  (stage s: s L2 zip edges of 24, 4s L3 zip edges of 96), same
  500-tick measurement windows, same sustained-jump and
  genuine-merge definitions, same synchronization definition.

## Structural note (a fact about the code, known before measuring)

In the per-half cells the zip edges connect the two halves WITHIN
each level (L2: groups 0↔1; L3: groups 2↔3); with the fan-out
removed there is NO cross-level coupling in (S2,P) or (F,P), and
the per-group frames pull each group toward its own mean only.
So in per-half cells L2 and L3 are dynamically independent (they
share only the RNG stream); the level PLV is a drift statistic of
two independent frame phases, which rotate at similar rates
(both levels have the same ±Δ structure) and so hold a
quasi-static relative phase once internally locked. A "genuine
merge" in a per-half cell is therefore a within-level Q jump
coinciding with a drift alignment of the two levels — the
experiment measures whether the W2 wiring changes the rate and
timing of such coincidences versus fixed wiring. In the
global-frame cells the single global frame DOES couple the
levels (that is why (S,G) PLV is 0.996–0.997). This note is
recorded so the interpretation is honest; it changes no frozen
bar — the bars below are identical to v0.2.0 so the comparison
with it is clean.

## Setup (reused from v0.2.0, unchanged)

- Frozen parameters: κ = 0.15; κ_p = 0.00; κ_f = 0.15 (frame ON) /
  0.00 (frame OFF control); κ_x = 0.15 (zip-edge coupling);
  σ = 0.30 per-tick angular noise; ω = 0.06 rad/tick; σ_ω = 0.02;
  ring frequency offsets Δ = ±0.02.
- Seeds {7, 21, 42} (same as v0.1.0/v0.2.0). Random zip order uses
  the seeded permutation with seed 99 (same shuffles as v0.2.0:
  the 24 L2 zip edges and the 96 L3 zip edges shuffled
  independently; stage s adds the first s L2 edges of the shuffled
  list and the first 4s L3 edges — lockstep by normalized fraction
  preserved).
- Per stage: equilibrate 150 ticks after adding the edge(s), then
  measure 500 ticks. Initial transient 500 ticks.
- Q definition unchanged: per-level Q = r_level · (1 − S_err_level),
  as in Experiments 4/5H. PLV is measured CONCURRENTLY over each
  500-tick measurement window (same ticks as the Q measurement at
  that stage), between the L2 and L3 level frame phases.
- Levels: L2/L3 only as honeycomb patches (as in Experiments 4/5H);
  L0/L1 have no honeycomb patch.

## Definitions (frozen, identical to v0.2.0)

- **Sustained jump** at stage k (5 ≤ k ≤ 19) holds iff BOTH:
  (i) ΔQ_k = Q[k] − Q[k−1] ≥ 0.10, AND (ii) min(Q[k .. k+5]) ≥
  pre_mean(k) + 0.10, where pre_mean(k) = mean of Q over the 5
  stages immediately before the jump, Q[k−5 .. k−1]. The 2σ
  condition of v0.1.0 stays removed.
- **Genuine merge:** for a sustained jump at k, PLV_pre = PLV at
  stage k−1 and PLV_post = PLV at stage k+5. The merge is genuine
  iff PLV_post ≥ 0.80 AND PLV_post − PLV_pre ≥ 0.10.
- **Synchronization:** the L2 and L3 sustained jumps are
  SYNCHRONIZED if their event stages coincide within ±2
  (|k_L2 − k_L3| ≤ 2) AND the PLV at stage max(k_L2, k_L3) ≥ 0.80.
  First event per level is used when a level has several.
- **Locking stage (frozen diagnostic):** L* = the first stage s
  (0 ≤ s ≤ 20) such that PLV[s .. s+4] are ALL ≥ 0.80 (5
  consecutive stages); else None. The PLV series is per cell
  (one series for the (L2, L3) pair), so L* is per cell. The
  **jump stage** k* is per level: the first sustained-jump stage
  at that level, else None. Classification per (seed, cell,
  level): "locking first" (both exist, L* ≤ k* − 3), "coincident"
  (both exist, |L* − k*| ≤ 2), "jump first" (both exist,
  k* ≤ L* − 3), "locking only" (L* exists, no k*), "jump only"
  (k* exists, no L*), "neither" (neither exists). The full
  classification table is reported for every cell.

## Experiment 6H — honeycomb, superposition without fan-out

Cells (6, mirroring v0.2.0's Experiment 5H):

- (S2,P): superposition-no-fanout + per-half frames, zip order.
  MAIN cell.
- (S2,G): superposition-no-fanout + global frame, zip order.
- (F,P): fixed + per-half frames, zip order. Control
  (replication of v0.2.0).
- (F,G): fixed + global frame, zip order. Diagnostic, no claim.
- (S2,P,OFF): superposition-no-fanout + per-half frames, frame OFF
  (κ_f = 0.00), zip order.
- (S2,P,RAND): superposition-no-fanout + per-half frames, random
  zip order (seed 99).

Frozen claims (median of 3 seeds unless stated):

- **N-H0 (global-frame saturation replicates):** under (S2,G),
  median sustained count = 0 at L2 AND L3, AND median max |ΔQ| <
  0.10 at both levels (no jump possible; baseline saturated).
- **N-H1 (sustained jump exists, per-half frame):** under (S2,P),
  median sustained count ≥ 1 at L2 AND L3.
- **N-H2 (none, frame OFF):** under (S2,P,OFF), median sustained
  count = 0 at L2 AND L3.
- **N-H3 (none, random order):** under (S2,P,RAND), median
  sustained count = 0 at L2 AND L3.
- **N-H4 (the merge is genuine, superposition-no-fanout):** in ≥ 2
  of 3 seeds, at least one sustained jump under (S2,P) (L2 or L3)
  satisfies the genuine-merge condition. If fewer than 2 seeds
  have any sustained jump under (S2,P), N-H4 FAILs (no merge to
  check).
- **N-H5 (synchronization, global frame — CONDITIONAL):** IF ≥ 2
  seeds have a sustained jump at BOTH L2 and L3 under (S2,G),
  then in ≥ 2 of those seeds the jumps synchronize (definition
  above). If fewer than 2 seeds have jumps at both levels under
  (S2,G), N-H5 is reported NOT TESTABLE (not PASS, not FAIL) with
  the reason.
- **N-H6 (synchronization, per-half frame):** under (S2,P), in ≥ 2
  of 3 seeds, sustained jumps at L2 and L3 synchronize
  (definition above). Judged on seeds with jumps at both levels;
  if fewer than 2 seeds have jumps at both levels, N-H6 FAILs.
- **N-H7 (fixed control replicates):** under (F,P), ≥ 1 of 3 seeds
  has a genuine sustained jump (v0.2.0 showed exactly 1: seed 21,
  L3, k = 5). Diagnostic detail: report whether the same
  seed/level/stage reproduces exactly — the (F,P) setup is
  bit-identical to v0.2.0, so exact reproduction is expected, and
  any difference would indicate a setup error.
- **N-H8 (comparison — earlier / later / not at all):** Let G_S =
  the seeds with a genuine sustained jump under (S2,P), and G_F =
  the seeds with a genuine sustained jump under (F,P). For each
  seed in G_S (resp. G_F), its first-genuine-jump stage is the
  earlier of its levels' first genuine jump stages. Let m_S be
  the median first-genuine-jump stage over G_S, and m_F the median
  over G_F (median = middle value, or mean of the two middle
  values for an even count — the waves._median convention).
  N-H8 PASSES iff G_S is non-empty AND (G_F is empty OR
  m_S < m_F). It FAILs iff G_S is empty while G_F is non-empty
  ("not at all"), or G_S is non-empty and m_S ≥ m_F ("later or
  equal"). It is NOT TESTABLE iff both G_S and G_F are empty.
  The outcome label is recorded in every case: "earlier" /
  "later-or-equal" / "not at all" / "both none".
- **N-L1 (two-stage merge):** In ≥ 2 of 3 seeds, under (S2,P), at
  least one level has BOTH a locking stage and a sustained jump
  with locking first (L* ≤ k* − 3, L* the cell's locking stage,
  k* the level's first sustained-jump stage). If fewer than 2
  seeds have both a locking stage and a jump at any level under
  (S2,P), N-L1 FAILs (with the reason). The full locking/jump
  classification table for all cells is reported alongside.

## Runtime estimate (before measuring)

6 cells × 3 seeds × 25 stages × 650 ticks × 240 oscillators ≈
72M oscillator-steps; v0.2.0's honeycomb portion ran in roughly
half of its 358 s total, so ~3–4 min expected, plus PLV
accumulation overhead. Plan for ~5 min.

## Scope / honest limits

- Classical toy only (phase oscillators, stdlib). D is a geometric
  overlap measure, not consciousness or experience. The
  "superposition" is a classical mixture of two wirings, not
  quantum superposition. No claim about real atoms, brains, or
  living organisms.
- A sustained jump is a defined event in this toy's Q series, not
  a discovery about nature. If no sustained jump exists anywhere,
  the answer is that the merge is gradual in this toy — that is
  itself the result.
- Parameters are frozen from v0.1.0/v0.2.0 (precedent), not tuned
  to this data. The ONLY change vs v0.2.0 is the one written
  here: the superposition cell has no cross-level fan-out at
  stage 0, plus the locking-stage diagnostic (frozen above).
