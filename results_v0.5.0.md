# Results — Consciousness Waves Membrane v0.5.0
# The prey-and-predator experiment (measured 2026-12-08)

**Score: 2/6 PASS (R2, R5).** Both passes are degenerate
(see the mechanism section): their bars are met, but the
mechanism is not the one the claims intended. The bars were
frozen in PREREG_PREYPRED.md before measuring and were not
moved. The pilot (disclosed in the prereg) predicted R1, R4,
and R6 would fail; the 3-seed suite confirms it, and the
outcomes are strikingly seed-robust (both-on D_prey =
−0.069/−0.072/−0.075 across seeds).

Frozen prereg: `prereg_v0.5.0.md` (2026-12-08). Seeds
{7, 21, 42}. Main strengths κ_e = κ_h = 0.15 (the grid's
center; the pilot found no healthy cell). σ = 0.30, M = 48
per ring, offsets (0, 0), ring coupling κ = 0.15, anchor
κ_p = 0.03, σ_ω = 0.02. TRANSIENT 500, MEASURE 1500 ticks.
Run: `run_preypred.py`, ~9 s, exit 0. Full tables:
`results_preypred_data.json`. Raw output:
`results_preypred_raw.txt`. Tests: 8/8 on Python 3.12
(direct) and Python 3.11 (pytest), run from the push
directory. The full suite was also re-run on Python 3.11
from the push directory: all six verdicts reproduce (2/6,
same passes), but see the cross-interpreter note below —
the both-on condition is chaotic, so its exact values
differ between interpreters.

## Cross-interpreter note (both-on is chaotic)

The documented numbers above are the Python 3.12 run.
Re-running the full suite on Python 3.11 reproduces all
six verdicts (R1 gap −0.854 vs −0.855; R2 gap +0.943 vs
+0.944; R5 gap −0.640 vs −0.623) and bit-identical values
for evasion-only, pursuit-only, none, and ladder rungs
L0–L2 — but the both-on condition differs: D_prey −0.0709
vs −0.0723, D_pred 0.1249 vs 0.1417, chase amplitude
0.1850 vs 0.1441 (per-seed 0.213/0.125/0.217 vs
0.091/0.131/0.211), periods [35, 30, 34] vs [34, 39, 40].
The cause is known: `_phasors()` uses `sum()`, which is
compensated (Neumaier) on Python 3.12 and naive on 3.11,
so the mean phasor differs by ~1e-16 per tick — and the
both-on chase amplifies that over 500 transient ticks
into macroscopic differences, while the single-arm
conditions sit at stable fixed points (antipode lock,
phase lock, no coupling) where the same ~1e-16
differences decay to exactly zero. The chase amplitude
is the most sensitive observable; it stays well below
the 0.30 bar on both interpreters, so no verdict depends
on the interpreter. Treat both-on D values as accurate
to ~±0.02 and the chase amplitude to ~±0.05, not to the
four decimals printed.

## Verdicts (frozen bars, judged on 3-seed means)

### R1: FAIL — evasion destroys D_prey, it does not sustain it

D_prey both-on = −0.0723 vs pursuit-only = 0.7830.
Gap = **−0.8553** (bar: both ≥ pursuit + 0.05).
Per-seed D_prey both = [−0.0694, −0.0721, −0.0753];
pursuit-only = [0.7993, 0.7611, 0.7887].

Why the reasoning was wrong: evasion moves the prey to the
antipode of the predator's mean phase, and the predator's
mean phase sits near the shared pattern (0), so the
antipode is π — the anti-pattern. The prey is coherent
(r_prey = 0.906 in evasion-only) but at the wrong phase:
D_prey = −0.8624 in evasion-only. "Away from the predator"
IS "away from the pattern" in this toy, because the
predator lives at the pattern. Under pursuit-only the prey
is untouched (D_prey = 0.7830, identical to the none
control). Fleeing costs the prey its self-knowing entirely;
nothing about evasion protects it.

### R2: PASS — but degenerate (the gap measures a collapsed baseline, not pursuit)

T both-on = −0.0457 vs evasion-only = −0.9894.
Gap = **+0.9437** (bar: ≥ +0.10). Diagnostics:
T none = 0.9445, T pursuit-only = 0.9931.

