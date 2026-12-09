# PREREGISTRATION — Consciousness Waves Membrane v0.7.0
# The ratio hypothesis behind the prey/predator wall
# (frozen 2026-12-09)

**Frozen before any measurement.** No pilot was run for
this version and no v0.7.0 number was consulted before
freezing: the arms, strengths, seeds, and bars below are
fixed here first. The only numbers cited are v0.5.0's and
v0.6.0's published results, used as the prior
experiments' findings — not as data for this version's
bars. If a claim fails, the bar stays and the failure is
reported.

## The question

v0.5.0 found a structural wall: prey/predator
cross-couplings cannot create a sustained chase between
self-knowing organisms. v0.6.0 tested whether the wall
was the shared pattern — distinct anchors (prey toward 0,
predator toward π/2, orthogonal) — and the wall HELD:
both-on D_prey = 0.0184, D_pred = 0.0243, the same
collapse as v0.5.0. But the single-arm physics changed
completely: the none control went neutral (T = −0.089
vs 0.9445), pursuit's clean gain became +1.0583 and its
clean cost −0.5346, and evasion softened from coherent
anti-pattern (D_prey = −0.8624) to a quadrature
compromise (D_prey = +0.2920).

The v0.6.0 results file's hypothesis: each cross term
(κ_e = κ_h = 0.15) is FIVE times its anchor (κ_p =
0.03), so once both couplings are on, neither ring can
hold a phase long enough to chase or flee from. The wall
may be the RATIO, not the pattern.

The question this version answers: **is the wall the
coupling/anchor ratio?** Bring the ratio near ~1.5 from
BOTH sides and measure the same conditions. If a
sustained chase now exists with D preserved on both
rings, the wall was the ratio — and the side that breaks
it says which lever matters. If both arms still
collapse, the wall is deeper than the ratio too, and
that is the result.

## Design (the intervention, and nothing else)

- Two rings in the membrane, N = 48 oscillators each:
  a PREY ring (group 0) and a PREDATOR ring (group 1).
- **Distinct anchors, as in v0.6.0** — prey toward τ = 0,
  predator toward τ = π/2 (orthogonal). Unchanged.
- **Two arms, each changing ONE thing relative to the
  v0.6.0 baseline** (κ_e = κ_h = 0.15, κ_p = 0.03,
  ratio 5.0):
  - **Arm A "WEAK" (weaker cross-couplings):**
    κ_e = κ_h = 0.05, κ_p = 0.03 (ratio 0.05/0.03
    ≈ 1.67). The cross is gentler; the anchor is
    untouched.
  - **Arm B "STRONG" (stronger anchor):**
    κ_p = 0.10, κ_e = κ_h = 0.15 (ratio 0.15/0.10
    = 1.5). The anchor is stronger; the cross is
    untouched.
- **Everything else is frozen from v0.6.0.** Same
  cross-couplings: prey REPELLED from the predator
  ring's mean phase (evasion, κ_e), predator ATTRACTED
  to the prey ring's mean phase (pursuit, κ_h). Same
  seeds {7, 21, 42}. Same TRANSIENT = 500, MEASURE =
  1500 ticks. Same σ = 0.30, σ_ω = 0.02, ring coupling
  κ = 0.15, offsets (0.0, 0.0), M = 48. Same conditions:
  both, evasion-only, pursuit-only, none. Same ladder
  L0–L4, with one frozen design choice (see below).
  L5 animal and L6 human are NAMED as next steps, NOT
  built here.

## Frozen design choice: the ladder's lower rungs

L0–L2 are single-ring configurations (flower, tree,
insect) that contain no predator ring and no
cross-coupling. They are the membrane's baseline, not
the arm's intervention, so they are FROZEN IDENTICAL
across both arms at κ_p = 0.03, exactly as in v0.5.0
and v0.6.0. Only L3/L4 come from each arm's own
both-on two-ring run (with that arm's κ_p). This keeps
the arms comparable: any ladder difference between
arms is a difference in L3/L4 alone. The alternative
(L0–L2 with each arm's κ_p) would mix anchor
strengths into the ladder's lower rungs and confound
the R4 reading; it is rejected here, stated before
measuring.

## Operational definitions (toy parameters, not animal behavior)

Unchanged from v0.6.0: D is measured against each
ring's OWN target (D_prey = time-mean mean cos(e_i),
target 0; D_pred = time-mean mean cos(e_i − π/2) =
time-mean mean sin(e_i), target π/2). r_prey, r_pred,
Φ_prey, Φ_pred, T, E, mean |Δ|, locked/antipode
fractions, and the chase cycle (autocorrelation of
cos Δ, same dip-then-rise rule) are computed in the
shared error frame, unchanged. The internal-consistency
checks hold per arm: D_prey(pursuit-only) =
D_prey(none) and D_pred(evasion-only) = D_pred(none)
exactly, because a ring with no cross-coupling is
independent of the other ring.

The ratio is defined per arm as κ_cross / κ_p, where
κ_cross = κ_e = κ_h (the two cross-couplings are
always equal in this version, as in v0.5.0/v0.6.0):
arm A 0.05/0.03 ≈ 1.67, arm B 0.15/0.10 = 1.5,
baseline v0.6.0 0.15/0.03 = 5.0.

## Why each arm should matter (reasoning, not a bar)

- **Arm A (weaker cross):** the cross pulls each ring
  off its target less hard. Single-arm compromises
  should sit closer to the anchors: evasion-only
  D_prey above v0.6.0's 0.2920, pursuit-only D_pred
  above v0.6.0's 0.2302, both closer to their none
  values (0.7830, 0.7648). Both-on D should rise above
  v0.6.0's ~0.02. But there is a real tension: a
  chase cycle NEEDS drive, and D-preservation needs
  gentleness — R3 (amplitude ≥ 0.30) may fail on
  amplitude even if R6 passes. That split, if it
  appears, is a finding, not a contradiction.
- **Arm B (stronger anchor):** each ring holds its own
  target harder against the same 90° cross pull.
  Single-arm compromises should sit closer to the
  anchors than v0.6.0's (arccos 0.292 ≈ 73° and
  arccos 0.230 ≈ 77° from target); the compromise
  angle shifts toward the anchor. Both-on D should
  rise above v0.6.0's ~0.02. The none control's T
  should stay neutral (Δ ≈ π/2 regardless of how
  tightly the rings sit at their targets) — R7 tests
  this per arm.
