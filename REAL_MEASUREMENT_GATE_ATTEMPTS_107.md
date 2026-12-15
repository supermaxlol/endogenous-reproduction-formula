# Gate attempts for the next discriminating tests

Shehzad Ahmed, Dhaka, 15 December 2026.

Status: gate attempts only, under the preregistration in
REAL_MEASUREMENT_NEXT_TESTS_PREREGISTRATION.md (commit 4daed23).
No outcome in any family was computed. Every family below is
blocked at its data gate; each blocked primary is excluded from
multiplicity and reported as not run. This is logged attempt 1
of 2 under the preregistration stop rules for Brake, Skin and
Watcher. Labels are unchanged: bridges remain bridges, withdrawn
claims remain withdrawn, and no prediction result is claimed.

## Family A: EOIR contestability — blocked, holdout preserved

The primary FOIA Library page was readable by text fetch on
15 December 2026 and lists EOIR Case Data (October 2026), EOIR
Case Data (November 2026) and the Code Key, updated monthly.
The matching October edition is still listed. Its fileshare
address returned HTTP 200 with an empty body through the
text-fetch route: no bytes were obtained, so no whole-archive
hash and no member, bridge or field reconciliation could be
performed. A 200 is route evidence, not acquisition. Gate (a)
therefore did not pass. Gate (b), explicit written acceptance
of the archived-original reconciliation, was not recorded; that
decision belongs to the decision-maker and must state the
reason and that it was made without knowledge of any outcome.

Local gate state was verified untouched: gate_pass remains
false, outcome_run remains false, and the holdout script was
not executed.

Next step, exactly one of: complete gate (a) through a
byte-delivering primary route the host accepts, before the
generic monthly filename is replaced, hash the archive whole,
reconcile members, bridge counts and IDs (proceedings
5,239,370; appeals 554,332) and field agreement at least as
exact as the archived-original reconciliation, then run the
unchanged holdout once; or record gate (b) explicitly.

## Family B: Brake — blocked, no dataset passes as registered

Eight candidate sources were verified from their source pages.
The nearest miss is Bonny et al. 2021 (Cell Reports 34:108854;
Mendeley DOI 10.17632/djrjbxzxd8.1): repeated-pulse Hog1 traces
and a morphology outcome in the same experiments with three
biological replicates, but a single challenge load, so the
registered high-versus-low mismatch interaction is inestimable,
with no rich-to-rich or non-cognate controls and per-experiment
linkage unverified in the deposit. Duveau et al. 2024 lacks
same-experiment linkage and delay estimability; Jashnsaz and
Neuert 2025 separates growth recovery from microscopy;
Granados et al. 2017 deposits dynamics without survival counts
and survival is two experiments; Mitchell, Wei and Lim 2015
states two biological repeats; Johnson et al. 2021 separates
bulk and microscopy assays. No candidate supplies dynamics and
recovery outcome in the same experiments, two mismatch strata,
both controls, and at least three biological replicates.

Family B waits at the gate. The bridge label is unchanged and
no benefit claim is made from bridge data. An acquisition that
would pass is specified in the working record: same
experiments, two mismatch strata, adaptation-speed variation
within strata, both controls, at least three biological
replicates with experiment identity, and a per-experiment
deposit pinned by DOI and hashes before outcomes. The Bonny
design extended to a second load and a third speed variant is
the closest template.

## Family D: Skin — blocked at the replication gate

The pinned deposit (Cano Muniz et al. 2025, Nature
Microbiology, DOI 10.1038/s41564-025-02175-5) carries the
influx time series for WT, ompF, ompC, kch and tolC in two
replicates only, with tolC present in a single replicate. That
fails the gate of at least three biological replicates per
strain and is exactly the single-replicate control pairing the
gate forbids re-testing. Other deposited source data lack tolC
influx data or replicate identity. No alternative deposited
dataset meets the five-strain, three-replicate, time-resolved
gate. Unblock requires release of further replicates with tolC
in at least three replicates beside same-replicate WT, or new
deposited data. Control exactness remains PARTIAL.

## Family E: Watcher — blocked at the per-cell archive gate

The pinned material in hand is aggregated 10-minute slices,
with no per-cell series, cell identity or replicate column.
The slow-growth deposit (Sharma et al. 2026, PLOS Genetics
e1012109, DOI 10.1371/journal.pgen.1012109; data DOI
10.6084/m9.figshare.31144990) covers all six genotypes with a
pre-UV slice, but its landing page returned HTTP 403 to the
available fetch route, so the archive was not obtained or
hashed, and tracked per-cell identity and replicate identity
are unverified; the 10-minute grid also sits above the
registered 5-minute latency floor. The rapid-growth companion
lacks recB, states cell number is an identifier within ROI and
frame only, and uses a different regime, so it is not
equivalent. Unblock requires obtaining and hashing the
slow-growth archive through an accepted route and verifying
stable cell and replicate identity from the files before any
outcome, or an equivalent deposit. Slice onset will not be
renamed as latency.

## Meaning

Nothing here moves any claim. Contestability still has no
real-data prediction result and its single holdout remains
preserved. Brake remains a measured response with conditional
simulation benefit and no demonstrated payoff. Skin separation
remains direct with partial control exactness. Watcher remains
aggregate persistence separation with registered nulls. Memory
was not attempted in this round and its calibration gate and
withdrawn benefit claim are unchanged. The next actions are
acquisition actions, in preregistered priority order, not
re-analysis.
