# Real Measurement, Better Data: Gate Outcomes and Holdouts Run

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: gate exercise under
REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md, attempted in
family order. A holdout was run only where its gate passed.
Family 1 did not run. Family 2 ran once and its primary failed
at the registered standard. Family 3 organ subfamilies ran;
the Brake bridge passed, and no Brake prediction was run,
because the preregistration registers none until the bridge
passes. Nothing below rescues the withdrawn memory-benefit or
reflexive-feedback claims, or the falsified dwell-by-memory
result.

## Family 1: Contestability (EOIR) — gate failed, holdout not run

Primary re-pull attempted directly on 15 December 2026: the
EOIR FOIA Library page returned HTTP 401 (Akamai) and
fileshare.eoir.justice.gov case-data routes
(`EOIR%20Case%20Data.zip`, `FOIA-TRAC-Report.zip`) returned
HTTP 403 (Cloudflare, body "Your request was blocked."), with
default and browser user agents, HEAD and ranged GET, http
and https; the code-key route returned HTTP 401/403. The
preregistration requires re-pull of the primary archive
before outcomes and does not name an archived-original
alternative, so the gate is recorded failed for outcome
purposes and the Family 1 holdout was not run and remains
unevaluated. Running it under a gate interpretation the
registration did not state cannot be undone; waiting costs
only time.

Mirror reconciliation already in hand: the mirror
(Nason/eoir-database, September 2026 archive dated
2026-10-01) publisher record states the original archive is
4,596,977,100 bytes, SHA-256
a1d0394d31a6b810b81ae91a676adef5d6839ead7ca33c8e3ee38653687a7d2f,
98 members, 174,560,256 rows; 97 tables reconcile exactly
against source record counts, and cases differ only by the
159 invalid UTF-8 source records the importer skipped
(source 12,869,752, stored 12,869,593). Table counts read
directly from the mirror database match the publisher
record: proceedings 16,899,722, appeals 1,585,540, cases
12,869,593, representatives 27,105,444, charges 19,270,794,
applications 16,460,394. The bridge extract is 5,239,370
proceedings (4,171,922 distinct cases) and 554,332 appeals.
Representation, charges and applications exist in the source
with the registered join keys (representatives and
case-level E-28/attorney fields by IDNCASE; charges and
applications by IDNPROCEEDING), but the sample-level extract
and the archived-original hash reconciliation were still in
progress when this note was written, and neither substitutes
for the primary re-pull under the registration as written.
Edition discipline: the primary page now lists October and
November 2026 editions; a newer edition would not reconcile
exactly with the September archive. Next step is obtaining
the primary archive by a route the primary host accepts, or
explicitly accepting the archived-original alternative as
satisfying the gate, then running the conditional holdout
specification once, unchanged. No contestability prediction
claim is made.

## Family 2: Payment contingency (ICRISAT VDSA) — gate passed, primary failed

Gate: the cultivation input module (doi:10.21421/D2/HDEUKU,
Dataverse file 6590, nested SAT input zip) contains 394,815
rows, 748 households, 2009-2014, and merges to 100 percent
of SAT leased-in subplot-season units (LI 1,316, SI 741;
99.9 percent of all 15,177 SAT units), with plot area
matching the cropping module wherever both are recorded.
Cost-sharing itself remains unrecorded: no landlord/tenant
payer field and no contractual share rate (remarks mention
"share" in 12 of 394,815 rows, "landlord" in none), exactly
the named confound. Input margins per acre are lower on
share plots (total input mean Rs 9,071 SI against Rs 13,233
LI and Rs 11,094 owned), consistent with the Marshallian
margin and/or selection; no causal reading is made.
Same-subplot switching is thin: 64 household-plots ever
carry both LI and SI (54 at household-plot-season level),
with 60 LI/SI transitions between consecutive observations.
Village merge: SAT direct match 95.6 percent (the bridge's
9.7 percent unmatched pooled SAT and East; SAT alone is
4.4 percent unmatched), concentrated in 2009 (9.5 percent)
and 2014 (6.1 percent); every household in the compiled
file maps to exactly one village and state, so village is
recoverable for all but 55 of 15,177 units (8 of 2,057
leased-in). Gate passes; East India excluded in advance.