- **If both arms still collapse** (both-on D ≈ 0.02
  in both), the ratio is ruled out as the wall's
  cause at these two points, and the wall is deeper
  than the ratio too — the cross-coupling dynamics
  themselves, at any ratio near 1.5–5, cannot hold a
  chase between coherent rings. The next candidates
  would then be the strong-coupling cell (0.30, 0.30)
  at distinct anchors, or a structural change (L5).

## Expectations (stated before measuring; they are not bars)

- **R4 is expected to fail at the L1→L2 step
  regardless of arm.** L0/L1/L2 are the same
  single-ring configurations as v0.5.0/v0.6.0 (L1 =
  0.9778, L2 = 0.7918 there): noise lowers D by
  construction, so the ladder cannot be monotone. The
  ladder claim is kept with its frozen bar because the
  claim structure is frozen — the failure at the
  insect step is a property of the ladder's
  definition, not of the ratio design.
- **R1 is expected to fail in both arms.** Pursuit-only
  leaves the prey untouched (D_prey ≈ 0.78, as in
  v0.5.0/v0.6.0), so both-on would have to EXCEED
  that by +0.05 while the prey is fleeing. The
  diagnostic of interest is the SIZE of the D_prey
  loss (pursuit-only minus both-on) against v0.6.0's
  0.7646: a smaller loss means the ratio softened
  the wall even if the bar is not met.
- **R6 is the direct test, per arm.** Both D ≥ 0.50
  in the both-on run is the "chase with D preserved"
  test. In v0.6.0 it failed at D_prey = 0.018,
  D_pred = 0.024. If it passes in an arm, the wall
  was the ratio — from that side. If it fails by a
  similar margin in both arms, the wall is deeper
  than the ratio.
- **R3 carries a tension warning (arm A especially).**
  The amplitude bar (≥ 0.30) was written for a chase
  driven at κ = 0.15. At κ = 0.05 the drive is
  three times weaker, so a small amplitude does not
  by itself mean "no chase" — the results file must
  report the amplitude against the single-arm and
  none controls, and must not re-interpret a small
  amplitude as a cycle. The bar stays as written.
- **R2 and R5 carry the same degeneracy warning as
  v0.6.0.** If R2 passes because evasion-only pins
  T ≈ −1, the results file must say so; the clean
  pursuit measure is T(pursuit-only) − T(none). If
  R5 passes because the both-on churn costs D_pred,
  the results file must say so; the clean pursuit-cost
  measure is D_pred(pursuit-only) − D_pred(none).
  Both clean measures are reported per arm.

## Claims (frozen bars; judged on 3-seed means, per arm)

R1–R7 are the v0.6.0 claims, bars unchanged, judged
SEPARATELY in each arm. R8 is new in v0.7.0: the
cross-arm headline claim about the ratio itself.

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
- **R7** (the neutral control): with no coupling, the
  rings sit at their own targets, so the tracking
  baseline is neutral: |T| with no coupling (3-seed
  mean) ≤ 0.20.
- **R8** (NEW — the ratio headline, cross-arm): the
  wall breaks from at least one side: AT LEAST ONE
  of the two arms passes R6 (both D ≥ 0.50 in the
  both-on run). If neither arm passes R6, R8 fails
  and the wall is deeper than the ratio too. The side
  diagnostic is reported, not separately barred: if
  exactly one arm passes R6, that side broke the
  wall; if both pass, both levers work; if neither
  passes, neither does.

Score is reported per arm (X/7 for R1–R7) plus R8
separately: e.g. "Arm A 4/7, Arm B 2/7, R8 PASS".

