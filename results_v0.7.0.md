# Results — Consciousness Waves Membrane v0.7.0
# The ratio hypothesis behind the prey/predator wall
# (measured 2026-12-09)

**Score: arm WEAK 3/7 PASS (R2, R5, R7); arm STRONG 3/7
PASS (R2, R5, R7); R8 FAIL.** Both arms still collapse in
the both-on run (D ≈ 0.04–0.07, the same churn as
v0.5.0/v0.6.0). The ratio moved the single-arm physics
exactly as designed — the compromise angle follows
arctan(κ_cross/κ_p) to ~1–2° — and the both-on physics
almost not at all. **The wall is deeper than the ratio
too.**

Frozen prereg: `prereg_v0.7.0.md` (2026-12-09). No pilot
was run for this version. Seeds {7, 21, 42}. Distinct
anchors: prey 0, predator π/2 (as v0.6.0). Arm WEAK:
κ_e = κ_h = 0.05, κ_p = 0.03 (ratio ~1.67). Arm STRONG:
κ_e = κ_h = 0.15, κ_p = 0.10 (ratio 1.5). v0.6.0
baseline ratio 5.0 (0.15/0.03). σ = 0.30, M = 48 per
ring, offsets (0, 0), ring coupling κ = 0.15, σ_ω =
0.02. TRANSIENT 500, MEASURE 1500 ticks. Run:
`run_ratio.py`, ~13 s, exit 0. Full tables:
`results_ratio_data.json`. Raw output:
`results_ratio_raw.txt`. Tests: the full suite passes
79/79 on Python 3.12 and 79/79 on Python 3.11 (direct
runs from the push directory), including the 12 new
v0.7.0 tests. The full measurement was also run on
Python 3.11 and all verdicts reproduce (WEAK 3/7,
STRONG 3/7, R8 FAIL — same passes), but see the
cross-interpreter note below — the both-on condition is
chaotic, so its exact values differ between interpreters.

## Cross-interpreter note (both-on is chaotic)

The documented numbers above are the Python 3.12 run.
Re-running the full measurement on Python 3.11
reproduces every verdict (R1–R7 per arm, R8) and
bit-identical values for evasion-only, pursuit-only,
none, and ladder rungs L0–L2 — but the both-on
condition differs: WEAK reproduces bit-identically on
this run (D 0.0513/0.0691, amp 0.0317 on both), while
STRONG differs by D_prey 0.0412 vs 0.0440, D_pred
0.0468 vs 0.0376, chase amplitude 0.0391 vs 0.0471.
All differences sit inside the prereg's tolerances
(±0.02 on D, ±0.06 on amplitude). The cause is the
known one (v0.5.0/v0.6.0): `_phasors()` uses `sum()`,
which is compensated (Neumaier) on Python 3.12 and
naive on 3.11, so the mean phasor differs by ~1e-16
per tick — and the both-on chase amplifies that over
500 transient ticks into macroscopic differences, while
the single-arm conditions sit at stable fixed points
where the same ~1e-16 differences decay to exactly
zero. Treat both-on D values as accurate to ~±0.02 and
the chase amplitude to ~±0.06, not to the four decimals
printed.

## Verdicts — arm WEAK (frozen bars, judged on 3-seed means)

### R1: FAIL — evasion still destroys D_prey; the loss shrank only slightly

D_prey both-on = 0.0513 vs pursuit-only = 0.7830.
Gap = **−0.7318** (bar: both ≥ pursuit + 0.05).
Per-seed D_prey both = [0.0026, 0.0630, 0.0882];
pursuit-only = [0.7993, 0.7611, 0.7887] (the same
pursuit-only values as v0.6.0 — the prey is untouched
by pursuit, as designed).

The D_prey loss (pursuit-only minus both-on) is 0.7318
against v0.6.0's 0.7646 — a reduction of 0.033, in
the direction the design predicted, but small:
weakening the cross threefold bought almost nothing
in the both-on run. Fleeing still costs the prey its
self-knowing entirely.

### R2: PASS — and the mechanism is real (same shape as v0.6.0)

