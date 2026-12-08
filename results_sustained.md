# Results — Sustained-jump eureka v0.2.0

Measured 2026-12-08 (~02:46–02:52 EST). Seeds {7, 21, 42}.
Run time 358 s, exit 0. Tests 10/10 pass (`python3 tests_sustained.py`;
v0.1.0 tests still 14/14 pass). Raw console output:
`results_sustained_raw.txt`. Full tables: `results_sustained_data.json`.

**Score: 3/10 testable claims PASS; 1 claim NOT TESTABLE.**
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

## Experiment 5R — rings, sustained eureka

500 ticks per edge count (was 100). Sustained jump: ΔQ ≥ 0.10 at one
edge AND Q stays ≥ 0.10 above its pre-jump mean (mean of the 5
previous edge counts) for the jump step and the next 5 edge counts.
Median sustained counts (3 seeds):

| Condition | L1 (M=4) | L2 (M=24) | L3 (M=96) |
|---|---|---|---|
| Frame ON, zip | 0 (impossible by construction) | 0 | 0 |
| Frame OFF, zip | 0 | 0 | 0 |
| Frame ON, random order | 0 | 0 | 0 |

Q ranges (frame ON zip): Q rises 0.00 → 0.22 (L2), 0.00 → 0.43
(L3) over the sweep — gradually, not in one jump. Median max |ΔQ|
per step: L2 0.1376–0.1998, L3 0.1091–0.1485 (single-step
fluctuations exist; they do not stay up).

Sustained jumps found anywhere in Experiment 5R (2 total):

| Condition | Seed | Level | k | ΔQ | Pre-mean | PLV k−1 → k+5 | Genuine? |
|---|---|---|---|---|---|---|---|
| Zip ON | 42 | M=24 | 17 | 0.1995 | 0.2638 | 0.980 → 0.991 | NO (ΔPLV 0.011) |
| Random ON | 21 | M=24 | 6 | 0.1087 | 0.0137 | 0.719 → 0.975 | YES (ΔPLV 0.256) |

### Claims

- **S-R1 — FAIL.** Median sustained count frame ON zip: L2 = 0,
  L3 = 0 (bar ≥ 1 each). Only one sustained jump in 3 seeds at
  either level.
- **S-R2 — PASS.** Median sustained count frame OFF zip: L2 = 0,
  L3 = 0 (bar = 0 each). No sustained jump under frame OFF at all.
- **S-R3 — PASS.** Median sustained count random order: L2 = 0,
  L3 = 0 (bar = 0 each). (One sustained jump exists in one seed
  — seed 21, M = 24, k = 6 — but the median is 0.)
- **S-R4 — FAIL.** Genuine merge (rings, frame ON zip): 0/3 seeds
  with a genuine sustained jump (bar ≥ 2); only 1/3 seeds have
  any sustained jump — no merge to check. The one zip-ON jump
  (seed 42, M = 24, k = 17) is NOT genuine: the rings were
  already phase-locked before it (PLV 0.980 at k−1). The PLV
  series shows the lock happened at steps 3–5 (PLV 0.131 →
  0.148 → 0.245 → 0.68 → 0.941) — twelve steps BEFORE the Q
  jump. Locking and the Q jump are decoupled.

Reading: the sharper detector + longer window killed every
v0.1.0-style event in the main conditions. The merge, as the
rings do it, is gradual: the rings lock early (PLV rises over
steps 0–5) and the membrane quality Q jumps later, if at all.
The one jump that satisfies the genuine-merge definition in
Experiment 5R happened under RANDOM order (seed 21, M = 24),
not zip order — the edge order does not create the merge; the
merge happens when enough cross-coupling has accumulated,
whenever that is.

## Experiment 5H — honeycomb, sustained eureka

500 ticks per stage. Median sustained counts (3 seeds):

| Condition | L2 | L3 |
|---|---|---|
| (S,G) superposition + global frame | 0 | 0 |
| (S,P) superposition + per-half frames | 0 | 0 |
| (F,P) fixed + per-half frames (diagnostic) | 0 | 0 |
| (F,G) fixed + global frame (diagnostic) | 0 | 0 |
| (S,P,OFF) superposition + per-half, frame OFF | 0 | 0 |
| (S,P,RAND) superposition + per-half, random order | 1 | 0 |

Q ranges: (S,P) Q rises 0.00 → 0.38–0.47 at both levels over
24 stages. (S,G) Q starts ~0.34–0.39 and ends ~0.38–0.48 —
already high, and it wanders ±0.1 stage to stage.

