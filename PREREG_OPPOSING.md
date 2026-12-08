# PREREGISTRATION — The opposing-frame experiment
# (Consciousness Waves Membrane v0.4.0)

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may
not move. This document does NOT change, move, or reinterpret any
claim in PREREG.md (v0.1.0), PREREG_ADDENDUM_2026-12-08.md,
PREREG_SUSTAINED.md (v0.2.0), PREREG_NOFANOUT.md (v0.3.0), or
PREREG_REPLICATION10.md (v0.3.1) — those stay exactly as frozen
there.

## Why (the question it answers)

cI's core claim is the OPPOSING observer: the self-determination
factor's observer facing the opposite direction is necessary for
the self-cycle of self-knowing. Every coupling in this program so
far is positive; every frame pulls toward the common mean
(consensus). The toy has therefore been testing cI's shadow, not
cI. This experiment — the outside-the-box evaluation's TOP PICK
(EVALUATION_OUTSIDE_BOX.md §7.1, §3) — is the first test of the
theory's central mechanism rather than a downstream definition:
does opposition sustain self-determination while creating
antiphase order, or destroy it? Either outcome is decisive.

## Design (frozen)

Two sub-membranes (rings, M=48, as in Exp 2), frequency offsets
+DELTA (half A, group 0) and -DELTA (half B, group 1),
DELTA = 0.02. Ring coupling kappa = 0.15. Pattern anchor
kappa_p = 0.03 (see "Why kappa_p = 0.03" below — this is a
change from Exp 2's kappa_p = 0.00, and it is REQUIRED for D to
be a measure at all). Noise sigma over the sweep SIGMA_SWEEP
(0.00..0.60 in 0.05 steps, 13 values — the Exp 3 sweep; Exp 2
has no sigma sweep, so the evaluation's phrase "same sigma sweep
as Exp 2" is read as the package's only sigma sweep, Exp 3's).
TRANSIENT = 500 ticks, MEASURE = 1500 ticks. Seeds {7, 21, 42}.

### The frame (frozen definition — read carefully)

The shared frame phase Phi is the direction of group A's mean
error phasor, recomputed every tick from the current errors
(exactly as the per-group frame computes it for one group).
Group A is pulled toward Phi with +kappa_f; group B is pulled
toward Phi with sign s * kappa_f, where s = +1 (consensus) or
s = -1 (opposition). Since -kappa_f * sin(Phi - e) =
kappa_f * sin(Phi + pi - e), pulling B with -kappa_f toward Phi
IS pulling B toward the antiphase target Phi + pi. kappa_f =
0.15 in OPP and CON; kappa_f = 0.00 in OFF.

Conditions (3): OPP (opposing, signs +1/-1), CON (consensus,
signs +1/+1), OFF (no frame, kappa_f = 0.00).

Consequences of this definition, frozen as design facts (not
claims):
- Group A's dynamics do not depend on group B at all (no
  cross-edge between the rings; A's frame is A's own mean).
  D_A and r_A are therefore IDENTICAL in OPP and CON for the
  same seed and sigma, by construction. The OPP/CON comparison
  is a comparison of B alone, against the same A. A regression
  test asserts this identity.
- Phi is well-defined in both conditions (it is A's mean phasor
  direction, and A is coherent). See "Considered and rejected"
  for why Phi is NOT the global mean phasor.

### Why kappa_p = 0.03 (and why Exp 2's 0.00 cannot be used here)

With kappa_p = 0, nothing anchors the errors to the pattern:
the rotational symmetry is unbroken, the common error phase is
a Goldstone mode that random-walks, and D (time-mean mean-cos
error) is seed noise. Exp 2 could use kappa_p = 0.00 because it
measured Q = r * (1 - S_err), which is phase-invariant; this
experiment measures D, which is not. kappa_p = 0.03 is the
package default (Exp 1, Exp 3) and the smallest anchor that
makes D a measure of alignment with the pattern. A design probe
(seed 7, sigma = 0.30 only, in /tmp — see "Design probe") confirmed
the structure: with kappa_p = 0, D is ~0 in every condition;
with kappa_p = 0.03, D is a stable alignment measure.

### Matched total coupling (frozen — heeding Challenge 2)

The evaluation showed the "matched 3k totals" claim was false
in earlier versions. Here the totals are matched BY
CONSTRUCTION and verified by a regression test that checks the
distribution (min and max), not just the max:
- Per-oscillator ring coupling total: 2 neighbours x kappa =
  2 x 0.15 = 0.30, in every condition, both groups.
- Per-oscillator frame pull magnitude: |s * kappa_f| = 0.15 in
  OPP and CON (the sign differs; the magnitude does not), 0.00
  in OFF.
- Per-oscillator TOTAL |coupling| = 0.45 in OPP and CON
  (identical for every oscillator in both groups), 0.30 in OFF.
The test asserts min == max == 0.45 (OPP/CON) and == 0.30
(OFF) over all 96 oscillators. If the test fails, the run does
not proceed.

## Measures (frozen definitions)

