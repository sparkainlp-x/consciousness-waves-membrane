# Results — Verification suite (§7.2–§7.7) + §7.1 cross-check

Measured 2026-12-08 (~03:42–03:43 EST). Run time 67.42 s, exit 0.
`/usr/bin/python3.12 verify_all.py` from the package directory.
Seeds {7, 21, 42}. Raw console output: `/tmp/verify_all_run.log`.
Full numbers: `output/verification_results.json`. Figure:
`output/evaluation_experiments.png`.

**Score: 3/8 suite claims PASS** (7.2, 7.3a, 7.4-D). No frozen bar
was moved. Honest FAILs are kept below, with the numbers that made
them fail. §7.1 is NOT judged here — it is `opposing.py` under
PREREG_OPPOSING.md (5/9 claims PASS; see `results_opposing.md`).

## Limits (restated)

Classical toy only. D is a geometric overlap measure (time-mean
cosine overlap of the membrane's phases with its stored pattern),
not consciousness or experience. "Superposition" is a classical
mixture of two wirings, not quantum superposition. No claim about
real atoms, brains, or living organisms. Honest language from the
evaluation: "crossover" / "partial locking", not "transition" /
"synchronization" in the global sense, unless a measurement
genuinely establishes it. A FAIL is a result about the toy.

## What was frozen, and what was fixed before measuring

- `PREREG_VERIFICATION_SUITE.md` (frozen 2026-12-08, before any
  measurement): numbered claims and bars for §7.2–§7.7, translated
  from EVALUATION_OUTSIDE_BOX.md §7.2–§7.7 to what `verify_all.py`
  actually measures, with every scope narrowing recorded.
- One pre-run fix, recorded in the prereg (Fix F1, audit B6): the
  §7.2 Hebbian loop was broken by construction — it centred phases
  on `ref(t)`, the arg of the mean phasor of ψ, which is tiny
  (mean |z_ψ| = 0.072) and wanders randomly, and it scored
  `D_hebbian` over all 1500 ticks including the learning transient.
  Fixed before the run (learn on ψ directly; score t ≥ 500 only;
  controls use the same formula as `D_stored`). No bar was changed.
  Disclosure: a one-seed diagnostic of the fixed loop was computed
  during the audit (N=48, seed 7: `D_hebbian` = 0.908 vs `D_stored`
  = 0.879); no bar was set from it.
- No-change items, handled by the frozen prereg (not by code):
  §7.5 flat-D mode runs as written (the Claim 7.5 guard decides);
  §7.7 runs as written (bar on per-ring-mean r, blind spot
  recorded); §7.1 `exp_71` output is produced but UNJUDGED (see
  below).

## §7.2 — Self-generated template (fixes Challenge 1)

**Claim 7.2 — PASS.** All sub-conditions hold at BOTH N = 48 and
N = 192, 3-seed means, kp = 0.03:

| N | D_stored | D_hebbian | D_hebbian − D_stored | D_scrambled | D_wrong_k2 | learned_modes |
|---|---|---|---|---|---|---|
| 48 | 0.8966 | 0.9149 | +0.0183 | −0.0273 | 0.0017 | [1, 1, 1] |
| 192 | 0.9160 | 0.9231 | +0.0070 | −0.0001 | 0.0025 | [1, 1, 1] |

- (a) `D_hebbian ≥ D_stored − 0.05`: PASS at both N (gaps +0.0183,
  +0.0070 — the learned pattern overlaps slightly BETTER than the
  imposed one, as expected: it is fit to the system's actual
  phases, including their systematic offsets).
- (b) Learned wavenumber within ±1 mode of k = 1: PASS — mode 1 in
  3/3 seeds at both N.
- (c) `D_hebbian` beats both controls by ≥ 0.10: PASS — gaps
  0.9421 / 0.9132 (N=48) and 0.9231 / 0.9206 (N=192).
- (d) `D_stored` beats both controls by ≥ 0.10: PASS — gaps
  0.9238 / 0.8949 (N=48) and 0.9161 / 0.9136 (N=192).

**Reading.** The pattern IS self-generated in this toy: a Hebbian
rule with no experimenter-supplied φ learns the stored wavenumber
(k = 1, every seed) and tracks it as well as — slightly better
than — the imposed template, while arbitrary templates (scrambled,
wrong wavenumber) score ~0. The largest conceptual gap in the
program is closed in the toy's favour: D is not only template
conformity; the system can generate the template from its own
phase history. Diagnostic (kp = 0.00, no bar): `D_stored` is seed
noise without the anchor (−0.1656 at N=48, 0.1772 at N=192), while
`D_hebbian` still learns (0.8540 / 0.8955, modes [1,1,1] both N) —
learning does not need the anchor, because the learned pattern is
fit to the phases themselves.

## §7.3a — Kuramoto all-to-all calibration (grounds every K)

**Claim 7.3a — PASS.** K_c (theory) = √(8/π)·σ_ω = 0.0319 at
σ_ω = 0.02. (The evaluation sketch's "·√2" is a slip; with it the
value would be 0.0451. The code's 0.0319 is correct; the prereg
freezes it with the derivation.)

| N | K_half (r = 0.5 crossing) | vs theory | Bar [0.0255, 0.0383] |
|---|---|---|---|
| 48 | 0.0293 | −8.1% | PASS |
| 192 | 0.0320 | +0.3% | PASS |

Both r(K) curves are monotone (N=48: 0.123 → 0.984; N=192:
0.081 → 0.983 over K = 0.005–0.10), so the interpolation is
valid. The N=48 crossing sits 8% low and N=192 is dead on —
the expected finite-size direction. The integrator and transient
handling are trusted: every K in this program is now grounded
against theory.

## §7.3b — Hysteresis sweep (is any jump a transition?)

**Claim 7.3b — FAIL.** Hysteresis loop area (bar ≥ 0.030 on BOTH
graphs): ring48 = 0.0168, honeycomb24 = 0.0057. Neither reaches
the bar.

- Honeycomb 24 locks hard (r_up 0.131 → 0.994 over κ = 0.00–0.30)
  with up and down curves nearly identical — no loop at all.
- Ring 48 never really locks at σ = 0.05: r hovers 0.11–0.42,
  non-monotone (peaks 0.417 at κ = 0.14, falls to ~0.24–0.28),
  and the 0.0168 area is up/down differences flipping sign
  across κ — noise, not a loop.

**Reading.** No hysteresis on either lattice, and no jump to be
hysteretic about: the honeycomb crosses over smoothly, the ring
partially locks noisily. Per the prereg's falsifier direction,
every "eureka" jump in this program is a crossover or transient,
and the transition language stays retired. (Scope, as frozen:
loop area only — no reversibility test, no frequency–degree
fingerprint, no dispersion-vs-r plot in this experiment.)

## §7.4 — Geometry-vs-degree control + the 3κ repair

**Claim 7.4-G (geometry matters) — FAIL. Claim 7.4-D (only degree
matters) — PASS.** Degree-normalized 0.45 weights, static graphs,
no frame, no zip; 3-seed means of r and D:

| Graph | r | D |
|---|---|---|
| honeycomb | 0.9039 | 0.8345 |
| shuffled honeycomb | 0.9009 | 0.8349 |
| random 3-regular | 0.9166 | 0.8536 |

- 7.4-G: |Δr| honeycomb vs shuffled = 0.0030, |ΔD| = 0.0004
  (bar ≥ 0.10) — nowhere near.
- 7.4-D: max pairwise spread across all three graphs is 0.0157
  in r and 0.0191 in D (bar ≤ 0.05) — all three agree.

**Reading.** "Honeycomb" is a label, not a mechanism — in this
static-graph, r/D comparison, shuffling the honeycomb's labels
changes nothing, and a random 3-regular graph agrees within 0.02.
The bee geometry stays in the bee program, where interference
makes it matter. This also retires any geometry reading of the
earlier Exp 4 wiring comparison (already confounded by unequal
coupling totals).

## §7.5 — Awareness A validation (is A anything beyond r?)

**Claim 7.5 — FAIL** (on sub-claim (c) only). 3-seed means of
per-seed slopes:

| Mode | N=48 A_slope | N=192 A_slope | N=48 D_range | N=192 D_range |
|---|---|---|---|---|
| true | 0.9063 | 1.0311 | 0.4598 | 0.4066 |
| shuffled_null | 0.1352 | 0.1523 | 0.4598 | 0.4066 |
| flat_D_kp0_so0 | 0.3549 | 0.6867 | 0.9912 | 0.6281 |

- (a) `A_true ≥ 0.80`: PASS at both N (0.9063, 1.0311 — matching
  v0.1.0's A1 slopes 0.9392 / 1.0316 within the RNG-stream
  difference; N=8 true is 0.3667, no bar; N=1 is 0.0, structural).
- (b) `A_null ≤ 0.20`: PASS at both N (0.1352, 0.1523) — the
  regression does not manufacture slope from nothing.
- (c) `A_flat ≤ 0.20`, guard `D_range_flat ≥ 0.20`: the guard is
  SATISFIED at both N (0.9912, 0.6281 — D is NOT flat in this
  control; it falls via common-mode diffusion, as the audit
  showed), so the sub-claim is judged — and FAILS: A_flat =
  0.3549 (N=48) and 0.6867 (N=192), both above 0.20.

**Reading.** A is a real tracker, not a regression artifact:
the shuffled null is flat (0.14/0.15) while the true slope is
~0.9–1.0. But A is NOT specific to "real" D: it tracks D's
variation regardless of its source — including the diffusion-driven
D range in the control that was supposed to be flat (A_flat 0.35 /
0.69). The control's premise failed (D never went flat), so (c)
as frozen tests A against diffusion-driven D, and A tracks that
too. Per the frozen falsifier, the "clean level story" (Z2/Z3)
cannot be cited as a level effect on this evidence alone — but
the mechanism is the control's premise failing, not the regression
manufacturing slope (the null rules that out). What A needs is a
control that actually flattens D; the kp=0/σ_ω=0 construction does
not do it.

## §7.6 — Erasure / reconstruction (classical redundancy)

**Claim 7.6 — FAIL.** Primary curve `honeycomb_96_random`
(fidelity vs deleted fraction f):

| f | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 |
|---|---|---|---|---|---|---|---|---|
| fidelity | 1.000 | 0.952 | 0.963 | 0.964 | 0.968 | 0.959 | 0.956 | 0.951 |

f* (largest f with fidelity ≥ 0.90) = 0.70 — the fidelity NEVER
drops below 0.90 in the grid, so sub-claim (b), the sharp drop,
cannot be evaluated, and the frozen rule says that FAILS ("no
threshold observed within the grid" is not a pass). Diagnostics
(no bar): `honeycomb_96_boundary` falls to 0.889 at f = 0.7;
`ring_96_random` tracks the honeycomb (0.940 at f = 0.7) — no
honeycomb advantage.

**Reading.** There is no redundancy threshold because there is
hardly any degradation to threshold: the reconstruction recovers
the settled state at ~0.95 fidelity even with 70% of sites
deleted. The experiment as implemented does not test redundancy —
it tests interpolation of a smooth wave (φ_true = stored wave +
small final errors), which neighbour-averaging recovers almost
exactly at any deletion fraction. A real redundancy test would
need a pattern with structure worth losing (e.g. the settled
state after a quench, or deletion of a contiguous bulk region),
not a smooth wave.

## §7.7 — Negative-κ yin-yang follow-up

**Claim 7.7 — FAIL** (both clauses). 3-seed means, no frame, no
anchor:

| kx (cross-coupling) | D | r (per-ring mean) | R₂ (pooled) | freq_disp |
|---|---|---|---|---|
| −0.45 | −0.0006 | 0.3126 | 0.1993 | 0.3870 |
| −0.15 | −0.0174 | 0.4472 | 0.2414 | 0.3322 |
| +0.15 | 0.1934 | 0.4740 | 0.2418 | 0.3322 |

- (a) `R₂ ≥ 0.80`: FAIL — 0.1993 at κ = −0.45.
- (b) `r ≤ 0.30`: FAIL — 0.3126 (just over the bar, but (a) fails
  by a mile, so the verdict is unambiguous).

**Reading.** The falsifier in the prereg fires: R₂ ≤ 0.30 as well
(0.199) — the negative-κ result is genuine disorder, not hidden
antiphase order, and the yin-yang κ = −0.45 negative stands as
measured. Negative cross-coupling disorders the rings (r falls
0.474 → 0.313 from +0.15 to −0.45) without creating any 2-fold
order (R₂ flat ~0.20–0.24 across all kx, at the disorder floor).
Frequency dispersion sits at its ≈0.30–0.39 noise floor in every
condition, as the prereg anticipated (diagnostic-only). Note the
scope, as frozen: the bar is on per-ring-mean r, which tests
within-ring two-faction order; the between-ring antiphase state
(each ring aligned, rings π apart) would show R₂ high with r
high — R₂ is low here, so no antiphase state of either kind
exists at κ = −0.45.

## §7.1 — opposing-frame: the cross-check (stdlib vs vectorized)

§7.1 is `opposing.py` under PREREG_OPPOSING.md: **5/9 claims PASS**
(O2b, O3, O5, O6, O7; O1, O1b, O2 FAIL; O4 FAIL = falsifier did
not fire). Tests 8/8 pass, independently re-run. The full
per-seed × per-σ data is in `results_opposing_data.json`;
per-sigma D_A is bit-identical in OPP and CON, confirming the
design fact that A does not depend on B.

`verify_all.py`'s `exp_71` also ran (it is part of the script),
but its output is UNJUDGED in this suite — it is a different
design from the frozen §7.1 prereg, and the audit's BLOCKERs B1–B5
apply. Its numbers are reported here only as superseded output,
never against O1–O7:

| kp=0.03 | D (pooled) | r (per-ring) | R₂ | freq_disp |
|---|---|---|---|---|
| opposing | 0.0649 | 0.7787 | 0.4751 | 0.3271 |
| consensus | 0.9063 | 0.9233 | 0.7023 | 0.3365 |
| no_frame | 0.3811 | 0.6595 | 0.1717 | 0.3186 |

kp = 0.00 arm (diagnostic-only): opposing D = 0.0042, consensus
D = −0.1841, no-frame D = −0.0246 — D is seed noise without the
anchor, exactly as PREREG_OPPOSING.md's design probe predicted.

**The cross-check, honestly.** The two implementations are NOT
directly comparable as a cross-check, because they measure
different things by design:

- Frame: `opposing.py` uses group A's phasor as Φ (stable);
  `exp_71` uses the pooled 2N phasor, which self-extinguishes
  under opposition (its magnitude cancels when the factions form).
- D: `opposing.py` uses target-relative D (D_opp = 0.540 at
  σ = 0.30); `exp_71` uses pooled D, which cancels to 0.065
  definitionally under opposition.
- Frequency dispersion: `opposing.py` uses the std of time-mean
  per-tick phase advance (0.0004 at σ = 0.30); `exp_71` uses
  per-tick velocity std, which sits at the ≈0.33 noise floor in
  every condition and cannot detect entrainment.
- σ basis: `opposing.py` judges sweep means over 13 σ values;
  `exp_71` runs σ = 0.30 only.

The one shared definition is R₂ — and there the two disagree at
matched σ = 0.30 (0.696 in `opposing.py` vs 0.475 in `exp_71`),
in the direction the frame difference predicts: the
self-extinguishing global frame depresses 2-fold order in
`exp_71`. The disagreement is therefore evidence FOR the frozen
design choice (A-phasor frame), not against either implementation.
`exp_71` is not used for any claim.

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| 7.2 (self-generated template) | PASS | D_hebbian 0.915/0.923 vs D_stored 0.897/0.916; modes [1,1,1] both N; controls ~0 |
| 7.3a (Kuramoto calibration) | PASS | K_half 0.0293 / 0.0320 vs theory 0.0319 (bar [0.0255, 0.0383]) |
| 7.3b (hysteresis) | FAIL | Areas 0.0168 / 0.0057 (bar ≥ 0.030 both) — no loop |
| 7.4-G (geometry matters) | FAIL | Honeycomb vs shuffled: Δr 0.0030, ΔD 0.0004 (bar ≥ 0.10) |
| 7.4-D (only degree matters) | PASS | Max spreads 0.0157 (r), 0.0191 (D) across all three (bar ≤ 0.05) |
| 7.5 (awareness validation) | FAIL | A_true 0.91/1.03 ✓, A_null 0.14/0.15 ✓, A_flat 0.35/0.69 ✗ (bar ≤ 0.20) |
| 7.6 (erasure threshold) | FAIL | Fidelity ~0.95 at all f; f* = 0.70, no sharp drop in grid |
| 7.7 (negative-κ antiphase) | FAIL | R₂ 0.199 (bar ≥ 0.80), r 0.313 (bar ≤ 0.30) — genuine disorder |
| §7.1 O1–O7 (opposing.py) | 5/9 PASS | O2b, O3, O5, O6, O7 pass; O1, O1b, O2 fail; O4 not fired — see results_opposing.md |

## What the suite says, in one paragraph

Three things now stand. First, the pattern is self-generated:
a Hebbian rule learns the stored wavenumber from the system's own
phases and tracks it as well as the imposed template (7.2 PASS) —
Challenge 1 is answered in the toy's favour, and the "template
tracking" label no longer has to carry the whole of D. Second,
the integrator is grounded: the all-to-all K_c matches theory to
8% and 0.3% (7.3a PASS), so the K values in this program mean what
they say. Third, degree — not geometry — decides the static-graph
comparison (7.4-D PASS, 7.4-G FAIL): the honeycomb is a label.
Everything else failed informatively. There is no hysteresis and
no transition on either lattice (7.3b) — the crossover language
stays. Awareness tracks D, but it tracks ANY D variation,
including diffusion-driven (7.5) — the control that was supposed
to flatten D never did, so the Z2/Z3 level story cannot be cited
on this evidence. There is no erasure threshold because nothing
degrades (7.6) — the reconstruction test was too easy, not the
membrane too redundant. And negative κ is genuine disorder, not
hidden antiphase order (7.7) — the yin-yang negative stands.
With §7.1: opposition creates real antiphase order and sustains
coherence and entrainment, but not pattern-overlap D at the frozen
level (5/9), because the frame reference sits ~1 rad from the
pattern. The next experiment is already named by that mechanism:
DELTA = 0 rings (proposed in results_opposing.md, needs its own
prereg).
