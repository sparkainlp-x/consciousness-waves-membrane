# Results — Consciousness Waves Membrane v0.1.0

Measured 2026-12-08 (~02:33–02:36 EST). Seeds {7, 21, 42}.
Run time 183 s, exit 0. Tests 14/14 pass (`python3 tests.py`).
Raw console output: `results_raw.txt`. Full Exp 1/1b tables:
`results_data.json`.

**Score: 6/10 original claims PASS; 2/6 addendum claims PASS.**
No frozen bar was moved. Honest FAILs are kept below, with the
numbers that made them fail.

## Limits (restated)

Classical toy only. D is a geometric overlap measure (time-mean
cosine overlap of the membrane's phases with its stored pattern),
not consciousness or experience. No claim about real atoms, brains,
or living organisms. The honeycomb is bee geometry on a toy
cylinder, not a real microtubule; the "superposition" is a classical
mixture of two wirings, not quantum superposition. The results are
statements about this toy's geometry.

---

## Experiment 1 — D(level) in the combined membrane

3-seed means. Frame ON (κ_f = 0.15), F = 0.9667:

| Level | N | D | r | S_err | I = D·(1−S_err) | S_err/edge | C | C_loo |
|---|---|---|---|---|---|---|---|---|
| L0 | 1 | 0.8503 | 1.0000 | 0.6475 | 0.2997 | 0.6475 | 0.8517 | 0.8507 |
| L1 | 8 | 0.9188 | 0.9379 | 0.5408 | 0.4219 | 0.0676 | 0.9823 | 0.9812 |
| L2 | 48 | 0.9180 | 0.9235 | 0.5419 | 0.4205 | 0.0113 | 0.9976 | 0.9963 |
| L3 | 192 | 0.9171 | 0.9205 | 0.5438 | 0.4184 | 0.0028 | 0.9998 | 0.9968 |

Frame OFF (κ_f = 0.00), F = 0.8264:

| Level | N | D | r | S_err | I | S_err/edge | C | C_loo |
|---|---|---|---|---|---|---|---|---|
| L0 | 1 | 0.3238 | 1.0000 | 0.9439 | 0.0210 | 0.9439 | 0.3292 | 0.3268 |
| L1 | 8 | 0.7996 | 0.8901 | 0.7054 | 0.2356 | 0.0882 | 0.8968 | 0.8900 |
| L2 | 48 | 0.7779 | 0.7935 | 0.7289 | 0.2110 | 0.0152 | 0.9855 | 0.9776 |
| L3 | 192 | 0.7625 | 0.7668 | 0.7432 | 0.1959 | 0.0039 | 0.9989 | 0.9802 |

Entropy per edge collapses with level in both conditions (0.65 →
0.003 ON; 0.94 → 0.004 OFF): the membrane's entropy is spread over
more connections, so each connection carries less. Retained
information I saturates at ~0.42 ON and ~0.20 OFF for N ≥ 8.

### Claims

- **P1 — FAIL.** D(frame ON) = [0.8503, 0.9188, 0.9180, 0.9171].
  Monotone: no (2 inversions, max size 0.0008 — tiny). Gap
  L3−L0 = 0.0669 (bar ≥ 0.15). Fit of D on 1/√N: slope −0.0765
  (bar < 0, met), R² = 0.9095 (bar ≥ 0.70, met). The fit passes;
  the gap fails. The frame equalizes the levels.
- **P2 — FAIL.** D(frame OFF) = [0.3238, 0.7996, 0.7779, 0.7625].
  Gap L3−L0 = 0.4387 (bar < 0.15 for "no growth"). The growth is
  there WITHOUT the frame — the opposite of the prediction.
- **F1 — PASS.** F = 0.9667 ON (bar ≥ 0.90), 0.8264 OFF (bar < 0.90).
  The frame aligns the levels' frame phases.
- **F2 — PASS.** D-spread L3−L0: ON 0.0669 < OFF 0.4387 (bar: ON
  < OFF). The frame compresses the D spread instead of creating it.

Reading: the pro-rata growth of D with level is the 1/√N
common-mode law (a single oscillator's mean error is noisy; a
large level averages the noise away), and it shows WITHOUT the
frame. With the frame ON, D is nearly flat across levels
(0.85 → 0.92). The vision's "evolution pro-rata of level inside
the convergence frame" is not what the toy does — the frame
equalizes; the level growth is a noise-averaging law that the
frame suppresses. (This was the design note's prediction, and the
data confirms it.)

## Experiment 1b — each level alone (frame ON)

| Level | N | D | r | S_err | I | S_err/edge |
|---|---|---|---|---|---|---|
| L0 | 1 | 0.2882 | 1.0000 | 0.9599 | 0.0140 | 0.9599 |
| L1 | 8 | 0.8358 | 0.9380 | 0.6351 | 0.3058 | 0.0794 |
| L2 | 48 | 0.9062 | 0.9242 | 0.5628 | 0.3962 | 0.0117 |
| L3 | 192 | 0.9166 | 0.9211 | 0.5444 | 0.4176 | 0.0028 |

- **S1 — PASS.** Gap L3−L0 = 0.6284 (bar ≥ 0.15). Alone, each
  level's D grows with its size — again the 1/√N law, present
  without any cross-level frame.

## Experiment 2 — eureka (two rings, ±Δ, zip interconnection)

Median of 3 seeds (counts of eureka events, |ΔQ| ≥ 0.10 AND
|ΔQ| > 2σ_typ):

| Condition | L2 (M=24) | L3 (M=96) | L1 (M=4, reported only) | Median max \|ΔQ\| L2 / L3 |
|---|---|---|---|---|
| Frame ON, zip | 2 | 5 | 1 | 0.1500 / 0.1629 |
| Frame OFF, zip | 1 | 0 | — | — |
| Frame ON, random order | 2 | 7 | — | 0.1585 / 0.2181 |

- **E1 — PASS.** Frame ON zip: L2 = 2, L3 = 5 events (bar ≥ 1 each).
- **E2 — FAIL.** Frame OFF zip: L2 = 1, L3 = 0 (bar = 0 each).
  One eureka event survives with the frame off at L2.
- **E3 — FAIL.** Random order: L2 = 2, L3 = 7 (bar = 0 each).
  Randomizing the edge order does NOT suppress the events — L3
  has more events random (7) than zip (5).

Post-hoc diagnostic (seed 7, not a claim measurement): the Q
series rises GRADUALLY (M=96, frame ON zip: Q 0.024 → 0.441 over
97 edge counts), and the "events" are early noise fluctuations
in that rise — M=96 events at steps 1, 2, 6, 7 with mixed signs
(+0.133, −0.116, +0.131, −0.163), M=24 at steps 2, 6 (−0.111,
−0.105). The same early noise appears in the random-order run
(M=96 events at steps 1, 2, 5, 6, 8, 9, 20) and one survives
frame OFF (M=24, step 21, +0.120; M=96 max jump only 0.0255).

Reading: the eureka detector as frozen does not isolate a single
sharp merge from noise in this toy. Interconnection raises Q
gradually (a threshold effect of total cross-coupling vs the
±Δ drift), and the early, low-Q part of the rise fluctuates by
more than the 0.10 bar. E1 passes its (weak) bar, but the data
does not show one clean "eureka moment" per level — it shows a
gradual accumulation with noisy steps, and the controls inherit
the same noise. A sharper definition (a sustained jump, or a
longer measurement window) is needed; see the proposed next
experiment.

## Experiment 3 — awareness A (separate membranes)

A = regression slope of the coarse 3-bit reading of r on the true
D across σ ∈ [0.00, 0.60]:

| Level | A slope | Blind fraction |
|---|---|---|
| L0 (N=1) | 0.0000 | — |
| L1 (N=8) | 0.4393 | — |
| L2 (N=48) | 0.9392 | 0.1429 |
| L3 (N=192) | 1.0316 | 0.0000 |

- **A1 — PASS.** L2 slope 0.9392 (bar [0.8, 1.2]), blind 0.1429
  (bar ≤ 0.25); L3 slope 1.0316, blind 0.0.
- **A2 — PASS.** A(L3) = 1.0316 ≥ A(L0) = 0.0000. Awareness
  tracking grows with level: the atom's reading does not track D
  at all (a single oscillator has no D range to track), while the
  network and the organism track it almost 1:1.

## Experiment 4 (addendum) — honeycomb eureka, synchronization

Honeycomb patches (bee vertex graph): R=1 → 24 vertices, 30 edges,
48 second-neighbour edges (12 vertices degree 2, 12 degree 3);
R=3 → 96 vertices, 132 edges, 240 second-neighbour edges (24
degree 2, 72 degree 3). Cylinder mapping: R=1 spans 3
protofilaments, 24 nm axially; R=3 spans 7 protofilaments, 56 nm.
Per-oscillator within-level coupling totals 3κ in both wirings
(fixed: 3 × κ; superposition: 3 × 0.5κ + 6 × 0.25κ).

Per-seed L2 stage / L3 stage / PLV (24 stages; synchronized =
stages within ±2 AND PLV ≥ 0.80):

| Condition | Seed 7 | Seed 21 | Seed 42 | Synchronized |
|---|---|---|---|---|
| (S,G) superposition + global frame | None / None / 0.997 | None / None / 0.996 | None / None / 0.997 | 0/3 |
| (F,P) fixed + per-half frames | 2 / 3 / 0.834 | 1 / 3 / 0.894 | 1 / 2 / 0.868 | 3/3 |
| (F,G) fixed + global frame | — | — | — | 0/3 |
| (S,P) superposition + per-half frames | — | — | — | 3/3 |

PLV per seed: (F,G) 0.995, 0.995, 0.996; (S,P) 0.981, 0.988, 0.984.

- **Y1 — FAIL.** (S,G) synchronized 0/3 seeds (bar ≥ 2). No
  eureka events at all under the global frame — nothing to
  synchronize — although the PLV is 0.996–0.997.
- **Y2 — FAIL.** (F,P) control NOT synchronized 0/3 seeds
  (bar ≥ 2). The control synchronized in all 3 seeds (stages
  within ±2, PLV 0.834–0.894) — the opposite of the prediction.
- **Y0 — FAIL.** No events to compare: L3 event stages (S,G) =
  [], (F,G) = [] (bar: ≥ 2 events each).

Post-hoc diagnostic (seed 7): under the global frame the baseline
Q is already high — (S,G) L2 Q = 0.408 → 0.485, L3 Q = 0.412 →
0.479 over the 24 stages, max jump < 0.10 — so no eureka jump is
possible. Under per-half frames the baseline Q is low — (F,P) L2
Q = 0.031 → 0.453 (events at stages 2, 10, 14), L3 Q = 0.062 →
0.462 (events at stages 3, 6) — and the events are again early
noise jumps in a gradual rise, as in Experiment 2.

Reading: the frame SCOPE, not the wiring, decides whether eureka
events exist at all. The global frame saturates Q from the start
(the whole membrane is coherent before any interconnection is
added), so adding edges cannot produce a jump. Per-half frames
leave the halves incoherent, so the interconnections raise Q and
produce jumps. The superposition vs fixed wiring changes nothing
about event presence (both (S,P) and (F,P) have events; both (S,G)
and (F,G) have none). Two bars were too weak to discriminate:
the PLV bar (0.80) sits below the diffusion floor — the
(F,P) control reaches 0.834–0.894 over a 500-tick window by
diffusion alone (the level phases wander less than ~1 rad in that
window) — and the event stages cluster in the first few stages in
every cell because the Q noise is largest early. The PLV does
order the cells by coupling strength (global 0.995–0.997 >
superposition per-half 0.981–0.988 > fixed per-half 0.834–0.894),
but the frozen 0.80 bar cannot see it.

## Experiment 3b (addendum) — awareness through the shared frame

A slopes in the combined membrane (shared global frame), same
σ sweep:

| Level | A slope | C (frame ON) | C_loo | A* = A × C |
|---|---|---|---|---|
| L0 | 0.0000 | 0.8517 | 0.8507 | 0.0000 |
| L1 | 0.7863 | 0.9823 | 0.9812 | 0.7725 |
| L2 | 1.0327 | 0.9976 | 0.9963 | 1.0302 |
| L3 | 1.0393 | 0.9998 | 0.9968 | 1.0391 |

- **Z1 — FAIL.** C = [0.8517, 0.9823, 0.9976, 0.9998]:
  monotone (no inversion), but C_L3 − C_L0 = 0.1481 (bar ≥ 0.30).
  The projection factor is already 0.85 at the atom — the frame
  pull aligns even a single oscillator with the global frame —
  so the level rise is compressed. (For comparison, frame OFF:
  C = [0.3292, 0.8968, 0.9855, 0.9989], rise 0.6697 — the frame
  compresses the C spread, exactly as it compresses the D spread
  in F2.) The leave-one-out C is nearly identical to C, so the
  alignment is genuine cross-level, not self-dominance of the
  largest level. Note C is also high frame OFF for L2/L3 because
  the pattern anchor (κ_p = 0.03) pulls every error toward 0,
  giving all levels a common reference — C is a weak measure of
  the frame's own effect.
- **Z2 — PASS.** A*(L3) = 1.0391 ≥ 0.80 × A(L3) = 0.8314. The
  projected awareness at the top level is essentially the full
  awareness (C_L3 = 0.9998).
- **Z3 — PASS.** A*(L3) − A*(L0) = 1.0391 − 0.0000 = 1.0391
  (bar ≥ 0.10). The projected awareness grows with level — driven
  by A itself (the atom tracks nothing, the organism tracks 1:1),
  with the projection factor near 1 at the top.

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| P1 (pro-rata D, frame ON) | FAIL | Gap 0.0669 < 0.15; frame equalizes |
| P2 (no growth, frame OFF) | FAIL | Gap 0.4387; growth is there without the frame |
| F1 (frame aligns) | PASS | F 0.9667 ON / 0.8264 OFF |
| F2 (frame compresses spread) | PASS | ON 0.0669 < OFF 0.4387 |
| S1 (growth alone) | PASS | Gap 0.6284 |
| E1 (eureka, frame ON zip) | PASS | L2 = 2, L3 = 5 events (median) |
| E2 (no eureka, frame OFF) | FAIL | L2 = 1 event survives |
| E3 (no eureka, random order) | FAIL | L2 = 2, L3 = 7 events |
| A1 (awareness tracks) | PASS | L2 slope 0.9392, blind 0.143; L3 slope 1.0316, blind 0 |
| A2 (A grows with level) | PASS | A(L3) 1.0316 ≥ A(L0) 0.0000 |
| Y0 (superposition merges earlier) | FAIL | No events under the global frame to compare |
| Y1 (synchronization in superposition) | FAIL | 0/3 synchronized; no events, PLV 0.996–0.997 |
| Y2 (control does not synchronize) | FAIL | Control synchronized 3/3 (PLV 0.834–0.894) |
| Z1 (C grows with level) | FAIL | Rise 0.1481 < 0.30; C already 0.85 at L0 |
| Z2 (projection preserves top A) | PASS | A*(L3) 1.0391 ≥ 0.8314 |
| Z3 (projected A grows) | PASS | A*(L3) − A*(L0) = 1.0391 |

## What the toy says, in one paragraph

Levels grow by noise-averaging (1/√N), not by the frame: D, I,
and A all rise with level when the levels are alone or the frame
is off, and the frame — the convergence frame — equalizes them
instead of creating the growth. Interconnection raises membrane
quality gradually, not in one sharp eureka jump, and the jumps the
frozen detector counts are early noise in that rise, present in
the controls too. The global frame saturates the membrane's
coherence before any interconnection is added, so under it there
is no eureka at all; the eureka lives only where the halves start
incoherent (per-half frames). The honeycomb superposition does
not add synchronization beyond the frame: the levels' phases lock
tightest under the global frame (PLV 0.996–0.997) regardless of
wiring, and the control's PLV (0.834–0.894) already clears the
frozen 0.80 bar by diffusion alone. The awareness projection is
the one clean level story: A tracks D almost 1:1 at L2/L3, the
projection factor is ~1 at the top, and the projected awareness
A* grows from 0.0000 (atom) to 1.0391 (organism).