All measures are time-means over the MEASURE window (1500
ticks) after TRANSIENT (500 ticks). Same D definition as
waves.py (time-mean mean-cos-error per group).

- D_A, D_B: per-group D (waves.py definition: time-mean of the
  mean cos error).
- D^target_B: B's overlap with ITS target pattern: D_B in CON
  (target = the pattern, error 0) and -D_B in OPP (target = the
  antiphase pattern, error pi). -D_B = time-mean mean cos(e-pi).
- D (per condition): (D_A + D^target_B) / 2. NOTE: the POOLED
  D_all = (D_A + D_B) / 2 is NOT the D of this experiment: under
  opposition D_B is negative by construction (B sits near pi),
  so D_all cancels to ~0 for a definitional reason, not a
  physical one. D_all is reported in the data file for
  transparency, but no claim is judged on it.
- r_A, r_B: per-group in-phase order (time-mean |mean error
  phasor|).
- r_all: time-mean |global mean error phasor| (pooled over both
  rings).
- R2: antiphase order parameter, time-mean |(1/N) sum_j
  e^{2i e_j}| pooled over all N = 96 oscillators. R2 ~ 1 for a
  perfect antiphase two-faction state AND for a perfect in-phase
  state (both are 2-fold ordered); R2 ~ 0 for disordered phases
  (disorder floor ~ 1/sqrt(N) ~ 0.10). R2 therefore CANNOT
  distinguish antiphase from in-phase on its own — that is why
  r_all is co-primary: antiphase order is (R2 high AND r_all
  low); in-phase order is (R2 high AND r_all high); disorder is
  (R2 low AND r_all low).
- disp (frequency dispersion, CO-PRIMARY): std across all 96
  oscillators of their time-mean per-tick wrapped phase advance
  (mean dE per tick, dE = wrap(e(t+1) - e(t))). Frequency
  entrainment = all oscillators advancing at the same long-run
  rate, so disp ~ 0 when locked and ~ the unlocked scale when
  not. The per-tick std would be dominated by the sigma noise
  term (~0.30 in every condition) and cannot detect entrainment,
  so the time-mean frequency is the entrainment observable.
  disp_A, disp_B (per-group) are reported as diagnostics.
- Diagnostics (reported in full, no claim): mean error phase
  per group; align_B = time-mean cos(b(t) - target(t)), where
  b(t) is B's mean error phase at tick t and target(t) = Phi(t)
  + pi (OPP) or Phi(t) (CON) — B's alignment with its frame
  target; Phi_A_cos = time-mean cos(Phi(t)) — how aligned the
  frame reference itself is with the pattern.

## Judgement basis (frozen)

Every claim is judged on SWEEP MEANS: the mean over the 13
sigma values of the 3-seed mean of the measure. Per-sigma
tables (3-seed means) are reported in full in the data file
and the results file, so any sigma-dependence is visible.
"3-seed means" in the evaluation's sketch is read as this
sweep-mean rule, stated explicitly here before measuring.

## Frozen claims

- **O1 (D sustained — PRIMARY, cI-faithful):** mean_sigma
  D_opp >= mean_sigma D_cons - 0.05. Opposition sustains
  self-determination (pattern-overlap, target-relative) at
  least as well as consensus, within 0.05.
- **O1b (the opposing half alone):** mean_sigma D^opp_B >=
  mean_sigma D^cons_B - 0.05. Half B holds its antiphase
  target as well as it holds the pattern under consensus.
- **O2 (antiphase order — PRIMARY, absolute):** mean_sigma
  R2_opp >= 0.80. The absolute bar from the evaluation's
  sketch. NOTE (frozen before measuring): R2 is a coherence
  measure that degrades with sigma — analytically R2 ~
  e^{-2 s^2} with s from r (Exp 1: r ~ 0.92 at sigma = 0.30
  gives R2 ~ 0.72), so the sweep mean mixes low-sigma order
  with high-sigma degradation. O2 is kept exactly as sketched;
  O2b below is the relative form that isolates whether
  antiphase order exists at all.
- **O2b (antiphase order — relative):** mean_sigma R2_opp >=
  mean_sigma R2_cons - 0.05 AND mean_sigma R2_opp >=
  mean_sigma R2_off + 0.10. Opposition creates as much
  2-fold order as consensus (both are 2-fold ordered, so the
  gap should be ~0), and well above the no-frame disorder
  floor (~1/sqrt(96) ~ 0.10).
- **O3 (frequency entrainment held):** mean_sigma disp_opp <=
  mean_sigma disp_cons + 0.005. Opposition does not destroy
  frequency entrainment. The 0.005 margin is a quarter of the
  unlocked scale (~0.02, the delta spread): it allows small
  degradation and catches real unlocking.
