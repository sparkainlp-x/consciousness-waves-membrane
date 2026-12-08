# Consciousness Waves Membrane

**A preregistered classical toy simulation — geometry, NOT consciousness.**

Multiple consciousness waves, levels of evolution inside a holographic
membrane: from a single atom (N=1) to multiple connections (living
organisms, N=192). Measures self-knowing (self-determination factor
D), the convergence frame, membrane entropy performance, eureka
(interconnection) events, and the awareness factor A.

## What this is

A classical simulation of coupled phase oscillators on rings and on
honeycomb lattices. The membrane's phases are compared with a stored
travelling-wave pattern; the overlap is the self-determination factor
D. A cross-level coupling (the convergence frame) pulls the levels'
errors toward their common mean. Interconnections are added one at a
time; a sharp jump in the membrane quality Q = r·(1 − S_err) is a
eureka event. The awareness factor A is a second-order quantity: how
well a coarse internal reading tracks the true D across a noise sweep.

## What this is NOT (honest limits)

- **Not consciousness or experience.** D is a geometric overlap
  measure (time-mean cosine overlap of the membrane's phases with
  its stored pattern), not a measure of consciousness, selfhood, or
  experience. Φ is not used as a consciousness measure anywhere.
- **Not a claim about real atoms, brains, or living organisms.** The
  "atom" is one oscillator; the "organism" is 192 oscillators. The
  honeycomb is bee geometry on a toy cylinder, not a real
  microtubule; the "superposition" is a classical mixture of two
  wirings (weights 0.5/0.25), not quantum superposition.
- **Not quantum mechanics.** Everything is classical: phases,
  sines, Gaussian noise. No Hilbert space, no entanglement, no
  collapse. The cI formalism's D, R, C are used as geometric
  definitions only.
- **Not a discovery about nature.** The results are statements
  about this toy's geometry. A FAIL is a result about the toy, not
  a falsification of any real theory.

## Package

