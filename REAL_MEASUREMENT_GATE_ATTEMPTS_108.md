# Gate acquisition attempt 2 for the next discriminating tests

Shehzad Ahmed, Dhaka, 15 December 2026.

Status: second logged data-acquisition attempt under the
preregistration in REAL_MEASUREMENT_NEXT_TESTS_PREREGISTRATION.md
(commit 4daed23), following attempt 1 in
REAL_MEASUREMENT_GATE_ATTEMPTS_107.md (commit d8d7747).
No outcome in any family was computed. No gate passed, so no
holdout was run and every blocked primary remains excluded from
multiplicity and reported as not run. Bridges remain bridges,
withdrawn claims remain withdrawn, and no prediction result is
claimed. Working records: run108/GATE_A_EOIR_ATTEMPT2.md,
run108/GATE_B_BRAKE_ATTEMPT2.md and
run108/GATE_DE_SKIN_WATCHER_ATTEMPT2.md.

## Family A: EOIR contestability — blocked, holdout preserved

Four legitimate non-browser probes on 15 December 2026 obtained
zero archive bytes. HEAD and ranged GET on the October 2026
matching edition at fileshare.eoir.justice.gov/EOIR Case Data.zip
returned HTTP 403 (Cloudflare); the ranged body was the 25-byte
block message. HEAD on the November dated alternate also returned
403, and the FOIA Library page returned HTTP 401 (Akamai). No
whole-archive hash and no reconciliation were therefore possible,
and gate (a) did not pass. Gate (b), explicit written acceptance
of the archived-original reconciliation, was not recorded; that
decision belongs to the decision-maker and must state the reason
and that it was made without knowledge of any outcome. Gate files
were verified untouched: gate_pass false, outcome_run false, and
the holdout script was not executed.

Next step is a byte-delivering primary route through a live
browser session, before the generic monthly filename is replaced:
confirm the October 2026 edition is still listed, download it
(expected about 4.597 GB), hash the archive whole, reconcile
members, bridge counts and IDs (proceedings 5,239,370; appeals
554,332) and field agreement at least as exact as the
archived-original reconciliation, record the gate decision with
hashes, and only then run the unchanged holdout once. If that
route also blocks, the fallback is gate (b) recorded explicitly,
never an inferred substitution.

## Family B: Brake — blocked, stop rule triggered

Attempt 2 searched outside the eight attempt-1 candidates:
earlier frequency-response and dynamics literature, bulk
sustained-challenge datasets with growth readouts, recent and
other-substrate work, author and data-availability routes for the
attempt-1 near misses, and repository routes. No dataset supplies,
in the same experiments, per-experiment gain, delay and adaptation
half-time plus a downstream recovery outcome under repeated or
sustained challenge, two mismatch strata, adaptation-speed
variation within strata, rich-to-rich and non-cognate controls, and
at least three biological replicates. The closest new candidate
still lacks a qualifying recovery outcome and controls.

This is the second successive blocked acquisition attempt, so
under the preregistration stop rule Family B is reported blocked
with attempts logged and effort moves on. It reopens only if a
dataset meeting the acquisition specification in the working
record is actually obtained and pinned, with the gate decision and
hashes recorded before any outcome. The bridge label is unchanged
and no benefit claim is made from bridge data.

## Family D: Skin — blocked, stop rule triggered

No replicate release and no alternative deposit were found. The
deposited influx sheet still carries WT, ompF, ompC and kch in two
replicates and tolC in one replicate only, failing the gate of at
least three biological replicates per strain. Repository searches
found no five-strain, three-replicate, time-resolved dataset.
After two successive blocked attempts Family D is reported blocked
under the stop rule. Control exactness remains PARTIAL; unblocking
requires further deposited replicates with tolC in at least three
replicates beside same-replicate WT, or new deposited data.

## Family E: Watcher — archive obtained, gate still blocked

The slow-growth figshare archive (DOI 10.6084/m9.figshare.31144990,
version 2) was obtained whole through the public API and named
download endpoint that attempt 1 could not reach. All four files
were MD5-verified against the API record and SHA-256 pinned
locally, including TIFF_xls_Files.zip at 2,716,128,939 bytes. The
record states no licence, so the files are held locally and not
redistributed.

Verified structure fails the gate: the foci-table cell column is a
within-slice outline index, outlines are drawn independently per
frame with no cross-frame lineage, and WT, recB, recJ and recF have
one imaging session each. Tracked per-cell latency and persistence
and experiment-clustered inference therefore cannot be run as
registered, and slice onset is not renamed as latency. After two
successive blocked attempts Family E is reported blocked under the
stop rule. Unblocking requires an equivalent deposit with stable
cell identity, replicate identity and pre-damage frames, or newly
collected data under the registration.

## Meaning

Nothing here moves any claim. Contestability still has no
real-data prediction result and its single holdout remains
preserved pending a byte-delivering primary download or an
explicit recorded acceptance. Brake remains a measured response
with conditional simulation benefit and no demonstrated payoff.
Skin separation remains direct with partial control exactness.
Watcher remains aggregate persistence separation with registered
nulls; obtaining the archive settled that the deposited structure
cannot support the registered unit-level test. Memory was not
attempted in this round and its calibration gate and withdrawn
benefit claim are unchanged. The next actions are acquisition
actions in preregistered priority order, not re-analysis.