T both-on = 0.0142 vs evasion-only = −0.8482.
Gap = **+0.8624** (bar: ≥ +0.10). Diagnostics:
T none = −0.0887, T pursuit-only = 0.8125.

The frozen bar passes — but as in v0.6.0, the gap
contains the evasion-only baseline (T ≈ −0.85, the
prey pinned ~90° from the predator). The clean pursuit
gain is **+0.9011**: pursuit-only moves T from
−0.0887 (neutral control) to +0.8125 (locked 32.2% of
the time — lower than v0.6.0's 99.0%, because the
weaker cross tracks less tightly). Pursuit genuinely
raises tracking; the bar alone would overstate it.

### R3: FAIL — the chase got weaker still

Both-on chase amplitude (3-seed mean) = **0.0317**
(bar: ≥ 0.30); no-coupling control amplitude = **0.0162**
(bar: < 0.10 — the control clause PASSES). Per-seed
both-on amplitudes = [0.0520, 0.0216, 0.0215], periods =
[244, 103, 156]. Per-seed none amplitudes = [0.0000,
0.0182, 0.0304], periods = [None, 172, 334].

The amplitude halved against v0.6.0's 0.0610 — the
prereg's tension warning, realized: a chase cycle
needs drive, and weakening the cross threefold
weakens the cycle too. The dip-then-rise rule still
fires on seed 7 (the 0.052 amplitude), but seeds 21
and 42 sit at ~0.02, indistinguishable from the
control's noise floor. With the cross gentled, the
rings barely move relative to each other at all.

### R4: FAIL — the ladder breaks at the insect step and the prey step, as predicted

3-seed means: L0 = 0.7887, L1 = 0.9778, L2 = 0.7918,
L3 = 0.0513, L4 = 0.0691. Steps = [+0.189, −0.186,
−0.7405, +0.0178] (bar: each ≥ +0.02). Per-seed ladders:
seed 7: 0.788/0.981/0.792/0.003/0.052; seed 21:
0.748/0.973/0.788/0.063/0.056; seed 42:
0.831/0.979/0.796/0.088/0.099.

As the prereg stated, the L1→L2 step fails by
construction (noise lowers D: the insect is noisier
than the tree, so D falls — the ladder's definition,
not the ratio design). The L2→L3 step fails hugely
(fleeing is off-pattern). The L3→L4 step fails
narrowly (+0.0178 vs the +0.02 bar — closer than
v0.6.0's +0.0059, but both D are ~0.05–0.07, so the
ordering is noise between two collapsed rings, not a
level effect).

### R5: PASS — and the mechanism is real

D_pred both-on = 0.0691 vs evasion-only = 0.7648.
Gap = **−0.6957** (bar: both ≤ evasion − 0.03).
Diagnostics: D_pred pursuit-only = 0.5046,
D_pred none = 0.7648.

The frozen bar passes. Decomposed: pursuit alone
costs the predator **−0.2602** (D_pred 0.7648 →
0.5046 — half v0.6.0's clean cost of −0.5346, because
the weaker cross pulls the predator less far off its
anchor), and the both-on churn costs a further
−0.4355 (D_pred 0.5046 → 0.0691). The claim's
mechanism ("knowing the prey costs knowing yourself")
is present in the single-arm cell, with the churn on
top. This is a genuine pass.

### R6: FAIL — extinction by mutual incoherence, again

Both-on 3-seed means: D_prey = 0.0513, D_pred = 0.0691
(bar: both ≥ 0.50). Per-seed D_prey both =
[0.0026, 0.0630, 0.0882]; D_pred both =
[0.0516, 0.0563, 0.0994].

The predator does not "catch" the prey in the T → 1
sense (T = 0.014). Instead the chase decoheres both
rings: r_prey = 0.380, r_pred = 0.396 (v0.6.0: 0.365,
0.363 — the same churn, to ~0.02), mean |Δ| = 1.557
(≈ π/2 — Δ is roughly uniform, the rings
uncorrelated), frac_locked = 0.106, frac_anti = 0.146.
R6 is the direct test of "chase with D preserved",
and it fails by nearly the same margin as v0.6.0
(D ≈ 0.05–0.07 vs the 0.50 bar). Weakening the cross
threefold roughly tripled D in absolute terms (0.018
→ 0.051) and still left it an order of magnitude short.

