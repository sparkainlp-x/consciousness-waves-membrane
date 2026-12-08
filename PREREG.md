# PREREGISTRATION — Consciousness Waves Membrane v0.1.0

Written BEFORE any measurement. Frozen 2026-12-08. Thresholds may not move.

## Vision (Jean, 2026-12-08 ~02:13 EST)

Multiple consciousness waves, levels of evolution inside a holographic
membrane. From a single atom to multiple connections (living organisms).
Evaluate possible levels for self-knowing (self-determination factor),
evolution pro-rata of level inside a convergence frame. Eureka moments:
interconnection events for membrane entropy performance.

## Grounding (definitions reused, not reinvented)

- **D = self-determination factor**, the overlap of a state with its stored
  self (⟨ψ|P|ψ⟩ in the Faggin bridge / cI formalism). Here, the
  phase-oscillator analog: the time-mean cosine overlap of the membrane's
  phases with its stored pattern (see "D definition" below). The
  squared-magnitude form |⟨p|z⟩|² is degenerate at N = 1 (identically 1),
  so the cosine overlap is used; it is the same construction at every
  level.
- **R = overlap ("knowing")**, **C = concurrence ("love")** — cI terms,
  not measured here (no two-qubit states in this toy; the membrane is
  phase oscillators).
- **A = awareness factor** (awareness-correction-sim, 2026-11-30): a
  SECOND-ORDER quantity, distinct from D — how well the system registers
  its own self-knowing. Reference values there: ideal observer A = 1.0000;
  noisy σ = 0.05 A = 0.9919; coarse 3-bit observer blind over 26.3% of
  the D-range (a resolution effect, not a property of D).
- **Membrane precedents**: membrane-crystallization (8 oscillators,
  3 patterns; spectrum entropy, subspace fidelity, residue whiteness);
  yin-yang membranes (two rings of 48 phase oscillators; κ = 0.45
  NEGATIVE result; only hint κ = 0.15, one seed); tensor-membrane
  (7 boundary qubits, entropy 0.955 bits).

## The model (frozen for all experiments unless stated)

A membrane is a set of phase oscillators θ_i. The stored pattern is a
travelling wave (yin-yang convention):

- φ_i(t) = 2πi/N + ω·t, ω = 0.06 rad/tick. (Sign convention: the
  pattern travels in the + direction, matching the oscillators'
  rotation. The yin-yang form 2πk/N − ωt differs by a time
  reversal, which does not change the statistics.)
- Error e_i(t) = wrap(θ_i(t) − φ_i(t)) to [−π, π).
- Natural frequencies ω_i = ω + δ_i, δ_i ~ N(0, σ_ω), σ_ω = 0.02,
  drawn once per run from the run seed.
- Initial errors ε_i ~ N(0, 0.1), seeded. The membrane starts near its
  pattern and must HOLD it (tracking). Bootstrap from noise is already
  falsified in the yin-yang work and is not tested here.
- Dynamics, written directly on the errors (equivalent to the θ form
  since every coupling is a function of errors only):
  e_i(t+1) = e_i(t) + δ_i
    + κ · Σ_{j∈nbr(i)} sin(e_j − e_i)          (local error-coupling)
    + κ_f · sin(Φ_frame − e_i)                (convergence-frame pull)
    + κ_p · sin(−e_i)                         (pattern anchor)
    + η_i(t),  η_i ~ N(0, σ)
  where δ_i = ω_i − ω is the oscillator's frequency offset from the
  pattern. The local coupling couples ERRORS, not raw phases: it
  aligns the membrane's deviation from its pattern (its frame); it
  does not fight the travelling wave.
- Frozen parameters: κ = 0.15 (local error-coupling); κ_p = 0.03
  (pattern anchor; 0.00 in Experiment 2, see below);
  κ_f = 0.15 (frame ON) / 0.00 (frame OFF control);
  σ = 0.30 per-tick angular noise (yin-yang baseline; Experiment 3
  sweeps σ).
- Transient 500 ticks; measurement window 1500 ticks (Experiments 1,
  1b, 3). Seeds {7, 21, 42} for every experiment.

## (a) Levels of evolution

- **L0 — single unit ("atom")**: N = 1 oscillator. No neighbours, no
  frame of its own (the frame pull toward its own mean error is
  identically zero at N = 1).
