# Results — 10-seed replication of the two main cells v0.3.1

Measured 2026-12-08 (~03:12–03:15 EST). Seeds {7, 21, 42, 3, 11,
13, 17, 23, 29, 31} (the frozen {7, 21, 42} plus 7 fresh seeds,
frozen in PREREG_REPLICATION10.md before any measurement on them).
Run time 2m30s (estimate was ~3 min), exit 0. Tests 9/9 pass
(`python3 tests_replication10.py`; v0.3.0 still 9/9, v0.2.0 still
10/10, v0.1.0 still 14/14). Raw console output:
`results_replication10_raw.txt`. Full tables:
`results_replication10_data.json`.

**Score: 4/8 testable claims PASS; 0 claims NOT TESTABLE.**
No frozen bar was moved. Honest FAILs are kept below, with the
numbers that made them fail.

## Limits (restated)

Classical toy only. D is a geometric overlap measure (time-mean
cosine overlap of the membrane's phases with its stored pattern),
not consciousness or experience. No claim about real atoms, brains,
or living organisms. The honeycomb is bee geometry on a toy
cylinder, not a real microtubule; the "superposition" is a classical
mixture of two wirings, not quantum superposition. The results are
statements about this toy's geometry. A sustained jump is a defined
event in this toy's Q series, not a discovery about nature.

## Correction (detail string, not a verdict)

After the run, before this file was written, a bug was found in
the R-L1 detail string in `replication10.py`: it appended
"; fewer than 3 seeds have both a locking stage and a jump"
whenever fewer than 3 seeds were locking-first — but that is only
true when fewer than 3 seeds have both. In this run 4 seeds have
both a locking stage and a jump (all coincident), so the suffix
was wrong. The verdict rule (0/10 locking-first < 3/10 → FAIL)
was and is correct; only the explanatory suffix was wrong. The
code is fixed, the verdicts were recomputed from the saved data
(`results_replication10_data.json`) and match the stored verdicts
on all 8 claims, and the R-L1 detail below carries the corrected
wording. The raw console output (`results_replication10_raw.txt`)
still carries the old suffix on its R-L1 line; this file is
authoritative.

---

## Experiment 7 — honeycomb, 10-seed replication, two main cells

500 ticks per stage. Only (S2,P) superposition-no-fan-out +
per-half frames and (F,P) fixed + per-half frames, zip order.
No global frame, no frame-OFF, no random order in this run.

Sustained counts (10 seeds):

| Condition | L2 median | L3 median | L2 seeds with ≥1 | L3 seeds with ≥1 |
|---|---|---|---|---|
| (S2,P) | 0.5 | 0.0 | 5/10 (21, 11, 13, 17, 31) | 0/10 |
| (F,P) | 0.5 | 0.0 | 5/10 (21, 11, 13, 17, 31) | 1/10 (21) |

The medians are 0.5 at L2 (counts [0,0,0,0,0,1,1,1,1,1] in
both cells) and 0.0 at L3 in both cells. The (F,P) L3 column is
1/10 on the strength of seed 21 alone — the frozen
reproduction; no other seed jumps at L3 in either cell.

Q ranges: L2 rises 0.002–0.011 → 0.36–0.43 and L3 rises
0.001–0.006 → 0.40–0.47 over the 24 stages in both cells —
gradually, as in v0.2.0/v0.3.0.

Sustained jumps found anywhere in Experiment 7 (10 total — 5 per
cell, ALL of them genuine by the frozen definition):

| Condition | Seed | Level | k | ΔQ | Pre-mean | PLV k−1 → k+5 | Genuine? |
|---|---|---|---|---|---|---|---|
| (S2,P) | 21 | L2 | 5 | 0.1053 | 0.0097 | 0.508 → 0.847 | **YES (ΔPLV 0.339)** |
| (S2,P) | 11 | L2 | 7 | 0.1616 | 0.0428 | 0.755 → 0.892 | **YES (ΔPLV 0.137)** |
| (S2,P) | 13 | L2 | 5 | 0.1201 | 0.0129 | 0.384 → 0.863 | **YES (ΔPLV 0.479)** |
| (S2,P) | 17 | L2 | 6 | 0.1242 | 0.0385 | 0.671 → 0.981 | **YES (ΔPLV 0.310)** |
| (S2,P) | 31 | L2 | 9 | 0.1896 | 0.1308 | 0.691 → 0.812 | **YES (ΔPLV 0.121)** |
| (F,P) | 21 | L3 | 5 | 0.1031 | 0.0081 | 0.287 → 0.847 | **YES (ΔPLV 0.560)** |
| (F,P) | 11 | L2 | 7 | 0.1557 | 0.0366 | 0.755 → 0.892 | **YES (ΔPLV 0.137)** |
| (F,P) | 13 | L2 | 5 | 0.1071 | 0.0116 | 0.328 → 0.863 | **YES (ΔPLV 0.535)** |
| (F,P) | 17 | L2 | 6 | 0.1113 | 0.0354 | 0.684 → 0.981 | **YES (ΔPLV 0.297)** |
| (F,P) | 31 | L2 | 9 | 0.1882 | 0.1181 | 0.691 → 0.812 | **YES (ΔPLV 0.121)** |

### Claims

- **R-H1 — FAIL.** Sustained jump exists, (S2,P): 5/10 seeds
  with ≥ 1 sustained jump at L2 (seeds 21, 11, 13, 17, 31) and
  0/10 at L3 (bar ≥ 3/10 each); medians L2 = 0.5, L3 = 0.0. The
  L2 rate replicates (5/10, above the bar); the L3 rate is zero
  in 10 seeds. The claim fails on L3 alone.
- **R-H4 — PASS.** Genuine merge (S2,P): 5/10 seeds with a
  genuine sustained jump (bar ≥ 3/10); seeds with any sustained
  jump: 5/10 (seeds 11, 13, 17, 21, 31). Every sustained jump
  under (S2,P) is genuine: seed 21 L2 k=5 (PLV 0.508 → 0.847);
  seed 11 L2 k=7 (0.755 → 0.892); seed 13 L2 k=5 (0.384 →
  0.863); seed 17 L2 k=6 (0.671 → 0.981); seed 31 L2 k=9
  (0.691 → 0.812).
- **R-H6 — FAIL.** Synchronization under (S2,P): 0/10 seeds
  synchronized (bar ≥ 3/10); only 0/10 seeds have jumps at BOTH
  levels — fewer than 3, so the claim FAILs (same rule as N-H6,
  scaled). No synchronized seeds. Synchronization has now failed
  to become testable four times running — and this run shows why
  it cannot: every jump in either cell is at L2, none at L3
  (except seed 21 in (F,P)), so there is nothing at L3 to
  synchronize with. See the L3-asymmetry diagnostic below.
- **R-H7 — PASS.** Fixed control replicates (F,P): 5/10 seeds
  with a genuine sustained jump (bar ≥ 3/10); seeds with any
  sustained jump: 5/10 (seeds 11, 13, 17, 21, 31). Seed 21
  reproduces exactly: (F,P) L3 k=5, PLV 0.287 → 0.847 — the same
  seed, level, and stage as v0.2.0 and v0.3.0.
- **R-H8 — FAIL ("later-or-equal").** Median first-genuine-jump
  stage (S2,P) = 6 (seeds [(21, 5), (13, 5), (17, 6), (11, 7),
  (31, 9)]) vs (F,P) = 6 (seeds [(21, 5), (13, 5), (17, 6),
  (11, 7), (31, 9)]) (bar: S2,P strictly earlier). The
  distributions are IDENTICAL — the same seeds, the same stages,
  in both wirings. Not earlier, not later: the same.
- **R-L1 — FAIL.** Two-stage merge (S2,P): 0/10 seeds are
  locking-first (bar ≥ 3/10); 4/10 seeds have both a locking
  stage and a jump at any level (seeds 21, 11, 13, 17 — all
  coincident, L* = k*). The strong two-stage form (locking ≥ 3
  stages before the jump) appears nowhere in the main cells at
  10 seeds.
- **R-L2 — PASS.** Locking stage agrees across wirings: 10/10
  seeds (bar ≥ 7/10); agreeing seeds 7, 21, 42, 3, 11, 13, 17,
  23, 29, 31. L* (S2,P) = {7: 8, 21: 5, 42: 6, 3: 15, 11: 7,
  13: 5, 17: 6, 23: 5, 29: 5, 31: None}; L* (F,P) identical.
- **R-FLUKE — PASS.** Seed 21 is not a fluke (fresh seeds only):
  4/7 fresh seeds have a genuine sustained jump under (S2,P)
  (bar ≥ 2/7; v0.3.0 point rate 1/3 expects ~2.3 of 7);
  genuine fresh seeds 11, 13, 17, 31. The genuine-merge rate in
  (S2,P) is 5/10 — HIGHER than v0.3.0's 1/3, not lower. Seed 21
  was not a fluke; if anything, v0.3.0's 3 seeds undersampled
  the rate.

### The comparison — the two wirings are indistinguishable

R-H8's answer is stronger than a tie on the median: the two
cells produce the same genuine merges in the same seeds at the
same stages. First-genuine-jump stages, per seed:

| Seed | (S2,P) first genuine | (F,P) first genuine |
|---|---|---|
| 7 | — | — |
| 21 | 5 (L2) | 5 (L3) |
| 42 | — | — |
| 3 | — | — |
| 11 | 7 (L2) | 7 (L2) |
| 13 | 5 (L2) | 5 (L2) |
| 17 | 6 (L2) | 6 (L2) |
| 23 | — | — |
| 29 | — | — |
| 31 | 9 (L2) | 9 (L2) |

Same seeds (21, 11, 13, 17, 31), same stages (5, 5, 6, 7, 9),
same genuineness, same ΔQ within ~0.01, same post-jump PLV
(0.847, 0.863, 0.981, 0.892, 0.812 — identical to 3 decimals
between wirings except seed 13's pre-PLV, 0.384 vs 0.328). The
ONLY difference in the whole run is which level jumps in seed
21 (L2 in superposition, L3 in fixed). The wiring changes
nothing about the rate, the timing, or the genuineness of the
merge. Combined with R-L2 (locking stages identical in 10/10
seeds), the within-level wiring is invisible to every
measurement in this experiment: the merge is a property of the
seed's drift and the zip order, not of W1 vs W1+W2.

### The locking-stage diagnostic

Locking stage L* per seed, both cells (identical):

| Seed | L* |
|---|---|
| 7 | 8 |
| 21 | 5 |
| 42 | 6 |
| 3 | 15 |
| 11 | 7 |
| 13 | 5 |
| 17 | 6 |
| 23 | 5 |
| 29 | 5 |
| 31 | None |

Classification over all 40 (seed, cell, level) pairs: 28
"locking only", 8 "coincident" — seed 21 L2 in (S2,P), seed 21
L3 in (F,P), and seeds 11, 13, 17 L2 in both cells — 0 "locking
first", 2 "jump only" — seed 31 L2 in both cells (L* = None,
k* = 9) — 2 "neither" — seed 31 L3 in both cells — and 0 "jump
first". Seed 31 is the FIRST "jump only" pair in the whole
program (v0.1.0–v0.3.0 had zero jump-first or jump-only pairs):
its L2 jump is genuine (PLV 0.691 → 0.812) with NO sustained
locking stage at all — the PLV rises across the jump but never
holds ≥ 0.80 for 5 consecutive stages. So the "locking always
precedes or coincides" pattern of v0.3.0 does not survive 10
seeds: locking usually precedes or coincides, but a genuine
merge can occur without any sustained locking. The ΔPLV bar can
be met by a transient PLV excursion.

### Diagnostic (no claim): the L3 asymmetry

Across 10 seeds × 2 cells, L3 produces exactly ONE sustained
jump (seed 21, (F,P), k = 5 — the frozen reproduction) and L2
produces nine. L3's Q rises just as far (0.40–0.47) and just as
smoothly, but it never jumps. A likely structural reason,
recorded here as an interpretation, not a claim: L3 adds FOUR
zip edges per stage against L2's ONE, so a single edge's
contribution to the per-stage ΔQ is diluted roughly fourfold
at L3 — the sustained-jump detector reads per-STAGE ΔQ, so
its resolution differs by level. L3's silence may be an
artifact of the stage definition, not a property of the
levels. The proposed next experiment tests exactly this.

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| R-H1 (sustained jump exists, S2,P, as a rate) | FAIL | 5/10 at L2, 0/10 at L3 (bar ≥ 3/10 each) |
| R-H4 (genuine merge, S2,P, as a rate) | PASS | 5/10 genuine; every jump genuine |
| R-H6 (synchronization, S2,P, as a rate) | FAIL | 0/10 synchronized; 0 seeds with jumps at both levels |
| R-H7 (fixed control replicates) | PASS | 5/10 genuine; seed 21 reproduces exactly (L3 k=5) |
| R-H8 (comparison: earlier / later / not at all) | FAIL | Median 6 vs 6 — identical distributions |
| R-L1 (two-stage merge, as a rate) | FAIL | 0/10 locking-first; 4/10 have both, all coincident |
| R-L2 (locking stage agrees across wirings) | PASS | 10/10 seeds agree |
| R-FLUKE (seed 21 is not a fluke) | PASS | 4/7 fresh seeds genuine (bar ≥ 2/7) |

## What the toy says, in one paragraph

Seed 21 was not a fluke: at 10 seeds the genuine-merge rate in
superposition-no-fan-out is 5/10 — higher than v0.3.0's 1/3 —
with 4 of 7 fresh seeds genuine, and the fixed control
replicates at the same 5/10 with seed 21's merge reproducing
exactly. But the comparison the experiment was built to run
comes out as a perfect tie: the two wirings produce the same
genuine merges in the same seeds at the same stages (median 6
vs 6, distributions identical), the locking stages agree in
10/10 seeds, and the only difference in the whole run is which
level jumps in seed 21. The merge is a property of the seed's
drift and the zip order, not of the within-level wiring.
Synchronization is still unanswered for the fourth time running
— and this run shows why it cannot be answered in this design:
every jump is at L2 and L3 never jumps, so there is nothing to
synchronize. The strong two-stage form appears nowhere (0/10
locking-first), and seed 31 breaks the v0.3.0 pattern by
merging genuinely with no sustained locking at all. The eureka,
in this toy, is a within-level L2 half-merge riding a
seed-set drift locking, visible to neither wiring.

## Proposed next experiment

**L3 per-edge measurement (resolution test).** Rerun the two
main cells with L3 measured per added edge instead of per
stage of 4 edges — 96 stages of 1 L3 edge (L2 unchanged at 24
stages of 1 edge), same ticks, same sustained-jump and
genuine-merge definitions applied per edge-count, same seeds
(the frozen 10), same bars re-framed per edge-count. If L3
sustained jumps appear at a rate comparable to L2's, the L3
silence was a stage-resolution artifact and synchronization
(R-H6) becomes testable for the first time; if L3 stays silent
at per-edge resolution, the asymmetry is real and needs a
different explanation. Needs its own prereg, because it
changes what a "stage" means. A second, larger idea for later,
unchanged from v0.3.0: a cell with WEAK cross-level coupling
(a few cross-level edges at low κ, or a shared frame
component), so the merge can be a real coupling-driven event
rather than a drift coincidence.
