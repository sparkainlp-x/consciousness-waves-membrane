# PREREGISTRATION — 10-seed replication of the two main cells
# (Consciousness Waves Membrane v0.3.1)

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may not
move. This document does NOT change, move, or reinterpret any claim
in PREREG.md (v0.1.0), PREREG_ADDENDUM_2026-12-08.md,
PREREG_SUSTAINED.md (v0.2.0), or PREREG_NOFANOUT.md (v0.3.0) —
those stay exactly as frozen there.

## Why (the problem it answers)

The entire v0.3.0 comparison rests on a SINGLE coincident data
point: one genuine merge in superposition-no-fan-out and one in
fixed wiring, both in seed 21 at stage 5. And synchronization has
now failed to become testable three times running (no seed with
jumps at both levels). This run turns the single point into a
distribution and gives synchronization ten chances instead of
three: rerun ONLY the two main cells, (S2,P) and (F,P), with 10
seeds — the frozen {7, 21, 42} plus 7 fresh seeds.

## Seed set (frozen before any measurement)

REPLICATION_SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31).

The 7 fresh seeds {3, 11, 13, 17, 23, 29, 31} are small primes,
chosen before any measurement on them, and are distinct from every
seed used anywhere in this package so far: the run seeds {7, 21,
42} and the random-order shuffle seed 99. No seed is picked,
changed, or replaced after seeing results; any seed that fails or
errors is reported as such, never silently replaced. The frozen
three come first in the list so their indices (0, 1, 2) match
v0.1.0–v0.3.0; seed 21 is index 1.

## Setup (reused from v0.3.0, unchanged)

- Cells: (S2,P) superposition-no-fanout + per-half frames, zip
  order (MAIN cell) and (F,P) fixed + per-half frames, zip order
  (control). NO other cells: no global frame, no frame-OFF, no
  random order in this run.
- Same patches (R = 1 → 24 vertices, R = 3 → 96 vertices), same
  zip edge sets and orderings, same stages (stage s: s L2 zip
  edges of 24, 4s L3 zip edges of 96), same 500-tick measurement
  windows (EQUIL 150 ticks after each stage, TRANSIENT 500 ticks),
  same sustained-jump and genuine-merge definitions, same
  synchronization definition, same locking-stage diagnostic.
- Frozen parameters: κ = 0.15; κ_p = 0.00; κ_f = 0.15 (frame ON);
  κ_x = 0.15 (zip-edge coupling); σ = 0.30 per-tick angular
  noise; ω = 0.06 rad/tick; σ_ω = 0.02; ring frequency offsets
  Δ = ±0.02.
- Implementation: reuse `exp6h` from `nofanout.py` and the
  detector/helpers from `sustained.py` WITHOUT modifying either.
  New code only: `replication10.py` (verdicts), `run_replication10.py`
  (runner), `tests_replication10.py` (tests).

## Definitions (frozen, identical to v0.2.0/v0.3.0)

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
- **Locking stage:** L* = the first stage s (0 ≤ s ≤ 20) such
  that PLV[s .. s+4] are ALL ≥ 0.80 (5 consecutive stages); else
  None. Per cell (one PLV series for the (L2, L3) pair).
- **First-genuine-jump stage** per seed and cell: the earlier of
  the seed's levels' first genuine sustained-jump stages, else
  None. **Locking-first** per (seed, cell, level): both L* and
  k* exist and L* ≤ k* − 3.

## Why rates, and why these bars

v0.3.0's bars were medians over 3 seeds and mostly FAILED at the
observed rates (sustained jumps in (S2,P): 1/3 seeds; genuine:
1/3; synchronized: 0/3). A replication must test whether those
rates HOLD, not whether they exceed one half. Every rate bar
below is therefore set at the v0.3.0 observed rate, rounded down
to a count out of 10: 1/3 of 10 is 3.33, so the bar is ≥ 3/10.
A PASS means the v0.3.0 rate replicates; a FAIL means it
collapses toward zero. Medians are still reported alongside, for
comparability with v0.3.0. The one exception is R-L2 (locking
agreement), where v0.3.0 showed 3/3 agreement, so the bar is the
same rate rounded down: ≥ 7/10.

## Frozen claims (rates over 10 seeds unless stated)

- **R-H1 (sustained jump exists, S2,P):** the fraction of seeds
  with ≥ 1 sustained jump under (S2,P) is ≥ 3/10 at L2 AND
  ≥ 3/10 at L3. Medians reported alongside.
