# Results — Consciousness Waves Membrane v0.6.0
# Distinct anchor patterns (measured 2026-12-09)

**Score: 3/7 PASS (R2, R5, R7).** Unlike v0.5.0's
degenerate passes, R2 and R5 pass here with their
claimed mechanisms confirmed by clean single-arm
measures (see below) — and R7, the new claim, passes:
the design did what it was supposed to do. The headline
is nevertheless a FAIL for the experiment's question:
**the wall held.** Distinct anchors did not preserve D
in the both-on run (D_prey = 0.018, D_pred = 0.024,
r ≈ 0.36 — the same collapse as v0.5.0). The shared
pattern was not the wall; the wall is deeper.

Frozen prereg: `prereg_v0.6.0.md` (2026-12-09). No pilot
was run for this version. Seeds {7, 21, 42}. Main
strengths κ_e = κ_h = 0.15 (frozen from v0.5.0).
Anchor targets: prey 0, predator π/2. σ = 0.30, M = 48
per ring, offsets (0, 0), ring coupling κ = 0.15, anchor
κ_p = 0.03, σ_ω = 0.02. TRANSIENT 500, MEASURE 1500
ticks. Run: `run_anchors.py`, ~6 s, exit 0. Full tables:
`results_anchors_data.json`. Raw output:
`results_anchors_raw.txt`. Tests: the full suite passes
67/67 on Python 3.12 and 67/67 on Python 3.11 (direct
runs from the push directory), including the 9 new
v0.6.0 tests. The full measurement was also run on
Python 3.11 and all seven verdicts reproduce (3/7, same
passes), but see the cross-interpreter note below — the
both-on condition is chaotic, so its exact values differ
between interpreters.

## Cross-interpreter note (both-on is chaotic)

The documented numbers above are the Python 3.12 run.
Re-running the full suite on Python 3.11 reproduces all
seven verdicts (R1 gap −0.782 vs −0.765; R2 gap +0.978
vs +0.978; R5 gap −0.741 vs −0.741) and bit-identical
values for evasion-only, pursuit-only, none, and ladder
rungs L0–L2 — but the both-on condition differs:
D_prey mean 0.0184 vs 0.0014, D_pred 0.0243 vs 0.0371,
chase amplitude 0.0610 vs 0.1166 (per-seed 0.006/0.067/
0.110 vs 0.150/0.047/0.152). The cause is the known one
(v0.5.0): `_phasors()` uses `sum()`, which is
compensated (Neumaier) on Python 3.12 and naive on
3.11, so the mean phasor differs by ~1e-16 per tick —
and the both-on chase amplifies that over 500 transient
ticks into macroscopic differences, while the
single-arm conditions sit at stable fixed points where
the same ~1e-16 differences decay to exactly zero. The
chase-amplitude spread (0.056) slightly exceeds the
prereg's "about ±0.05" — that tolerance was approximate,
and no verdict depends on it: both amplitudes sit far
below the 0.30 bar. Treat both-on D values as accurate
to ~±0.02 and the chase amplitude to ~±0.06, not to the
four decimals printed.

## Verdicts (frozen bars, judged on 3-seed means)

### R1: FAIL — evasion still destroys D_prey; the loss shrank only slightly

D_prey both-on = 0.0184 vs pursuit-only = 0.7830.
Gap = **−0.7646** (bar: both ≥ pursuit + 0.05).
Per-seed D_prey both = [0.0521, 0.0154, −0.0123];
pursuit-only = [0.7993, 0.7611, 0.7887].

The D_prey loss (pursuit-only minus both-on) is 0.7646
against v0.5.0's 0.8553 — a reduction of 0.09, in the
direction the design predicted, but small: softening
the anchor conflict from 180° to 90° bought almost
nothing in the both-on run. Fleeing still costs the
prey its self-knowing entirely.

### R2: PASS — and this time the mechanism is real

T both-on = 0.0044 vs evasion-only = −0.9738.
Gap = **+0.9782** (bar: ≥ +0.10). Diagnostics:
T none = −0.0887, T pursuit-only = 0.9697.

The frozen bar passes, as in v0.5.0 — but the
mechanism is different this time, and the clean
measure proves it. In v0.5.0 the +0.94 gap measured
the collapse of the evasion-only baseline, and
pursuit's real contribution was T(pursuit-only) −
T(none) = +0.0486. Here the clean pursuit gain is
**+1.0583**: pursuit-only moves T from −0.0887 (the
now-neutral control) to +0.9697 (locked 99.0% of the
time). Pursuit genuinely raises tracking — against a
neutral baseline, for the first time. The frozen gap
(+0.98) still contains the evasion-only baseline
(T ≈ −1, the prey pinned at the antipode of Δ), so
the bar alone would overstate it; the +1.06 clean
gain is the number that carries the claim.

### R3: FAIL — the chase got weaker, not stronger