- **L1 — small cluster**: N = 8 (the membrane-crystallization toy
  scale: 8 oscillators).
- **L2 — network**: N = 48 (the yin-yang ring scale: 48 oscillators).
- **L3 — organism-like multi-connection system**: N = 192 (four rings
  of 48, cross-connected in Experiment 2; a single 192-ring in
  Experiments 1/1b/3).
- Sizes are chosen to reuse the precedent scales (8, 48) and to span
  1 → 192, a factor of ~200 in connection count, so that a 1/√N
  finite-size law (if that is what the growth is) is visible.

## (b) The convergence frame

The frame is the collective phase offset of the membrane's errors:
the mean error phasor m = (1/N)Σ e^{i·e_i}, its argument arg(m) is
the frame. The **frame parameter is κ_f**, the strength with which
each oscillator is pulled toward the frame:

- Experiment 1 (combined membrane): one membrane holds all four
  levels (N_total = 249). The frame is CROSS-LEVEL: Φ_frame =
  arg(mean error phasor over ALL 249 oscillators). κ_f is the
  cross-level coupling.
- Experiments 1b/3 (separate membranes): each level is its own
  membrane; the frame is that level's own mean error phasor.
- Experiment 2 (two sub-membranes): each ring has its own frame
  (its own mean error phasor); the cross edges are the only
  coupling between the two frames.
- Frame alignment F (Experiment 1): at each tick, per-level mean
  error phasor m_L(t), argument a_L(t); F(t) = |mean_L e^{i·a_L(t)}|;
  F = time-mean of F(t) over the measurement window. F = 1 means
  all levels share one frame.

## (c) D(level) — measured the SAME way at every level

D = time-mean over the measurement window of (1/N)Σ_i cos(e_i(t)).
D ∈ [−1, 1]; D = 1 is perfect tracking of the stored pattern.
Same formula, same window, same parameters at every level. D is a
geometric overlap measure, the phase-oscillator analog of ⟨ψ|P|ψ⟩.

## (d) The "pro-rata" bar (frozen)

D evolves pro-rata with level if, on 3-seed means:
- D is non-decreasing across L0 → L1 → L2 → L3 (allow one adjacent
  inversion ≤ 0.03, seed noise, same tolerance style as the heat
  prereg), AND
- D(L3) − D(L0) ≥ 0.15, AND
- the linear fit of D on x = 1/√N has R² ≥ 0.70 with slope < 0
  (D rises as 1/√N falls — the frame-estimate / finite-size law).
All three must hold. The linear slope of D on level index and its R²
are reported as diagnostics (no bar).

## (e) "Eureka moment" — defined BEFORE measuring (Experiment 2)

- Membrane entropy performance Q = r · (1 − S_err), where r is the
  time-mean frame coherence |mean error phasor| over the combined
  membrane, and S_err is the pooled-error entropy (see (f)).
- The membrane starts as TWO separate rings (M oscillators each),
  same pattern frequency ω, but ring means ω + Δ and ω − Δ,
  Δ = 0.02, so their frames drift apart at 0.04 rad/tick.
  No cross edges initially. Cross edges are added ONE at a time in
  zip order (A_i, B_i), i = 0..M−1 (pattern-matched pairs: same
  index, same pattern value), coupling κ_x = 0.15 per edge.
  After each added edge: equilibrate 150 ticks, measure 100 ticks.
  Initial transient 500 ticks. Levels: L1 (M = 4), L2 (M = 24),
  L3 (M = 96). L0 is excluded (one oscillator cannot be split).
- A **eureka moment** is one added edge with |ΔQ| ≥ 0.10 (absolute
  jump bar) AND |ΔQ| > 2σ_typ, where σ_typ is the population
  standard deviation of |ΔQ| over ALL edge steps in that run.
  Count the events per run; report where they occur (level, edge
  index, ΔQ, ΔD, ΔS_err).
- Controls: (i) frame OFF (κ_f = 0, zip order); (ii) random
  edge-addition order (same zip edge set, seeded random permutation,
  seed 99, frame ON). Diagnostic (no frozen claim): random PAIRS
  (A_i, B_{π(i)}), frame ON.

## (f) Membrane entropy performance