## Regression gates (must pass before any verdict is read)

1. The ratio module at baseline parameters (κ_e =
   κ_h = 0.15, κ_p = 0.03) reproduces v0.6.0
   `exp_anchors` bit-for-bit for seed 7, all four
   conditions (same D, r, T, chase amplitude —
   including both-on, where the dynamics sit at the
   same fixed point under identical parameters and
   seeds, so bit-for-bit holds). This gate proves the
   new driver changes nothing at baseline.
2. Arm A none condition reproduces v0.6.0's none
   condition bit-for-bit for seed 7 (same κ_p, same
   couplings-off parameters — a consequence of gate 1,
   asserted on the arm driver itself).

   **Correction note (2026-12-09, BEFORE any v0.7.0
   measurement was read — no claim bar is changed):**
   the filed v0.6.0 data differs by ONE float ulp from a
   fresh run on Python 3.11 (D_prey ...337 filed vs
   ...338 fresh; T likewise), because the filed data was
   written by the Python 3.12 run and `_phasors()` uses
   `sum()`, which is compensated on 3.12 and naive on
   3.11. The gate as first written (bit-for-bit against
   the filed JSON) is therefore unpassable on 3.11 for a
   reason that has nothing to do with the driver. It is
   restated as: (a) bit-for-bit against `exp_anchors`
   on the SAME interpreter (the real "no accidental
   change" check), and (b) within 1e-12 of the filed
   v0.6.0 values. The v0.6.0 results file's "bit-identical
   across interpreters" sentence for the none condition
   was overstated by that same 1 ulp.
3. Per-oscillator coupling totals per arm: 0.30 ring +
   the ring's cross-coupling — arm A 0.35 both-on,
   arm B 0.45 both-on (0.30 with both off in both
   arms) — asserted inside `exp_ratio` on every run,
   as in v0.6.0.
4. Anchor-target convergence with the STRONGER anchor
   (κ_p = 0.10, arm B): with κ = 0, σ = 0, σ_ω = 0,
   κ_e = κ_h = 0, after TRANSIENT ticks the
   predator's own-target D exceeds 0.999 and
   |Φ_pred − π/2| < 0.01 (same as v0.6.0 gate 2, at
   the stronger anchor).
5. With τ_pred = 0.0, κ_e = κ_h = 0, and the v0.4.0
   groups [(48, +DELTA), (48, −DELTA)], group 0's D
   reproduces the frozen v0.4.0 OFF value for seed 7,
   σ = 0.30 — 0.3843339208622494
   (results_opposing_data.json) — within 1e-12
   (same as v0.6.0 gate 4, through the ratio module).
6. Verdict logic on synthetic measures: an all-pass
   case passes R1–R7 in one arm; a falsifier case
   fails R1/R2/R3/R4/R6/R7 and passes R5; and the R8
   logic passes when exactly one arm's synthetic R6
   passes and fails when neither arm's does.

**Cross-interpreter rule (carried from v0.6.0, with
the corrected tolerance):** no gate asserts exact
equality on both-on values. The both-on condition is
chaotic across interpreters (v0.6.0: D_prey 0.0184 vs
0.0014, D_pred 0.0243 vs 0.0371, chase amplitude
0.0610 vs 0.1166 between Python 3.12 and 3.11 —
verdicts stable, exact values interpreter-dependent).
Treat both-on D as accurate to about ±0.02 and the
chase amplitude to about ±0.06 (v0.6.0's amplitude
spread, 0.056, slightly exceeded the old ±0.05
estimate — that estimate was approximate, and no
verdict depended on it). The full suite is run on
both interpreters and all verdicts must reproduce;
exact both-on values may differ within those
tolerances.

## Diagnostics (reported, not judged)

Per arm, condition, and seed: D_prey, D_pred, r_prey,
r_pred, T, E, mean |Δ|, fraction of ticks with
|Δ| < 0.5 (locked) and |Δ| > 2.5 (antipode), chase
amplitude / period / dip lag, and the full Δ series
(in the data JSON, for recomputation). Plus the
per-arm comparison against v0.6.0: D_prey loss
(pursuit-only minus both-on), D_pred pursuit-only
minus none (the clean pursuit cost), T(pursuit-only)
minus T(none) (the clean pursuit gain), T(none), and
the single-arm compromise angles arccos(D) for
evasion-only D_prey and pursuit-only D_pred. Plus the
cross-arm comparison: both-on D_prey/D_pred, chase
amplitude, and R6 verdict per arm.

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
different stored pattern in any physical sense. The
ratio κ_cross/κ_p is a toy parameter ratio, not a
physical constant.

## Next-step candidates (named, NOT built here)

- The (0.30, 0.30) strong-coupling cell at distinct
  anchors: v0.5.0 found a strong cycle (0.41–0.53)
  only where D had collapsed — does it survive the
  neutral baseline?
- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
- A ratio sweep (finer steps between 1.5 and 5.0) if
  exactly one side breaks the wall — where is the
  threshold?