- **R-H4 (the merge is genuine, S2,P):** ≥ 3 of 10 seeds have a
  genuine sustained jump under (S2,P) (L2 or L3). If fewer than
  3 seeds have any sustained jump under (S2,P), R-H4 FAILs (no
  merge to check).
- **R-H6 (synchronization, per-half frame):** ≥ 3 of 10 seeds
  have synchronized sustained jumps under (S2,P) (definition
  above). If fewer than 3 seeds have jumps at BOTH levels under
  (S2,P), R-H6 FAILs (same rule as N-H6, scaled: the
  both-levels precondition is ≥ 3 of 10, not ≥ 2 of 3).
- **R-H7 (fixed control replicates):** ≥ 3 of 10 seeds have a
  genuine sustained jump under (F,P), AND seed 21 reproduces its
  v0.2.0/v0.3.0 merge exactly (L3, first event k = 5, genuine by
  the frozen definition). If seed 21 does NOT reproduce, R-H7
  FAILs with the reason (that would indicate a setup error: the
  (F,P) setup is bit-identical to v0.2.0/v0.3.0).
- **R-H8 (comparison — earlier / later / not at all):** Let m_S
  be the median first-genuine-jump stage over the seeds with a
  genuine sustained jump under (S2,P), and m_F the median over
  the seeds with one under (F,P) (median = middle value, or mean
  of the two middle values for an even count — the waves._median
  convention). R-H8 PASSES iff both sets are non-empty AND
  m_S < m_F (superposition strictly earlier). It FAILs iff
  (S2,P) is empty while (F,P) is non-empty ("not at all"), or
  both are non-empty and m_S ≥ m_F ("later-or-equal"). It is NOT
  TESTABLE iff both sets are empty. If (S2,P) is non-empty and
  (F,P) is empty, R-H8 PASSES ("earlier — fixed has none"). The
  outcome label is recorded in every case, AND the full
  distributions (per-seed first-genuine stages in each wiring,
  not just the medians) are reported.
- **R-L1 (two-stage merge):** ≥ 3 of 10 seeds are locking-first
  in (S2,P) — at least one level with both a locking stage and a
  sustained jump with L* ≤ k* − 3. If fewer than 3 seeds have
  both a locking stage and a jump at any level under (S2,P),
  R-L1 FAILs (with the reason). The full locking/jump
  classification table for both cells is reported alongside.
- **R-L2 (locking stage agrees across wirings):** in ≥ 7 of 10
  seeds, the locking stage L* is identical in (S2,P) and (F,P)
  (equality includes both-None: if neither cell locks in a seed,
  that seed counts as agreement). v0.3.0 showed 3/3 agreement;
  the bar is the same rate rounded down. The per-seed L* table
  for both cells is reported.
- **R-FLUKE (seed 21 is not a fluke):** among the 7 FRESH seeds
  only, ≥ 2 have a genuine sustained jump under (S2,P).
  Rationale, frozen: under the fluke hypothesis (the v0.3.0
  result was a one-seed accident, true rate ≈ 0 among fresh
  seeds) ≥ 2 genuine in 7 would be unlikely; under the v0.3.0
  point rate of 1/3, ~2.3 of 7 are expected. R-FLUKE is judged
  on fresh seeds only, so the frozen seed 21 cannot carry it.

## Runtime estimate (before measuring)

v0.3.0 ran 6 cells × 3 seeds = 18 cell-runs in ~153 s, i.e.
~8.5 s per cell-run. This run is 2 cells × 10 seeds = 20
cell-runs, so ~170 s expected (about 3 min), plus verdict
overhead. Plan for ~5 min.

## Scope / honest limits

- Classical toy only (phase oscillators, stdlib). D is a
  geometric overlap measure, not consciousness or experience.
  The "superposition" is a classical mixture of two wirings, not
  quantum superposition. No claim about real atoms, brains, or
  living organisms.
- A sustained jump is a defined event in this toy's Q series, not
  a discovery about nature. If the genuine-merge rate collapses
  toward zero at 10 seeds, the answer is that seed 21 was a
  fluke and the merge is rarer than v0.3.0 suggested — that is
  itself the result.
- Parameters are frozen from v0.1.0–v0.3.0 (precedent), not tuned
  to this data. The ONLY changes vs v0.3.0 are the ones written
  here: 10 seeds (7 fresh, frozen above) and rate-framed bars.
