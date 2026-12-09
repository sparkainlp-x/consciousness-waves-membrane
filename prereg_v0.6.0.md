# PREREGISTRATION — Consciousness Waves Membrane v0.6.0
# Distinct anchor patterns for prey and predator
# (frozen 2026-12-09)

**Frozen before any measurement.** No pilot was run for
this version and no v0.6.0 number was consulted before
freezing: the strengths, seeds, and bars are carried over
from v0.5.0 unchanged, and the only numbers cited below
are v0.5.0's published results, used as the prior
experiment's findings — not as data for this version's
bars. If a claim fails, the bar stays and the failure is
reported.

## The question

v0.5.0 found a structural wall: in a membrane where all
rings share ONE stored pattern, prey/predator
cross-couplings cannot create a sustained chase between
self-knowing organisms. The shared pattern pins both rings
to the same phase (T = 0.94 with no coupling at all);
evasion can only mean coherent anti-pattern (D_prey =
−0.86, at the antipode 100% of the time); pursuit can
only mean extra anchoring (D_pred = 0.91); together they
churn both rings incoherent (r ≈ 0.37). The chase cycle
exists only where D has collapsed.

The question this version answers: **was the wall the
shared pattern, or something deeper?** Give each ring its
OWN anchor pattern and measure the same conditions. If a
sustained chase now exists with D preserved on both rings,
the wall was the shared pattern. If the same collapse
returns, the wall is deeper than the anchor — the
cross-couplings themselves, at these strengths, cannot
hold a chase between coherent rings.

## Design (the intervention, and nothing else)

- Two rings in the membrane, N = 48 oscillators each:
  a PREY ring (group 0) and a PREDATOR ring (group 1).
