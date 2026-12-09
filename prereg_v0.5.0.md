# PREREGISTRATION — Consciousness Waves Membrane v0.5.0
# The prey-and-predator experiment (frozen 2026-12-08)

**Frozen before the full measurement.** The only data
consulted before freezing are the disclosed pilot sweeps
below (strength choice + measure validation). No claim bar
was fitted to any pilot number; the bars R1–R6 are the ones
given in the task brief, unchanged. If a claim fails, the
bar stays and the failure is reported.

## The question

Jean's directive (Dec 8, 2026): after the steps of the
flowers, trees, insects, can the membrane hold live
organisms with a prey level and a predator level of
consciousness — the predator coming just before the animal,
the animal just before the human? The ladder named: flowers
→ trees → insects → prey → predator → animal → human. This
version builds L3 (prey) and L4 (predator). L5 animal (both
evasion and pursuit in one organism) and L6 human
(calibrator loop + projection) are NAMED as the next steps,
NOT built here.

## Operational definitions (toy parameters, not animal behavior)

- Two rings in the membrane, N = 48 oscillators each: a
  PREY ring (group 0) and a PREDATOR ring (group 1).
- Both rings share the membrane's stored pattern (error 0)
  and the same anchor κ_p = 0.03 toward it — this is the
  membrane's frozen machinery (waves.py, untouched). The
  prey's "home" pattern and the predator's target pattern
  are that same stored pattern; what differs between the
  rings is the cross-coupling, not the pattern.
- Prey dynamics: anchored toward the pattern and REPELLED
  from the predator ring's mean phase — evasion:
  −κ_e · sin(Φ_pred − e_i) per prey oscillator, i.e.
  +κ_e · sin(e_i − Φ_pred), stable at e_i = Φ_pred + π.
- Predator dynamics: anchored toward the pattern and
  ATTRACTED to the prey ring's mean phase — pursuit (hunt):
  +κ_h · sin(Φ_prey − e_i) per predator oscillator, stable
  at e_i = Φ_prey.
- Observables (geometric overlaps, the same D language as
  the membrane):
  - D_prey = time-mean mean cos(error) of the prey ring.
  - D_pred = time-mean mean cos(error) of the predator ring.
  - T = tracking = time-mean cos(Δ), Δ = Φ_pred − Φ_prey
    (wrapped to (−π, π]): the predator's knowing of the prey.
  - E = evasion gap = 1 − T.
  - Chase cycle: the autocorrelation of cos Δ over the
    measure window (see "Chase-cycle rule" below).
- Controls: none (κ_e = κ_h = 0), evasion only (κ_e, 0),
  pursuit only (0, κ_h), both on (κ_e, κ_h).
- The ladder (same run, same machinery):
  - L0 flower: single ring, anchor only, σ = 0, no local
    coupling (κ = 0, κ_f = 0). Note: the ring still carries
    the membrane's natural-frequency spread σ_ω = 0.02, so
    an uncoupled ring disperses and D is NOT ≈ 1 (pilot:
    D ≈ 0.79). "Pure pattern" means the anchor-only
    configuration, not D ≈ 1.
  - L1 tree: single ring, anchor + local coupling (κ = 0.15)
    + low noise σ = 0.05.
  - L2 insect: single ring, anchor + local coupling
    (κ = 0.15) + high noise σ = 0.30.
  - L3 prey: D_prey from the both-on two-ring run.
  - L4 predator: D_pred from the both-on two-ring run.

## Frozen parameters