### R7: PASS — the control is neutral, as designed

T with no coupling (3-seed mean) = **−0.0887**
(bar: |T| ≤ 0.20). Per-seed T none = [−0.1876,
+0.1089, −0.1873]. Bit-identical to v0.6.0's none
condition (same κ_p, same couplings-off parameters —
asserted by regression gate 2).

The none control is neutral, as in v0.6.0. This is
what makes the R2 and R5 clean measures
interpretable: pursuit's gain (+0.90) and cost
(−0.26) are measured against a neutral baseline
instead of an aligned one.

## Verdicts — arm STRONG (frozen bars, judged on 3-seed means)

### R1: FAIL — evasion still destroys D_prey; the loss GREW

D_prey both-on = 0.0412 vs pursuit-only = 0.8917.
Gap = **−0.8505** (bar: both ≥ pursuit + 0.05).
Per-seed D_prey both = [0.0430, 0.0477, 0.0328];
pursuit-only = [0.8938, 0.8885, 0.8927].

The D_prey loss (pursuit-only minus both-on) is 0.8505
against v0.6.0's 0.7646 — it GREW by 0.086. The
stronger anchor holds the prey tighter when it is
unopposed (D_prey none rises 0.7830 → 0.8917), but
the both-on floor stays ~0.04, so the loss grows.
The anchor helps only where the ring is unopposed;
where both couplings are on, it buys nothing.

### R2: PASS — and the mechanism is real

T both-on = −0.0207 vs evasion-only = −0.8297.
Gap = **+0.8090** (bar: ≥ +0.10). Diagnostics:
T none = −0.0238, T pursuit-only = 0.8182.

The frozen bar passes, with the same degeneracy
warning as v0.6.0: the gap contains the evasion-only
baseline (T ≈ −0.83). The clean pursuit gain is
**+0.8420**: pursuit-only moves T from −0.0238 (a
MORE neutral control than v0.6.0's −0.0887 — the
tighter anchor pins Δ closer to π/2) to +0.8182.
Pursuit genuinely raises tracking; the bar alone
would overstate it.

### R3: FAIL — the chase got weaker still, from the other side

Both-on chase amplitude (3-seed mean) = **0.0391**
(bar: ≥ 0.30); no-coupling control amplitude = **0.0814**
(bar: < 0.10 — the control clause PASSES on the mean,
but two of three seeds exceed 0.10 individually:
[0.0046, 0.1092, 0.1304], periods [58, 79, 107]).
Per-seed both-on amplitudes = [0.0310, 0.0747, 0.0117],
periods = [83, 79, 63].

The amplitude fell against v0.6.0's 0.0610 — from the
opposite mechanism to arm WEAK. With the anchor
stronger, both rings sit pinned near their targets
(Δ ≈ π/2 nearly constant), so cos Δ barely moves and
there is little cyclic structure left to detect. The
control's own amplitude ROSE to 0.0814 (v0.6.0:
0.0162): with Δ nearly constant, the autocorrelation
of cos Δ's small noise fluctuations can throw a
spurious "peak" after a dip — the cycle detector's
noise floor rises when the rings are pinned hard.
Both arms agree: the cycle needs the rings to MOVE
relative to each other, and both ways of bringing
the ratio to ~1.5 stop them moving.

### R4: FAIL — the ladder breaks at the insect step and the prey step, as predicted

3-seed means: L0 = 0.7887, L1 = 0.9778, L2 = 0.7918,
L3 = 0.0412, L4 = 0.0468. Steps = [+0.189, −0.186,
−0.7506, +0.0056] (bar: each ≥ +0.02). Per-seed ladders:
seed 7: 0.788/0.981/0.792/0.043/0.050; seed 21:
0.748/0.973/0.788/0.048/0.037; seed 42:
0.831/0.979/0.796/0.033/0.053.

