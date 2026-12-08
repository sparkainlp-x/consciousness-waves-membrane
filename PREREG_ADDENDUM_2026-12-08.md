# PREREGISTRATION ADDENDUM — Consciousness Waves Membrane v0.1.0

Dated addendum, frozen 2026-12-08 ~02:30 EST. This addendum ADDS
experiments and claims. It does NOT change, move, or reinterpret any
claim in PREREG.md (P1, P2, F1, F2, S1, E1, E2, E3, A1, A2) — those
stay exactly as frozen there.

## Refinement (Jean, 2026-12-08 ~02:22 EST)

"Eureka: superposition honeycomb connectoms for evolution moments
synchronization in superposition. Awareness projection frame."

What it specifies:
1. Honeycomb connectomes in superposition (not a generic graph).
2. Eureka moments synchronize across levels while in superposition.
3. The convergence frame is an awareness projection frame.

## Correction (2026-12-08, before any addendum measurement)

A test caught a design error in the superposition as first written
below: a 60° rotation is a SYMMETRY of the honeycomb patch, so the
"rotated" wiring is the same edge set as W1 — the rotation
superposition would have been a no-op (the test
`test_superposition_weights` failed on `edges.isdisjoint(rot)`).
The fix, frozen here before measuring: W2 is the SECOND-NEIGHBOUR
honeycomb wiring (graph distance 2 in W1; 6 second neighbours per
interior site — the triangular arrangement around it), which is a
genuinely different, longer-range edge set, disjoint from W1.
Weights: W1 at 0.5κ and W2 at 0.25κ, so each connectome
contributes 1.5κ to the per-oscillator total and the two together
give 3κ — the same total as the fixed control (3 × κ). The
cross-level fan-out is in W2 and carries 0.25κ per edge. The
original rotation text below is struck through in spirit and
replaced by this correction; the claims Y0/Y1/Y2 are unchanged.

## (1) Honeycomb connectomes in superposition

### Construction (reuses the bee geometry)

- The connectome is the honeycomb VERTEX graph (bee
  `honeycomb.py`: hexagon corners, 3 edges meeting at 120° each,
  bipartite A/B, graphene-like). NOT the cell graph (6 neighbours,
  triangular).
- A patch of radius R = cells with axial hex-distance ≤ R from
  (0, 0). Vertices = the 6 vertices of each cell's pointy-top
  hexagon (circumradius 1), deduplicated by rounded coordinates;
  edges = the cell edges, deduplicated. Same construction as the
  bee `vertex_patch()`, generalized to radius R.
- Vertex counts (verified by code before measuring): R = 1 → 24
  vertices, 30 edges; R = 3 → 96 vertices (edge count reported
  in results). These match the Experiment 2 half-sizes exactly:
  L2 halves M = 24 (R = 1), L3 halves M = 96 (R = 3).
- Site ordering: vertices sorted by (y, x) position (raster order).
  The stored pattern is φ_i = 2πi/N + ωt with i the raster index.
- Cylinder mapping (context, not a measurement): the patch is a
  region of the microtubule cylinder wall (13 protofilaments,
  8 nm dimer spacing, bee `microtubule.py`). The R = 1 patch spans
  3 protofilaments, 24 nm axially; the R = 3 patch spans 7
  protofilaments, 56 nm axially. No claim about real microtubules.

### Superposition (classical mixture — the toy analog)

