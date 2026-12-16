# Prospective Skin protocol — FROZEN (T13)

Status: **FROZEN 2026-12-17 by owner approval** (Shehzad Ahmed).
SHA-256 lock + git timestamp recorded in `TASKS.md` (T13) and
the freeze commit. This file is read-only after freezing:
changes only via dated amendment files, never by editing this
file. No data collected yet; lab run pending partner/access.

## Question

Does efflux deficiency (ΔtolC) increase intracellular
accumulation *rate* relative to WT when strains are measured
**paired, same day, same batch**, after normalising for cell
size/volume — i.e. is the Skin (boundary/efflux) effect a
paired-trace influx/efflux difference, not a pooled endpoint
ratio? (Tier-R S-R2 reproduced a published endpoint fold-change
0.4696; this protocol tests the original gate quantity.)

## Design

- **Strains:** BW25113 WT; ΔtolC (Keio JW5503, verified by
  PCR/sequencing); ΔtolC + plasmid complement (tolC under
  native promoter); ΔacrB as secondary efflux-deficient arm.
- **Assays (same-day paired blocks):**
  1. Hoechst 33342 accumulation time-course (fluorescence
     every 30–60 s for 60 min, 37°C, matched OD600 at start).
  2. Ethidium bromide efflux after glucose energisation
     (de-energised loading, then efflux decay) — separates
     influx from efflux capacity.
- **Replicates:** ≥3 independent biological replicates
  (separate colonies/days), target 5; WT and ΔtolC always
  paired within block/day. Technical triplicates averaged
  within block before analysis (block = analysis unit).
- **Controls per block:** membrane integrity (propidium
  iodide exclusion + NPN uptake), growth/OD matched,
  cell-size/volume distribution per replicate (microscopy
  segmentation or Coulter), no-substrate blanks.
- **Randomisation/blinding:** plate positions randomised per
  block; analyst blinded to strain labels until primary
  endpoint computed (labels held by second person/file).

## Primary estimand (pre-registered at freeze)

Paired block-level log ratio of size-normalised accumulation
AUC (Hoechst, 0–60 min), ΔtolC − WT, averaged over blocks;
95% CI + paired t-test (two-sided α=.05, Holm across the two
substrates). Success criterion (sign + size): mean log ratio
> log(1.5) with CI excluding 0 — mirroring the Tier-R floor
logic at paired-trace level. Secondary: efflux decay rate
ratio; complement rescue (ΔtolC+tolC not different from WT).

## Exclusions (frozen at freeze)

Block excluded if integrity control fails (pre-set PI/NPN
thresholds), contamination, or OD mismatch >10% at start.
No post-hoc outlier removal on endpoints.

## Power sketch

Paired design removes day/batch variance (the S-R failure
mode). With 5 blocks and within-pair SD of log-ratio ≈0.25
(guess — to be replaced by pilot variance at freeze), a
1.5× ratio (log≈0.405) gives t≈3.6 on 4 df — adequate as a
design target; final n set from a 1-block pilot *before*
freezing the confirmatory n (pilot data excluded from test).

## Data/code

Raw plate-reader exports + segmentation outputs hashed at
collection; analysis script SHA-locked before unblinding;
public deposit (Zenodo) with replicate/block IDs on completion.

## Go/no-go

Needs: owner approval of this design, lab access (plate
reader + microscopy/Coulter), strain verification. Estimated
wet-lab time: days, not months — the cheapest of the three
gates. Until frozen: design only, no claims.