As in arm WEAK and as the prereg stated: the L1→L2
step fails by construction, the L2→L3 step fails
hugely, and the L3→L4 step (+0.0056) is noise between
two collapsed rings (both D ≈ 0.04–0.05), not a level
effect. L0–L2 per-seed values are bit-identical to
arm WEAK's (the frozen design choice — the ladder's
lower rungs are the membrane's baseline, not the
arm's intervention).

### R5: PASS — and the mechanism is real

D_pred both-on = 0.0468 vs evasion-only = 0.8898.
Gap = **−0.8430** (bar: both ≤ evasion − 0.03).
Diagnostics: D_pred pursuit-only = 0.5307,
D_pred none = 0.8898.

The frozen bar passes. Decomposed: pursuit alone
costs the predator **−0.3590** (D_pred 0.8898 →
0.5307 — smaller than v0.6.0's clean cost of
−0.5346, because the stronger anchor holds the
predator nearer its target against the same cross
pull), and the both-on churn costs a further −0.4839
(D_pred 0.5307 → 0.0468). The claim's mechanism is
present in the single-arm cell, with the churn on
top. This is a genuine pass.

### R6: FAIL — extinction by mutual incoherence, again

Both-on 3-seed means: D_prey = 0.0412, D_pred = 0.0468
(bar: both ≥ 0.50). Per-seed D_prey both =
[0.0430, 0.0477, 0.0328]; D_pred both =
[0.0504, 0.0371, 0.0529].

The predator does not "catch" the prey in the T → 1
sense (T = −0.021). Instead the chase decoheres both
rings: r_prey = 0.464, r_pred = 0.458 (HIGHER than
v0.6.0's 0.365/0.363 — the stronger anchor keeps each
ring more coherent even while churning, but coherence
is not D: the rings are coherent at the WRONG phases,
mean |Δ| = 1.596 ≈ π/2, frac_locked = 0.068,
frac_anti = 0.101). R6 fails by the same margin as
v0.6.0 (D ≈ 0.04 vs the 0.50 bar). The stronger
anchor raised r and the ceiling (D none 0.89 vs
0.78) and left the floor where it was.

### R7: PASS — the control is MORE neutral than designed

T with no coupling (3-seed mean) = **−0.0238**
(bar: |T| ≤ 0.20). Per-seed T none = [−0.0474,
+0.0327, −0.0568].

The none control is neutral — more neutral than
v0.6.0's −0.0887, because the tighter anchor pins
each ring closer to its own target and Δ closer to
π/2. This is what makes the R2 and R5 clean measures
interpretable: pursuit's gain (+0.84) and cost
(−0.36) are measured against a neutral baseline.

## R8: FAIL — the wall is deeper than the ratio too

At least one arm must pass R6 (both D ≥ 0.50 in the
both-on run). WEAK R6 = False (D_prey = 0.0513,
D_pred = 0.0691); STRONG R6 = False (D_prey =
0.0412, D_pred = 0.0468). **Neither arm passes R6 —
the wall is deeper than the ratio too.**

The ratio moved every number it was supposed to move
— single-arm D up (0.29 → 0.52–0.53 evasion, 0.23 →
0.50–0.53 pursuit), clean pursuit cost down (−0.53 →
−0.26/−0.36), compromise angles from ~73–77° to
~58°, the none control more neutral — and the
both-on floor moved from ~0.02 to ~0.04–0.07, an
order of magnitude short of the 0.50 bar, in BOTH
arms. The wall is not the pattern (v0.6.0) and not
the ratio (this version). The next candidates are the
(0.30, 0.30) strong-coupling cell at distinct anchors
or a structural change (L5).

## Full tables (3-seed means)

### Arm WEAK (κ_e = κ_h = 0.05, κ_p = 0.03, ratio ~1.67)

| Condition | D_prey | D_pred | r_prey | r_pred | T | E | mean |Δ| | locked | anti | chase amp | period |
|---|---|---|---|---|---|---|---|---|---|---|---|
| both | 0.0513 | 0.0691 | 0.380 | 0.396 | 0.0142 | 0.9858 | 1.557 | 0.106 | 0.146 | 0.0317 | 244/103/156 |
| evasion-only | 0.5237 | 0.7648 | 0.866 | 0.791 | −0.8482 | 1.8482 | 2.615 | 0.000 | 0.732 | 0.0741 | 149/79/82 |
| pursuit-only | 0.7830 | 0.5046 | 0.800 | 0.861 | 0.8125 | 0.1875 | 0.593 | 0.322 | 0.000 | 0.0664 | 108/79/107 |
| none | 0.7830 | 0.7648 | 0.800 | 0.791 | −0.0887 | 1.0887 | 1.663 | 0.001 | 0.004 | 0.0162 | None/172/334 |

