# PREREGISTRATION — Consciousness Waves Membrane: Verification Suite (§7.2–§7.7)

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may not move.

This preregistration covers the verification suite of
EVALUATION_OUTSIDE_BOX.md §7.2–§7.7, as implemented in `verify_all.py`
(Jean's script, saved verbatim). It freezes numbered claims and bars for
§7.2, §7.3a, §7.3b, §7.4, §7.5, §7.6, §7.7. It claims NOTHING about
§7.1 (the opposing-frame experiment): §7.1 belongs to
PREREG_OPPOSING.md, written separately. The single run of `verify_all.py`
executes §7.1–§7.7 together; judging is split between the two preregs
(see "§7.1 designation" below). No `verify_all.py` run has been made
for this suite at the time of freezing.

## Scope rule (read first)

Every claim below is about what `verify_all.py` ACTUALLY measures, not
what the §7 sketch hoped for. Where the script narrows the sketch's
scope, the narrowing is recorded explicitly in the experiment's section
under "Narrowing (script vs sketch)" and the claim is written on the
script's quantities. A narrowing is never silently repaired by
re-interpreting the claim. Where a sketch leaves a bar unspecified, a
bar is picked BEFORE any measurement, marked **[judgment bar]** with its
reasoning, and will never be changed after seeing results.

## Frozen parameters, seeds, runtime

- **Frozen constants** (waves.py / PREREG.md, unchanged): κ = 0.15,
  κ_p = 0.03, κ_f = 0.15 (ON) / 0.00 (OFF), σ = 0.30, σ_ω = 0.02,
  ω = 0.06, TRANSIENT = 500 ticks, MEASURE = 1500 ticks.
  Per-experiment deviations from these defaults are frozen in the
  experiment's section (e.g. §7.3b uses σ = 0.05 noise; §7.6 uses
  σ = 0.15 noise; §7.3a uses no per-tick noise at all).
