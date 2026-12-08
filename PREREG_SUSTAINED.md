# PREREGISTRATION — Sustained-jump eureka (Consciousness Waves Membrane v0.2.0)

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may not
move. This document does NOT change, move, or reinterpret any claim in
PREREG.md (v0.1.0) or PREREG_ADDENDUM_2026-12-08.md — those stay
exactly as frozen there.

## Why (the problem it answers)

In v0.1.0 the eureka detector (|ΔQ| ≥ 0.10 AND |ΔQ| > 2σ_typ, 100-tick
windows) caught early noise fluctuations in a gradual Q rise, not sharp
merges: events appeared in the frame-OFF and random-order controls too
(E2/E3 FAIL), and under the global frame the baseline Q was already
saturated (~0.41) so no jump was possible at all (Y0/Y1 FAIL). This
experiment retests the eureka with a sharper definition — a SUSTAINED
jump — and a 5× longer measurement window (500 ticks per edge count),
to average out the early noise.

## Setup (reused from v0.1.0, unchanged)

- Frozen parameters: κ = 0.15 (local error-coupling); κ_p = 0.00 in
  Experiments 5R/5H (frames free to drift, as in Experiments 2/4);
  κ_f = 0.15 (frame ON) / 0.00 (frame OFF control); κ_x = 0.15
  (cross-edge coupling); σ = 0.30 per-tick angular noise;
  ω = 0.06 rad/tick; σ_ω = 0.02; ring frequency offsets Δ = ±0.02;
  pattern anchor κ_p = 0.00.
- Seeds {7, 21, 42} (same as v0.1.0). Random edge-addition order uses
  the seeded permutation with seed 99 (same as Experiment 2).
- Per edge count: equilibrate 150 ticks after adding the edge(s),
  then measure 500 ticks (was 100 in v0.1.0). Initial transient
  500 ticks (unchanged).
- NOTE on comparability: the same seeds do NOT reproduce identical
  trajectories after the first measurement window, because the noise
  draws per step differ (500 vs 100 ticks). Comparability is about
  the setup (same parameters, seeds, edge sets, orderings), not
  identical trajectories.
- Q definition unchanged: rings Q = r_all · (1 − S_err_all), r_all
  the time-mean GLOBAL phasor magnitude over both rings; honeycomb
  per-level Q = r_level · (1 − S_err_level), as in Experiments 2/4.
- Levels: Experiment 5R covers L1 (M = 4), L2 (M = 24), L3 (M = 96)
  as rings (Experiment 2 machinery). Experiment 5H covers L2/L3
  only as honeycomb patches (Experiment 4 machinery): L0/L1 have no
  honeycomb patch (smallest is 24 vertices, R = 1), exactly as in
  Experiment 4. The package's "levels L0–L3" scope is therefore
  covered across the two parts, not within each part.

## The sustained-jump definition (frozen)

Q series: one value per edge count. Rings: steps 0..M (M edges added,
one per step; M + 1 points). Honeycomb: stages 0..24 (25 points;
stage s adds 1 L2 zip edge and 4 L3 zip edges).

- Pre-jump mean at step/stage k: pre_mean(k) = mean of Q over the 5
  edge counts immediately before the jump, Q[k−5 .. k−1].
- A **sustained jump** at k (5 ≤ k ≤ len(Q) − 6) holds iff BOTH:
  (i) ΔQ_k = Q[k] − Q[k−1] ≥ 0.10 (same absolute bar as v0.1.0), AND
  (ii) min(Q[k .. k+5]) ≥ pre_mean(k) + 0.10 — the Q level stays at
  least 0.10 above its pre-jump mean for the jump step itself and
  the next 5 edge counts.
- The 2σ_typ condition of v0.1.0 is DELIBERATELY REMOVED: the
  sustained requirement plus the 500-tick window do the noise
  filtering. (In v0.1.0 σ_typ was computed over the whole series
  including the gradual rise, which made the 2σ bar weak.)
- Count: the number of k satisfying the definition. Report each
  event's step, ΔQ, pre_mean, and the 6 follow-up Q values.
  Overlapping qualifying steps (e.g. jumps at k and k+2) each count.
- L1 rings (M = 4): only 5 Q points (steps 0..4); a sustained jump
  needs k ≥ 5 and k+5 ≤ 4 — impossible by construction. L1 is
  reported only, never claimed.

## Genuine merge (operational, frozen)

PLV is measured CONCURRENTLY over each 500-tick measurement window
(same ticks as the Q measurement at that step/stage):

- Rings: PLV between the two rings' frame phases (arg of each ring's
  mean error phasor), over the window.