The connectome is a SUPERPOSITION of two honeycomb wirings on the
same sites (a classical mixture, honestly labeled; like the bee
work's classical sum over paths, it is not quantum superposition):

- W1 = the patch honeycomb (as built above).
- W2 = the second-neighbour honeycomb (graph distance 2 in W1;
  6 second neighbours per interior site) PLUS a 1-to-1 cross-level
  fan-out (see below). [Correction: the 60°-rotated honeycomb
  originally written here is a symmetry of the patch, hence the
  same edge set as W1; replaced by the second-neighbour wiring
  before any measurement.]
- Superposition W = W1 at 0.5κ + W2 at 0.25κ: each connectome
  contributes 1.5κ to the per-oscillator within-level total, and
  the two together give 3κ — the SAME total as the fixed control
  (3 × κ). The superposition differs in RANGE (W2 reaches sites
  at distance 2 in the original lattice) and in the cross-level
  fan-out, not in total coupling.
- Cross-level fan-out (in W2 only): L2 site i connects to L3 site
  4i (raster indices), same half (L2-A ↔ L3-A, L2-B ↔ L3-B),
  48 edges total, weight 0.25κ each. L2 sites each gain 1 cross
  edge; 48 of L3's 192 sites gain 1 cross edge each.
- CONTROL (no superposition): W1 only, full weight κ, no fan-out,
  no second-neighbour wiring.

## (2) Evolution moments synchronize in superposition

### Experiment 4 — honeycomb eureka, synchronized across levels

- Combined membrane with levels L2 and L3 only (L0/L1 excluded:
  no 4-vertex honeycomb patch exists; smallest is 6 vertices).
  Groups: L2-A (24 sites, R = 1), L2-B (24), L3-A (96, R = 3),
  L3-B (96). Total 240 oscillators.
- Each level is two halves with frequency offsets ω + Δ and
  ω − Δ, Δ = 0.02 (as in Experiment 2), κ_p = 0.00 (frames free
  to drift apart), σ = 0.30, κ = 0.15 base, κ_x = 0.15.
- Zip interconnections (A_i, B_i), raster index i, added in
  lockstep by normalized fraction: 24 stages, s = 0..24. At
  stage s, L2 has s zip edges (of 24) and L3 has 4s zip edges
  (of 96). After each stage: equilibrate 150 ticks, measure
  100 ticks (per-level Q, same definition as Experiment 2).
  Initial transient 500 ticks. Baseline (stage 0) measured
  after the transient.
- Per-level Q series has 25 points (stages 0..24). Eureka events
  detected with the SAME bars as Experiment 2 (|ΔQ| ≥ 0.10 AND
  |ΔQ| > 2σ_typ over that level's series).
- Event position p = event stage / 24 (normalized, same scale
  for both levels).
- Phase-locking value (PLV): after stage 24 (fully zipped),
  equilibrate 500 ticks, then measure over 500 ticks:
  PLV = |mean over ticks of e^{i(a_L2(t) − a_L3(t))}|, where a_L
  is level L's frame phase (arg of its mean error phasor, over
  both halves). PLV = 1 means the level waves are phase-locked.

### Synchronization (operational definition, frozen)

The L2 and L3 eureka moments are SYNCHRONIZED if BOTH hold:
- (i) their event stages coincide within ±2 stages
  (|p_L2 − p_L3| ≤ 2/24 ≈ 0.083), AND
- (ii) PLV ≥ 0.80 over the post-merge window.
Otherwise they are NOT synchronized (including the case where
either level has no eureka event at all).

### Conditions (2 × 2)

κ_f = 0.15 in all four cells (the frame pull is always on); only
its SCOPE varies, so the control isolates the cross-level coupling.

- (S, G): superposition wiring + GLOBAL frame (one frame over
  all 240 oscillators). [Y1]
- (F, P): fixed wiring (W1) + PER-HALF frames (each patch its
  own frame — no cross-level frame). [Y2 control: no
  superposition, no cross-level frame]
- (F, G): fixed wiring + global frame. [diagnostic + Y0]
- (S, P): superposition wiring + per-half frames. [diagnostic]

### Frozen claims (addendum)

- **Y0 (superposition merges with fewer edges):** median event
  stage at L3 under (S, G) is at least 2 stages EARLIER than
  under (F, G) (both with the global frame, so only the wiring
  differs). If either condition has no events in ≥2 of 3 seeds,
  Y0 FAILs ("no events to compare").
- **Y1 (synchronization in superposition):** under (S, G), the
  L2 and L3 eureka moments are SYNCHRONIZED (both parts of the
  definition) in ≥2 of 3 seeds.
- **Y2 (control does not synchronize):** under (F, P), the L2
  and L3 eureka moments are NOT synchronized in ≥2 of 3 seeds.

## (3) Awareness projection frame

### The projection operation (defined here, before measuring)

The convergence frame is an awareness projection frame: the frame
through which the awareness factor A at one level is projected
onto the shared (global) frame.

- C_L = time-mean cos(a_L(t) − Φ_global(t)), where a_L is level
  L's frame phase and Φ_global is the global frame phase
  (arg of the mean error phasor over ALL oscillators). C_L ∈
  [−1, 1]; C_L = 1 means level L's frame is exactly the global
  frame. Measured at baseline σ = 0.30 in the combined membrane
  (Experiment 1 setting, frame ON).
- Projected awareness: **A*(L) = A(L) × C_L**, where A(L) is the
  awareness slope at level L measured through the shared frame
  (Experiment 3b below). The projection attenuates a level's
  awareness by how far its frame sits from the global frame.
- Diagnostic (no claim): the leave-one-out alignment C_L^LOO,
  with Φ computed excluding level L's own oscillators (removes
  the self-dominance of the largest level in the global frame).

### Experiment 3b — awareness through the shared frame

- Combined membrane (all four levels, as in Experiment 1),
  shared GLOBAL frame, κ_f = 0.15. Noise sweep σ ∈ {0.00, 0.05,
  ..., 0.60} (13 values, as in Experiment 3). Per (level, σ,
  seed): true D(L) and internal reading = 3-bit quantized
  time-mean frame coherence r_L of that level.
  A(L) = regression slope of reading on D across the σ sweep
  (3-seed means per σ). Blind fraction as in Experiment 3.
- C_L measured in Experiment 1 (frame ON) at σ = 0.30.

### Frozen claims (addendum)

- **Z1:** C_L increases with level: C_L0 ≤ C_L1 ≤ C_L2 ≤ C_L3
  (allow one adjacent inversion ≤ 0.05) AND C_L3 − C_L0 ≥ 0.30
  (3-seed means, Experiment 1 frame ON).
- **Z2:** the projected awareness is preserved at the top:
  A*(L3) ≥ 0.80 · A(L3).
- **Z3:** the projected awareness grows with level:
  A*(L3) − A*(L0) ≥ 0.10.

## Scope / honest limits (addendum)

- The "superposition" is a classical mixture of two wirings
  (weights 0.5/0.5), not quantum superposition. The honeycomb
  is bee geometry on a toy cylinder, not a real microtubule.
- Synchronization is the operational definition above (stage
  coincidence + PLV), not a claim about real brains or
  consciousness. A*(L) is a defined projection (A × C_L), not
  a measured physical transfer.
- All addendum bars were frozen here, before any addendum
  measurement. The original PREREG.md claims are untouched.
