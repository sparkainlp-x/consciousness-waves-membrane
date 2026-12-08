# Results — Superposition without the pre-locking fan-out v0.3.0

Measured 2026-12-08 (~03:00–03:03 EST). Seeds {7, 21, 42}.
Run time ~153 s, exit 0. Tests 9/9 pass (`python3 tests_nofanout.py`;
v0.2.0 tests still 10/10 pass, v0.1.0 tests still 14/14 pass). Raw
console output: `results_nofanout_raw.txt`. Full tables:
`results_nofanout_data.json`.

**Score: 1/9 testable claims PASS; 1 claim NOT TESTABLE.**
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

---

## Experiment 6H — honeycomb, superposition without fan-out

500 ticks per stage. The fan-out removal worked as designed: the
levels start unaligned in (S2,P) — stage-0 level PLV 0.564 / 0.229 /
0.071 across seeds, against 0.862–0.926 in v0.2.0's (S,P). Under the
global frame the PLV is 0.996 at stage 0 in every seed: the frame
pre-locks the levels from the start, the same confound in a
different guise.

Median sustained counts (3 seeds):

| Condition | L2 | L3 |
|---|---|---|
| (S2,P) superposition-no-fanout + per-half frames | 0 | 0 |
| (S2,G) superposition-no-fanout + global frame | 0 | 0 |
| (F,P) fixed + per-half frames | 0 | 0 |
| (F,G) fixed + global frame | 0 | 0 |
| (S2,P,OFF) superposition-no-fanout + per-half, frame OFF | 0 | 1 |
| (S2,P,RAND) superposition-no-fanout + per-half, random order | 1 | 0 |

Q ranges (S2,P): Q rises 0.002–0.011 → 0.34–0.37 (L2) and
0.002–0.011 → 0.37–0.46 (L3) over the 24 stages — gradually, as
in v0.2.0. (S2,G) Q starts 0.33–0.39 and ends 0.38–0.48 —
already high, wandering ±0.1 stage to stage.

Sustained jumps found anywhere in Experiment 6H (6 total):

| Condition | Seed | Level | k | ΔQ | Pre-mean | PLV k−1 → k+5 | Genuine? |
|---|---|---|---|---|---|---|---|
| (S2,P) | 21 | L2 | 5 | 0.1053 | 0.0097 | 0.508 → 0.847 | **YES (ΔPLV 0.339)** |
| (F,P) | 21 | L3 | 5 | 0.1031 | 0.0081 | 0.287 → 0.847 | **YES (ΔPLV 0.560)** |
| (S2,P,OFF) | 21 | L3 | 17 | 0.1199 | — | 0.936 → 0.937 | NO (ΔPLV 0.001) |
| (S2,P,OFF) | 42 | L3 | 19 | 0.1023 | — | 0.951 → 0.981 | NO (ΔPLV 0.030) |
| (S2,P,RAND) | 21 | L2 | 5 | 0.1782 | — | 0.381 → 0.847 | YES by definition (ΔPLV 0.466) |
| (S2,P,RAND) | 42 | L2 | 6 | 0.1184 | — | 0.725 → 0.920 | YES by definition (ΔPLV 0.195) |

(The two (S2,P,RAND) rows satisfy the frozen genuine-merge
definition, but no claim was frozen on random-order genuineness;
they are reported here as observations, not verdicts.)

### Claims

- **N-H0 — FAIL.** Global-frame saturation (S2,G): median
  sustained count L2 = 0, L3 = 0 (bar = 0 each, met), BUT
  median max |ΔQ| L2 = 0.1337, L3 = 0.1408 (bar < 0.10 each,
  NOT met). The count part replicates v0.2.0 — no sustained jump
  under the global frame — but single-step jumps ≥ 0.10 DO occur
  there: they are transient dips and recoveries, not jumps.
  (S2,G) Q wanders ±0.1 stage to stage, as (S,G) did.
- **N-H1 — FAIL.** Sustained count (S2,P): L2 = 0, L3 = 0
  (bar ≥ 1 each). Only one sustained jump in 3 seeds at either
  level (seed 21, L2, k = 5).
- **N-H2 — FAIL.** Sustained count (S2,P,OFF): L2 = 0, L3 = 1
  (bar = 0 each). The frame-OFF control HAS sustained jumps at
  L3 in 2 of 3 seeds (seed 21 k = 17, seed 42 k = 19) — late,
  and NOT genuine (PLV already 0.94–0.95). Removing the frame
  does not suppress sustained jumps; at L3 it produces them.
- **N-H3 — FAIL.** Sustained count (S2,P,RAND): L2 = 1, L3 = 0
  (bar = 0 each). Random order produced sustained jumps at L2
  in 2 of 3 seeds (seed 21 k = 5, seed 42 k = 6) — MORE than zip
  order (1 seed). Randomizing the edge order does not suppress
  sustained jumps; at L2 it produces them more often, exactly
  as in v0.2.0 (S-H3).