- Seeds {7, 21, 42} (the membrane's established seeds).
- M = 48 per ring; frequency offsets (0.0, 0.0) — no
  built-in drift, so any chase cycle comes from the
  couplings alone (the ±DELTA offsets of v0.4.0 would drive
  Δ around the circle once per ~157 ticks).
- Ring coupling κ = 0.15 per edge (total 0.30 per
  oscillator, as in v0.4.0); anchor κ_p = 0.03;
  σ = 0.30 (package default); σ_ω = 0.02 (package default).
- TRANSIENT = 500 ticks, MEASURE = 1500 ticks.
- Main strengths κ_e = κ_h = 0.15 (see pilot: the grid's
  center, the "moderate" strength; it also matches the
  membrane's κ_f = 0.15 scale).

## Pilot (disclosed — run BEFORE this prereg was frozen)

A 5×5 grid (κ_e, κ_h ∈ {0.05, 0.10, 0.15, 0.20, 0.30}),
seed 7 only, σ = 0.30, both-on, plus single-arm cells on
the diagonal and the none control, plus ladder singles
L0/L1/L2 (seed 7). The pilot chose ONLY the strengths; it
did not judge any claim and no bar was moved. Its findings
are disclosed here because they shape how the results must
be read:

1. **No cell was healthy.** In every both-on cell the
   rings churn toward incoherence (seed 7: D_prey −0.58…+0.08,
   D_pred 0.08…0.51 across the grid; at the frozen
   (0.15, 0.15): D_prey = −0.069, D_pred = 0.141, T = −0.049).
   The strength choice is therefore the grid's center, not
   an optimum — there is no optimum in the grid.
2. **The shared pattern aligns the rings even with no
   coupling.** None control (seed 7): T = 0.940, D_prey =
   0.799, D_pred = 0.770. Both rings sit near the same
   pattern because the anchor pulls both toward error 0.
   Tracking T is therefore NOT neutral in the control; any
   reading of R2 must reckon with this.
3. **Evasion-only pins the prey at the antipode.**
   Evasion-only (κ_e = 0.15, seed 7): D_prey = −0.847,
   T = −0.989, r_prey = 0.907 — the prey is COHERENT but at
   the anti-pattern (Φ_pred ≈ 0, so the evasion target
   Φ_pred + π ≈ π directly contradicts the anchor at 0).
   The evasion target and the anchor are in direct
   conflict; evasion can only win by destroying D_prey.
4. **Pursuit-only is extra anchoring.** Pursuit-only
   (κ_h = 0.15, seed 7): T = 0.993, D_pred = 0.912 (vs
   0.770 with no coupling) — because the prey's mean phase
   is near 0, pursuit pulls the predator toward its own
   pattern. Pursuit helps D_pred in the single-arm cell.
5. **The ladder is not monotone at the insect step.**
   Seed 7: L0 = 0.788, L1 = 0.981, L2 = 0.792. L1 > L0
   (the local coupling synchronizes the ring the anchor
   alone cannot hold) and L2 < L1 (noise lowers D). The
   break the task anticipated at the prey step already
   happens at the insect step.
6. **The collapse is structural, not noise-driven.** At
   σ = 0.10 (seed 7) both-on (0.15, 0.15) still gives
   D_prey = −0.109, D_pred = 0.201, and (0.30, 0.30) gives
   D_prey = 0.032, D_pred = −0.036. Lower noise does not
   rescue the design.
7. **A real cycle exists only where D has collapsed.**
   Both-on (0.30, 0.30), seeds 7/21/42: chase amplitude
   0.41/0.48/0.53 at period 20/19/20 ticks (dip-then-rise
   rule), with D_prey ≈ 0.06–0.08 and D_pred ≈ 0.05–0.09.
   The mean phases orbit each other while the rings are
   internally incoherent. At the frozen (0.15, 0.15) the
   amplitude is 0.09 (seed 7).

The pilot therefore predicts R1, R4, and R6 will fail and
R2 and R5 may pass for degenerate reasons (their baselines
are collapsed states: evasion-only T ≈ −1, evasion-only
D_pred ≈ 0.77 against a churned both-on D_pred ≈ 0.14).
The full 3-seed suite is the test; the pilot is seed 7
only and does not settle anything. If R2 or R5 passes, the
results file must say whether the mechanism is the one the
claim intended or the collapsed-baseline artifact.

## Chase-cycle rule (frozen)

ρ(τ) = autocorrelation of cos Δ over the 1500-tick measure
window (mean-removed, normalized by the variance), τ =
1..750. A peak counts ONLY if ρ first dips to ≤ 0.0
(anti-correlation at half-period, the oscillation
signature) at some lag d ≤ 750, and the peak is the FIRST
POSITIVE local maximum (ρ(τ) > 0, ρ(τ) > ρ(τ−1), ρ(τ) ≥
ρ(τ+1)) at lag ≥ max(10, d). Amplitude 0.0 and period None
if ρ never dips to ≤ 0.0 or no positive local maximum
follows. A perfect cycle of period P has peak amplitude
(n − P)/n, not 1.0 (finite-window edge effect: the
numerator sums n − τ terms against a denominator of n
terms). A collapsed constant Δ has zero variance and
returns (0.0, None).

The dip requirement is load-bearing and was frozen after
the pilot showed why: the no-coupling control's Δ wanders
slowly, so its autocorrelation decays monotonically from
1.0 with small sampling wiggles, and the naive
first-local-max rule misreads a wiggle at lag 28
(amplitude 0.41, seed 7) as a cycle. A monotone decay never
dips below 0, so it returns no peak under this rule; a
genuine oscillation dips negative at half-period and then
rises to a peak (pilot, both-on 0.30/0.30: ρ dips to −0.69
at lag 9, rises to +0.41 at lag 19–20, dips again to −0.32
at lag 31, period ~20 ticks).

## Claims (frozen bars; judged on 3-seed means)

- **R1**: prey evasion sustains self-knowing under pursuit:
  D_prey with evasion (both on) exceeds D_prey with
  pursuit-only (no evasion) by ≥ +0.05.
- **R2**: predator pursuit raises tracking: T with pursuit
  (both on) exceeds T with evasion-only (no pursuit) by
  ≥ +0.10.
- **R3**: the chase cycle exists: the autocorrelation peak
  of cos Δ (both on) has amplitude ≥ 0.30, and the
  no-coupling control has no such peak (amplitude < 0.10).
  If Δ collapses to a constant, the claim fails.
- **R4** (the ladder — genuine falsifier): D rises pro-rata
  with level — D increases monotonically across
  L0 → L1 → L2 → L3 → L4 (flower < tree < insect < prey <
  predator), each step ≥ +0.02. The vision says D evolves
  pro-rata with level; the prey may in fact be pulled OFF
  its pattern by fleeing, which would break the
  monotonicity — that is the finding if it happens.
- **R5** (trade-off): the predator's tracking costs the
  predator's self-knowing: D_pred with pursuit (both on) is
  BELOW D_pred with evasion-only (no pursuit) by ≥ 0.03.
- **R6** (stability falsifier): no extinction — after 2000
  ticks, both D_prey and D_pred stay ≥ 0.50 with both
  couplings on. If the predator catches the prey (T → 1
  and D_prey collapses), the cycle dies and the claim fails.

## Regression gates (must pass before any verdict is read)

1. With κ_e = κ_h = 0, PreyPredSystem reproduces
   waves.System bit-for-bit (same seed, same groups,
   50 ticks). The step mirrors System.step() line for line
   except for the cross term, which sits in the frame
   term's position.
2. With κ_e = κ_h = 0 and the v0.4.0 groups
   [(48, +DELTA), (48, −DELTA)], group 0's D reproduces
   the frozen v0.4.0 OFF value for seed 7, σ = 0.30 —
   0.3843339208622494 (results_opposing_data.json) — within
   1e-12.
3. Per-oscillator coupling totals: 0.30 ring + the ring's
   cross-coupling (0.45 both-on, 0.30 with both off).

## Diagnostics (reported, not judged)

Per condition and seed: D_prey, D_pred, r_prey, r_pred, T,
E, mean |Δ|, fraction of ticks with |Δ| < 0.5 (locked) and
|Δ| > 2.5 (antipode), chase amplitude / period / dip lag,
and the full Δ series (in the data JSON, for recomputation).

## Limits

Classical toy only. D is geometric overlap, not
consciousness or experience. Prey, predator, evasion,
pursuit, tracking, and the chase cycle are named coupling
rules between rings of oscillators, not animal behavior.
No claim about real flowers, trees, insects, animals,
brains, or living organisms. The ladder is a sequence of
toy configurations, not an evolutionary claim about nature.

## Next-step candidates (named, NOT built here)

- Distinct anchor patterns per ring (e.g. prey toward 0,
  predator toward π/2), so the none control is neutral
  (T ≈ 0) and evasion/pursuit no longer fight a shared
  anchor. This is a DIFFERENT experiment: it changes the
  membrane's one-pattern machinery, and it was NOT
  adopted here because the task's design specifies the
  shared pattern.
- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