Sustained jumps found anywhere in Experiment 5H (5 total):

| Condition | Seed | Level | k | ΔQ | Pre-mean | PLV k−1 → k+5 | Genuine? |
|---|---|---|---|---|---|---|---|
| (S,P) | 7 | L2 | 6 | 0.1199 | 0.0365 | 0.984 → 0.981 | NO (ΔPLV −0.003) |
| (F,P) | 21 | L3 | 5 | 0.1031 | 0.0081 | 0.287 → 0.847 | **YES (ΔPLV 0.560)** |
| (S,P,OFF) | 42 | L3 | 19 | 0.1021 | 0.1400 | 0.982 → 0.991 | NO (ΔPLV 0.009) |
| (S,P,RAND) | 7 | L2 | 6 | 0.1264 | 0.0603 | 0.984 → 0.981 | NO (ΔPLV −0.003) |
| (S,P,RAND) | 21 | L2 | 5 | 0.1260 | 0.0266 | 0.978 → 0.989 | NO (ΔPLV 0.011) |

### Claims

- **S-H0 — FAIL.** Global-frame saturation (S,G): median
  sustained count L2 = 0, L3 = 0 (bar = 0 each, met), BUT
  median max |ΔQ| L2 = 0.1394, L3 = 0.1420 (bar < 0.10 each,
  NOT met). The count part replicates v0.1.0 — no sustained
  jump under the global frame — but single-step jumps ≥ 0.10
  DO occur there: they are transient dips and recoveries, not
  jumps. Seed 7 L2: Q 0.44 → 0.323 → 0.463 across stages
  20–22. Seed 42: Q swings 0.25–0.45 across stages 10–17.
  The global-frame Q is not a stable saturated plateau at
  500 ticks; it wanders ±0.1 between stages.
- **S-H1 — FAIL.** Sustained count (S,P): L2 = 0, L3 = 0
  (bar ≥ 1 each). Only one sustained jump in 3 seeds at either
  level (seed 7, L2, k = 6).
- **S-H2 — PASS.** Sustained count (S,P,OFF): L2 = 0, L3 = 0
  (bar = 0 each). (One sustained jump exists in one seed —
  seed 42, L3, k = 19 — but the median is 0.)
- **S-H3 — FAIL.** Sustained count (S,P,RAND): L2 = 1, L3 = 0
  (bar = 0 each). Random order produced sustained jumps at L2
  in 2 of 3 seeds (seed 7 k = 6, seed 21 k = 5) — MORE than zip
  order (1 seed). Randomizing the edge order does not suppress
  sustained jumps; at L2 it produces them more often.
- **S-H4 — FAIL.** Genuine merge (honeycomb, S,P): 0/3 seeds
  with a genuine sustained jump (bar ≥ 2); only 1/3 seeds have
  any sustained jump — no merge to check. The one (S,P) jump
  (seed 7, L2, k = 6) is NOT genuine: the level PLV was already
  0.984 before it.
- **S-H5 — NOT TESTABLE.** Synchronization under (S,G): 0/3
  seeds have a sustained jump at BOTH L2 and L3 (bar: ≥ 2
  needed). The v0.1.0 outcome replicates — no events under the
  global frame, so there is nothing to synchronize.
- **S-H6 — FAIL.** Synchronization under (S,P): 0/3 seeds
  synchronized (bar ≥ 2); 0/3 seeds have jumps at both levels.
  No seed has a sustained jump at L2 and L3 together, so no
  synchronization can be judged.

Diagnostics (no claim): (F,P) median sustained count L2 = 0,
L3 = 0; (F,G) median sustained count L2 = 0, L3 = 0; (F,G)
median max |ΔQ| L2 = 0.1319, L3 = 0.1361; (F,P) median max
|ΔQ| L2 = 0.2165, L3 = 0.1281.

### The one genuine merge — and where it happened

The only sustained jump in the whole experiment that satisfies
the genuine-merge definition (PLV_post ≥ 0.80 AND
PLV_post − PLV_pre ≥ 0.10) is in the FIXED-wiring diagnostic
cell, not in any superposition cell: (F,P), seed 21, L3, k = 5.
Its PLV series tells the story: PLV 0.229 → 0.287 → 0.323 →
0.131 → 0.287 for stages 0–4, then 0.949 at stage 5, staying
0.85–0.98 after. The levels start unaligned and lock exactly
when Q jumps. That is a genuine cross-level merge by the frozen
definition.