- **N-H4 — FAIL.** Genuine merge (superposition-no-fanout, S2,P):
  1/3 seeds with a genuine sustained jump (bar ≥ 2); seeds with
  any sustained jump: 1/3; seed#1 L2 k=5: PLV 0.508 -> 0.847;
  fewer than 2 seeds have any sustained jump — no merge to
  check. The one jump IS genuine by the frozen definition
  (ΔPLV 0.339) — but one seed is not two.
- **N-H5 — NOT TESTABLE.** Synchronization under (S2,G): only
  0/3 seeds have a sustained jump at BOTH L2 and L3 (bar: ≥ 2
  needed). No events under the global frame, so there is nothing
  to synchronize — the v0.1.0/v0.2.0 outcome replicates a third
  time.
- **N-H6 — FAIL.** Synchronization under (S2,P): 0/3 seeds
  synchronized (bar ≥ 2); seeds with jumps at both levels: 0/3;
  no synchronized seeds. The one (S2,P) jump is at L2 only.
- **N-H7 — PASS.** Fixed control replicates (F,P): 1/3 seeds
  with a genuine sustained jump (bar ≥ 1; v0.2.0 showed exactly
  1: seed 21, L3, k = 5); seeds with any sustained jump: 1/3;
  seed#1 L3 k=5: PLV 0.287 -> 0.847. The same seed, level, and
  stage as v0.2.0 — and the regression test proves the Q series
  reproduces v0.2.0 bit-for-bit (see tests_nofanout.py).
- **N-H8 — FAIL ("later-or-equal").** Median first-genuine-jump
  stage (S2,P) = 5 (seeds [(1, 5)]) vs (F,P) = 5 (seeds
  [(1, 5)]) (bar: S2,P strictly earlier). Superposition without
  the fan-out DOES produce a genuine merge — in the same seed,
  at the same stage, as fixed wiring. Not earlier, not later:
  coincident. See the comparison section below.
- **N-L1 — FAIL.** Two-stage merge (S2,P): 0/3 seeds have at
  least one level with locking stage ≥ 3 stages before its first
  sustained jump (bar ≥ 2); fewer than 2 seeds have both a
  locking stage and a jump at any level. The one (S2,P) jump is
  coincident with locking (L* = 5, k* = 5), not after it.

Diagnostics (no claim): (F,G) median sustained count L2 = 0,
L3 = 0; (F,G) median max |ΔQ| L2 = 0.1319, L3 = 0.1361.

### The comparison — superposition does merge, at the same stage

N-H8 is the claim this experiment was built to answer, and its
answer is a precise tie. Both wirings produce exactly one genuine
merge, in the same seed (21), at the same stage (5):

- (S2,P): L2, k = 5, ΔQ = 0.1053, PLV 0.508 → 0.847.
- (F,P): L3, k = 5, ΔQ = 0.1031, PLV 0.287 → 0.847.

The locking event itself is the same drift event in both cells:
the level PLV at stage 5 is 0.950 in (S2,P) and 0.949 in (F,P)
for seed 21, and the PLV series agree closely across wirings
(max |ΔPLV| 0.22 over all stages, seed 21). What the wiring
decides is WHICH level's Q jumps alongside the locking — L2 in
the superposition cell, L3 in the fixed cell — not WHEN the
locking happens. The locking is set by the seed's slow drift:
the two levels' frame phases rotate at similar rates and their
relative phase settles near zero at stage 5 in seed 21,
independently of the within-level wiring. So the fan-out was
masking the merge in v0.2.0 (by pre-locking), but removing it
does not make superposition merge EARLIER — it makes the two
wirings merge at the same time, because the merge's timing was
never the wiring's to decide.

### The locking-stage diagnostic

Locking stage L* (first stage with PLV ≥ 0.80 for 5 consecutive
stages) per cell, by seed (7, 21, 42):

| Cell | L* per seed |
|---|---|
| (S2,P) | 8, 5, 6 |
| (F,P) | 8, 5, 6 |
| (S2,P,RAND) | 8, 5, 6 |
| (S2,G) | 0, 0, 0 |
| (F,G) | 0, 0, 0 |
| (S2,P,OFF) | 9, 11, 16 |