The bar is met, but the mechanism is not the claim's.
Evasion-only pins the prey at the antipode (T ≈ −1,
frac_anti = 1.0000 on all seeds); both-on churn unpins it
(T ≈ −0.05). The +0.94 gap is the collapse of the
evasion-only baseline, not the power of pursuit.
Pursuit's actual contribution is T(pursuit-only) −
T(none) = 0.9931 − 0.9445 = **+0.0486** — pursuit raises
tracking by less than +0.05 over no coupling at all,
because the shared pattern already aligns the rings
(T(none) = 0.94). The claim passes on its frozen bar; the
reading "pursuit raises tracking" is not supported beyond
+0.05.

### R3: FAIL — a weak damped oscillation, not a chase cycle

Both-on chase amplitude (3-seed mean) = **0.1441** (bar:
≥ 0.30); no-coupling control amplitude = **0.0287** (bar:
< 0.10 — the control clause PASSES). Per-seed both-on
amplitudes = [0.0906, 0.1307, 0.2111], periods =
[34, 39, 40] ticks, dip lags = [7, 8, 7]. Per-seed none
amplitudes = [0.0798, 0.0055, 0.0009], periods =
[300, 218, 354], dip lags = [123, 108, 116].

The dip-then-rise rule worked: the control's spurious 0.41
peak under the naive first-local-max rule (pilot, seed 7)
becomes 0.0287 — a monotone decay is no longer misread as
a cycle. The both-on condition DOES show a genuine
dip-then-rise oscillation signature (ρ dips negative at
lag 7–8, then rises to a positive peak at lag 34–40,
consistent across seeds), but at amplitude 0.14 — a weak
damped oscillation, not a strong chase cycle. And it
exists only where both D's have collapsed (D_prey −0.07,
D_pred 0.14, r ≈ 0.37). The pilot found a strong cycle at
(0.30, 0.30) — amplitude 0.41/0.48/0.53 at period 20/19/20
— with D_prey ≈ 0.06–0.08 and D_pred ≈ 0.05–0.09. The
cycle and self-knowing are mutually exclusive in this toy:
the stronger the chase, the less either ring knows its
pattern.

### R4: FAIL — the ladder breaks at the insect step and the prey step

3-seed means: L0 = 0.7887, L1 = 0.9778, L2 = 0.7918,
L3 = −0.0723, L4 = 0.1417. Steps = [+0.189, −0.186,
−0.864, +0.214] (bar: each ≥ +0.02). Per-seed ladders:
seed 7: 0.788/0.981/0.792/−0.069/0.141; seed 21:
0.748/0.973/0.788/−0.072/0.144; seed 42:
0.831/0.979/0.796/−0.075/0.140.

The vision's "D evolves pro-rata with level" is falsified
in this toy, and the break happens EARLIER than the task
anticipated (at the insect, not only at the prey):
- L0 → L1 = +0.189 (PASSES): the local coupling
  synchronizes the ring the anchor alone cannot hold
  (L0's uncoupled ring disperses under the σ_ω = 0.02
  frequency spread, D ≈ 0.79, not ≈ 1).
- L1 → L2 = −0.186 (FAILS): noise lowers D. The insect is
  noisier than the tree, so D falls. Adding noise cannot
  raise a pattern-overlap measure.
- L2 → L3 = −0.864 (FAILS): the prey flees off-pattern
  (see R1).
- L3 → L4 = +0.214 (PASSES): the predator keeps more D
  than the prey — but for a geometric reason, not a level
  reason: pursuit pulls the predator toward the prey's
  phase (≈ 0, the pattern), while evasion pulls the prey
  away from it. The ordering L4 > L3 holds because pursuit
  is pattern-aligned and evasion is pattern-opposed.

### R5: PASS — but degenerate (the cost is the churn, not the tracking)

D_pred both-on = 0.1417 vs evasion-only = 0.7648.
Gap = **−0.6231** (bar: both ≤ evasion − 0.03).
Diagnostics: D_pred pursuit-only = 0.9079,
D_pred none = 0.7648.

The bar is met, but the mechanism is backwards.
D_pred(evasion-only) = D_pred(none) = 0.7648 exactly — the
predator is untouched by evasion (its dynamics do not
depend on κ_e). And pursuit alone RAISES D_pred:
0.9079 vs 0.7648 (+0.143), because pursuit pulls the
predator toward the prey's phase, which sits at the
pattern. The predator knows the prey BEST when it sits
still at the pattern (pursuit-only: T = 0.993,
D_pred = 0.908). What costs D_pred is the both-on churn:
the prey's fleeing drags the predator around the circle
and both rings decohere (r ≈ 0.37). The claim's mechanism
("knowing the prey costs knowing yourself") is not what
happened; the pass measures the churn.