Both-on chase amplitude (3-seed mean) = **0.0610**
(bar: ≥ 0.30); no-coupling control amplitude = **0.0162**
(bar: < 0.10 — the control clause PASSES). Per-seed
both-on amplitudes = [0.0056, 0.0670, 0.1103], periods =
[29, 28, 32] ticks, dip lags = [7, 7, 6]. Per-seed none
amplitudes = [0.0000, 0.0182, 0.0304], periods =
[None, 172, 334].

The dip-then-rise rule still fires (ρ dips negative at
lag 6–7, then rises to a small positive peak), so the
0.061 is a genuine weak oscillation signature, not a
misread monotone decay — but it is WEAKER than
v0.5.0's 0.1441 at the same strengths, and the per-seed
values straddle zero (0.006 on seed 7). With distinct
anchors the both-on Δ is roughly uniform noise
(T = 0.004, mean |Δ| = 1.563 ≈ π/2, locked 0.119,
anti 0.154) rather than a weak oscillation. Removing
the shared pattern removed the last trace of cyclic
structure: the rings no longer even orbit each other
weakly. The chase cycle does not exist in this toy at
(0.15, 0.15) with D preserved — or at all, at these
strengths, once the control is neutral.

### R4: FAIL — the ladder breaks at the insect step and the prey step, as predicted

3-seed means: L0 = 0.7887, L1 = 0.9778, L2 = 0.7918,
L3 = 0.0184, L4 = 0.0243. Steps = [+0.189, −0.186,
−0.7734, +0.0059] (bar: each ≥ +0.02). Per-seed ladders:
seed 7: 0.788/0.981/0.792/0.052/0.038; seed 21:
0.748/0.973/0.788/0.015/0.002; seed 42:
0.831/0.979/0.796/−0.012/0.034.

As the prereg stated, the L1→L2 step fails by
construction (noise lowers D: the insect is noisier
than the tree, so D falls — the ladder's definition,
not the anchor design). The L2→L3 step fails hugely
(fleeing is off-pattern). The L3→L4 step fails
narrowly (+0.0059 vs the +0.02 bar): the predator
keeps slightly more D than the prey in the both-on
run, but both are ~0.02, so the ordering is noise
between two collapsed rings, not a level effect.

### R5: PASS — and this time the mechanism is real

D_pred both-on = 0.0243 vs evasion-only = 0.7648.
Gap = **−0.7405** (bar: both ≤ evasion − 0.03).
Diagnostics: D_pred pursuit-only = 0.2302,
D_pred none = 0.7648.

The frozen bar passes, as in v0.5.0 — but again the
mechanism is different, and the clean measure proves
it. In v0.5.0 pursuit alone RAISED D_pred (+0.143),
so the pass measured only the both-on churn. Here
pursuit alone COSTS the predator **−0.5346**
(D_pred 0.7648 → 0.2302): pursuit pulls the predator
90° off its own anchor, exactly as the design
predicted. Decomposed: pursuit costs −0.535, and the
both-on churn costs a further −0.206 (D_pred 0.2302
→ 0.0243). The claim's mechanism ("knowing the prey
costs knowing yourself") is present in the
single-arm cell, with the churn on top. This is a
genuine pass.

### R6: FAIL — extinction by mutual incoherence, again

Both-on 3-seed means: D_prey = 0.0184, D_pred = 0.0243
(bar: both ≥ 0.50). Per-seed D_prey both =
[0.0521, 0.0154, −0.0123]; D_pred both =
[0.0378, 0.0015, 0.0336].

The predator does not "catch" the prey in the T → 1
sense (T = 0.004). Instead the chase decoheres both
rings: r_prey = 0.365, r_pred = 0.363 (v0.5.0: 0.368,
0.377 — the same churn, to two decimals), mean |Δ| =
1.563 (≈ π/2 — Δ is roughly uniform, the rings
uncorrelated), frac_locked = 0.119, frac_anti = 0.154.
The cycle dies not by capture but by mutual
incoherence: neither ring holds a phase well enough to
chase or flee from. R6 is the direct test of "chase
with D preserved", and it fails by the same margin as
v0.5.0 (D ≈ 0.02 vs the 0.50 bar).

### R7: PASS — the control is neutral, as designed (new claim)

T with no coupling (3-seed mean) = **−0.0887**
(bar: |T| ≤ 0.20). Per-seed T none = [−0.1876,
+0.1089, −0.1873]. v0.5.0's shared pattern gave
T(none) = 0.9445.

The design's own premise holds: with no coupling the
rings sit at their own targets (mean |Δ| = 1.663 ≈
π/2, locked 0.001, anti 0.004), so the tracking
baseline is neutral. This is what makes the R2 and
R5 clean measures interpretable for the first time:
pursuit's gain (+1.06) and cost (−0.53) are measured
against a neutral baseline instead of an aligned one.
Two of the three seeds sit just inside the ±0.20 band
individually (−0.19, +0.11, −0.19); the 3-seed mean
(−0.089) passes with margin 0.11.

## Full tables (3-seed means)