- **S_err** = Shannon entropy of the pooled errors over the
  measurement window (all oscillators × all window ticks), binned
  into 16 equal bins over [−π, π), normalized by log(16) → [0, 1].
  Same procedure at every level (L0 pools its single oscillator
  over time, so S_err is meaningful there too).
- **Retained information** I = D · (1 − S_err) (Experiments 1/1b/3):
  high only when the membrane is both correct (D) and ordered
  (low S_err).
- **Entropy per connection** = S_err / E, E = edge count (ring:
  E = N; L0: E = 0, reported as n/a).
- **Q = r · (1 − S_err)** (Experiment 2 only): retained frame
  coherence; r replaces D because the two rings' patterns drift
  apart by design and D vs a common pattern is not the quantity
  that merges.

## (g) Controls

- Frame OFF (κ_f = 0) in every experiment: same construction, same
  seeds, same parameters otherwise.
- Random edge-addition order in Experiment 2 (see (e)).
- Expectation frozen here (to be tested, not assumed): eureka
  events vanish or fall below the bar under both controls.

## Experiments and frozen claims

All claims are judged on 3-seed means unless stated. PASS = all
sub-conditions hold.

### Experiment 1 — levels inside ONE membrane, cross-level frame

Combined membrane, N_total = 249, frame = global mean error phasor.
κ_f = 0.15 (ON) vs 0.00 (OFF). All other parameters frozen.

- **P1 (pro-rata, frame ON):** D non-decreasing across levels (one
  inversion ≤ 0.03 allowed) AND D(L3) − D(L0) ≥ 0.15 AND fit of D
  on 1/√N has R² ≥ 0.70 with slope < 0.
- **P2 (frame OFF):** D(L3) − D(L0) < 0.15 (no pro-rata growth
  without the frame).
- **F1 (frame alignment):** F ≥ 0.90 with frame ON and F < 0.90
  with frame OFF.
- **F2 (frame converges D):** D-spread D(L3) − D(L0) with frame ON
  is SMALLER than with frame OFF.

### Experiment 1b — separate membranes (diagnostic of the size law)

Each level alone, per-level frame, κ_f = 0.15 (ON) only.

- **S1:** D grows with level: D(L3) − D(L0) ≥ 0.15 (3-seed means).
  If S1 passes while P1 fails, the growth is a per-level size
  effect, not a cross-level frame effect.

### Experiment 2 — eureka: interconnection merges two frames

Two rings (M each), κ_p = 0.00 (so the frames are free to drift
apart), Δ = ±0.02 ring frequency offset, κ_x = 0.15. Zip order,
150-tick equilibration + 100-tick measurement per edge.

- **E1 (frame ON, zip):** median eureka count ≥ 1 at L2 AND at L3
  (3 seeds each; L1 reported only).
- **E2 (frame OFF, zip):** median eureka count = 0 at L2 AND at L3.
- **E3 (frame ON, random order):** median eureka count = 0 at L2
  AND at L3.

### Experiment 3 — awareness A per level

Separate membranes (as 1b), frame ON. Noise sweep σ ∈ {0.00, 0.05,
0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60}
(13 values). Per (level, σ, seed): true D and internal reading =
3-bit quantized time-mean frame coherence r̄, reading =
round(r̄·7)/7 (the awareness-correction-sim coarse observer).
A = global regression slope of reading on D across the σ sweep
(3-seed means per σ). Blind fraction = fraction of the D-grid
where the smoothed local slope (dD = 0.1 window, interpolated)
has |A_local| < 0.1 (awareness convention).

- **A1:** at L2 AND at L3, the coarse internal reading TRACKS D:
  slope in [0.8, 1.2] AND blind fraction ≤ 0.25.
- **A2:** A(L3) ≥ A(L0) (awareness does not decrease with level).

## Scope / honest limits

- Classical toy only (phase oscillators, stdlib). D is a geometric
  overlap measure, not consciousness or experience. No claim about
  real atoms, brains, or living organisms. "Levels of evolution"
  are sizes of oscillator networks, not evolutionary stages.
- The frame is a mean error phasor, not a physical field. The
  "eureka" is a synchronization transition in a toy, not a
  discovery about nature.
- Parameters are frozen from precedent (yin-yang defaults,
  awareness bars, heat tolerances), not tuned to this data.
