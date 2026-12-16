# Preregistration — Tier-R relaxed-gate registrations (owner decision 2026-12-16)

Owner decision (2026-12-16): option 3 — relax the blocked-gate
standards under new registrations naming adjacent quantities.
Original checklists in `MECHANISM_EXPANSION.md` §3 remain the
confirmatory standard and are **not** retroactively met by any
Tier-R run. Each Tier-R study below is a reproduction/bridge:
it verifies a pinned deposit supports the named adjacent quantity
at its published size, with frozen processing. Scripts for each
study are SHA-256-frozen before that study's outcome run (per-gate
trigger, below); no Tier-R outcome has been computed at this
freeze. Websearch note: built-in search was credit-exhausted
(HTTP 402); deposits below were located via Firecrawl search and
verified at primary sources (PMC full text, BioImage Archive API,
GitLab API) on 2026-12-16.

## W-R — Watcher adjacent: author-tracked SOS first-crossing rates

**Substrate (verified bridge, counts/structure only):**
Jaramillo-Riveri et al. 2022 (Mol Syst Biol 18:e10441, PMC9136515;
CC BY 4.0). Deposit: GitLab `MEKlab/growth-sos-msb-2021` pinned at
commit `53b99e672a8aede3ac3f34389d7f71b62875f9a0` (2022-05-27),
`mmc_segmentation-and-lineage-data/Data tables/{WT,2pal}/<date>_<media>_Analysis_tables/`
per-experiment CSV matrices (`*_gfpmat_scaled`, `*_lengthmats`,
`*_divframemats`, `*_mchmats`, `*_areamats`, `interval = N min.txt`).
Bridge sample: one 2pal/Gluaa GFP matrix = 171 lineage-rows ×
139 frames, 167,722 bytes. Raw images (BioImage Archive
S-BSST833; MotherMachine_Timelapse.zip 179 GB) are **not** used.

**Adjacent quantity (named):** first-crossing time to high-SOS
state per *author-tracked* (BACMMAN) mother-machine lineage, and
the exponential switching rate α per growth medium — not
independently re-tracked latency, and no repair-outcome claim.

Script (frozen 2026-12-16): `eoir-data/scripts/watcher_tierr.py`
SHA-256 `035d60086f2a284c1fbd4fd5182c676fb03dfaf5817ab0d45686898d36ac36c0`
(commit `626dec7`); workflow `eoir-watcher-r.yml` downloads the
pinned-commit archive in-run (archive hash recorded, not asserted
— GitLab archives regenerate; per-file SHA-256 of every used CSV
is recorded by the script), extracts only the Data-tables subtree,
and gates on a synthetic self-test (planted ordering recovered,
WT events = 0; passed locally).