| Condition | D_prey | D_pred | r_prey | r_pred | T | E | mean |Δ| | locked | anti | chase amp | period |
|---|---|---|---|---|---|---|---|---|---|---|---|
| both | 0.0184 | 0.0243 | 0.365 | 0.363 | 0.0044 | 0.9956 | 1.563 | 0.119 | 0.154 | 0.0610 | 29/28/32 |
| evasion-only | 0.2920 | 0.7648 | 0.918 | 0.791 | −0.9738 | 1.9738 | 2.940 | 0.000 | 1.000 | 0.0335 | 53/67/26 |
| pursuit-only | 0.7830 | 0.2302 | 0.800 | 0.916 | 0.9697 | 0.0303 | 0.220 | 0.990 | 0.000 | 0.0252 | 24/77/32 |
| none | 0.7830 | 0.7648 | 0.800 | 0.791 | −0.0887 | 1.0887 | 1.663 | 0.001 | 0.004 | 0.0162 | None/172/334 |

Per-seed values (all conditions): `results_anchors_data.json`.

Internal-consistency checks (exact, by construction):
D_prey(pursuit-only) = D_prey(none) = 0.7830 and
D_pred(evasion-only) = D_pred(none) = 0.7648 — a ring
with no cross-coupling is independent of the other ring.

## The single-arm cells prove the design worked

The both-on run collapsed, but the single-arm cells
show the 90° geometry exactly as designed:

- **Evasion-only:** D_prey = 0.2920 (v0.5.0: −0.8624).
  The prey is coherent (r = 0.918) at arccos(0.292) ≈
  73° from its anchor — the compromise between its
  anchor (0°) and the evasion target (−90°), weighted
  toward evasion (κ_e = 0.15 vs κ_p = 0.03). In
  v0.5.0 the same cell gave coherent anti-pattern
  (D = −0.86, at the antipode 100% of the time). The
  180° conflict is gone; the prey now sits at the
  expected quadrature compromise.
- **Pursuit-only:** D_pred = 0.2302 (v0.5.0: 0.9079).
  The predator is coherent (r = 0.916) at arccos(0.230)
  ≈ 77° from its anchor — the compromise between its
  anchor (90°) and the pursuit target (0°). Pursuit
  now costs D instead of raising it, as predicted.
  And it tracks: T = 0.9697, locked 99.0% of the time.

The intervention changed the single-arm physics
completely and the both-on physics not at all. That
split is the finding.

## The mechanism, in one paragraph

Distinct anchors fixed everything they were supposed
to fix — the control is neutral (R7, T(none) = −0.09
vs 0.94), pursuit's gain (+1.06 clean) and cost
(−0.53 clean) are real and measurable for the first
time, evasion softened from coherent anti-pattern
(D = −0.86) to a quadrature compromise (D = +0.29) —
and the both-on run still collapses both rings to
D ≈ 0.02 with r ≈ 0.36, the same churn to two
decimals as v0.5.0. The shared pattern was not the
wall. The wall is the cross-coupling dynamics at
these strengths: each ring's cross term (κ = 0.15)
is five times its anchor (κ_p = 0.03), so once both
couplings are on, neither ring can hold a phase long
enough to chase or flee from — the mean phases
wander uniformly (Δ ≈ uniform, T ≈ 0) and the
chase cycle, which needed at least a weak shared
phase to orbit around, weakens from 0.14 to 0.06.
The next test is the coupling/anchor ratio itself:
weaker cross-couplings, or a stronger anchor, at
distinct anchors — does a gentler chase hold D?

## Regression gates

1. τ_pred = 0.0, κ_e = κ_h = 0 reproduces
   PreyPredSystem bit-for-bit (test
   `test_tau_zero_reproduces_preypred`, 50 ticks).
2. Anchor-target convergence: κ = 0, σ = 0, σ_ω = 0,
   couplings off — after TRANSIENT ticks the
   predator's own-target D > 0.999 and |Φ_pred −
   π/2| < 0.01 (test `test_anchor_target_convergence`).
3. Per-oscillator coupling totals: 0.30 ring + the
   ring's cross-coupling (0.45 both-on, 0.30 with
   both off) — asserted inside `exp_anchors` on every
   run.
4. τ_pred = 0.0, both couplings off, v0.4.0 groups
   [(48, +DELTA), (48, −DELTA)] reproduces the frozen
   v0.4.0 OFF value D[0] = 0.3843339208622494 (seed 7,
   σ = 0.30) within 1e-12 (test
   `test_frozen_v040_off`).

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

## Next steps (named, NOT built here)

- Weaker cross-couplings at distinct anchors
  (κ_e = κ_h = 0.05): does a gentler chase hold D?
  Or a stronger anchor (κ_p = 0.15, matching the
  cross-coupling): can the rings hold their patterns
  while they chase?
- The (0.30, 0.30) strong-coupling cell at distinct
  anchors: v0.5.0 found a strong cycle (0.41–0.53)
  only where D had collapsed — does it survive the
  neutral baseline?
- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