- **Seeds:** {7, 21, 42} for every experiment. These are the
  CONFIRMATORY seeds (the program's standard set, as in PREREG.md).
  No pilot seeds were used for this suite; any later pilot must use
  disjoint seeds, labelled as pilot.
- **Runtime (frozen):** from the package directory,
  `/usr/bin/python3.12 verify_all.py`. One run executes exp_71–exp_77.
  Outputs: `output/verification_results.json` (all derived data) and
  `output/evaluation_experiments.png` (2×2 diagnostic figure: §7.3a,
  §7.3b, §7.4, §7.6 only — §7.2, §7.5, §7.7 are JSON-only).
  Do not re-run per experiment; do not cherry-pick seeds; do not
  re-run until a failure is understood.
- **Judging:** all claims are judged on 3-seed means unless stated
  otherwise (per-seed majority where the quantity is discrete, e.g.
  learned Fourier mode). PASS = all sub-conditions hold. A claim that
  is not testable as frozen (e.g. an undefined crossing) is recorded
  NOT TESTABLE, never redefined post hoc, never counted as a pass.

## RNG caveat (independent implementation, not bit-for-bit replication)

`verify_all.py` implements the same dynamics as waves.py but with
NumPy (`numpy.random.default_rng(seed)`) where waves.py uses
`random.Random(seed).gauss`, and with vectorized updates. Same
distributions, same update equations, different noise streams — so
this suite is an INDEPENDENT implementation of the same statistical
setup, not a bit-for-bit replication of waves.py runs. Agreement is
therefore evidence about the dynamics, not about the code path; a
disagreement is a finding about one of the two implementations, to be
investigated, not averaged away. Graph-construction seeds are frozen
in the script: random-regular graph seed 101, label-shuffle seed 202,
shuffled-null seed offset +555, erasure tie-break `random.Random(seed)`.

## Estimands (ADEMP, §7.8)

- **Aims:** test whether the outside-the-box challenges (§1–§4, §6–§7
  of the evaluation) survive their own controls — learned vs imposed
  template, Kuramoto calibration, hysteresis, geometry vs degree,
  awareness validation, erasure redundancy, negative-κ order.
- **Data-generating mechanism:** the exact generators in
  `verify_all.py` (per-experiment sections below give the generator,
  grid, and seeds); no data are collected from anywhere else.
- **Estimands:** D (time-mean cosine overlap with a pattern),
  r (time-mean |mean error phasor|), R₂ (time-mean |mean e^{2iθ}|),
  frequency dispersion (time-mean std of instantaneous velocities),
  A (regression slope of a 3-bit quantized reading on D across the
  σ sweep), hysteresis loop area (trapz of |r_up − r_dn| over κ),
  reconstruction fidelity (mean cos of reconstruction error on
  deleted sites). D, r, R₂, A are geometric/statistical summaries of
  phase-oscillator error distributions — nothing more (see "Standing
  limits").
- **Methods:** the script's functions, frozen below.
- **Performance measures:** the frozen bars in the claims below.

## Standing limits (unchanged from PREREG.md and the evaluation)

- Classical toy only (phase oscillators, NumPy). D is a geometric
  overlap measure, not consciousness or experience. No claim about
  real atoms, brains, or living organisms. "Superposition" is a
  classical mixture of two wirings, not quantum superposition. Φ is
  not used anywhere.
- Until §7.2 says otherwise, the honest label for D is **"template
  tracking"**, not "self-determination": the stored pattern is
  imposed by the experimenter and the anchor pulls errors toward it.
- Honest language is **"crossover" / "partial locking" / "locking
  range"**, not "transition" / "critical point" / "synchronization"
  in the global sense — a 1D ring or 2D honeycomb with heterogeneous
  frequencies has no global Kuramoto transition (evaluation §2b).
  "Transition" language may be used only if a measurement in this
  suite genuinely establishes it (hysteresis with a frozen bar,
  §7.3b); otherwise it stays retired.
- No geometry claim may be made until §7.4 is done; no A-growth
  claim (Z3-style) may be cited until §7.5 is done.

---

## §7.2 — Self-generated template (fixes Challenge 1: D is template conformity)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.2. Same membrane as
Exp 1, pattern learned by a Hebbian-style local rule from the system's
own phase history; D_learned vs D_stored; scrambled and wrong-k2
controls; learned wavenumber converges to the stored wavenumber.

**Script (verified, `exp_72_self_template`):** a single ring run by
`run_ring_fast` (frame ON, κ_f = 0.15; σ = 0.30; σ_ω = 0.02;
TRANSIENT 500, MEASURE 1500), at N = 48 and N = 192 only, for
kp ∈ {0.03, 0.00}. The Hebbian rule is an exponential moving average
of the relative phase, learning rate **0.01**: per tick,
`rel = ψ(t) − ref(t)` where ψ = φ_stored + errors and ref(t) is the
frame phase (arg of the mean phasor of ψ); `h_cos/h_sin` are the EMA
of cos/sin(rel); the learned angle is `arctan2(h_sin, h_cos)`.
Quantities stored (3-seed means, plus the per-seed mode list):

- `D_stored` = time-mean mean cos(error) — overlap with the imposed
  travelling-wave pattern φ_i = 2πi/N.
- `D_hebbian` = time-mean mean cos(ψ(t) − learned_angle − ref(t)) —
  overlap with the learned pattern, frame phase removed.
- `D_scrambled` = overlap with a scrambled template (random
  permutation of the stored pattern indices, `default_rng(seed+1000)`),
  frame phase removed.
- `D_wrong_k2` = overlap with the wrong-wavenumber template
  φ_i = 2π·2i/N, frame phase removed.
- `learned_modes` = per-seed argmax Fourier mode k ∈ {0, …, N/2−1} of
  the learned angle pattern. The stored wavenumber is k = 1.

**Narrowing (script vs sketch):**

1. The sketch says levels L0–L3; the script runs **N = 48 (L2) and
   N = 192 (L3) only**. L0 (N = 1: a Hebbian pattern over one site is
   undefined) and L1 (N = 8) are NOT run. No claim below covers L0/L1.
2. The script runs BOTH kp = 0.03 and kp = 0.00. **Primary is
   kp = 0.03** (the PREREG frozen anchor condition — the standard
   membrane); **kp = 0.00 is DIAGNOSTIC ONLY** (reported, no bar).
   Reasoning: kp = 0.00 removes the anchor that pulls errors toward
   the imposed template, so it tests anchor-independence of learning;
   if it passes too, the evidence is stronger, but a failure there
   does not falsify learning in the standard membrane. The primary
   claim is about the standard membrane.
3. The frame is ON (κ_f = 0.15) in both kp variants; there is no
   frame-OFF variant in this experiment.
4. `D_hebbian` is partly in-sample: the EMA is updated with the
   current tick's relative phase before that tick's overlap is scored.
   The bias is small (learning rate 0.01, effective window ~100
   ticks) and is NOT corrected — the bar is applied to the quantity
   as computed.
5. The sketch's "D must beat both [controls] by ≥ 0.10" is ambiguous
   between D_learned and D_stored, and its falsifier sentence names
   D_learned ("D_learned ≈ D_scrambled"). The frozen claim below
   applies the ≥ 0.10 bar to BOTH D_learned and D_stored (sub-conditions
   (c) and (d)): the controls must show the learned pattern beats
   arbitrary templates AND the stored pattern is special to the
   dynamics. This disambiguation is recorded here, pre-measurement.

### Claim 7.2 — the learned template tracks, and the stored pattern is special

PASS iff ALL of the following hold, at BOTH N = 48 and N = 192, on
3-seed means, in the **kp = 0.03** variant:

- (a) `D_hebbian ≥ D_stored − 0.05` (sketch bar, adopted unchanged).
- (b) Learned wavenumber within ±1 mode of the stored wavenumber
  (k = 1), i.e. `learned_modes ∈ {0, 1, 2}`, in **at least 2 of 3
  seeds** at each N. **[judgment bar — majority rule]** Reasoning:
  the mode is a discrete per-seed outcome, so a 3-seed mean does not
  apply; the 2-of-3 majority matches the program's seed convention
  (cf. Y1 ≥ 2/3 seeds). Note the conjunction with (a) protects the
  bar: a uniform learned pattern (k = 0, no spatial structure) would
  still score low on (a).
- (c) `D_hebbian − D_scrambled ≥ 0.10` AND
  `D_hebbian − D_wrong_k2 ≥ 0.10` (sketch bar, adopted unchanged).
- (d) `D_stored − D_scrambled ≥ 0.10` AND
  `D_stored − D_wrong_k2 ≥ 0.10` (sketch bar, applied to D_stored —
  see narrowing 5).

**What falsifies it:** `D_hebbian ≈ D_scrambled` (the system tracks
any template equally — D is a matched filter, nothing more), or the
learned wavenumber does not converge, or `D_hebbian` falls more than
0.05 below `D_stored`. Any of these keeps the label "template
tracking" for D.

**Diagnostics (no bar):** the full kp = 0.00 variant (all five
quantities at both N); per-seed `learned_modes` (stored in the JSON).

---

## §7.3a — Kuramoto all-to-all calibration (grounds every K)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.3(a). All-to-all
coupling at matched N ∈ {48, 192} and matched Gaussian g(ω)
(σ_ω = 0.02), K swept over a frozen grid spanning the theoretical
K_c; report r(K) against the Ott–Antonsen curve and the theoretical
K_c; frozen bar: measured K_c (r = 0.5 crossing) within ±20% of
theory.

**Script (verified, `exp_73a_kuramoto_calibration`):** K grid =
`linspace(0.005, 0.10, 20)` (step 0.005). Per (K, N, seed):
δ ~ N(0, 0.02), θ uniform on [−π, π); 1500 transient ticks, then
500 measure ticks of deterministic Kuramoto dynamics
`θ += δ + K·|z|·sin(arg z − θ)` (z = mean phasor). `r(K)` is the
3-seed mean. `K_half` is `np.interp(0.5, r(K), K_grid)` per N.
`K_c_theory = sqrt(8/π)·σ_ω` is stored in the JSON.

**The sketch's K_c typo — corrected here, pre-measurement:** the
sketch text writes "K_c = √(8/π)·σ_ω·√2 ≈ 0.032". The "·√2" is a
slip. The correct standard result for Gaussian g(ω) is

    g(0) = 1/(√(2π)·σ_ω),   K_c = 2/(π·g(0)) = 2√(2π)·σ_ω/π = √(8/π)·σ_ω.

At σ_ω = 0.02: √(8/π) = 1.5958, so **K_c = 0.0319** (0.03192 to 5
dp; the script stores the full-precision value as `K_c_theory`).
The sketch's extra √2 would give 0.0451, which is wrong and is NOT
used. The frozen bar is judged against the script's stored
`K_c_theory`.

**Narrowing (script vs sketch):**

1. **No Ott–Antonsen curve is computed or stored.** The sketch says
   "report r(K) against the Ott–Antonsen curve"; the script stores
   only r(K) and the theoretical K_c. The claim below is therefore
   K_half vs theory only. The OA benchmark is NOT part of this suite;
   if it is wanted, it must be preregistered and run separately.
2. There is NO per-tick noise in this experiment (deterministic
   given δ and θ₀) — unlike every other experiment in the suite,
   which add σ noise per tick.
3. `K_half` is defined by `np.interp(0.5, r(K), K_grid)`, which
   assumes r(K) is non-decreasing. If the measured r(K) is
   non-monotonic, or if r = 0.5 lies outside the measured r range
   (r never reaches 0.5, or already exceeds 0.5 at K = 0.005),
   `K_half` is undefined and the claim is NOT TESTABLE — it is not
   repaired by smoothing, by picking another crossing, or by
   extrapolating the grid.

### Claim 7.3a — the integrator's K_c matches theory

PASS iff BOTH hold:

- (a) `|K_half_48 − K_c_theory| / K_c_theory ≤ 0.20`, i.e.
  K_half_48 ∈ [0.0255, 0.0383] (sketch bar, adopted unchanged).
- (b) `|K_half_192 − K_c_theory| / K_c_theory ≤ 0.20`, same interval.

**What falsifies it / consequence:** if either N fails, the integrator
or transient handling is wrong and NO lattice claim in this suite is
trusted until the calibration is fixed. Note K_c is a thermodynamic-
limit (N → ∞) result; at finite N the r = 0.5 crossing is a crossover
proxy, which is why the tolerance is ±20% rather than exact — and
why the claim is about the crossing, never about a "critical point".

**Diagnostics (no bar):** the full r(K) curves at both N (stored in
the JSON).

---

## §7.3b — Hysteresis sweep (is any jump a transition?)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.3(b) and §7. On rings
and honeycomb, sweep the coupling up and then down; frozen prediction
for a genuine first-order transition: forward and backward r(K) curves
differ (hysteresis loop area > 0) AND the jump is reversible on edge
removal; plus explosive-sync fingerprints (frequency–degree
correlation at the jump, edge-identity null: targeted vs random edge
order). Also plot frequency dispersion and r together (the two-stage
question).

**Script (verified, `exp_73b_hysteresis`):** ring N = 48 and honeycomb
patch radius 1 (N = 24), κ swept 0.00–0.30 on a 16-point grid (step
0.02), σ = 0.05 per-tick noise, δ ~ N(0, 0.02), θ uniform. Per k:
400 settle ticks + 300 measure ticks, state carried forward across k
(a continuation sweep — the correct hysteresis design). Up sweep then
down sweep from the top state; `r_up`/`r_dn` stored as 3-seed means
per k; loop area = `trapz(|r_up − r_dn|, k)` per seed, stored as the
3-seed mean `hyst_area_ring48` / `hyst_area_hc24`. Pure Kuramoto
dynamics (adjacency × κ); NO frame term, NO anchor term.

**Narrowing (script vs sketch):**

1. **The explosive-sync fingerprints are NOT implemented:** no
   frequency–degree correlation, no edge-identity null (targeted vs
   random edge order), no reversibility-on-edge-removal test, no
   frequency-dispersion curve in this experiment. The ONLY hysteresis
   quantity is the loop area. This suite therefore tests "is there a
   loop", not "is it explosive synchronization".
2. The "plot frequency dispersion and r together" part (the two-stage
   question) is NOT implemented in §7.3b. Frequency dispersion is
   measured only in §7.1 and §7.7. The two-stage question is not
   answered by this experiment.

### Claim 7.3b — a hysteresis loop exists on both lattices

PASS iff BOTH hold (3-seed mean areas):

- (a) `hyst_area_ring48 ≥ 0.030`.
- (b) `hyst_area_hc24 ≥ 0.030`.

**[judgment bar — 0.030, with pre-measurement reasoning.]** Area has
units of r × κ over a κ-range of 0.30, so the maximum possible area
(full r difference over the whole range) is 0.30. Area > 0 alone is
TRIVIALLY true with noise and is NOT evidence — the bar must separate
signal from noise, so it is set at 0.030, i.e. a mean |r_up − r_dn|
of 0.10 sustained across the full sweep:

- Noise floor: per-k r is a 300-tick mean; even a generous per-point
  |Δr| noise of 0.05 would give a noise-only area of only
  ≈ 0.05 × 0.30 = 0.015 — half the bar.
- Dynamic lag (the sweep's 700 ticks per k-step may not fully settle
  near a crossover) can mimic a small loop, but a lag artefact of
  mean |Δr| ≥ 0.10 across the whole range would require the system to
  be far from steady state at every k, which the 400-tick settle
  makes unlikely.
- Genuine signal: a first-order loop with Δr ≳ 0.3 sustained over
  ≳ 1/3 of the range gives area ≳ 0.03 — the bar sits at the bottom
  edge of a genuine loop, not at its middle.

A bar of 0.030 is therefore ~2× a generous noise estimate and ~10%
of the maximum, while a real bistable loop clears it. If no loop
clears it, every "eureka" jump stays a crossover or transient and
the transition language stays retired permanently.

**What falsifies it:** no hysteresis (either area < 0.030) — then
there is no first-order transition in this geometry by this test.

**Diagnostics (no bar):** the full `r_up`/`r_dn` curves per graph
(stored in the JSON).

---

## §7.4 — Geometry-vs-degree control + the 3κ repair

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.4. (a) Repair the
weights — degree-normalized coupling, with a test asserting min,
median, and max of per-site totals, not only the max. (b) Three
graphs at matched N and matched degree distribution: honeycomb patch,
random regular graph (degree 3), shuffled honeycomb (same edges,
permuted site labels). Same frame scope, same zip protocol, same
seeds. Frozen prediction: if geometry matters, honeycomb differs from
shuffled honeycomb by ≥ 0.10 in median max|ΔQ| or in PLV; if only
degree matters, all three agree within ±0.05.

**Script (verified, `exp_74_geometry_vs_degree`):** honeycomb patch
radius 1 (N = 24), random-regular-3 graph (construction seed 101),
shuffled honeycomb (label permutation, construction seed 202).
Coupling is **0.45 × degree-normalized adjacency** — every site's
total coupling is exactly 0.45 (= 3κ with κ = 0.15), the repair the
sketch asked for. Dynamics: 500 transient + 1000 measure ticks,
δ ~ N(0, 0.02), anchor κ_p = 0.03, noise σ = 0.30. Stored per graph
(3-seed means): mean r and mean D.

**Narrowing (script vs sketch):**

1. **The script measures mean r and D only — no Q, no PLV, no zip
   protocol, no frame.** The sketch's bar is in "median max|ΔQ| or
   PLV"; neither quantity exists in this experiment. The bar is
   therefore TRANSLATED to r and D below (the translation is frozen
   here, pre-measurement): a geometry effect is a ≥ 0.10 difference
   in mean r or mean D between honeycomb and shuffled honeycomb.
   This is a translation, not the sketch's quantity — the sketch's
   ΔQ/PLV version of this test has NOT been run.
2. **No test asserts min/median/max of per-site totals.** The repair
   is implemented by construction (degree-normalized rows sum to
   exactly 0.45 for every degree > 0 site) but is NOT asserted by any
   test in the script. Recorded as an unasserted repair, not a
   verified one.
3. **The random-3-regular graph does NOT match the honeycomb's degree
   distribution.** The honeycomb patch mixes degree-2 (boundary) and
   degree-3 (interior) sites; the random regular graph is degree 3
   everywhere. Degree-normalization equalizes per-site TOTALS (0.45)
   but not the degree distribution. The shuffled honeycomb is the
   clean geometry control (label permutation preserves the degree
   sequence exactly); the random-3-regular graph is an approximate
   degree control only. Consequence, frozen here: a failure of the
   three-way agreement driven SOLELY by the random-3-regular graph
   does NOT establish geometry — only Claim 7.4-G does.
4. "Same frame scope, same zip protocol" from the sketch: there is no
   frame (κ_f absent = 0) and no zip protocol in this experiment at
   all — the comparison is static graphs, one frame scope (none),
   for all three graphs equally.

### Claim 7.4-G — geometry matters

PASS iff, on 3-seed means:

- `|r_honeycomb − r_shuffled_hc| ≥ 0.10` OR
  `|D_honeycomb − D_shuffled_hc| ≥ 0.10`.

(Sketch bar 0.10, adopted unchanged; translated to r/D per narrowing
1. The OR structure mirrors the sketch's "in median max|ΔQ| or in
PLV".)

### Claim 7.4-D — only degree matters

PASS iff, on 3-seed means, the max pairwise spread across ALL THREE
graphs is ≤ 0.05 in r AND ≤ 0.05 in D.

(Sketch bar ±0.05, adopted unchanged; translated to r/D per narrowing
1. A "no difference" claim is held to BOTH quantities, which is
stricter than the OR in 7.4-G, as befits a null.)

**The two claims cannot both pass.** If NEITHER passes — i.e. some
difference lies in the (0.05, 0.10) gap — the verdict is
**INCONCLUSIVE**: the geometry question is unresolved and NO geometry
claim may be made. If 7.4-G passes, honeycomb geometry does something
beyond degree; if 7.4-D passes, "honeycomb" is a label, not a
mechanism (and the bee geometry stays in the bee program, where
interference makes it matter).

**Diagnostics (no bar):** per-graph r and D for all three graphs
(stored in the JSON).

---

## §7.5 — Awareness A validation (is A anything beyond r?)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.5 and §4. Same Exp 3
setup, three additions: (a) null — internal reading shuffled across
the σ grid; bar A_null ≤ 0.20 while A_true ≥ 0.80. (b) flat-D
control — D flat by design across σ (e.g. κ_p = 0 and σ_ω = 0); bar
A ≤ 0.20 there. (c) calibration curve — A vs true D across the full
noise range, and the blind fraction at each level.

**Script (verified, `exp_75_awareness_validation`):** modes `true`,
`shuffled_null`, `flat_D_kp0_so0`; levels N ∈ {1, 8, 48, 192};
σ sweep 0.00–0.60 in 13 steps of 0.05. Per (mode, N, seed, σ):
`run_ring_fast` (frame ON) gives D = mean cos(error) and
r = time-mean |mean phasor|; reading = round(r·7)/7 (3-bit, as in
PREREG Exp 3). `A_slope` is the regression slope of readings on D
across the σ sweep, computed PER SEED and then averaged over the 3
seeds (mean of per-seed slopes — NOT the slope of the 3-seed-mean
curve, which is what PREREG v0.1.0's A computed; different estimator,
same quantity in spirit — recorded here). `R2` and `D_range`
(max D − min D across the sweep) are likewise means of per-seed
values. Shuffled null: readings shuffled with
`random.Random(seed + 555)`, D unchanged. Flat-D mode: **kp = 0 AND
σ_ω = 0** (both), κ = 0.15 and κ_f = 0.15 unchanged, σ sweep
unchanged.

**Narrowing (script vs sketch):**

1. **N = 1 is structurally A = 0 and is EXCLUDED from every bar.**
   At N = 1 the ring has no neighbours, the frame pull is identically
   zero, and r ≡ 1 identically, so the 3-bit reading is constant 1
   and the regression slope is exactly 0 — not a measurement but an
   arithmetic identity. N = 1 values are reported only. (This is the
   evaluation §4 structural-zero point; the A(L0) = 0 that made A2/Z3
   pass trivially in v0.1.0.)
2. **The A_true bar applies to N = 48 (L2) and N = 192 (L3) only.**
   N = 8 (L1) is reported with no bar: in v0.1.0 A(L1) was 0.4393
   alone, so requiring ≥ 0.80 at L1 would conflate the level effect
   with the validation question. The validation question is whether A
   tracks D where the original A1 claim lived (L2/L3).
3. **The "flat-D" mode does NOT produce flat D — the label is a
   misnomer, recorded here.** With κ_p = 0 and σ_ω = 0 the anchor and
   the frequency spread are removed, but the common error mode still
   random-walks under the σ sweep (diffusion ∝ σ√(1500/N)), so D
   still falls substantially with σ; what the mode actually removes
   is the TRACKING mechanism, while the reading r may still fall with
   σ because noise spreads the errors even without an anchor. The
   control is therefore a genuine test, not a formality: a FAIL here
   (A_flat > 0.20) means A tracks the noise-driven co-movement of r
   and D, not self-tracking. The bar stands as frozen; the premise
   is checked by the D_range guard below.
4. **No blind fraction and no calibration curve are computed or
   stored.** The sketch's (c) is NOT implemented: the JSON stores
   only `A_slope`, `R2`, `D_range` per (mode, level) — the per-σ
   (D, reading) pairs are not stored, so no calibration curve can be
   reconstructed from the output. R² and D_range are reported as
   diagnostics with NO bar (the sketch freezes no bar for them).
5. The shuffled null shuffles readings across the σ grid within each
   seed; D values are unchanged.

### Claim 7.5 — A is validated (tracks D, and is not definitional)

PASS iff ALL of the following hold, at BOTH N = 48 and N = 192
(3-seed means of per-seed slopes):

- (a) `A_true ≥ 0.80` (sketch bar, adopted unchanged; no upper bound
  — a slope above 1.2 still counts as tracking here; the [0.8, 1.2]
  window belongs to PREREG A1, not to this validation).
- (b) `A_null ≤ 0.20` (sketch bar, adopted unchanged).
- (c) `A_flat ≤ 0.20` (sketch bar, adopted unchanged), SUBJECT TO the
  guard: the flat-D sub-claim at a level is valid only if
  `D_range_flat ≥ 0.20` at that level (there must be a D range for A
  to (not) track). If `D_range_flat < 0.20` at either level, Claim
  7.5 is judged **NOT TESTABLE** (not a pass, not a fail) — the
  control did not have a D range to work with.

**What falsifies it:** `A_null ≈ A_true`, or `A_flat > 0.20` — then A
is an artifact of the regression, not a tracking measure, and the
"clean level story" (Z2/Z3) is withdrawn. N = 1 values and N = 8
values are reported alongside but judged by no bar (narrowing 1–2).

**Diagnostics (no bar):** `A_slope`, `R2`, `D_range` for every
(mode, level) including N = 1 and N = 8; the flat-D `D_range` guard
values.

---

## §7.6 — Erasure / reconstruction (HaPPY-inspired classical redundancy)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.6. Stored pattern on
a honeycomb membrane; delete a frozen fraction f of oscillators
(boundary sites first, then random); recover the bulk pattern from
survivors by a frozen reconstruction rule. Frozen prediction:
recovery fidelity ≥ 0.90 up to a threshold f* (bar: f* ≥ 0.20), then
a sharp drop — a classical redundancy threshold, reported as such,
never as holographic. Controls: random vs boundary deletion, and a
ring membrane at matched N.

**Script (verified, `exp_76_erasure_reconstruction`):** honeycomb
patch radius 3 (N = 96) vs ring N = 96 (matched N). Per run: 500
transient ticks at coupling 0.15 × raw adjacency, anchor κ_p = 0.03,
noise σ = 0.15; the "true" phases are
`φ_true = 2πi/n + errors` AFTER the transient (the membrane's settled
state, not the imposed travelling wave — see narrowing 3). Deletion:
k = round(f·n) sites, f grid 0.0–0.7 step 0.1. Boundary mode: sites
ordered by (degree, random tie-break), lowest degree first.
Random mode: shuffled order. Reconstruction: 25 iterations of
neighbor-mean-field vote (each deleted site takes the circular mean
of its currently-active neighbours; newly reconstructed sites become
active next iteration). Fidelity = mean cos(estimated − true) over
DELETED sites only, averaged over seeds {7, 21, 42}. Curves stored:
`honeycomb_96_random`, `honeycomb_96_boundary`, `ring_96_random`.

**Narrowing (script vs sketch):**

1. **Ring boundary deletion is skipped, not run.** All ring sites
   have degree 2, so there is no boundary/interior distinction; the
   script `continue`s that cell. Only three curves exist.
2. **The coupling is NOT degree-normalized here** (0.15 × raw
   adjacency, so per-site totals are 0.30 at degree-2 boundary sites
   and 0.45 at degree-3 interior sites). The §2a/§7.4 3κ confound is
   NOT repaired in this experiment — a honeycomb-vs-ring difference
   could ride on coupling totals as well as on redundancy. Recorded,
   not fixed.
3. **"Recovery of the stored pattern" is actually recovery of the
   settled state.** The sketch says "fit to the stored wave"; the
   script reconstructs φ_true = stored wave PLUS the membrane's own
   final errors. Fidelity therefore measures state reconstruction
   (can the survivors regenerate the membrane's own settled phases),
   not stored-pattern recovery. The claim below is written on that
   quantity.
4. Noise is σ = 0.15 here, NOT the frozen σ = 0.30 baseline.
5. Fidelity at f = 0.0 is exactly 1.0 by an early return (k_del = 0
   → return 1.0); it is not measured.
6. The figure draws a 0.90 line (see claim — adopted as the frozen
   bar, not replaced).

### Claim 7.6 — a classical redundancy threshold exists

**Primary curve: `honeycomb_96_random`.** Let f* be the largest f in
the grid {0.0, …, 0.7} with fidelity(f) ≥ 0.90 on the 3-seed mean
curve. PASS iff BOTH hold:

- (a) `f* ≥ 0.20` (sketch bar, adopted unchanged; the figure's 0.90
  line is the frozen bar).
- (b) **Sharp drop, defined precisely [judgment bar]:**
  `fidelity(f* + 0.20) ≤ fidelity(f*) − 0.30`. Reasoning: a drop of
  ≥ 0.30 over two grid steps (Δf = 0.20) is a slope of ≥ 1.5 per
  unit f — a cliff, not the gradual melt seen in the program's heat
  tests. A linear degradation from f = 0 (e.g. fidelity falling
  ~0.10 per 0.10 step from the start) fails (a) first, since f*
  would be small; a plateau that never drops fails (b). If
  f* = 0.70, (b) cannot be evaluated (no grid point beyond it) and
  the claim FAILS — "no threshold observed within the grid" is not a
  pass.

**What falsifies it:** no threshold (fidelity degrades linearly from
f = 0, so f* < 0.20) or no sharp drop after f* — then there is no
redundancy structure to report.

**Diagnostics (no bar):** `honeycomb_96_boundary` and `ring_96_random`
are reported with NO bar. **[judgment — diagnostic-only, with
reasoning.]** Boundary-first deletion's harshness relative to random
deletion is not determined pre-measurement (boundary sites have
fewer neighbours to lose, but also fewer neighbours to reconstruct
from), and the ring's degree-2-everywhere wiring gives it less
redundancy by construction, so neither curve has a calibrated
pre-measurement bar; both are reported to show the shape of the
threshold, not to pass or fail it.

---

## §7.7 — Negative-κ with a frequency-dispersion measure (yin-yang follow-up)

**Sketch source:** EVALUATION_OUTSIDE_BOX.md §7.7 and §3. Two rings,
κ = −0.45 (the yin-yang negative point) and κ = −0.15 (the hint
point), reporting r AND frequency dispersion AND the antiphase order
parameter R₂, all preregistered as co-primary before running (not r
alone). Frozen prediction: at κ = −0.45, R₂ ≥ 0.80 while r ≤ 0.30 —
i.e. the "negative" result is antiphase order misread as disorder.

**Script (verified, `exp_77_negative_kappa`):** two rings M = 48,
frequency offsets +Δ / −Δ with Δ = 0.02, within-ring κ = 0.15,
cross-coupling kx ∈ {−0.45, −0.15, +0.15}. TRANSIENT 500, MEASURE
1500, σ = 0.30 noise. **NO frame term and NO anchor term** (matching
the yin-yang setup). Stored per kx (3-seed means of per-seed
time-means):

- `D` = mean over rings of mean cos(error).
- `r` = MEAN OF THE PER-RING |mean phasor| magnitudes (not the
  pooled-global r — see narrowing 1).
- `R2` = |mean e^{2iθ}| POOLED over all 96 errors (both rings).
- `freq_disp` = mean over rings of the std of instantaneous
  velocities (per tick, per ring).

### Claim 7.7 — the negative-κ result is antiphase order

PASS iff, at **κ = −0.45** (3-seed means):

- (a) `R₂ ≥ 0.80` AND (b) `r ≤ 0.30` (sketch bars, adopted unchanged,
  applied to the script's quantities).

**What falsifies it:** R₂ ≤ 0.30 as well — then the negative result
is genuine disorder, not hidden order, and the yin-yang negative
stands as measured.

**Narrowing (script vs sketch) — read before judging:**

1. **The script's r is per-ring-mean, not pooled-global, and that
   changes what the bar detects.** The sketch's "r ≤ 0.30" with a
   pooled r would detect two factions π apart anywhere in the
   population. The script's r averages each ring's own phasor
   magnitude. Consequence, frozen here: the conjunction
   R₂ ≥ 0.80 ∧ r ≤ 0.30 as computed tests **within-ring two-faction
   order** (each ring split into two opposed factions, or splayed so
   its own phasor collapses while the doubled angles align). The
   OTHER antiphase state — each ring internally aligned but the two
   rings π apart — gives per-ring r ≈ 1 and pooled R₂ ≈ 1, and
   therefore FAILS the r ≤ 0.30 bar despite being antiphase-ordered
   at the between-ring level. Such an outcome (R₂ ≥ 0.80 with r
   high) must be REPORTED as between-ring antiphase order in the
   results write-up; it is NOT a pass under this prereg, and it must
   not be re-labelled as one after the fact. The bar is the sketch's
   bar on the script's quantities; its blind spot is recorded, not
   repaired.
2. **κ = −0.15 is DIAGNOSTIC ONLY (reported, no bar).** The sketch
   names it "the hint point" and freezes no bar for it; it is the
   intermediate point showing the trend from +0.15 to −0.45, not a
   judged condition.
3. **Frequency dispersion is DIAGNOSTIC ONLY (reported, no bar) at
   all kx.** **[judgment — diagnostic-only, with reasoning.]** As
   implemented it is the per-tick std of instantaneous velocities,
   which INCLUDES the independent σ = 0.30 per-tick noise — so its
   floor is ≈ 0.30 in every condition and any entrainment signal is
   a small difference on top of that floor. No absolute bar is
   meaningful, and no pre-measurement calibration of the
   cross-condition difference exists, so freezing a number would be
   guessing. It is reported for all three kx values and used only to
   interpret R₂/r, not to pass or fail the claim. Every co-primary
   measure thus has either a bar (R₂, r at κ = −0.45) or an explicit
   diagnostic-only designation (frequency dispersion; κ = −0.15).
4. **κ = +0.15 is DIAGNOSTIC ONLY (reported, no bar)** — the
   positive control, with the qualitative expectation of ordinary
   in-phase order (r substantially above the −0.45 value). No number
   is frozen for it: the sketch freezes none, and its r under ±0.02
   detuning is not calibrated pre-measurement.
5. `D` is reported for all kx with NO bar (the sketch bars no D
   value here; D is not a co-primary measure in this experiment).
6. No domain-wall / zigzag / defect-density analysis (Bhoyar & Gade)
   is implemented in the script; that part of the sketch is not run.

---

## §7.1 designation (this suite claims nothing about exp_71)

`verify_all.py` runs `exp_71_opposing_frame` in the same run, with
BOTH kp = 0.03 and kp = 0.00 variants. In THIS document:

- The **kp = 0.00 variant of exp_71 is DIAGNOSTIC ONLY** (no claim).
  Any claim on it lives in PREREG_OPPOSING.md, if the §7.1 worker
  froze one there. This document does not duplicate or contradict it.
- The kp = 0.03 variant of exp_71 is likewise NOT claimed here —
  §7.1 in full belongs to PREREG_OPPOSING.md.

---

## §7.8 process points (apply to this suite)

- **OSF/ADEMP:** aims, data-generating mechanism, estimands, methods,
  and performance measures are stated above (§7.8 template adopted
  for this prereg).
- **Full data stored:** `output/verification_results.json` stores the
  full derived data for every experiment (grids, curves, all
  conditions, all modes) — no experiment exists only as verdict
  strings (the M3 gap is fixed at the derived-data level).
  LIMITATION, recorded honestly: per-seed replicates are stored only
  as 3-seed means (except `learned_modes`, which is per-seed), so a
  per-seed re-derivation is NOT possible from the JSON alone. A
  future run should store per-seed values.
- **Pilot/confirmatory seeds:** {7, 21, 42} are confirmatory, labelled
  as such; no pilot seeds exist for this suite.
- **Errata M1/M2/M5** (Q-range quotations in results_sustained.md,
  L0 S_err/edge label in results.md) concern the frozen v0.1.0/v0.2.0
  files, not this suite; they remain open, to be appended as a dated
  errata note — never by editing the frozen files.
- **What this prereg does NOT do:** it does not re-run the eureka
  detector with a tweaked bar (§8: forbidden until §7.3b is done);
  it does not run a bigger N to "find the critical point" (§8);
  it adds no interference term and no quantum language (§8).

## Claim summary (frozen bars)

| Claim | Experiment | Bar (PASS iff all hold) |
|---|---|---|
| 7.2 | Self-generated template, kp=0.03, N=48 & N=192 | D_hebbian ≥ D_stored − 0.05; mode ∈ {0,1,2} in ≥2/3 seeds; D_learned AND D_stored beat scrambled & wrong-k2 by ≥ 0.10 |
| 7.3a | Kuramoto calibration, N=48 & N=192 | K_half within ±20% of K_c = 0.0319 ([0.0255, 0.0383]); undefined K_half = NOT TESTABLE → FAIL |
| 7.3b | Hysteresis, ring48 & hc24 | loop area ≥ 0.030 on BOTH graphs (area > 0 alone is not a pass) |
| 7.4-G | Geometry matters | \|Δr\| ≥ 0.10 OR \|ΔD\| ≥ 0.10, honeycomb vs shuffled |
| 7.4-D | Only degree matters | max pairwise spread ≤ 0.05 in r AND in D, all three graphs |
| 7.5 | Awareness validation, N=48 & N=192 | A_true ≥ 0.80; A_null ≤ 0.20; A_flat ≤ 0.20 (guard: D_range_flat ≥ 0.20 else NOT TESTABLE); N=1 excluded, N=8 no bar |
| 7.6 | Erasure, honeycomb_96_random | f* ≥ 0.20 at fidelity ≥ 0.90; sharp drop: fidelity(f*+0.20) ≤ fidelity(f*) − 0.30 |
| 7.7 | Negative-κ, κ=−0.45 | R₂ ≥ 0.80 AND r ≤ 0.30 (per-ring-mean r); κ=−0.15, κ=+0.15, D, freq_disp diagnostic-only |

## Judgment log (bars chosen pre-measurement, with reasoning)

1. §7.2(b) mode majority (≥2/3 seeds in {0,1,2}): discrete per-seed
   outcome; majority matches the program's seed convention.
2. §7.2(c)+(d) controls bar applied to BOTH D_learned and D_stored:
   disambiguates the sketch's "D must beat both"; falsifier names
   D_learned, control purpose names D_stored.
3. §7.2 kp=0.03 primary / kp=0.00 diagnostic: primary is the PREREG
   frozen anchor condition; kp=0.00 tests anchor-independence.
4. §7.3a K_c = 0.0319 (not the sketch's 0.0451): corrects the
   sketch's extra-√2 slip with the standard derivation.
5. §7.3b area ≥ 0.030: ~2× a generous noise-only estimate (0.015),
   ~10% of the 0.30 maximum, bottom edge of a genuine loop.
6. §7.4 translation of the ≥ 0.10 / ±0.05 bars from median max|ΔQ| /
   PLV to mean r / mean D: the script measures neither ΔQ nor PLV.
7. §7.5 A_true bar on N=48/192 only; N=1 excluded (structural zero),
   N=8 reported without a bar (level effect ≠ validation).
8. §7.5 flat-D guard (D_range_flat ≥ 0.20 else NOT TESTABLE): the
   control needs a D range to work with; the "flat-D" label is
   recorded as a misnomer.
9. §7.5 R² / D_range diagnostic-only: the sketch freezes no bar for
   them.
10. §7.6 sharp drop = −0.30 over Δf = 0.20: a cliff (slope ≥ 1.5 per
    unit f), not a gradual melt; f* = 0.70 unevaluable → FAIL.
11. §7.6 boundary + ring curves diagnostic-only: relative harshness
    not calibrated pre-measurement.
12. §7.7 frequency dispersion diagnostic-only: noise floor ≈ σ = 0.30
    dominates the measure; no absolute bar is meaningful.
13. §7.7 κ=−0.15 and κ=+0.15 diagnostic-only: sketch freezes no bar
    for either; −0.15 is the hint point, +0.15 the positive control.
14. §7.7 r-bar blind spot recorded: per-ring-mean r misses the
    rings-opposed antiphase state; such an outcome is reported, not
    passed.

## Scope / honest limits (restated for this suite)

- Classical toy only. D is a geometric overlap measure — "template
  tracking" until Claim 7.2 passes, not consciousness or experience.
- No claim in this suite is about real atoms, brains, or living
  organisms. "Levels of evolution" are sizes of oscillator networks.
- Nothing in this suite tests the opposing observer (cI's core) —
  that is §7.1 / PREREG_OPPOSING.md.
- Thresholds may not move. A FAIL is a result and is published as
  one; a bar-edge pass is reported with its margin, not rounded up.

## Pre-run fix note (2026-12-08, BEFORE any measurement in this suite)

Appended after freezing, before `verify_all.py` was run. No frozen
bar was changed. One implementation bug was fixed; everything else
runs exactly as Jean wrote it.

### Fix F1 — §7.2 Hebbian learning loop (BLOCKER, audit B6)

The audit found the learning loop broken by construction: it centred
phases on `ref(t)` = arg of the mean phasor of ψ, but ψ spans the
full circle, so that phasor is tiny (mean |z_ψ| = 0.072, 78% of
ticks < 0.1) and `ref` wanders randomly; and `D_hebbian` was
accumulated over all 1500 ticks including the learning transient.
The quantity as coded therefore measured ref-noise, not
learned-pattern overlap (audit diagnostic, N=48, seed 7:
implemented `D_hebbian` = 0.336 vs `D_stored` = 0.879). Fix applied
to `verify_all.py` `exp_72` (minimal, mechanistic, not tuned to
results): learn on ψ directly (`rel = psi[t]`); accumulate
`D_hebbian` only for t >= 500 and divide by MEASURE − 500; drop
`− ref` from the scrambled and wrong-k2 controls so they use the
same formula as `D_stored`; the now-unused `mc`/`ms`/`ref`
computation was deleted. This supersedes narrowing 4 in §7.2 (the
transient part of the in-sample bias is now corrected; the EMA
still updates with the current tick before scoring, which is
negligible once settled). Disclosure: during the audit, a one-seed
diagnostic of the FIXED loop was computed (N=48, seed 7:
`D_hebbian` = 0.908 vs `D_stored` = 0.879). No bar was set from
that number (all bars were frozen from the sketch before the
diagnostic); the full 3-seed × 2-level run remains the judge, and
this diagnostic value is recorded here so it cannot be mistaken
for a result.

### No-change items (audit BLOCKERs handled by the frozen prereg)

- §7.5 flat-D mode (audit B7): NOT removed. The frozen Claim 7.5
  guard judges the flat-D sub-claim only if `D_range_flat ≥ 0.20`
  (there must be a D range for A to (not) track); the audit's
  diagnostic (D spanning +1.00 → −0.04 at N=48, seed 7) shows the
  control does not deliver flat D, so the guard — not a code
  change — decides its status in the run.
- §7.7 r scope and frequency dispersion (audit B8/B9): NOT changed.
  The frozen Claim 7.7 bar is on the script's per-ring-mean r with
  its blind spot recorded in narrowing 1 (a rings-opposed outcome
  must be REPORTED as between-ring antiphase order, not a pass);
  frequency dispersion is diagnostic-only with its ≈0.30 noise floor
  recorded. Changing the estimand would move a frozen bar.
- §7.1 (audit B1–B5): `exp_71` in `verify_all.py` is NOT used as
  the §7.1 test. §7.1 is `opposing.py` under PREREG_OPPOSING.md
  (frozen 2026-12-08, already run: 5/9 claims PASS, tests 8/8).
  `verify_all.py` still executes `exp_71` when run; its output is
  produced but UNJUDGED in this suite (a different design: global
  frame, pooled D, per-tick dispersion, single σ) and is reported
  only as superseded output, never against O1–O7.