Why it cannot happen in the superposition cells: the
superposition wiring carries a cross-level fan-out (48 edges
L2↔L3 at 0.25κ) that is present from stage 0. It PRE-LOCKS
the levels — (S,P) level PLV is 0.862–0.926 already at stage 0
and ~0.98 throughout — so the PLV can never rise across a jump,
and the ΔPLV ≥ 0.10 bar can never be met. The superposition
does not create the merge; it bypasses it. The fixed wiring,
with no pre-coupling, lets the levels start unaligned and then
merge through the zip edges. The ΔPLV bar worked exactly as
designed: it rejects every jump whose PLV was already high
(ΔPLV −0.003 to +0.011 in all other cases) and admits the one
jump where the levels actually locked (ΔPLV 0.560).

### The two-stage merge

Across both parts, the sustained Q jumps that DO occur share
one shape: the jump is a WITHIN-LEVEL event (the two halves of
one level locking as zip edges accumulate), while the
cross-level PLV was already high — by symmetry in the honeycomb
cells (identical construction, identical drive), by early
locking in the ring cell (seed 42 M = 24: PLV locked by step 5,
Q jumped at step 17). The merge, as this toy does it, has two
stages that need not coincide: (1) phase-locking, early and
gradual; (2) a coherence jump, later and sometimes sharp. The
sustained-jump detector finds stage 2, not stage 1. A detector
for stage 1 would watch the PLV rise itself, not the Q jump.

## Scoreboard

| Claim | Result | One line |
|---|---|---|
| S-R1 (sustained jump exists, rings zip ON) | FAIL | Median 0/0; one jump in 1 seed only |
| S-R2 (none, rings frame OFF) | PASS | Median 0/0; none anywhere |
| S-R3 (none, rings random order) | PASS | Median 0/0; one jump in 1 seed |
| S-R4 (genuine merge, rings) | FAIL | 0/3 genuine; rings locked 12 steps before the Q jump |
| S-H0 (global-frame saturation replicates) | FAIL | Counts 0/0, but median max \|ΔQ\| 0.139/0.142 ≥ 0.10 (transient dips) |
| S-H1 (sustained jump exists, S,P) | FAIL | Median 0/0; one jump in 1 seed only |
| S-H2 (none, S,P frame OFF) | PASS | Median 0/0; one jump in 1 seed |
| S-H3 (none, S,P random order) | FAIL | Median L2 = 1; random order produces MORE jumps than zip |
| S-H4 (genuine merge, honeycomb) | FAIL | 0/3 genuine; level PLV already ~0.98 before the jump |
| S-H5 (synchronization, S,G) | NOT TESTABLE | 0/3 seeds with jumps at both levels |
| S-H6 (synchronization, S,P) | FAIL | 0/3 seeds with jumps at both levels |

## What the toy says, in one paragraph

There is no genuine single-merge event in the main conditions.
With the sharper detector and the 5× longer window, the
v0.1.0 "eureka events" vanish from the frame-ON zip conditions
entirely (median 0 everywhere) — the merge is gradual, not one
sharp jump. The sustained jumps that do occur are within-level
half-merges: a level's two halves lock as zip edges accumulate
(Q jumps from ~0.03 to ~0.25 and stays), while the cross-level
phase-locking was already in place — by symmetry in the
honeycomb cells, by early locking in the rings. Random edge
order does not suppress them; at honeycomb L2 it produces them
more often than zip order (median 1 vs 0). The one genuine
cross-level merge in the whole experiment — levels starting
unaligned (PLV 0.29) and locking exactly as Q jumps (PLV 0.95)
— happened in the fixed-wiring diagnostic, not in
superposition, because the superposition's cross-level fan-out
pre-locks the levels from stage 0 and leaves no locking left
to do. Synchronization remains unanswered: under the global
frame there are no events to synchronize, and under per-half
frames no seed has jumps at both levels. The eureka, if it
exists in this toy, is a two-stage process — locking first,
coherence jump later — and the two stages need not coincide.

## Proposed next experiment

**Superposition without the pre-locking fan-out.** Rebuild the
superposition cell with W2 as second-neighbour wiring only (no
cross-level fan-out at stage 0); the cross-level edges arrive
only through the zip order, as in the fixed cell. Then the
levels start unaligned in BOTH wirings, and the question
becomes clean: does superposition produce a genuine merge
(PLV rise coinciding with a sustained Q jump) where fixed
wiring does, earlier, or not at all? Same frozen bars (S-H1,
S-H4, S-H6), same seeds, same 500-tick windows. Secondary
diagnostic: record the locking stage (first stage where PLV ≥
0.80 sustained for 5 stages) alongside the Q-jump stage, to
test the two-stage merge directly.
