# Empirical Results — Tier-R relaxed gates

Author: Shehzad Ahmed, Dhaka, 16 December 2026. Registrations:
`PREREGISTRATION_RELAXED_GATES.md` (owner option-3 decision,
2026-12-16). Tier-R verdicts state only whether a pinned deposit
reproduces its named adjacent quantity at published size; no
organ-benefit or prediction claim is made from any Tier-R run.

## W-R (Watcher adjacent) — REPRODUCTION PASS

Run 49690855405 (success; in-run script hash matches frozen
`035d6008…`, eoir-data commit `626dec7`; evidence commit
`7758fd2`). Deposit: GitLab `MEKlab/growth-sos-msb-2021` @
`53b99e6…`, archive SHA-256 recorded in-run
(`567b3458ebea46da…`); per-file hashes of all used CSVs are in
the results JSON. Inventory: 17 experiments (WT 8, 2pal 9;
3 repeats per 2pal×medium), 3,121 kept lineages, 0 skipped.
Authors' excluded repeats were not present in the deposit.

First-crossing switching rates α (thr 5, 2pal, events/exposure-h):
Gly 0.0145 (190 events / 13,076 h), Glu 0.0209 (285 / 13,655 h),
Gluaa 0.0300 (202 / 6,731 h). Registered criterion met: ordering
Gluaa > Glu > Gly with repeat-cluster bootstrap (10,000)
Gluaa−Gly diff 95% CI [+0.0127, +0.0220] excluding 0 (adjacent
diffs also positive: Gluaa−Glu [+0.0024, +0.0161],
Glu−Gly [+0.0018, +0.0142]). WT specificity control α ≈
0.0015–0.0022 across media (~10× below 2pal). Threshold sweep
10/15/20 preserves the ordering at every level.

Reading, bounded as registered: the deposited author-tracked
matrices support the paper's growth-ordered SOS switching-rate
pattern under independent re-processing (own smoothing/
alignment/filters, no author .mat outputs used). This validates
a pinnable lineage-adjacent substrate only. Latency to *acute*
damage events, repair outcomes, and independently re-tracked
lineage recovery (179 GB raw images) remain unmeasured; the
original Watcher gate stays closed.

## S-R (Skin adjacent) — BRIDGE FAILURE (no verdict licensed)

Run 49692977320 (success as a run; in-run PDF hash matches the
Amendment-A1 pin `53b3b50f…`, script `b875d43d…`; evidence commit
`d16a6b7`). Double extraction (vector vs raster, tolerance
±0.02) **failed on the red (Keio 1) bars**: |raster−vector| =
1.51 (acrB red) and 0.82 (tolC red), while blue agreed
(0.006/0.005). Per the registered rule, disagreement beyond
tolerance = bridge failure with **no criterion verdict** — the
raster means printed by the run (tolC 1.88, acrB 2.67) are
recorded in evidence but are **not** claimed as reproduction,
because one or both red extractions misidentified the bars.
Panel-b (+PAβN) extraction also misassigned bands (identical
blue midpoints for acrB/tolC) and is void descriptively.

Root-cause hypothesis (not verified by re-peeking at this
figure): vector bars appear segmented into multiple strokes, so
"widest single stroke" ≠ bar; and the ±3 pt band-centre grouping
tolerance exceeds half the 5.9 pt row spacing, admitting
neighbour-row strokes. A corrected protocol (stroke-union
endpoints per band, grouping by band overlap) may only be
registered fresh — on the pre-designated secondary substrate
(Wang-Kan et al. 2021 Fig. S3 Hoechst accumulation, acrB mutants)
as S-R2, with this failure disclosed in its registration.
Fixing and re-running the same Fig. S2 extraction now that its
values have been seen would be a post-hoc rescue and is not done.

## S-R2 (Skin adjacent, corrected protocol) — REPRODUCTION PASS

Run 49695463644 (success; TIF hash matches pin `4bfd9ec7…`,
script `c79dc865…` v4; evidence commit `fbaf28a`). Three prior
S-R2 dispatches ended in tick-calibration errors with no
estimates computed (Amendments A2–A4 disclose each). Final
extraction: ΔacrB mean-line fold-change **0.4696** (criterion
> +0.25 ✓), WT line −0.0214 (≈0 sanity ✓), D408A line 0.8569
(descriptive). Double-extraction agreement (mean line vs
replicate-point mean): ΔacrB 0.0152, WT 0.0198 — both ≤0.05 ✓.
The deposited graphical summary reproduces at published size:
efflux-deficient (ΔacrB) Hoechst accumulation ≈ +0.47 fold over
WT. Bounded reading as registered: endpoint accumulation
adjacency only — no influx-rate or paired-trace claim; the
original Skin gate stays closed.

## B-R (Brake adjacent) — BRIDGE FAILURE (no ratio computed)

Run 49697600364 (PNG pin `e8db100c…` matched; script
`9cf4d96e…`; evidence commit `df8a2de`). Calibration was exact
(7 y-ticks, 6 x-majors at regular spacing) and A/B agreement
perfect (fraction within tolerance 1.0), but only 63 symbols
were detected and removal tracks = 3 ≠ 4, so the run stopped
before pairing: **no median ratio exists and none is claimed**.
Structural post-check (counts only) showed real-figure symbols
are r≈4 px (63 filled / 54 open template peaks) vs the r5
templates used — template scale mismatch.

## B-R2 (corrected detector, single rerun) — REPRODUCTION FAIL; B-R line closed

Run 49698774815 (success as a run; PNG pin matched; script
`e35ef1c7…`; evidence commit `0a1ca91`). Calibration exact,
agreement perfect (fraction 1.0), tracks 4/4 both classes,
86 symbols detected. But pairing recovered only **2 matched
pairs** (both ambient rank 2 ≈ 0.5 mM, Δc ≈ 0.5–1 mM), with
ratios 1.335 and 1.361 — median **1.348**, against the
registered criterion median < 1 (and below the ≥4-pair
completeness requirement in the frozen code). Verdict: **FAIL**
at the registered Tier-R criterion. Per Amendment B-R2's
one-rerun rule, the B-R line is now **closed**: no third attempt,
no re-operationalization after seeing the outcome. Bounded
reading: this records that our frozen matched-pair
operationalization of the paper's asymmetry claim does not
reproduce from the published Fig. 1 symbols at the recovered
pairs (thin evidence, n=2 — reported as failure of the Tier-R
reproduction, not as evidence against the paper's model-based
claim, which concerns initial-response amplitudes relative to
the static model, a different quantity). The Brake prediction
gate remains closed as before.

Tier-R programme complete: W-R PASS, S-R bridge failure,
S-R2 PASS, B-R bridge failure, B-R2 reproduction failure.
Original gates (full checklists) remain closed throughout.
