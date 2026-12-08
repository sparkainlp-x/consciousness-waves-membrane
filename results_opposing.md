# Results — The opposing-frame experiment v0.4.0

Measured 2026-12-08 (~03:38–03:39 EST). Seeds {7, 21, 42}.
Run time ~39 s, exit 0. Tests 8/8 pass
(`python3 tests_opposing.py`; v0.1.0 still 14/14, v0.2.0 still
10/10, v0.3.0 still 9/9, v0.3.1 still 9/9). Raw console output:
`results_opposing_raw.txt`. Full tables (every condition, seed,
and sigma): `results_opposing_data.json`.

**Score: 5/9 claims PASS.** No frozen bar was moved. Honest
FAILs are kept below, with the numbers that made them fail.

## Limits (restated)

Classical toy only. D is a geometric overlap measure (time-mean
cosine overlap of the membrane's phases with its stored pattern),
not consciousness or experience — the evaluation argues it is
"template tracking" until a learned-template control exists.
"Superposition" is a classical mixture of two wirings, not
quantum superposition. No claim about real atoms, brains, or
living organisms. A FAIL is a result about the toy; O4 PASS
would have falsified the cI "opposition is necessary" reading
IN THIS TOY ONLY, not in nature. Honest language from the
evaluation: "crossover" / "partial locking", not "transition" /
"synchronization" in the global sense.

## Design facts (verified in the data, not claims)

- **D_A is identical in OPP and CON** — at every sigma, to
  three decimals (sweep means 0.4980 both; per-sigma lists
  identical: 0.728, 0.722, ..., 0.236). Group A does not depend
  on group B at all (no cross-edge; A's frame is A's own mean),
  so the OPP/CON comparison is a comparison of B alone, against
  the same A. The regression test asserts this identity.
- **Pooled D_all cancels under opposition** (sweep mean
  +0.0193 vs +0.5683 in CON) for a definitional reason: D_B is
  negative by construction (B sits near pi), so the pooled mean
  cancels. No claim is judged on D_all; D is target-relative
  (see PREREG_OPPOSING.md).
- **Coupling totals matched** (asserted in every run):
  0.45 per oscillator in OPP and CON (0.30 ring + 0.15 frame),
  0.30 in OFF, min == max over all 96 oscillators.

## Claims

- **O1 — FAIL.** D sustained (target-relative, sweep means):
  D_opp = 0.4787 vs D_cons = 0.5683 (bar: D_opp >= D_cons -
  0.05); gap = -0.0897. Per-seed sweep-mean D: OPP [0.5066,
  0.4318, 0.4975] vs CON [0.5933, 0.5292, 0.5826] — the gap is
  present in all three seeds. Per-sigma gap (OPP - CON):
  -0.073, -0.074, -0.077, -0.080, -0.084, -0.089, -0.095,
  -0.103, -0.098, -0.105, -0.104, -0.096, -0.088 — it fails
  the -0.05 bar at every sigma, and never reaches the -0.15
  falsifier.
- **O1b — FAIL.** Opposing half alone: D^opp_B = 0.4594 vs
  D^cons_B = 0.6387 (bar: >= D^cons_B - 0.05); gap = -0.1793.
  Half B holds its antiphase target worse than it holds the
  pattern under consensus, by 0.18.
- **O2 — FAIL.** Antiphase order, absolute (sweep mean):
  R2_opp = 0.6455 (bar >= 0.80); R2_cons = 0.6397, R2_off =
  0.1533. Per-sigma R2_opp: 0.993, 0.984, 0.957, 0.913, 0.854,
  0.781, 0.696, 0.603, 0.501, 0.402, 0.309, 0.230, 0.169 — it
  clears 0.80 at sigma <= 0.20 (5 of 13 values) and degrades
  with sigma, exactly as the prereg anticipated (R2 ~
  e^{-2 s^2} is a coherence measure). The sweep mean mixes
  low-sigma order with high-sigma degradation.
- **O2b — PASS.** Antiphase order, relative (sweep means):
  R2_opp = 0.6455 vs R2_cons = 0.6397 (bar: >= R2_cons -
  0.05) and R2_off = 0.1533 (bar: >= R2_off + 0.10).
  Opposition creates as much 2-fold order as consensus
  (gap +0.0058) and far above the no-frame baseline (+0.49).
- **O3 — PASS.** Frequency entrainment held (sweep means):
  disp_opp = 0.0025 vs disp_cons = 0.0023 (bar: <= disp_cons
  + 0.005); disp_off = 0.0096. Per-sigma disp_opp tracks
  disp_cons at every sigma (0.0000 ... 0.0139 vs 0.0000 ...
  0.0128), both far below OFF at high sigma (0.0253).
- **O4 — FAIL (the falsifier did NOT fire).** Opposition
  destroys (sweep means): D_opp = 0.4787 vs D_cons = 0.5683
  (fires iff D_opp < D_cons - 0.15; gap is -0.0897, not a
  collapse); R2_opp = 0.6455 (fires iff < 0.50). Neither
  clause fires, so cI-opposition is NOT falsified in this toy.
- **O5 — PASS.** Consensus sanity (sweep means): D_cons =
  0.5683 vs D_off = 0.4527 (bar: >= D_off + 0.10); gap =
  +0.1156.
- **O6 — PASS.** In-phase cancellation / alignment (sweep
  means): r_all_opp = 0.0570 (bar <= 0.50), r_all_cons =
  0.8605 (bar >= 0.70). Per-sigma r_all_opp stays tiny at
  every sigma (0.009 ... 0.116) while r_all_cons stays high
  (0.992 ... 0.568). The two factions cancel in-phase under
  opposition and align under consensus.
- **O7 — PASS.** Within-group coherence survives (sweep
  means): r_A opp = 0.8721 vs cons = 0.8721 (identical by
  construction); r_B opp = 0.8544 vs cons = 0.8675 (bar: >=
  cons - 0.10; gap -0.0131).

## Per-sigma tables (3-seed means)

Sigma sweep: 0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35,
0.40, 0.45, 0.50, 0.55, 0.60.

| sigma | OPP D | CON D | OFF D | OPP R2 | CON R2 | OFF R2 |
|---|---|---|---|---|---|---|
| 0.00 | 0.722 | 0.795 | 0.723 | 0.993 | 0.969 | 0.238 |
| 0.05 | 0.715 | 0.789 | 0.716 | 0.984 | 0.961 | 0.227 |
| 0.10 | 0.700 | 0.776 | 0.669 | 0.957 | 0.937 | 0.210 |
| 0.15 | 0.676 | 0.756 | 0.630 | 0.913 | 0.896 | 0.169 |
| 0.20 | 0.643 | 0.727 | 0.568 | 0.854 | 0.841 | 0.168 |
| 0.25 | 0.599 | 0.688 | 0.492 | 0.781 | 0.773 | 0.167 |
| 0.30 | 0.540 | 0.635 | 0.444 | 0.696 | 0.693 | 0.145 |
| 0.35 | 0.449 | 0.552 | 0.402 | 0.603 | 0.603 | 0.132 |
| 0.40 | 0.348 | 0.446 | 0.346 | 0.501 | 0.504 | 0.125 |
| 0.45 | 0.295 | 0.400 | 0.323 | 0.402 | 0.408 | 0.115 |
| 0.50 | 0.204 | 0.309 | 0.249 | 0.309 | 0.315 | 0.105 |
| 0.55 | 0.147 | 0.242 | 0.186 | 0.230 | 0.235 | 0.098 |
| 0.60 | 0.185 | 0.274 | 0.138 | 0.169 | 0.181 | 0.094 |

| sigma | OPP r_all | CON r_all | OFF r_all | OPP disp | CON disp | OFF disp |
|---|---|---|---|---|---|---|
| 0.00 | 0.009 | 0.992 | 0.725 | 0.0000 | 0.0000 | 0.0000 |
| 0.05 | 0.013 | 0.990 | 0.717 | 0.0001 | 0.0001 | 0.0001 |
| 0.10 | 0.020 | 0.984 | 0.674 | 0.0001 | 0.0001 | 0.0010 |
| 0.15 | 0.028 | 0.973 | 0.637 | 0.0002 | 0.0002 | 0.0018 |
| 0.20 | 0.036 | 0.958 | 0.578 | 0.0002 | 0.0002 | 0.0025 |
| 0.25 | 0.044 | 0.937 | 0.506 | 0.0003 | 0.0003 | 0.0049 |
| 0.30 | 0.053 | 0.912 | 0.460 | 0.0004 | 0.0004 | 0.0067 |
| 0.35 | 0.061 | 0.880 | 0.425 | 0.0005 | 0.0005 | 0.0093 |
| 0.40 | 0.076 | 0.839 | 0.370 | 0.0010 | 0.0010 | 0.0131 |
| 0.45 | 0.086 | 0.788 | 0.346 | 0.0021 | 0.0018 | 0.0171 |
| 0.50 | 0.094 | 0.724 | 0.280 | 0.0045 | 0.0040 | 0.0204 |
| 0.55 | 0.106 | 0.642 | 0.219 | 0.0093 | 0.0084 | 0.0229 |
| 0.60 | 0.116 | 0.568 | 0.182 | 0.0139 | 0.0128 | 0.0253 |

## Diagnostics — the mechanism behind the O1/O1b FAILs

| Diagnostic (sweep mean) | OPP | CON | OFF |
|---|---|---|---|
| align_B (B's alignment with its frame target) | 0.980 | 0.954 | — (no frame) |
| Phi_A_cos (frame reference's alignment with the pattern) | 0.544 | 0.544 | 0.643 |
| r_B | 0.854 | 0.868 | 0.651 |
| disp_B | 0.0025 | 0.0022 | 0.0062 |

Per-sigma align_B under OPP: 1.000, 1.000, 0.999, 0.998,
0.996, 0.994, 0.991, 0.987, 0.977, 0.970, 0.961, 0.947,
0.927 — B locks to its opposing frame target almost perfectly
at every sigma. Per-sigma Phi_A_cos (identical in OPP and
CON): 0.729, 0.725, 0.715, 0.700, 0.679, 0.648, 0.604, 0.524,
0.427, 0.394, 0.303, 0.253, 0.373 — the frame reference Phi_A
sits far from the pattern (its cosine is 0.54 on average),
because A's +DELTA drift (+0.02) is balanced against the
anchor (0.03), putting Phi_A ~1 rad from error 0.

The D gap is quantitatively the frame-reference offset:
D^opp_B = 0.4594 ≈ r_B x Phi_A_cos = 0.8544 x 0.5442 =
0.4650. B is held at Phi_A + pi by its frame, and its overlap
with the antiphase pattern (pi) is reduced by cos(Phi_A) —
the angle between the frame target and the pattern. Under
consensus the same offset applies to B's overlap with the
pattern (D^cons_B = 0.6387, phase ~0.62 rad from 0), but the
offset is smaller there because the anchor drags B's lock
point toward 0. In short: B locks perfectly to its opposing
target (align_B 0.98); the D gap is the offset between that
target and the pattern, not a failure of opposition to hold B.

## Reading: the intermediate outcome

Opposition creates antiphase order and sustains everything
except pattern-overlap D at the frozen level:

- **Antiphase order is real.** R2 under opposition equals
  consensus at every sigma (sweep means 0.6455 vs 0.6397) and
  far exceeds no-frame (0.1533) — O2b PASS. The two factions
  cancel in-phase (r_all 0.057 vs 0.861) — O6 PASS. This is the
  first antiphase-ordered state in the program, and it is
  detected by the right detector (R2 + r_all together), not by
  r alone — which would have misread it as disorder (r_all
  0.057).
- **Coherence and entrainment survive.** Per-group r holds
  (O7 PASS: r_B 0.854 vs 0.868) and frequency dispersion holds
  (O3 PASS: 0.0025 vs 0.0023, both far below OFF's 0.0096).
  Opposition does not unlock, decohere, or disorder the
  membrane.
- **Pattern-overlap D does not sustain at the cI-faithful
  level.** O1 FAIL (gap -0.090) and O1b FAIL (gap -0.179).
  The mechanism is measured, not guessed: B locks to its
  opposing frame target (align_B 0.98), but that target sits
  ~1 rad from the antiphase pattern because the frame
  reference Phi_A is offset from the pattern by A's
  +DELTA/anchor balance. D^opp_B ≈ r_B x cos(Phi_A).
- **The falsifier did NOT fire.** O4 FAIL: the D gap
  (-0.090) is not a collapse (-0.15), and R2 (0.646) is far
  above the no-order bar (0.50). So cI-opposition is NOT
  falsified in this toy — but the cI-faithful prediction (O1)
  did not pass either. The honest statement is: in this
  geometry, opposition sustains the ORDER (antiphase,
  coherence, entrainment) but not the pattern-overlap D at
  the frozen level, because the frame reference is offset
  from the pattern.

Proposed next experiment (NOT approved, needs its own
prereg): DELTA = 0 rings — removing the opposing drift puts
Phi_A at 0 (the anchor pins it), so the frame target
coincides with the pattern and the D comparison tests
opposition alone, without the offset. The larger later idea
from the evaluation (a cell with weak cross-level coupling)
stands unchanged.

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| O1 (D sustained) | FAIL | Gap -0.0897 (bar -0.05) |
| O1b (opposing half alone) | FAIL | Gap -0.1793 (bar -0.05) |
| O2 (antiphase order, absolute) | FAIL | R2 0.6455 < 0.80 (high-sigma drag) |
| O2b (antiphase order, relative) | PASS | R2 0.6455 vs cons 0.6397, off 0.1533 |
| O3 (frequency entrainment held) | PASS | disp 0.0025 vs cons 0.0023 |
| O4 (falsifier — opposition destroys) | FAIL | No collapse, R2 0.646 — not falsified |
| O5 (consensus sanity) | PASS | D_cons 0.5683 vs D_off 0.4527 (+0.1156) |
| O6 (in-phase cancellation / alignment) | PASS | r_all 0.057 opp / 0.861 cons |
| O7 (within-group coherence survives) | PASS | r_B 0.854 vs cons 0.868 |

## What the toy says, in one paragraph

For the first time in this program, opposition was actually
tested — and it works as order, not as destruction. Two rings
pulled toward opposite frame targets lock antiphase: their
2-fold order equals consensus (R2 0.646 vs 0.640), their
in-phase order cancels (r_all 0.057 vs 0.861), each ring stays
coherent (r ~0.85-0.87), and their frequencies stay entrained
(dispersion 0.0025 vs 0.0023). What opposition does NOT do, in
this geometry, is sustain pattern-overlap D at the cI-faithful
level: D is 0.09 lower than consensus (0.18 lower for the
opposing half alone), because the frame reference sits ~1 rad
from the pattern and B is held at the frame target, not at the
pattern. The falsifier did not fire — this is not a collapse,
and cI-opposition is not falsified in the toy — but the
prediction did not pass either. The next experiment is already
named by the mechanism: remove the drift (DELTA = 0) and the
frame target coincides with the pattern, so D tests opposition
alone.