### Arm STRONG (κ_e = κ_h = 0.15, κ_p = 0.10, ratio 1.5)

| Condition | D_prey | D_pred | r_prey | r_pred | T | E | mean |Δ| | locked | anti | chase amp | period |
|---|---|---|---|---|---|---|---|---|---|---|---|
| both | 0.0412 | 0.0468 | 0.464 | 0.458 | −0.0207 | 1.0207 | 1.596 | 0.068 | 0.101 | 0.0391 | 83/79/63 |
| evasion-only | 0.5340 | 0.8898 | 0.924 | 0.896 | −0.8297 | 1.8297 | 2.558 | 0.000 | 0.713 | 0.0371 | 25/67/26 |
| pursuit-only | 0.8917 | 0.5307 | 0.897 | 0.923 | 0.8182 | 0.1818 | 0.604 | 0.168 | 0.000 | 0.0112 | 24/67/33 |
| none | 0.8917 | 0.8898 | 0.897 | 0.896 | −0.0238 | 1.0238 | 1.595 | 0.000 | 0.000 | 0.0814 | 58/79/107 |

Per-seed values (all conditions, both arms):
`results_ratio_data.json`.

Internal-consistency checks (exact, by construction):
D_prey(pursuit-only) = D_prey(none) and
D_pred(evasion-only) = D_pred(none) per arm — a ring
with no cross-coupling is independent of the other ring
(WEAK: 0.7830/0.7830 and 0.7648/0.7648; STRONG:
0.8917/0.8917 and 0.8898/0.8898). L0–L2 per-seed values
are bit-identical across arms (the frozen ladder
choice).

## The single-arm cells prove the ratio is the right variable — and that it is not enough

The both-on runs collapsed, but the single-arm cells
show the ratio geometry exactly as designed — in BOTH
arms, at the SAME angle:

- **Evasion-only:** D_prey = 0.5237 (WEAK) and 0.5340
  (STRONG), against v0.6.0's 0.2920. The prey is
  coherent (r = 0.866 / 0.924) at arccos(D) ≈ 58.4° /
  57.7° from its anchor.
- **Pursuit-only:** D_pred = 0.5046 (WEAK) and 0.5307
  (STRONG), against v0.6.0's 0.2302. The predator is
  coherent (r = 0.861 / 0.923) at arccos(D) ≈ 59.7° /
  57.9° from its anchor.

The compromise angle follows arctan(κ_cross/κ_p):
arctan(1.67) ≈ 59.0° against measured 58.4°/59.7°
(WEAK); arctan(1.5) ≈ 56.3° against measured 57.7°/
57.9° (STRONG); and at the v0.6.0 ratio 5.0,
arctan(5) ≈ 78.7° against measured 73.0°/76.7°. The
agreement is ~1–2° at ratio ~1.5–1.67 and ~2–6° at
ratio 5.0 — the residual is the ring coupling
(κ = 0.15) and noise (σ = 0.30), which the bare
two-force balance omits. The single-arm compromise
is set by the RATIO, not by the absolute strengths:
halving the cross and tripling the anchor land the
rings at the same angle. That is an analytic check
the design passes — and it makes the both-on failure
sharper: the ratio is doing exactly what the geometry
says it should, and the chase still dies.

## The mechanism, in one paragraph