- **O4 (FALSIFIER — opposition destroys):** mean_sigma D_opp <
  mean_sigma D_cons - 0.15 AND mean_sigma R2_opp < 0.50.
  PASS means the falsifier FIRED: opposition destroys
  self-determination (a collapse of 0.15, three times the O1
  tolerance) with no antiphase order — and the cI
  "opposition is necessary" reading is falsified in this toy.
  O1 PASS and O4 PASS are mutually exclusive by construction
  on the D clause. If O1 FAILs but O4 also FAILs, the outcome
  is intermediate (D reduced but not collapsed, and/or
  antiphase order present) and must be read from the
  diagnostics, not forced into either verdict.
- **O5 (consensus sanity):** mean_sigma D_cons >= mean_sigma
  D_off + 0.10. The consensus frame helps D over no frame.
  Bar derived from Exp 1: frame ON vs OFF at N = 48-192 was
  ~0.92 vs ~0.78 (gap ~0.14); 0.10 is that gap rounded down.
- **O6 (in-phase cancellation / alignment):** mean_sigma
  r_all_opp <= 0.50 AND mean_sigma r_all_cons >= 0.70. Under
  opposition the two factions cancel in-phase (r_all ~
  |r_A - r_B| / 2 ~ 0); under consensus they align
  (r_all ~ r ~ 0.9).
- **O7 (within-group coherence survives):** per-group
  r_opp >= per-group r_cons - 0.10 for BOTH groups (sweep
  means). Opposition does not degrade within-group coherence.

## Controls

CON (both halves toward Phi) and OFF (no frame), same seeds
{7, 21, 42}, same sigma sweep, same ticks. CON differs from
OPP in exactly one sign (B's frame pull); OFF differs in
kappa_f = 0.00 only.

## Design probe (disclosure — what it was and was not)

BEFORE this prereg was written, a design probe was run in
/tmp (seed 7, sigma = 0.30 only, 6 runs: OPP/CON/OFF x
kappa_p in {0.00, 0.03}) to validate WELL-POSEDNESS only:
does B lock antiphase under opposition? Is Phi well-defined?
Is D a measure (kappa_p question)? Does the dispersion
separate locked from unlocked? It confirmed the STRUCTURE
(B locks antiphase; Phi is well-defined through A; D needs
the anchor; R2 does not distinguish in-phase from antiphase;
dispersion separates locked from unlocked). NO numeric bar
in this prereg was fitted to probe numbers: O1/O2/O4 are the
evaluation's sketch bars verbatim; O1b/O2b/O3/O5/O6/O7 are
derived from analytic scale arguments recorded above
(disorder floor 1/sqrt(N); R2 ~ e^{-2 s^2}; unlocked
dispersion ~ the delta spread 0.02; Exp 1's ON-OFF gap
~0.14; antiphase cancellation |r_A - r_B| / 2). The probe's
numbers do not appear in the results file and are not the
experiment's measurements.

## Considered and rejected

- **Phi = global mean phasor (the package's global frame).**
  Under opposition the two factions cancel, the global phasor
  magnitude goes to ~0, and Phi becomes ill-defined noise —
  the frame self-extinguishes exactly when antiphase order is
  achieved. The frame would vanish in the condition it is
  supposed to define. Rejected; Phi is A's mean phasor in both
  conditions.
- **Phi = antiphase-aware pooled phasor (A - B in OPP, A + B
  in CON).** Well-defined in both conditions, but the frame
  definition itself differs by condition — a confound: any
  outcome difference could be the pooling, not the opposition.
  Rejected; one rule for Phi in both conditions, one sign flip
  as the only difference.
- **Phi = an external fixed reference (the pattern phase).**
  The frame would be a second pattern anchor, not the system's
  own mean — it changes what "frame" means in this program.
  Rejected.
- **kappa_p = 0.00 (Exp 2's value).** D is seed noise (see
  above). Rejected for a D experiment; Exp 2 could use it
  because Q is phase-invariant.
- **DELTA = 0 (identical rings).** Would put Phi_A at 0 and
  remove the frame-reference offset from D, but it removes
  the two rings' opposing drift — the "two observers" of Exp 2
  — and deviates from "as in Exp 2". Kept at +/-DELTA; the
  offset is a real feature of this geometry, and the
  diagnostics (align_B, Phi_A_cos) exist to read it.

## Runtime estimate (before measuring)

6 probe runs x 2000 ticks x 96 oscillators took ~2 s. This
run is 3 conditions x 13 sigma x 3 seeds = 117 runs of 2000
ticks: ~40 s of dynamics plus measurement overhead. Plan for
~2 minutes.

## Scope / honest limits

- Classical toy only (phase oscillators, stdlib). D is a
  geometric overlap measure — the evaluation argues it is
  "template tracking" until a learned-template control exists
  (experiment 7.2) — not consciousness or experience. The
  "superposition" is a classical mixture of two wirings, not
  quantum superposition. No claim about real atoms, brains, or
  living organisms.
- Honest language from the evaluation: "crossover" /
  "partial locking", not "transition" / "synchronization" in
  the global sense, unless the measurement genuinely
  establishes it. Antiphase order here is (R2 high AND r_all
  low), not synchronization.
- A FAIL is a result about the toy. O4 PASS would falsify the
  cI "opposition is necessary" reading IN THIS TOY ONLY, not
  in nature.