The locking stage is set by the SEED, not by the wiring or the
edge order: (S2,P), (F,P), and (S2,P,RAND) agree on L* in all
3 seeds (8/5/6), even though their PLV series differ in detail
(max |ΔPLV| up to 0.78 between zip and random order in one
seed). The first 5-stage-sustained crossing lands on the same
stage because the crossing is determined by the slow drift of
the levels' relative phase, which is set by the initial
conditions (same seed) and barely moved by the within-level
wiring or the order edges arrive. Under the global frame L* = 0
in every seed — the frame pre-locks the levels from stage 0,
so there is no locking left to observe (the same confound as
the fan-out, in a different guise). Without the frame pull
(S2,P,OFF) locking comes later (9/11/16): the phases wander
more and sustained locking takes longer.

Locking/jump classification per (seed, cell, level) — the full
table is in the run output and `results_nofanout_data.json`.
Summary: "locking only" dominates (30 of 36 pairs); "coincident"
4 pairs — (S2,P) seed 21 L2, (F,P) seed 21 L3, (S2,P,RAND)
seed 21 L2 and seed 42 L2; "locking first" 2 pairs, BOTH in the
frame-OFF control — (S2,P,OFF) seed 21 L3 (L* = 11, k* = 17)
and seed 42 L3 (L* = 16, k* = 19). NO pair anywhere is "jump
first" or "jump only": in every case the locking stage precedes
or coincides with the jump. The two-stage order (locking before
jump) holds in the weak sense everywhere, but the strong form —
locking ≥ 3 stages before the jump — appears only in the
frame-OFF control, not in the main cell (N-L1 FAIL).

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| N-H0 (global-frame saturation replicates) | FAIL | Counts 0/0, but median max \|ΔQ\| 0.134/0.141 ≥ 0.10 (transient dips) |
| N-H1 (sustained jump exists, S2,P) | FAIL | Median 0/0; one jump in 1 seed only |
| N-H2 (none, frame OFF) | FAIL | Median L3 = 1; frame OFF produces jumps at L3 |
| N-H3 (none, random order) | FAIL | Median L2 = 1; random produces MORE jumps than zip |
| N-H4 (genuine merge, S2,P) | FAIL | 1/3 seeds genuine (bar ≥ 2); the one jump IS genuine |
| N-H5 (synchronization, global frame) | NOT TESTABLE | 0/3 seeds with jumps at both levels |
| N-H6 (synchronization, per-half frame) | FAIL | 0/3 seeds with jumps at both levels |
| N-H7 (fixed control replicates) | PASS | 1/3 genuine, seed 21 L3 k=5, exact v0.2.0 reproduction |
| N-H8 (comparison: earlier / later / not at all) | FAIL | Median first-genuine stage 5 vs 5 — coincident, not earlier |
| N-L1 (two-stage merge) | FAIL | 0/3 seeds locking-first in (S2,P); only the frame-OFF control shows it |

## What the toy says, in one paragraph

Removing the fan-out worked exactly as designed — the levels
start unaligned (stage-0 PLV 0.07–0.56, against 0.86–0.93 with
the fan-out) — and superposition without it DOES produce a
genuine merge. But not earlier than fixed wiring: both wirings
produce exactly one genuine merge, in the same seed (21), at the
same stage (5), riding the same drift-locking event, differing
only in which level's Q jumps alongside it (L2 in superposition,
L3 in fixed). The merge's timing was never the wiring's to
decide — the locking stage is set by the seed (8/5/6 identically
across superposition, fixed, and random order), and the global
frame pre-locks from stage 0 just as the fan-out did. Events stay
rare (6 sustained jumps in the whole run, 4 of them genuine by
the frozen definition, 2 of those in the random-order control),
the controls misbehave in both directions again (frame OFF
produces jumps at L3, random order produces them at L2 and
genuinely), and synchronization is still unanswered for the third
time running — there are no events under the global frame and no
seed has jumps at both levels under per-half frames. The eureka,
in this toy, is a within-level half-merge riding a seed-set drift
locking, not a wiring-driven event.

## Proposed next experiment

**10-seed replication of the two main cells.** Rerun ONLY
(S2,P) and (F,P) with 10 seeds (the frozen {7, 21, 42} plus 7
fresh seeds, frozen in the new prereg), same frozen bars (N-H1,
N-H4, N-H6, N-H7, N-H8, N-L1), same 500-tick windows. The
v0.3.0 comparison rests on a single coincident data point
(seed 21, stage 5); 10 seeds turn it into a distribution: does
superposition without the fan-out produce genuine merges at the
same rate and the same stage as fixed wiring, or was seed 21 a
fluke? It also tests whether the locking stage agrees across
wirings in most seeds, and gives synchronization (N-H6) ten
chances to become testable instead of three. Cost is about
two-thirds of this run (~2 min). A second, larger idea for
later: a cell with a WEAK cross-level coupling (a few
cross-level edges at low κ, or a shared frame component), so
the merge can be a real coupling-driven event rather than a
drift coincidence — that needs its own prereg, because it
changes what "merge" means in this toy.