- **Distinct anchor patterns** — the ONLY change from
  v0.5.0. The prey ring's anchor target is τ_prey = 0
  (the membrane's stored pattern, as before). The
  predator ring's anchor target is τ_pred = π/2 — an
  ORTHOGONAL target (the exact design named in the
  v0.5.0 prereg's next-step list). The anchor term for
  group g is −κ_p · sin(e_i − τ_g): prey −κ_p · sin(e_i)
  (unchanged), predator +κ_p · cos(e_i).
- **Everything else is frozen from v0.5.0.** Same
  cross-couplings: prey REPELLED from the predator
  ring's mean phase (evasion, κ_e), predator ATTRACTED
  to the prey ring's mean phase (pursuit, κ_h). Same
  main strengths κ_e = κ_h = 0.15. Same seeds {7, 21,
  42}. Same TRANSIENT = 500, MEASURE = 1500 ticks.
  Same σ = 0.30, σ_ω = 0.02, ring coupling κ = 0.15,
  anchor κ_p = 0.03, offsets (0.0, 0.0), M = 48.
  Same conditions: both, evasion-only, pursuit-only,
  none. Same ladder L0–L4 (L0/L1/L2 single-ring
  configs unchanged; L3/L4 from the both-on run).
  L5 animal and L6 human are NAMED as next steps, NOT
  built here.

## Operational definitions (toy parameters, not animal behavior)

- D is measured against each ring's OWN target:
  - D_prey = time-mean mean cos(e_i) of the prey ring
    (target 0 — unchanged from v0.5.0).
  - D_pred = time-mean mean cos(e_i − π/2) = time-mean
    mean sin(e_i) of the predator ring (target π/2).
- r_prey, r_pred = time-mean |mean phasor| per ring
  (unchanged — coherence is target-independent).
- Φ_prey, Φ_pred = the rings' mean error-phasor
  directions in the SHARED error frame (unchanged).
  T = time-mean cos(Δ), Δ = Φ_pred − Φ_prey (wrapped),
  E = 1 − T, mean |Δ|, locked/antipode fractions, and
  the chase cycle (autocorrelation of cos Δ, same
  dip-then-rise rule as v0.5.0) are all computed in the
  shared frame, unchanged.
- The internal-consistency checks change: in v0.5.0,
  D_prey(pursuit-only) = D_prey(none) and
  D_pred(evasion-only) = D_pred(none) exactly, because
  a ring with no cross-coupling is independent of the
  other ring. Those equalities still hold in v0.6.0
  (same argument, own-target D) and are reported.

## Why this design should matter (reasoning, not a bar)

The anchor conflict softens from 180° to 90°:

- v0.5.0: evasion's target (Φ_pred + π ≈ π) directly
  opposed the prey's anchor (0); pursuit's target
  (Φ_prey ≈ 0) directly aligned with the predator's
  anchor (0). Evasion destroyed D_prey; pursuit raised
  D_pred (+0.143 over none).
- v0.6.0: the predator sits near π/2 (its anchor), so
  evasion's target for the prey is Φ_pred + π ≈ 3π/2
  (−π/2) — 90° from the prey's anchor at 0, not 180°.
  The prey's mean phase sits near 0, so pursuit's
  target for the predator is Φ_prey ≈ 0 — 90° from the
  predator's anchor at π/2, not aligned with it.
  Pursuit should now COST the predator D (it pulls the
  predator off its own anchor), where in v0.5.0 it
  helped. That cost is a diagnostic, reported — the
  clean measure is D_pred(pursuit-only) − D_pred(none).
- The none control should now be NEUTRAL: Φ_prey ≈ 0,
  Φ_pred ≈ π/2, so Δ ≈ π/2 and T(none) ≈ 0 — instead
  of v0.5.0's T(none) = 0.94. Claim R7 tests this
  directly. If R7 passes, the pursuit-only vs none
  comparison (T and D_pred) becomes interpretable for
  the first time: pursuit's real contribution, measured
  against a neutral baseline instead of an aligned one.

## Expectations (stated before measuring; they are not bars)

- **R4 is expected to fail at the L1→L2 step
  regardless of anchors.** L0/L1/L2 are the same
  single-ring configurations as v0.5.0 (L1 = 0.9778,
  L2 = 0.7918 there): noise lowers D by construction,
  so the ladder cannot be monotone. The ladder claim
  is kept with its frozen bar because the task's claim
  structure is frozen — the failure at the insect step
  is a property of the ladder's definition, not of the
  anchor design.
- **R1 is expected to fail.** Pursuit-only leaves the
  prey untouched (D_prey ≈ 0.78, as in v0.5.0), so
  both-on would have to EXCEED that by +0.05 while
  the prey is fleeing. The diagnostic of interest is
  the SIZE of the D_prey loss (pursuit-only minus
  both-on) against v0.5.0's 0.855: a smaller loss
  means the distinct anchors softened the wall even
  if the bar is not met.
- **R6 is the direct test.** Both D ≥ 0.50 in the
  both-on run is the "chase with D preserved" test.
  In v0.5.0 it failed at D_prey = −0.07, D_pred =
  0.14. If it passes here, the wall was the shared
  pattern. If it fails by a similar margin, the wall
  is deeper.
- **R2 and R5 carry the same degeneracy warning as
  v0.5.0.** If R2 passes because evasion-only pins
  T ≈ −1 (prey at −π/2, predator at π/2, Δ ≈ π),
  the results file must say so; the clean pursuit
  measure is T(pursuit-only) − T(none). If R5 passes
  because the both-on churn costs D_pred, the
  results file must say so; the clean pursuit-cost
  measure is D_pred(pursuit-only) − D_pred(none).

## Claims (frozen bars; judged on 3-seed means)

R1–R6 are the v0.5.0 bars, unchanged. R7 is new in
v0.6.0: it tests the design's own premise (the neutral
control).

- **R1**: prey evasion sustains self-knowing under
  pursuit: D_prey with evasion (both on) exceeds
  D_prey with pursuit-only (no evasion) by ≥ +0.05.
- **R2**: predator pursuit raises tracking: T with
  pursuit (both on) exceeds T with evasion-only (no
  pursuit) by ≥ +0.10.
- **R3**: the chase cycle exists: the autocorrelation
  peak of cos Δ (both on) has amplitude ≥ 0.30, and
  the no-coupling control has no such peak (amplitude
  < 0.10). If Δ collapses to a constant, the claim
  fails.
- **R4** (the ladder — genuine falsifier): D rises
  pro-rata with level — D increases monotonically
  across L0 → L1 → L2 → L3 → L4 (flower < tree <
  insect < prey < predator), each step ≥ +0.02.
- **R5** (trade-off): the predator's tracking costs
  the predator's self-knowing: D_pred with pursuit
  (both on) is BELOW D_pred with evasion-only (no
  pursuit) by ≥ 0.03.
- **R6** (stability falsifier): no extinction — after
  2000 ticks, both D_prey and D_pred stay ≥ 0.50 with
  both couplings on. If the predator catches the prey
  (T → 1 and D_prey collapses), the cycle dies and
  the claim fails.
- **R7** (new — the neutral control): with no
  coupling, the rings sit at their own targets, so
  the tracking baseline is neutral: |T| with no
  coupling (3-seed mean) ≤ 0.20. (v0.5.0: T(none) =
  0.9445 — the shared pattern aligned the rings.)

## Regression gates (must pass before any verdict is read)

1. With τ_pred = 0.0 and κ_e = κ_h = 0,
   DistinctAnchorSystem reproduces PreyPredSystem
   bit-for-bit (same seed, same groups, 50 ticks).
   The step mirrors PreyPredSystem.step() line for
   line except for the generalized anchor term, which
   reduces to −κ_p · sin(e_i) at τ = 0.
2. Anchor-target convergence (deterministic): with
   κ = 0, σ = 0, σ_ω = 0, κ_e = κ_h = 0, after
   TRANSIENT ticks the predator ring's own-target D
   exceeds 0.999 and |Φ_pred − π/2| < 0.01. (If the
   π/2 anchor's sign were flipped, the predator
   would converge to −π/2 and own-target D would be
   ≈ −1 — this gate fails loudly on a sign error.)
3. Per-oscillator coupling totals: 0.30 ring + the
   ring's cross-coupling (0.45 both-on, 0.30 with
   both off) — the same totals as v0.5.0; the anchor
   targets change no coupling.