Bringing the ratio from 5.0 to ~1.5 from both sides
did everything the geometry predicted in the
single-arm cells — the compromise angle moved from
~73–77° to ~58° in both arms, following
arctan(κ_cross/κ_p) to ~1–2°; the clean pursuit cost
halved (−0.53 → −0.26/−0.36); the none control stayed
neutral (WEAK bit-identical, STRONG more neutral
still) — and the both-on run still collapses both
rings to D ≈ 0.04–0.07 with r ≈ 0.38–0.46, Δ
roughly uniform (mean |Δ| ≈ 1.56–1.60), and the
chase amplitude FALLING in both arms (0.061 →
0.032/0.039). The two arms fail the chase from
opposite sides: WEAK starves it of drive, STRONG
pins the rings so hard they cannot move relative to
each other. The wall is not the pattern (v0.6.0) and
not the ratio (this version): once both cross terms
are on, the rings cannot hold a phase long enough to
chase or flee from, at any ratio tried from 1.5 to
5.0. The chase cycle needs the rings to move
relative to each other, and every way of making the
rings hold their patterns stops them moving.

## Regression gates

1. The ratio module at baseline (κ_e = κ_h = 0.15,
   κ_p = 0.03) reproduces v0.6.0 `exp_anchors`
   bit-for-bit for seed 7, all four conditions (test
   `test_ratio_baseline_reproduces_anchors`).
2. Arm A none condition reproduces v0.6.0's none
   condition for seed 7: bit-for-bit against
   `exp_anchors` on the same interpreter, and within
   1e-12 of the filed v0.6.0 values (test
   `test_arm_a_none_reproduces_v060`). Note: the
   prereg's gate 2 was restated before any v0.7.0
   measurement was read — the filed v0.6.0 data
   differs by ONE float ulp from a fresh Python 3.11
   run (D_prey ...337 filed vs ...338 fresh), because
   the filed data was written by the Python 3.12 run
   and `_phasors()` uses `sum()` (compensated on
   3.12, naive on 3.11). The v0.6.0 results file's
   "bit-identical across interpreters" sentence for
   the none condition was overstated by that same 1
   ulp. No claim bar was changed.
3. Per-oscillator coupling totals per arm: arm A 0.35
   both-on, arm B 0.45 both-on (0.30 with both off) —
   asserted inside `exp_ratio` on every run (test
   `test_coupling_totals_per_arm`).
4. Anchor-target convergence with the STRONGER anchor
   (κ_p = 0.10): predator D > 0.999, |Φ_pred − π/2| <
   0.01 (test `test_strong_anchor_convergence`).
5. τ_pred = 0.0, both couplings off, v0.4.0 groups
   [(48, +DELTA), (48, −DELTA)] reproduces the frozen
   v0.4.0 OFF value D[0] = 0.3843339208622494 (seed 7,
   σ = 0.30) within 1e-12 (test
   `test_frozen_v040_off`).
6. Verdict logic on synthetic measures: all-pass case
   passes R1–R7; falsifier case fails R1/R2/R3/R4/R6/
   R7 and passes R5; R8 passes when exactly one arm's
   synthetic R6 passes or both pass, and fails when
   neither does (tests `test_verdicts_all_pass_case`,
   `test_verdicts_falsifier_case`,
   `test_verdicts_r8_one_side`, `test_verdicts_r8_neither`,
   `test_verdicts_r8_both`).

## Limits

Classical toy only. D is geometric overlap, not
consciousness or experience. Prey, predator, evasion,
pursuit, tracking, and the chase cycle are named
coupling rules between rings of oscillators, not
animal behavior. No claim about real flowers, trees,
insects, animals, brains, or living organisms. The
ladder is a sequence of toy configurations, not an
evolutionary claim about nature. The distinct anchor
is a phase offset (π/2) on a toy cylinder, not a
different stored pattern in any physical sense. The
ratio κ_cross/κ_p is a toy parameter ratio, not a
physical constant.

## Next steps (named, NOT built here)

- The (0.30, 0.30) strong-coupling cell at distinct
  anchors: v0.5.0 found a strong cycle (0.41–0.53)
  only where D had collapsed — does it survive the
  neutral baseline?
- L5 animal (both evasion and pursuit in one organism).
- L6 human (calibrator loop + projection).
- A ratio sweep (finer steps between 1.5 and 5.0) if
  exactly one side had broken the wall — it did not,
  so a sweep is not the next step; the wall needs a
  structural change, not a finer ratio.