| File | Contents |
|---|---|
| `PREREG.md` | Frozen preregistration (2026-12-08): definitions, frozen parameters, 10 claims (P1, P2, F1, F2, S1, E1, E2, E3, A1, A2). |
| `PREREG_ADDENDUM_2026-12-08.md` | Dated addendum (Jean's refinement, 2026-12-08 02:22 EST): honeycomb connectomes in superposition, eureka synchronization across levels, awareness projection frame. 6 claims (Y0, Y1, Y2, Z1, Z2, Z3). Includes a pre-measurement correction (the 60° rotation is a symmetry of the patch, so W2 is the second-neighbour wiring, not the rotated wiring). |
| `waves.py` | The simulation (stdlib only: `math`, `random`). |
| `tests.py` | 14 tests (plain asserts; `python3 tests.py`, or pytest). |
| `run.py` | Runs the full v0.1.0 suite and tees output to `results_raw.txt`. |
| `results.md` | Measured v0.1.0 results: PASS/FAIL per frozen claim, with numbers. |
| `results_raw.txt` | Raw console output of the v0.1.0 run. |
| `PREREG_SUSTAINED.md` | Frozen preregistration for v0.2.0 (2026-12-08): the sustained-jump eureka retest. 11 claims (S-R1–R4, S-H0–H6). |
| `sustained.py` | The v0.2.0 experiment (stdlib only; reuses `waves.py` without modifying it). |
| `tests_sustained.py` | 10 tests (plain asserts; `python3 tests_sustained.py`). |
| `run_sustained.py` | Runs the v0.2.0 suite and tees output to `results_sustained_raw.txt`. |
| `results_sustained.md` | Measured v0.2.0 results: PASS/FAIL per frozen claim, with numbers. |
| `results_sustained_raw.txt` | Raw console output of the v0.2.0 run. |
| `results_sustained_data.json` | Full v0.2.0 Q/PLV series and claim details. |
| `LICENSE` | AGPL-3.0. |
| `CITATION.cff` | Citation metadata. |

## Design (summary)

- **Levels:** L0 N=1 ("atom"), L1 N=8, L2 N=48, L3 N=192 — each
  level's size is four times the previous, from a single unit to a
  48-unit network to a 192-unit organism-like system.
- **Dynamics:** each oscillator carries an error e_i(t) against a
  stored travelling-wave pattern φ_i(t) = 2πi/N + ω·t. Local
  error-coupling κ·sin(e_j − e_i) on a ring (Experiments 1–3) or a
  honeycomb lattice (Experiment 4); a pattern anchor κ_p; a
  convergence-frame pull κ_f toward the frame's mean error phase;
  Gaussian noise σ.
- **D(level)** is measured the SAME way at every level: the
  time-mean mean-cosine-error, ⟨cos e⟩. **Q = r·(1 − S_err)**,
  with r the time-mean phasor magnitude and S_err the pooled-error
  Shannon entropy (16 bins, normalized). **I = D·(1 − S_err)** is
  the retained information.
- **Eureka:** adding one interconnection changes Q by |ΔQ| ≥ 0.10
  AND |ΔQ| > 2σ_typ (σ_typ = std of |ΔQ| over the sequence).
- **Awareness A:** the regression slope of a coarse (3-bit)
  internal reading of the frame coherence r on the true D across a
  noise sweep σ ∈ [0.00, 0.60]; the blind fraction is where the
  local slope is < 0.1.
- **Projection frame (addendum):** A*(L) = A(L) × C_L, where C_L
  is the time-mean cos of the angle between level L's frame phase
  and the global frame phase.
- **Honeycomb connectome (addendum):** the honeycomb vertex graph
  (bee geometry; R=1 → 24 vertices, R=3 → 96 vertices) on the
  microtubule cylinder (13 protofilaments, 8 nm). The superposition
  is W1 (nearest-neighbour honeycomb, 0.5κ) + W2 (second-neighbour
  honeycomb, 0.25κ) + a 1-to-1 cross-level fan-out (0.25κ); the
  fixed control is W1 at full κ. Both wirings total 3κ per
  oscillator within a level.

## Experiments

1. **Exp 1** — all levels in one membrane, frame ON vs OFF.
   Pro-rata bar: D monotone (≤1 inversion ≤0.03), gap
   D(L3)−D(L0) ≥ 0.15, fit of D on 1/√N with R² ≥ 0.70 and
   slope < 0. Frame alignment F ≥ 0.90.
2. **Exp 1b** — each level alone (control for the frame).
3. **Exp 2** — two rings (±Δ), zip interconnection, eureka
   detection; controls: frame OFF, random edge order.
4. **Exp 3** — awareness A per level across the noise sweep.
5. **Exp 4 (addendum)** — honeycomb eureka at L2/L3, 2×2
   (superposition/fixed × global/per-half frame); synchronization
   = event stages within ±2 AND PLV ≥ 0.80.
6. **Exp 3b (addendum)** — awareness A per level in the combined
   membrane, through the shared global frame; projection A*.
7. **Exp 5R / 5H (v0.2.0, sustained-jump eureka)** — the eureka
   retested with a sharper definition: a sustained jump (ΔQ ≥ 0.10
   at one edge AND Q stays ≥ 0.10 above its pre-jump mean for the
   jump step and the next 5 edge counts), 500 ticks per edge count,
   concurrent per-step PLV. Rings (Exp 2 machinery) and honeycomb
   (Exp 4 machinery, 6 cells). A merge is genuine only if the PLV
   rises across the jump (PLV_post ≥ 0.80 AND ΔPLV ≥ 0.10).

## Running

```sh
python3 tests.py             # 14 tests (v0.1.0)
python3 run.py               # full v0.1.0 suite, ~4 min; output to results_raw.txt
python3 tests_sustained.py   # 10 tests (v0.2.0)
python3 run_sustained.py     # full v0.2.0 suite, ~6 min; output to results_sustained_raw.txt
```

Python ≥ 3.10, stdlib only. No numpy, no network, no files read
or written outside this directory (except the console output).

## Results

See `results.md` for the measured v0.1.0 PASS/FAIL per frozen claim
(6/10 original, 2/6 addendum), and `results_sustained.md` for the
measured v0.2.0 PASS/FAIL (3/10 testable, 1 not testable). The
v0.2.0 headline: no genuine single-merge event in the main
conditions — the merge is gradual, in two stages (phase-locking
first, coherence jump later), and the one genuine cross-level
merge in the whole run happened in the fixed-wiring diagnostic,
not in superposition, because the superposition's cross-level
fan-out pre-locks the levels from stage 0. The frozen bars were
never moved to force a pass; honest FAILs are kept visible.

## Licence

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
SPDX-License-Identifier: AGPL-3.0-only.