### R6: FAIL — no extinction by capture; extinction by mutual incoherence

Both-on 3-seed means: D_prey = −0.0723, D_pred = 0.1417
(bar: both ≥ 0.50). Per-seed D_prey both =
[−0.0694, −0.0721, −0.0753]; D_pred both =
[0.1405, 0.1444, 0.1401].

The predator does not "catch" the prey in the T → 1
sense (T = −0.046). Instead the chase decoheres both
rings: r_prey = 0.368, r_pred = 0.377, mean |Δ| = 1.628
(≈ π/2 — Δ is roughly uniform, the rings uncorrelated),
frac_locked = 0.137, frac_anti = 0.210. The cycle dies
not by capture but by mutual incoherence: neither ring
holds a phase well enough to chase or flee from.

## Full tables (3-seed means)

| Condition | D_prey | D_pred | r_prey | r_pred | T | E | mean |Δ| | locked | anti | chase amp | period |
|---|---|---|---|---|---|---|---|---|---|---|---|
| both | −0.0723 | 0.1417 | 0.368 | 0.377 | −0.0457 | 1.0457 | 1.628 | 0.137 | 0.210 | 0.1441 | 34/39/40 |
| evasion-only | −0.8624 | 0.7648 | 0.906 | 0.791 | −0.9894 | 1.9894 | 3.026 | 0.000 | 1.000 | 0.0503 | 34/20/56 |
| pursuit-only | 0.7830 | 0.9079 | 0.800 | 0.923 | 0.9931 | 0.0069 | 0.094 | 1.000 | 0.000 | 0.0528 | 58/18/25 |
| none | 0.7830 | 0.7648 | 0.800 | 0.791 | 0.9445 | 0.0555 | 0.270 | 0.851 | 0.000 | 0.0287 | 300/218/354 |

Per-seed values (all conditions): `results_preypred_data.json`.

Internal-consistency checks (exact, by construction):
D_prey(pursuit-only) = D_prey(none) = 0.7830 and
D_pred(evasion-only) = D_pred(none) = 0.7648 — a ring with
no cross-coupling is independent of the other ring.

## The mechanism, in one paragraph

In a membrane where all rings share one stored pattern,
prey/predator cross-couplings cannot create a sustained
chase between self-knowing organisms. The shared pattern
pins both rings to the same phase (T(none) = 0.94);
evasion can only mean coherent anti-pattern (D_prey =
−0.86, r = 0.91, at the antipode 100% of the time);
pursuit can only mean extra anchoring (D_pred = 0.91,
locked 100% of the time); together they churn both rings
incoherent (r ≈ 0.37, Δ roughly uniform). The chase cycle
exists — weakly at (0.15, 0.15), strongly at (0.30, 0.30)
— only where D has collapsed. The ladder's monotonicity
fails at the insect step (noise lowers D) and the prey
step (fleeing is off-pattern). The design's wall is
structural: it needs distinct anchor patterns per ring, so
the none control is neutral (T ≈ 0) and evasion/pursuit no
longer fight a shared anchor. That is a DIFFERENT
experiment (it changes the membrane's one-pattern
machinery) — named as the next step, not built here.
Lower noise does not rescue the design (pilot, σ = 0.10:
both-on D_prey = −0.109, D_pred = 0.201).

## Regression gates

1. κ_e = κ_h = 0 reproduces waves.System bit-for-bit
   (test `test_couplings_off_reproduce_system`, 50 ticks).
2. Both-off with the v0.4.0 groups [(48, +DELTA),
   (48, −DELTA)] reproduces the frozen v0.4.0 OFF value
   D[0] = 0.3843339208622494 (seed 7, σ = 0.30) within
   1e-12 (test `test_both_off_matches_frozen_v040`).
3. Per-oscillator coupling totals: 0.30 ring + the ring's
   cross-coupling (0.45 both-on, 0.30 with both off) —
   asserted inside `exp_preypred` on every run.

## Limits

Classical toy only. D is geometric overlap, not
consciousness or experience. Prey, predator, evasion,
pursuit, tracking, and the chase cycle are named coupling
rules between rings of oscillators, not animal behavior.
No claim about real flowers, trees, insects, animals,
brains, or living organisms. The ladder is a sequence of
toy configurations, not an evolutionary claim about nature.

## Next steps (named, NOT built here)

- Distinct anchor patterns per ring (e.g. prey toward 0,
  predator toward π/2), so the none control is neutral and
  the chase is measured against a neutral baseline.
- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