Holdout, run once as registered (villages split once,
stratified by state, seed 20261215; 8 training and 8
held-out villages; 1,796 primary-eligible units, holdout
785 LI and 343 SI; matched-mean reweighting within
year-season strata, holdout effective sample sizes LI 578,
SI 238): the share-by-common-shock interaction on held-out
villages is -0.372 log points per unit shock (cluster SE
0.179, 95 percent CI [-0.796, 0.052]), in the registered
direction, but wild cluster bootstrap p = 0.233 and
Holm-adjusted p = 0.466 at family alpha 0.01. The
training-village interaction is +0.109, the opposite sign.
The companion residual-variance ratio SI/LI is 0.615
(permutation p 0.376, Holm 0.466). The rainfall-proxy
interaction is -0.184 per SD (raw p 0.019, Holm 0.075) with
a wrong-signed rainfall main effect. The owned-plot
specificity arm shows a similar interaction (-0.308, raw
p 0.022, Holm 0.075), so the pattern is not specific to
share payment. Weighted R-squared: full model 0.212,
contract-main-effect competitor 0.209, village-year mean
output alone 0.206. Under the registered falsification rule
the common-shock payment-contingency claim is not supported
in this domain and is closed there as a prediction result;
no secondary sensitivity rescues it (season-rent-only
+0.393, net-of-material-cost -0.564,
village-year-season fixed effects +0.112). The bridge fact
stands separately: share payments covary with realised
output far more than fixed rents. Power was registered in
advance as large interactions only; settling this needs many
more villages or a randomised contract arm, not re-analysis.

## Family 3: Organ quantities — Brake bridge passed, subfamilies run

Brake download, alternate route: the Edinburgh DataShare
deposit (doi:10.7488/ds/2214, item
82d65e34-a1a2-4a8d-9bc7-b72d14b80111) was retrieved through
its DSpace REST bitstream-content route after the landing
and legacy bitstream routes refused this machine. Files
verified against deposit sizes and MD5 checksums:
README.txt 9,932 bytes, fig2_stress_type_expts.json
27,014,075 bytes, fig3_stress_level_expts.json 51,227,456
bytes, figS7_rich_to_rich_expts.json 7,280,122 bytes, all
MD5-matching the deposit record. The Dryad chemotaxis
alternative (doi:10.5061/dryad.nvx0k6dzz) remains
download-blocked (API file download HTTP 401) and was not
needed. Brake bridge, Hog1 nuclear localisation (nucLoc,
median trace, baseline pre-switch): 0.4 M NaCl, 210 cells,
peak gain 0.776 (bootstrap 95 percent CI [0.725, 0.823]) at
7.5 min, adaptation half-time 12.9 min after peak, late
(90-120 min) excess 0.033, 4.3 percent of peak gain.
Controls flat: rich-to-rich gain 0.011 (133 cells),
non-cognate glucose 0.005, oxidative 0.008, each under
2 percent of the cognate gain. Dose response in fig3 is
monotone: peak gain 0.138 at 0.1 M, 0.545 at 0.2 M, 0.677
at 0.3 M, 0.776 at 0.4 M NaCl (183-210 cells per level).
Bridge verdict: PASS. No Brake prediction was run; a passed
bridge enables registering one, it does not retroactively
register it.

Registered subfamilies, Holm 0.01 within each:

- Skin: influx slope ratios to wild type ompF 0.508, ompC
  0.417, kch 0.328 (498 cells), all Holm-significant. The
  efflux-deletion negative control tolC ratio is 0.839
  (95 percent CI [0.764, 0.968]): it departs from one, so
  the strict near-one control reading fails, but its
  departure is smaller than the porin effects, which is the
  registered falsification comparison. Reported as such,
  not as a clean control.
- Spotlight: median pairwise allocation L1 distance between
  conditions 0.299 across 2,347 proteins and 11 conditions,
  against a shuffled protein-label null median of 1.742
  (Holm p 0.003). Translation-block share glucose minus
  acetate is 94.0 mg/g (259.2 against 165.2), Holm p 0.018,
  not significant at 0.01. Condition means only; no
  replicate-reliability claim.
- Watcher: pre-damage control pooled rate 0.011 foci/cell
  (9 foci, 800 cells). Persistence (AUC 0-170 min) differs
  by repair genotype: drecFO, drecO and drecB Holm-
  significant, drecF and drecJ not. Aggregated 10-min
  slices only; no fine per-cell latency claimed.
- Memory: re-induction T50 rises with glucose gap (median
  0.47 h at 6 h gap to 1.14-1.20 h at 20-24 h; Spearman
  rho 0.894, Holm p 0.0024; slope 0.040 h per gap hour,
  Holm p 0.0024), against never-primed median T50 1.31 h
  (short-gap against control Holm p 0.019, not significant
  at 0.01). Unit is experiment-phase. This measures dwell
  in this system only and does not rescue the withdrawn
  integrated memory-benefit claim.

## Programme-level reading

One family could not run because its primary source refused
this machine; that is a measurement-access failure, assigned
to measurement, not reinterpreted. One family ran and
failed at its registered standard, with the no-contract arm
matching the effect size. The organ quantities are now all
directly measured, including Brake, and the subfamily
results are mixed at family alpha 0.01 with controls
reported beside primaries. The programme-level term is
unchanged: if forced-mapping predictions fail at the
hand-mapped rate across domains, the architecture claim is
withdrawn to "sufficient design pattern". Better measurement
raised the standard; these results are what meeting it
currently looks like.
