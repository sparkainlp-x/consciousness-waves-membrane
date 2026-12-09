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
  Prey, predator, evasion, pursuit, tracking, and the chase cycle
  are named coupling rules between rings of oscillators, not animal
  behavior; no claim about real flowers, trees, insects, animals,
  brains, or living organisms. The ladder (flower → tree → insect
  → prey → predator → animal → human) is a sequence of toy
  configurations, not an evolutionary claim about nature.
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
| `PREREG_NOFANOUT.md` | Frozen preregistration for v0.3.0 (2026-12-08): superposition without the pre-locking fan-out. 10 claims (N-H0–N-H8, N-L1). |
| `nofanout.py` | The v0.3.0 experiment (stdlib only; reuses `waves.py` and `sustained.py` without modifying either). |
| `tests_nofanout.py` | 9 tests (plain asserts; `python3 tests_nofanout.py`), including the (F,P) seed-21 exact reproduction of v0.2.0. |
| `run_nofanout.py` | Runs the v0.3.0 suite and tees output to `results_nofanout_raw.txt`. |
| `results_nofanout.md` | Measured v0.3.0 results: PASS/FAIL per frozen claim, with numbers. |
| `results_nofanout_raw.txt` | Raw console output of the v0.3.0 run. |
| `results_nofanout_data.json` | Full v0.3.0 Q/PLV series, locking stages, and claim details. |
| `PREREG_REPLICATION10.md` | Frozen preregistration for v0.3.1 (2026-12-08): 10-seed replication of the two main cells only, (S2,P) and (F,P). 8 claims (R-H1, R-H4, R-H6, R-H7, R-H8, R-L1, R-L2, R-FLUKE), rate-framed at the v0.3.0 observed rate (≥ 3/10). Seeds {7, 21, 42} plus 7 fresh seeds {3, 11, 13, 17, 23, 29, 31}, frozen before any measurement on them. |
| `replication10.py` | The v0.3.1 experiment (stdlib only; reuses `nofanout.py` and `sustained.py` without modifying either). |
| `tests_replication10.py` | 9 tests (plain asserts; `python3 tests_replication10.py`), including synthetic verdict checks and a smoke test on frozen seed 7 only (no fresh seed is measured in the tests). |
| `run_replication10.py` | Runs the v0.3.1 suite and tees output to `results_replication10_raw.txt`. |
| `results_replication10.md` | Measured v0.3.1 results: PASS/FAIL per frozen claim, with numbers. |
| `results_replication10_raw.txt` | Raw console output of the v0.3.1 run. |
| `results_replication10_data.json` | Full v0.3.1 Q/PLV series, locking stages, and claim details. |
| `PREREG_OPPOSING.md` | Frozen preregistration for v0.4.0 (2026-12-08): the opposing-frame experiment — the first test of cI's central mechanism (opposition). Two rings M=48, ±DELTA, opposing frame pulls (half A toward Phi, half B toward Phi+pi, kappa_f = +0.15 vs -0.15), matched total coupling (0.45 per oscillator), kappa_p = 0.03 (required for D to be a measure), sigma sweep 0.00..0.60. 9 claims (O1, O1b, O2, O2b, O3, O4, O5, O6, O7), judged on sweep means. Phi is group A's mean phasor direction (not the global mean — that self-extinguishes under opposition). |
| `opposing.py` | The v0.4.0 experiment (stdlib only; reuses `waves.py` without modifying it — the opposing frame is a subclass overriding step() only). |
| `tests_opposing.py` | 8 tests (plain asserts; `python3 tests_opposing.py`), including the kappa_f = 0 bit-for-bit reproduction of `waves.System`, the coupling-total distribution check, the R2 definition, the A-identity between OPP and CON, and three synthetic verdict cases (all-pass, falsifier, intermediate). |
| `run_opposing.py` | Runs the v0.4.0 suite and tees output to `results_opposing_raw.txt`. |
| `results_opposing.md` | Measured v0.4.0 results: PASS/FAIL per frozen claim, with numbers. |
| `results_opposing_raw.txt` | Raw console output of the v0.4.0 run. |
| `results_opposing_data.json` | Full v0.4.0 tables: every condition, seed, and sigma (D, r, R2, dispersion, align_B, Phi_A_cos). |
| `prereg_v0.5.0.md` | Frozen preregistration for v0.5.0 (2026-12-08): the prey-and-predator experiment — two rings M=48, prey repelled from the predator's mean phase (evasion, κ_e) and predator attracted to the prey's mean phase (pursuit, κ_h), main strengths κ_e = κ_h = 0.15 chosen by a disclosed 5×5 pilot sweep (seed 7 only) that found no healthy cell; the ladder L0 flower → L1 tree → L2 insect → L3 prey → L4 predator (L5 animal and L6 human named, NOT built). 6 claims (R1–R6), judged on 3-seed means. Chase cycle = autocorrelation peak of cos Δ, counted only after a dip to ≤ 0.0 (the pilot showed the naive first-local-max rule misreads the control's monotone decay as a 0.41 cycle). |
| `preypred.py` | The v0.5.0 experiment (stdlib only; reuses `waves.py` without modifying it — the prey/predator cross-couplings live in a subclass overriding step() only). |
| `tests_preypred.py` | 8 tests (plain asserts; `python3 tests_preypred.py`), including the κ_e = κ_h = 0 bit-for-bit reproduction of `waves.System`, the frozen v0.4.0 OFF regression gate (D[0] = 0.3843339208622494, seed 7, σ = 0.30, within 1e-12), the evasion-repels / pursuit-attracts synthetic checks, the chase-cycle definitions (including the dip rule), and two synthetic verdict cases (all-pass, falsifier). |
| `run_preypred.py` | Runs the v0.5.0 suite and tees output to `results_preypred_raw.txt`. |
| `results_v0.5.0.md` | Measured v0.5.0 results: PASS/FAIL per frozen claim, with numbers. **2/6 PASS (R2, R5 — both degenerate; see the file).** |
| `results_preypred_raw.txt` | Raw console output of the v0.5.0 run. |
| `results_preypred_data.json` | Full v0.5.0 tables: every condition and seed (D, r, T, E, mean |Δ|, locked/antipode fractions, chase amplitude/period/dip lag, full Δ series) plus the ladder. |
| `prereg_v0.6.0.md` | Frozen preregistration for v0.6.0 (2026-12-09): distinct anchor patterns for prey and predator — prey toward 0, predator toward π/2 (orthogonal); everything else frozen from v0.5.0 (strengths, seeds, bars). 7 claims (R1–R6 with v0.5.0 bars unchanged, plus new R7: the none control is neutral, |T| ≤ 0.20). No pilot was run for this version. |
| `anchors.py` | The v0.6.0 experiment (stdlib only; reuses `waves.py` and `preypred.py` without modifying either — the distinct anchors live in a subclass of PreyPredSystem overriding step() only; D is measured against each ring's own target). |
| `tests_anchors.py` | 9 tests (plain asserts; `python3 tests_anchors.py`), including the τ_pred = 0.0 bit-for-bit reproduction of PreyPredSystem, the anchor-target convergence gate, the anchor force-direction and own-target-D synthetic checks, the frozen v0.4.0 OFF regression gate, and two synthetic verdict cases (all-pass, falsifier). |
| `run_anchors.py` | Runs the v0.6.0 suite and tees output to `results_anchors_raw.txt`. |
| `results_v0.6.0.md` | Measured v0.6.0 results: PASS/FAIL per frozen claim, with numbers. **3/7 PASS (R2, R5, R7 — R2 and R5 genuine this time; see the file).** |
| `results_anchors_raw.txt` | Raw console output of the v0.6.0 run. |
| `results_anchors_data.json` | Full v0.6.0 tables: every condition and seed (D, r, T, E, mean |Δ|, locked/antipode fractions, chase amplitude/period/dip lag, full Δ series) plus the ladder. |
| `prereg_v0.7.0.md` | Frozen preregistration for v0.7.0 (2026-12-09): the ratio hypothesis behind the prey/predator wall — at the same distinct anchors (prey 0, predator π/2), two arms each changing ONE thing relative to the v0.6.0 baseline (ratio 5.0): arm WEAK with weaker cross-couplings (κ_e = κ_h = 0.05, κ_p = 0.03, ratio ~1.67) and arm STRONG with a stronger anchor (κ_p = 0.10, κ_e = κ_h = 0.15, ratio 1.5). R1–R7 per arm with v0.6.0 bars unchanged, plus new cross-arm headline R8 (at least one arm passes R6). No pilot was run for this version. Includes a pre-measurement correction note on regression gate 2 (the filed v0.6.0 data differs by 1 float ulp from a fresh Python 3.11 run). |
| `ratio.py` | The v0.7.0 experiment (stdlib only; reuses `anchors.py` without modifying it — the ratio arms live in this module, calling DistinctAnchorSystem / measure_anchors / verdicts_anchors; D is measured against each ring's own target). |
| `tests_ratio.py` | 12 tests (plain asserts; `python3 tests_ratio.py`), including the baseline bit-for-bit reproduction of `exp_anchors`, the arm-A none reproduction of v0.6.0, the per-arm coupling totals, the strong-anchor convergence gate, the frozen v0.4.0 OFF regression gate, the ladder lower rungs frozen across arms, and synthetic verdict cases (all-pass, falsifier, R8 one-side/neither/both). |
| `run_ratio.py` | Runs the v0.7.0 suite and tees output to `results_ratio_raw.txt`. |
| `results_v0.7.0.md` | Measured v0.7.0 results: PASS/FAIL per frozen claim, with numbers. **Arm WEAK 3/7 PASS (R2, R5, R7); arm STRONG 3/7 PASS (R2, R5, R7); R8 FAIL — the wall is deeper than the ratio too.** |
| `results_ratio_raw.txt` | Raw console output of the v0.7.0 run. |
| `results_ratio_data.json` | Full v0.7.0 tables: every condition and seed per arm (D, r, T, E, mean |Δ|, locked/antipode fractions, chase amplitude/period/dip lag, full Δ series) plus the ladder per arm. |
| `PREREG_VERIFICATION_SUITE.md` | Frozen preregistration for the verification suite (2026-12-08): §7.2–§7.7 from the evaluation, as implemented in `verify_all.py`. 8 claims (7.2, 7.3a, 7.3b, 7.4-G, 7.4-D, 7.5, 7.6, 7.7) with frozen bars; includes a pre-run fix note (Fix F1, §7.2 Hebbian loop — the only code change). §7.1 belongs to PREREG_OPPOSING.md, not this document. |
| `verify_all.py` | The verification suite (NumPy + matplotlib; run with `/usr/bin/python3.12`): implements §7.1–§7.7. Independent implementation (different RNG stream from `waves.py`), not a bit-for-bit replication. |
| `results_verification_suite.md` | Measured verification-suite results: PASS/FAIL per frozen claim, with numbers. **3/8 PASS (7.2, 7.3a, 7.4-D).** Includes the §7.1 cross-check (stdlib `opposing.py` vs vectorized `exp_71` — different designs, only R₂ shared). |
| `output/verification_results.json` | Full verification-suite numbers (3-seed means; per-seed values not stored — see prereg §7.8 note). |
| `output/evaluation_experiments.png` | Diagnostic figure (2×2): §7.3a calibration, §7.3b hysteresis, §7.4 geometry vs degree, §7.6 erasure fidelity. |
| `EVALUATION_OUTSIDE_BOX.md` | Deep outside-the-box evaluation of the program (separate work, 2026-12-08): literature, challenged assumptions, robustness ranking, ranked next experiments. Not part of any version's claims. |
| `LICENSE` | AGPL-3.0. |
| `CITATION.cff` | Citation metadata. |

## Verification suite — status (2026-12-08)

The evaluation's ranked experiments §7.2–§7.7 were frozen in
`PREREG_VERIFICATION_SUITE.md` and run once via `verify_all.py`
(67 s, exit 0). **3/8 PASS: 7.2** (the pattern is self-generated —
Hebbian learning finds k = 1 and tracks it as well as the imposed
template), **7.3a** (all-to-all K_c matches theory to 8% / 0.3%),
**7.4-D** (only degree matters — honeycomb, shuffled honeycomb and
random 3-regular agree within 0.02). **FAIL: 7.3b** (no hysteresis
on either lattice), **7.4-G** (geometry does nothing), **7.5**
(awareness tracks any D variation, including diffusion-driven —
the flat-D control never went flat), **7.6** (no erasure threshold;
fidelity ~0.95 at all deletion fractions — the test was too easy),
**7.7** (negative κ is genuine disorder, R₂ = 0.20 — the yin-yang
negative stands). §7.1 (`opposing.py`, v0.4.0): **5/9 PASS** —
opposition creates real antiphase order and sustains coherence and
entrainment, but not pattern-overlap D at the frozen level; see
`results_opposing.md`. Full scoring: `results_verification_suite.md`.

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
8. **Exp 6H (v0.3.0, superposition without the fan-out)** — the
   superposition cell rebuilt with W2 as second-neighbour wiring
   ONLY (no cross-level fan-out at stage 0), so the levels start
   unaligned in both wirings; same frozen bars, seeds, and
   500-tick windows as v0.2.0. Plus the locking-stage diagnostic
   (first stage with PLV ≥ 0.80 for 5 consecutive stages) recorded
   alongside the jump stage, to test the two-stage merge directly.
9. **Exp 7 (v0.3.1, 10-seed replication)** — ONLY the two main
   cells, (S2,P) and (F,P), with 10 seeds (the frozen {7, 21, 42}
   plus 7 fresh seeds {3, 11, 13, 17, 23, 29, 31}). Same bars as
   v0.3.0, re-framed as rates (≥ 3/10, the v0.3.0 observed rate
   rounded down), plus a fresh-seed-only fluke check (R-FLUKE)
   and a locking-agreement claim (R-L2). Turns the single
   coincident data point of v0.3.0 (seed 21, stage 5) into a
   distribution and gives synchronization ten chances instead of
   three.
10. **Exp 8 (v0.4.0, the opposing-frame experiment)** — the first
    test of cI's central mechanism: two rings M=48, ±DELTA, with
    opposing frame pulls (half A toward Phi, half B toward
    Phi+pi, kappa_f = +0.15 vs -0.15) at matched total coupling
    (0.45 per oscillator), kappa_p = 0.03, sigma sweep 0.00..0.60,
    seeds {7, 21, 42}. Co-primary measures: D (target-relative),
    R2 = |(1/N) sum e^{2i theta}| (antiphase order), and the
    frequency dispersion (std of time-mean per-tick phase
    advances). Antiphase order is (R2 high AND r_all low) — r
    alone would misread it as disorder. Controls: consensus
    frames (both halves toward Phi) and no frame.
11. **Exp 9 (v0.5.0, the prey-and-predator experiment)** — two
    rings M=48, no frame: the prey ring is repelled from the
    predator ring's mean phase (evasion, κ_e = 0.15) and the
    predator ring is attracted to the prey ring's mean phase
    (pursuit, κ_h = 0.15), both anchored toward the shared
    stored pattern (κ_p = 0.03), σ = 0.30, seeds {7, 21, 42}.
    Controls: none, evasion-only, pursuit-only, both-on.
    Observables: D_prey, D_pred, T = tracking = mean cos Δ,
    E = 1 − T, and the chase cycle (autocorrelation peak of
    cos Δ, counted only after a dip to ≤ 0.0). Plus the ladder
    L0 flower (anchor only) → L1 tree (low noise) → L2 insect
    (high noise) → L3 prey → L4 predator (L5 animal and L6
    human named, NOT built).
12. **Exp 10 (v0.6.0, distinct anchor patterns)** — the
    v0.5.0 wall test: was it the shared pattern, or
    something deeper? Same two rings, same cross-couplings
    and strengths (κ_e = κ_h = 0.15), but each ring anchors
    toward its OWN target — prey toward 0, predator toward
    π/2 (orthogonal). D is measured against each ring's own
    target; T, E, Δ, and the chase cycle are computed in the
    shared frame. Claims R1–R6 carry the v0.5.0 bars
    unchanged; R7 is new (the none control is neutral,
    |T| ≤ 0.20). No pilot was run for this version.
13. **Exp 11 (v0.7.0, the ratio hypothesis)** — the
    v0.6.0 wall test, continued: was the wall the
    coupling/anchor ratio? At the same distinct anchors,
    two arms each changing ONE thing relative to the
    v0.6.0 baseline (ratio 5.0): arm WEAK with weaker
    cross-couplings (κ_e = κ_h = 0.05, κ_p = 0.03,
    ratio ~1.67) and arm STRONG with a stronger anchor
    (κ_p = 0.10, κ_e = κ_h = 0.15, ratio 1.5). Claims
    R1–R7 per arm with v0.6.0 bars unchanged, plus new
    cross-arm headline R8 (at least one arm passes R6).
    The ladder's lower rungs L0–L2 are frozen identical
    across arms (κ_p = 0.03); only L3/L4 come from each
    arm's own both-on run. No pilot was run for this
    version.

## Running

```sh
python3 tests.py             # 14 tests (v0.1.0)
python3 run.py               # full v0.1.0 suite, ~4 min; output to results_raw.txt
python3 tests_sustained.py   # 10 tests (v0.2.0)
python3 run_sustained.py     # full v0.2.0 suite, ~6 min; output to results_sustained_raw.txt
python3 tests_nofanout.py    # 9 tests (v0.3.0)
python3 run_nofanout.py      # full v0.3.0 suite, ~3 min; output to results_nofanout_raw.txt
python3 tests_replication10.py    # 9 tests (v0.3.1)
python3 run_replication10.py      # full v0.3.1 suite, ~3 min; output to results_replication10_raw.txt
python3 tests_opposing.py         # 8 tests (v0.4.0)
python3 run_opposing.py           # full v0.4.0 suite, ~1 min; output to results_opposing_raw.txt
python3 tests_preypred.py         # 8 tests (v0.5.0)
python3 run_preypred.py           # full v0.5.0 suite, ~10 s; output to results_preypred_raw.txt
python3 tests_anchors.py          # 9 tests (v0.6.0)
python3 run_anchors.py            # full v0.6.0 suite, ~10 s; output to results_anchors_raw.txt
python3 tests_ratio.py            # 12 tests (v0.7.0)
python3 run_ratio.py              # full v0.7.0 suite, ~15 s; output to results_ratio_raw.txt
```

Python ≥ 3.10, stdlib only. No numpy, no network, no files read
or written outside this directory (except the console output).

## Results

See `results.md` for the measured v0.1.0 PASS/FAIL per frozen claim
(6/10 original, 2/6 addendum), `results_sustained.md` for the
measured v0.2.0 PASS/FAIL (3/10 testable, 1 not testable),
`results_nofanout.md` for the measured v0.3.0 PASS/FAIL (1/9
testable, 1 not testable), `results_replication10.md` for the
measured v0.3.1 PASS/FAIL (4/8 testable, 0 not testable),
`results_opposing.md` for the measured v0.4.0 PASS/FAIL (5/9),
and `results_v0.5.0.md` for the measured v0.5.0 PASS/FAIL
(2/6), `results_v0.6.0.md` for the measured v0.6.0
PASS/FAIL (3/7), and `results_v0.7.0.md` for the measured
v0.7.0 PASS/FAIL (arm WEAK 3/7, arm STRONG 3/7, R8 FAIL).
The v0.2.0 headline: no genuine single-merge event in the main
conditions — the merge is gradual, in two stages (phase-locking
first, coherence jump later), and the one genuine cross-level
merge in the whole run happened in the fixed-wiring diagnostic,
not in superposition, because the superposition's cross-level
fan-out pre-locks the levels from stage 0. The v0.3.0 headline:
removing the fan-out lets superposition produce a genuine merge —
but at the same seed and the same stage as fixed wiring (seed 21,
stage 5), riding the same drift-locking event; the locking stage
is set by the seed, not the wiring or the edge order. The v0.3.1
headline: seed 21 was not a fluke — at 10 seeds the genuine-merge
rate is 5/10 in both wirings, with identical first-genuine-stage
distributions (median 6 vs 6) and locking stages agreeing in
10/10 seeds; the only difference in the whole run is which level
jumps in seed 21. Synchronization is still unanswered for the
fourth time running, because every jump is at L2 and L3 never
jumps. The v0.4.0 headline: opposition was finally tested — and
it works as order, not destruction. Two rings pulled toward
opposite frame targets lock antiphase: their 2-fold order equals
consensus (R2 0.646 vs 0.640), their in-phase order cancels
(r_all 0.057 vs 0.861), each ring stays coherent (r ~0.85–0.87),
and their frequencies stay entrained (dispersion 0.0025 vs
0.0023). What opposition does not do, in this geometry, is
sustain pattern-overlap D at the cI-faithful level (gap -0.090,
-0.179 for the opposing half alone), because the frame reference
sits ~1 rad from the pattern and B is held at the frame target,
not at the pattern — D_B^opp ≈ r_B × cos(Phi_A). The falsifier
did not fire: no collapse, so cI-opposition is not falsified in
the toy — but the prediction did not pass either. The v0.5.0
headline: in a membrane where all rings share one stored
pattern, prey/predator cross-couplings cannot create a
sustained chase between self-knowing organisms. The shared
pattern pins both rings to the same phase (T = 0.94 with no
coupling at all); evasion can only mean coherent anti-pattern
(D_prey = −0.86, at the antipode 100% of the time); pursuit
can only mean extra anchoring (D_pred = 0.91, locked 100% of
the time); together they churn both rings incoherent
(r ≈ 0.37, Δ roughly uniform). The chase cycle exists —
weakly at the frozen strengths (amplitude 0.14, period
~35–40 ticks), strongly at (0.30, 0.30) (amplitude 0.41–0.53,
period ~20) — only where D has collapsed. The ladder breaks
at the insect step (noise lowers D: L1 0.978 → L2 0.792) and
at the prey step (fleeing is off-pattern: L3 −0.072). The two
passes (R2, R5) are degenerate: R2's +0.94 gap measures the
collapse of the evasion-only baseline (T ≈ −1), since
pursuit raises T by only +0.05 over no coupling; R5's −0.62
gap measures the both-on churn, since pursuit alone RAISES
D_pred. The frozen
bars were never moved to force a pass; honest FAILs are kept
visible. The v0.6.0 headline: distinct anchors did
everything they were supposed to do — the control is
neutral (R7, T(none) = −0.09 vs 0.94), pursuit's gain
(+1.06 clean) and cost (−0.53 clean) are real and
measurable for the first time, evasion softened from
coherent anti-pattern (D = −0.86) to a quadrature
compromise (D = +0.29) — and the both-on run still
collapses both rings to D ≈ 0.02 with r ≈ 0.36, the
same churn to two decimals as v0.5.0, while the chase
cycle weakens from 0.14 to 0.06. The shared pattern was
not the wall; the wall is the cross-coupling dynamics
at (0.15, 0.15), five times the anchor. The v0.7.0
headline: bringing the ratio from 5.0 to ~1.5 from
both sides did everything the geometry predicted in
the single-arm cells — the compromise angle follows
arctan(κ_cross/κ_p) to ~1–2° in both arms (58° vs
73–77°), the clean pursuit cost halved, the none
control stayed neutral — and the both-on run still
collapses both rings to D ≈ 0.04–0.07, an order of
magnitude short of the 0.50 bar, in BOTH arms, while
the chase amplitude falls further (0.06 → 0.03–0.04).
The wall is not the pattern and not the ratio: once
both cross terms are on, the rings cannot hold a phase
long enough to chase or flee from, at any ratio tried
from 1.5 to 5.0.

## Licence

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
SPDX-License-Identifier: AGPL-3.0-only.