- Honeycomb: PLV between the L2 and L3 level frame phases (mean
  error phasor over each level's two halves), over the window.
- For a sustained jump at k: PLV_pre = PLV at step/stage k−1 (the
  window just before the jump edge was added); PLV_post = PLV at
  step/stage k+5 (the last window of the sustained elevation).
- The merge is **genuine** iff PLV_post ≥ 0.80 AND
  PLV_post − PLV_pre ≥ 0.10.
- Why the Δ bar: v0.1.0 showed the 0.80 PLV bar sits below the
  diffusion floor for LEVELS (the (F,P) control reached 0.834–0.894
  by diffusion alone over 500 ticks); the Δ ≥ 0.10 condition is
  the discriminator there. For RINGS the drift (±Δ, 0.04 rad/tick)
  sweeps ~20 rad over 500 ticks, so an unlocked pair has PLV ≈ 0
  and the 0.80 bar alone discriminates; the Δ condition is kept
  for symmetry.

## Synchronization (reused definition, frozen)

As in Experiment 4 (Y1/Y2): the L2 and L3 sustained jumps are
SYNCHRONIZED if their event steps/stages coincide within ±2
(|k_L2 − k_L3| ≤ 2) AND the PLV at stage max(k_L2, k_L3) ≥ 0.80
(the PLV recorded at the later jump's own stage window).

## Experiment 5R — rings, sustained eureka

Same construction as Experiment 2 (two rings M each, ω ± Δ,
κ_p = 0.00), but 500-tick measurement windows, per-step PLV, and
the sustained-jump detector. Conditions: zip frame ON; zip frame
OFF (κ_f = 0.00); random order frame ON (seed 99 permutation).
M ∈ {4, 24, 96}.

Frozen claims (median of 3 seeds unless stated):

- **S-R1 (sustained jump exists, frame ON zip):** median sustained
  count ≥ 1 at L2 (M = 24) AND at L3 (M = 96).
- **S-R2 (none, frame OFF zip):** median sustained count = 0 at L2
  AND at L3.
- **S-R3 (none, random order frame ON):** median sustained count = 0
  at L2 AND at L3.
- **S-R4 (the merge is genuine, rings):** in ≥ 2 of 3 seeds, at least
  one sustained jump (frame ON zip, L2 or L3) satisfies the
  genuine-merge condition. If fewer than 2 seeds have any sustained
  jump under frame ON zip, S-R4 FAILs (no merge to check).

## Experiment 5H — honeycomb, sustained eureka

Same construction as Experiment 4 (L2 patches R = 1, L3 patches
R = 3; superposition W1 at 0.5κ + W2 second-neighbour at 0.25κ +
cross-level fan-out, vs fixed W1 at κ), but 500-tick measurement
windows, per-stage PLV, and the sustained-jump detector. No
separate end-PLV measurement: the stage-24 PLV is the post-merge
PLV (the 500-tick end equilibration + PLV of Experiment 4 is
dropped to save runtime).

Cells (6):

- (S,G): superposition + global frame, zip order.
- (S,P): superposition + per-half frames, zip order.
- (F,P): fixed + per-half frames, zip order. Diagnostic, no claim
  (does fixed wiring also produce sustained jumps?).
- (F,G): fixed + global frame, zip order. Diagnostic, no claim.
- (S,P,OFF): superposition + per-half frames, frame OFF
  (κ_f = 0.00), zip order.
- (S,P,RAND): superposition + per-half frames, random zip order
  (seed 99: the 24 L2 zip edges and the 96 L3 zip edges shuffled
  independently; stage s adds the first s L2 edges of the shuffled
  list and the first 4s L3 edges — lockstep by normalized fraction
  preserved).

Frozen claims (median of 3 seeds unless stated):

- **S-H0 (global-frame saturation replicates):** under (S,G),
  median sustained count = 0 at L2 AND L3, AND median max |ΔQ| <
  0.10 at both levels (no jump possible; baseline saturated).
- **S-H1 (sustained jump exists, per-half frame):** under (S,P),
  median sustained count ≥ 1 at L2 AND L3.
- **S-H2 (none, frame OFF):** under (S,P,OFF), median sustained
  count = 0 at L2 AND L3.
- **S-H3 (none, random order):** under (S,P,RAND), median sustained
  count = 0 at L2 AND L3.
- **S-H4 (the merge is genuine, honeycomb):** in ≥ 2 of 3 seeds, at
  least one sustained jump under (S,P) (L2 or L3) satisfies the
  genuine-merge condition (level PLV). If fewer than 2 seeds have
  any sustained jump under (S,P), S-H4 FAILs.
- **S-H5 (synchronization, global frame — CONDITIONAL):** IF ≥ 2
  seeds have a sustained jump at BOTH L2 and L3 under (S,G), then
  in ≥ 2 of those seeds the jumps synchronize (definition above).
  If fewer than 2 seeds have jumps at both levels under (S,G),
  S-H5 is reported NOT TESTABLE (not PASS, not FAIL) with the
  reason — the v0.1.0 outcome (no events under the global frame)
  would replicate.
- **S-H6 (synchronization, per-half frame):** under (S,P), in ≥ 2
  of 3 seeds, sustained jumps at L2 and L3 synchronize
  (definition above). Judged on seeds with jumps at both levels;
  if fewer than 2 seeds have jumps at both levels, S-H6 FAILs.

## Runtime estimate (before measuring)

Rings: 3 conditions × 3 seeds × (97 steps × 650 ticks × 2M
oscillators, summed over M = 4/24/96) ≈ 140M oscillator-steps.
Honeycomb: 6 cells × 3 seeds × (500 + 25 × 650) ticks × 240
oscillators ≈ 72M oscillator-steps. Total ≈ 212M oscillator-steps;
v0.1.0 ran ~119M in 183 s (~650k/s), so ~330 s (~5.5 min) expected,
plus PLV accumulation overhead. Plan for ~6–8 min.

## Scope / honest limits

- Classical toy only (phase oscillators, stdlib). D is a geometric
  overlap measure, not consciousness or experience. The
  "superposition" is a classical mixture of two wirings, not quantum
  superposition. No claim about real atoms, brains, or living
  organisms.
- A sustained jump is a defined event in this toy's Q series, not a
  discovery about nature. If no sustained jump exists anywhere, the
  answer is that the merge is gradual in this toy — that is itself
  the result.
- Parameters are frozen from v0.1.0 (precedent), not tuned to this
  data. The only changes vs v0.1.0 are the ones written here:
  500-tick windows, the sustained-jump definition (2σ condition
  removed), concurrent per-step PLV, and the dropped end-PLV
  measurement in Experiment 5H.