4. With τ_pred = 0.0, κ_e = κ_h = 0, and the v0.4.0
   groups [(48, +DELTA), (48, −DELTA)], group 0's D
   reproduces the frozen v0.4.0 OFF value for seed 7,
   σ = 0.30 — 0.3843339208622494
   (results_opposing_data.json) — within 1e-12.

**Cross-interpreter rule (carried from v0.5.0):** no
gate asserts exact equality on both-on values. The
both-on condition is chaotic across interpreters
(v0.5.0: D_prey −0.0709 vs −0.0723, D_pred 0.1249 vs
0.1417, chase amplitude 0.1850 vs 0.1441 between
Python 3.11 and 3.12 — verdicts stable, exact values
interpreter-dependent). Treat both-on D as accurate
to about ±0.02 and the chase amplitude to about
±0.05. The full suite is run on both interpreters
and all verdicts must reproduce; exact both-on
values may differ.

## Diagnostics (reported, not judged)

Per condition and seed: D_prey, D_pred, r_prey,
r_pred, T, E, mean |Δ|, fraction of ticks with
|Δ| < 0.5 (locked) and |Δ| > 2.5 (antipode), chase
amplitude / period / dip lag, and the full Δ series
(in the data JSON, for recomputation). Plus the
v0.5.0-vs-v0.6.0 comparison: D_prey loss
(pursuit-only minus both-on), D_pred pursuit-only
minus none (the clean pursuit cost), T(pursuit-only)
minus T(none) (the clean pursuit gain), and T(none).

## Limits

Classical toy only. D is geometric overlap, not
consciousness or experience. Prey, predator, evasion,
pursuit, tracking, and the chase cycle are named
coupling rules between rings of oscillators, not
animal behavior. No claim about real flowers, trees,
insects, animals, brains, or living organisms. The
ladder is a sequence of toy configurations, not an
evolutionary claim about nature. The distinct anchor
is a phase offset (π/2) on a toy cylinder, not a
different stored pattern in any physical sense.

## Next-step candidates (named, NOT built here)

- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
- Stronger/weaker cross-coupling sweeps at distinct
  anchors (does the chase appear at (0.30, 0.30) with
  D preserved, where v0.5.0 found a strong cycle only
  where D had collapsed?).