**Frozen processing (from authors' `mmc_postanalysis` semantics):**
rows = lineages; valid entries = finite values of the length
matrix row (authors' `getvalids`); time = frame × interval/60 h;
GFP smoothed with 5-point moving average (authors' mmc6);
primary threshold 5.0 on `gfpmat_scaled` (authors' primary),
sweep 5–20 secondary; lineages starting below threshold only;
minimal filters frozen here (≥10 valid frames; no author
mmc2/mmc4 discards re-applied — stated divergence); excluded
repeats per authors' `mmc0_aux.m` rmvsets {Gly_20191222,
Gluaa_20191101} if present.

**Estimand/criterion (reproduction):** α (events/exposure-hour,
first crossing) for 2pal at thr 5 ordered **Gluaa > Glu > Gly**
(day/repeat-pooled, repeat-cluster bootstrap CI reported);
WT strain as specificity control (α near zero). Pass = ordering
holds with pooled-α CI separation Gluaa>Gly. Sweep ordering
reported descriptively. **Limits:** author segmentation/tracking
taken as given; scaled-GFP units as deposited; chronic
replication-dependent damage (2pal), not acute event latency.

## S-R — Skin adjacent: published relative-accumulation ratios

**Substrate:** Holden et al. 2023 (Microbiology 169:001296,
PMC10197877, CC BY): resazurin accumulation AUC (60 min, ≥3
biological replicates, ±PAβN) for Keio single-gene deletions vs
WT (Fig. 3; supplement Fig. S2). No raw traces deposited
(ArrayExpress E-MTAB-12353 covers only the TraDIS sequences).
Secondary cross-check substrate: Wang-Kan et al. 2021 (mBio)
Fig. S3 Hoechst-accumulation/supplement — bridge-gated (below).

**Amendment A1 (2026-12-16, bridge-driven, pre-extraction):**
bridge inspection found ΔtolC is **absent from Fig. 3a**
(*E. coli* panel) but **present in supplement Fig. S2a**
(untreated *E. coli*, row 7 of 50; ΔacrB row 2) — same paper,
assay, and mutant series. S-R substrate is therefore Fig. S2a
(untreated) with Fig. S2b (+PAβN) descriptive. The original
"tolC in Fig. 3a else void" trigger is superseded by this
amendment, recorded before any quantitative extraction.
Operational extraction target (frozen): per Keio copy, the
**midpoint of the plotted 95% CI bar** in ratio units (the
plotted summary the paper's asterisks/CIs refer to; replicate
dots are not the target). Double extraction: (A) vector-path
geometry from the supplement PDF (page is vector; 0 raster
images), (B) independent raster pixel measurement at 300 dpi;
agreement tolerance ±0.02 ratio units on the tolC and acrB
midpoints (each Keio copy); disagreement beyond tolerance =
bridge failure, no verdict. PDF pin: supplement
`mic-169-1296-s001.pdf` SHA-256
`53b3b50fadd4c241a981a02ce61e0801e1cea9ca21a0e67be96072c4b21fb8fa`
(17 pp.; Fig. S2 on p. 11); EuropePMC zip hash recorded in-run.
Script (frozen 2026-12-16):
`eoir-data/scripts/skin_tierr.py` SHA-256
`b875d43de8ededbbaf2c73fc53f1c186d0919b521761f14a290a880de8e04dea`
(commit `5b0d185`); geometry debug on the real PDF (structure
only, midpoints stripped) validated before freezing: panels a/b
50 row bands each, 7 tick clusters, fit residuals ≤0.012,
dashed-line ratio-1 checks 1.016/1.014.

**Adjacent quantity (named):** published *relative accumulation
ratio* (mutant/WT AUC, pooled replicates) — net accumulation
disadvantage, **not** influx rate, not paired traces, no
cell-size normalisation available.

**Bridge trigger (must pass before any S-R run):** figure-value
extraction protocol frozen in the S-R script (vector-path
extraction if the supplement PDF is vector; else raster point
extraction performed twice independently, agreement tolerance
±0.02 ratio units on the tolC/acrB points, both extractions
logged). Bridge must confirm a **tolC** deletion point is plotted
in Fig. 3a; if absent, S-R fails its bridge and is void (no
silent substitution).

**Estimand/criterion (reproduction):** tolC and acrB relative
accumulation without PAβN > 1.5 (efflux-deficient disadvantage
at published size); PAβN attenuation reported descriptively.
**Limits:** pooled replicates as published; dye-accumulation
adjacency only — Skin paired-trace gate remains closed.

## B-R — Brake adjacent: published FRET adaptation asymmetry

**Substrate:** Clausznitzer et al. 2010 (PLoS Comput Biol 6:
e1000784, PMC2873904, CC BY): in-vivo FRET (Sourjik–Berg data)
dose-response amplitudes (Fig. 1: ambient MeAsp 0/0.1/0.5/2 mM,
addition & removal) and adaptation time courses (Figs. 2–3).
No raw-trace deposit (supplement = Text S1 PDF).

**Adjacent quantity (named):** published mean initial response
amplitudes to addition vs removal steps — adaptation *asymmetry*
at matched step sizes. No downstream recovery outcome exists in
this deposit; the Brake *prediction* gate remains closed.

**Bridge trigger:** Fig. 1 symbol digitization (double
extraction, tolerance ±5% of full-scale amplitude, logged);
bridge must recover the four ambient curves' addition/removal
arms as plotted.

**Operationalization (frozen 2026-12-16, pre-extraction):**
substrate image = PLOS `type=large` PNG of Fig. 1
(971×770, SHA-256 `e8db100cc5accbc49bfa4c78d4864d564714057b736a09de5db9307e69388358`;
the 485-px EuropePMC web jpg is not used). Symbols: open circles
= addition, filled discs = removal (inset-panel symbols excluded
by rectangle). Calibration: y-axis inside tick marks (7 ticks,
0–3) and x-axis decade major ticks (10⁻⁴…10¹) by regular-spacing
selection; linear (y) and log-linear (x) fits. Curves: 4 addition
and 4 removal tracks by nearest-neighbour chaining in
(log Δc, activity); ambient rank assigned by track ordering at
Δc = 0.1 mM (addition: descending activity = ambient
0/0.1/0.5/2 mM; removal: ascending). Matched pairs (ambient
0.5 and 2 mM only): removal symbol with Δc ≥ 0.1 mM paired to
nearest same-rank addition symbol within 0.15 dex; ratio
r = (1 − A_rem)/(A_add − 1) when A_add > 1.05 and A_rem < 0.95.
**Criterion (unchanged):** median r < 1. Double extraction:
(A) disc/ring template matching; (B) independent darkness-weighted
centroid refinement in a window around each A centre (estimator
variant, same pixels — stated). Agreement gate: ≥90% of symbols
within ±0.15 activity units and ±0.10 dex; median |Δactivity|
reported. Failure of calibration (≠7 y-ticks or ≠6 x-majors) or
agreement = bridge failure, no verdict.
Script (frozen 2026-12-16):
`eoir-data/scripts/brake_tierr.py` SHA-256
`9cf4d96ec6202d8f35f6226100b83f2a039eebbe9c0c191f23c404738398c10d`
(commit `6a24282`); synthetic self-test passed (planted median
ratio ≈0.52 recovered as 0.520, agreement fraction 1.0).

**Amendment B-R2 (2026-12-16, single corrected rerun):** B-R
failed its bridge (removal tracks = 3; no ratio computed —
`EMPIRICAL_RESULTS_TIER_R.md`). Structural template-scale scan
of the substrate (peak counts only) shows real symbols are
r≈4 px, not r5. B-R2 changes detector templates to r4
(disc d²≤16, ring 6≤d²≤25) and the synthetic self-test to
native-scale symbols with a supersampled-antialiasing variant
(both must pass: tracks 4/4, median ratio in (0.15, 1)).
Everything else (calibration, pairing, criterion, substrate,
tolerances) unchanged. One rerun; failure again closes B-R.
Script SHA-256
`e35ef1c766be0abc423fea990e2563fb6e82eebd9dfc4607b988307dd25f357c`
(commit `f302650`).

**Estimand/criterion (reproduction):** at ambient ≥0.5 mM,
removal amplitude at matched |ΔMeAsp| < addition amplitude
(paper's asymmetry, quantified as median removal/addition ratio
< 1 across matched steps ≥0.1 mM). **Limits:** population-mean
curves from 2002-era FRET; gain/delay refit beyond digitization
tolerance is not claimed.

## S-R2 — Skin adjacent, second substrate (registered 2026-12-16, pre-extraction)

S-R on Holden Fig. S2 failed its bridge (red-channel extraction
disagreement; see `EMPIRICAL_RESULTS_TIER_R.md`). S-R2 is a fresh
registration on the pre-designated secondary substrate with the
corrected protocol frozen *before* any S-R2 extraction. No
re-extraction of Holden Fig. S2 is performed or claimed.

**Substrate:** Wang-Kan et al. 2021 (mBio 12:e00109-21,
PMC8092203), supplement Fig. S3 (`mBio.00109-21-sf003.tif`,
5646×4592, SHA-256
`4bfd9ec7c137d016983d1bfad30866c4098a18255cf7aaa3447fc8b3f71711d0`;
EuropePMC supplementaryFiles zip SHA-256 recorded in-run).
Panel A-right: Hoechst-33342 accumulation fold-change per
replicate point (4/strain) with mean line, strains MG1655 WT
(blue), ΔacrB (green), AcrB D408A (red). Panel A-left:
accumulation time courses (secondary).

**Adjacent quantity (named):** published ΔacrB mean fold-change
line value (efflux-deficient accumulation disadvantage vs WT
centred at 0) — endpoint accumulation adjacency, not influx
rate, not paired traces.

**Corrected double extraction (frozen):** (A) mean-line position:
colour-mask row-profile maximum within each strain column
(line spans ≫ points); (B) replicate-point mean: connected-component
centroids of colour-mask components excluding the wide line
component. Agreement tolerance ±0.05 fold units on ΔacrB and WT.
Calibration: y-axis tick marks (6 ticks, −0.5…2.0) linear fit.
**Criterion:** ΔacrB line fold-change > **+0.25** (half the
published ≈0.47) with A/B agreement passing; WT line ≈ 0
reported as sanity. Panel A-left endpoint (55–60 min median)
green/blue ratio reported descriptively only.
Script (frozen 2026-12-16):
`eoir-data/scripts/skin2_tierr.py` SHA-256
`bb92efe6672854abb76109bb3ea797cb999b0969b08f012d1039dc590e686048`
(commit `0ace330`); synthetic self-test passed (planted ΔacrB
0.47 recovered as 0.4688; agreements ≤0.010).

**Amendment A2 (2026-12-16, engineering fix, pre-results):** the
first S-R2 dispatch (run 49694161933) completed with a
*tick-calibration error and no strain estimates computed*
(delta_acrB = null in evidence): the tick strip caught tick-label
glyphs (32 clusters ≠ 6). Fix, frozen before any S-R2 estimate
exists: tick rows = dark runs *touching* the axis extending left
(label glyphs do not touch it); panel bottom derived from the
lowest tick (−0.5) instead of ambiguous horizontal-line pairing.
New script SHA-256
`8d7ab3e3882cda64cc0367da25051253ce5dfb0ea29932386e767b3475d6526d`
(commit `47b49e5`); synthetic self-test re-passed (0.4688).
Estimand, criterion, and substrate unchanged.

**Amendment A3 (2026-12-16, engineering fix):** the A2 dispatch
(run 49694488606) also ended in tick-calibration error with **no
estimates computed**. Structural diagnosis (counts/geometry only):
the A2 axis finder (column dark-sum) selected the rotated
axis-title text column (x≈3366), not the true y-axis (x≈3716,
12 px continuous run of 1193 px). Fix v3: axis = longest-continuous-
run column cluster in the right panel region; tick clusters via
leftward runs from the true axis left edge (structurally verified
on the real TIF before freezing: exactly 6 tick clusters at
regular 236 px spacing, coincident with the dotted fold-0 line).
New script SHA-256
`04a35f2bd32d2c6d33d7e6a0af045be7b881db4b0b122d7b630ee20d23043332`
(commit `d0fdff3`); synthetic self-test re-passed. Estimand,
criterion, substrate unchanged; both error-only runs disclosed.

**Amendment A4 (2026-12-16, engineering fix):** the A3 dispatch
(run 49694993618) again ended in tick-calibration error with no
estimates: the correct 6 Panel-A ticks were detected plus 2
Panel-B ticks sharing the axis column (8 clusters ≠ 6). Fix v4:
tick search restricted to the matched Panel-A axis segment
(longest dark run in the axis centre column). Structural
pre-verification on the real TIF (ticks only, no estimates):
exactly 6 clusters at 302.5…1483.5 px, fit slope −0.002116
fold/px (= −1/472, matching the regular 236 px/0.5-fold spacing).
New script SHA-256
`c79dc865889c71cc093cfb7740bd402d17aef1fd9a1df364a155b59cb7b83c4c`
(commit `e42eba0`); synthetic self-test re-passed. All three
error-only dispatches disclosed; estimand/criterion unchanged.

## Order and language rules

Run order W-R → S-R → B-R (deposit strength descending). Each
study: script SHA-256 + registration addendum committed before
its run; synthetic self-test gates the outcome computation.
Tier-R verdicts are stated only as "deposit reproduces adjacent
quantity X at published size" or failure thereof — never as
organ-benefit/prediction evidence. Original gates reopen only
on full-checklist deposits or prospective collection.
