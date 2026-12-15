# Gate 1: EOIR Contestability Data Gate

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: **gate failed for outcome purposes. The Family 1
holdout was not run and remains unevaluated.** No outcome
estimate is reported in this document. Representation,
charges, and applications were extracted, and the mirror
bridge extract was reconciled exactly against the archived
original archive members. The remaining blocker is isolated
to the direct primary download route.

## Verdict and gate rule

The preregistration
(`REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md`, Family 1)
requires, before outcomes: re-pull the primary EOIR archive,
reconcile row counts against the mirror extract used for the
bridge, and extract representation, charges, and
applications. If reconciliation fails materially, the family
waits. The rules that do not move include: holdout evaluated
once, Holm correction within family at family alpha 0.01,
simpler model reported beside every estimate, negative and
shuffled controls reported with the primary, no tuning after
the first outcome run.

The direct primary re-pull was blocked from this machine on
every route tried (next section). The archived original held
by the mirror release was therefore reconciled instead, as
supporting evidence and to complete the extraction. That
reconciliation passes materially (below). It does **not**
by itself open the outcome gate in this exercise, for a
reason recorded in `GATE1_PLAN.md` before any outcome was
computed: the preregistration requires a re-pull of the
primary archive and does not name an archived-original
alternative; the bridge report named that alternative for
publication-grade use, which is a different standard. The
holdout is evaluated once, so an ambiguous gate is resolved
in the direction that preserves it. Running the outcome
under a gate interpretation the registration did not state
cannot be undone; waiting costs only time.

Consequence, stated exactly: **Family 1 waits.** The
conditional holdout specification in `GATE1_PLAN.md` and
its implementation in `gate1_holdout.py` are ready to run
once, unchanged, when either (a) the primary archive is
obtained by a route the primary host accepts and reconciles
against the mirror extract, or (b) the archived-original
alternative is explicitly accepted as satisfying the gate.
`GATE1_DECISION.json` records `gate_pass: false`, and
`gate1_holdout.py` refuses to run while that stands.

## Primary re-pull attempt

Primary page: https://www.justice.gov/eoir/foia-library-0 .
A text fetch of that page (crawled 15 December 2026,
11:34 UTC) lists, under EOIR Case Data: EOIR Case Data
(October 2026), EOIR Case Data (November 2026), and EOIR
Case Data Code Key (May 2019), and states the data are
updated monthly. Direct requests from this machine,
11:57-12:07 UTC on 15 December 2026, full log in
`primary_attempts_head.txt`:

| Route | Method / agent | Result |
|---|---|---|
| https://www.justice.gov/eoir/foia-library-0 | HEAD, default and browser user agent | HTTP 401, Akamai (`Server: AkamaiGHost`), 7,244-byte body |
| https://www.justice.gov/eoir/foia-library | HEAD, browser user agent | HTTP 401, Akamai |
| https://fileshare.eoir.justice.gov/EOIR%20Case%20Data.zip | HEAD and ranged GET (bytes 0-1023), browser user agent, FOIA Library referrer | HTTP 403, Cloudflare, 25-byte body: `Your request was blocked.` |
| http://fileshare.eoir.justice.gov/EOIR%20Case%20Data.zip | HEAD, browser user agent | HTTP 403, Cloudflare |
| https://fileshare.eoir.justice.gov/FOIA-TRAC-Report.zip | HEAD, default and browser user agent | HTTP 403, Cloudflare |
| https://akamai-staging.justice.gov/eoir/page/file/eoir-case-data-code-key/dl | HEAD, default and browser user agent | HTTP 403, Akamai staging |
| https://www.justice.gov/eoir/page/file/eoir-case-data-code-key/dl | HEAD, browser user agent | HTTP 401, Akamai |

The case-data zip route in the second and third rows is the
route recorded in the mirror provenance record
(`mirror_sources-2026-11-16.json`: `source_url`
https://fileshare.eoir.justice.gov/EOIR%20Case%20Data.zip ).
The TRAC-named route is the older route recorded in the
bridge report. A Wayback Machine CDX query for
`fileshare.eoir.justice.gov/*` from 2026-10-01 returned no
snapshots, so there is no archived primary-host copy to
fall back on there.

This is a machine-route block, not evidence that the
primary source is down: the FOIA Library page itself was
readable by text fetch and lists current October and
November 2026 editions, and independent publishers report
reading the 2026-10-01 case-data file directly in November
2026 (see the pending-proceedings cross-check below). A
route the primary host accepts — for example a live
browser session rather than this machine's egress — is the
exact next step, not a new data search.

Edition discipline matters for that next step. The bridge
extract was built from the September 2026 archive dated
2026-10-01. The October 2026 edition on the primary page
is the matching edition to reconcile against. The November
2026 edition is a later monthly update: its row counts
will differ by new records and retroactive corrections,
and a count difference against the September archive would
not by itself be a reconciliation failure. Counts from
different editions must not be mixed into the bridge
extract.

## Archived-original reconciliation

Mirror: https://huggingface.co/datasets/Nason/eoir-database ,
September 2026 source archive dated 2026-10-01, built
2026-11-16. Publisher-stated archive:
`source-archive-2026-10-01.zip`, 4,596,977,100 bytes,
SHA-256
`a1d0394d31a6b810b81ae91a676adef5d6839ead7ca33c8e3ee38653687a7d2f`.
The whole-archive hash was **not** independently recomputed
in this exercise and is not claimed: the schedule table
alone is 2,228,703,871 compressed bytes of the
4,596,977,100-byte archive and is irrelevant to this
family, and at the bandwidth available to this machine the
full download was the binding delay. Instead the archive
central directory was fetched by range request and the six
members this family uses, plus three lookups, were fetched
by range request and decompressed, with uncompressed byte
count, SHA-256, and CRC32 checked for each
(`gate1_download_members.py`, `member_download.json`,
`zip_central_directory.json`). Raw member copies were
deleted after reconciliation; the hashed extracts below
are retained.

Central directory: 103 members. Uncompressed sizes match
the mirror provenance record for all 98 CSV members, with
no mismatches. The five members not in the provenance
record are three directory entries, `Readme.txt`, and
`Schema_Related/Count.txt`, both fetched and retained
here. The Readme states the `.csv` members are in fact
tab-separated; all reads below used a tab delimiter with
permissive parsing (`strict_mode=false`, null padding),
matching the mirror importer's behaviour as described in
its validation record.

Member identity, all checks passed:

| Member | Uncompressed bytes | SHA-256 match | CRC match |
|---|---:|---|---|
| B_TblProceeding.csv | 3,537,654,163 | yes | yes |
| tblAppeal.csv | 192,154,152 | yes | yes |
| A_TblCase.csv | 1,907,040,483 | yes | yes |
| tbl_RepsAssigned.csv | 2,254,696,872 | yes | yes |
| B_TblProceedCharges.csv | 747,390,449 | yes | yes |
| tbl_Court_Appln.csv | 933,053,567 | yes | yes |
| tblLookUp_Appln.csv | 4,703 | yes | yes |
| tbllookupCharges.csv | 30,193 | yes | yes |
| tblLookupCaseType.csv | 904 | yes | yes |

Full hashes are in `member_download.json`. The cases
member was taken from a partial full download already on
disk; the rest were range requests. Source does not affect
the checks, which are on decompressed bytes.

### Table counts: Count.txt, permissive read, mirror stored

`Count.txt` inside the archive records the source system's
own row counts. Comparing it with a permissive tab read of
the raw members and with the mirror's stored counts
separates three different things that are easy to confuse:

| Table | Count.txt (source) | Permissive read here | Mirror stored |
|---|---:|---:|---:|
| A_TblCase | 12,869,752 | 12,869,752 | 12,869,593 |
| B_TblProceeding | 16,899,699 | 16,899,722 | 16,899,722 |
| B_TblProceedCharges | 19,270,794 | 19,270,794 | 19,270,794 |
| tblAppeal | 1,585,540 | 1,585,540 | 1,585,540 |
| tbl_Court_Appln | 16,460,387 | 16,460,394 | 16,460,394 |
| tbl_RepsAssigned | 27,105,444 | 27,105,444 | 27,105,444 |

Reading: the case table differs by exactly the documented
159 invalid-UTF-8 records the mirror importer skips
(12,869,752 source, 12,869,593 stored). Proceedings and
applications read 23 and 7 rows **above** the source count
under permissive parsing, in both the mirror and the
independent read here — malformed tab-separated records
split into extra padded rows, as the mirror validation
record warns. Those excesses are 1.4e-6 and 4.3e-7 of the
tables. They are a parser artefact shared by both reads,
not a mirror-versus-archive discrepancy, and they do not
enter the bridge filter (next section). Charges, appeals,
and representatives match on all three counts.

### Bridge filter reconciliation: exact

The exact bridge filters were re-applied to the raw
members (`gate1_reconcile_extract.py`,
`gate1_reconciliation.json`). Bridge extract hashes were
also re-verified against `../SHA256SUMS.txt`: all seven
files OK.

Proceedings, completed 2015-01-01 to 2024-12-31, case
types RMV/AOC/WHO/CFR/RFR/CSR: raw and bridge counts are
identical by type — RMV 4,980,170; CFR 183,936; WHO
40,971; RFR 28,945; AOC 5,261; CSR 87; total 5,239,370,
all proceeding IDs distinct in both, zero IDs in raw not
in bridge, zero IDs in bridge not in raw.

Appeals, filed 2015-01-01 to 2025-12-31: raw and bridge
both 554,332 rows, 522,139 with a proceeding ID, zero IDs
on either side not in the other.

Field level, joined on proceeding ID (5,239,370 rows) and
appeal ID (554,332 rows): IDNCASE, BASE_CITY_CODE,
CASE_TYPE, CRIM_IND, and COMP_DATE match exactly in
proceedings; idncase, idnProceeding, appeal category and
type, filed-by, BIA decision, case type, custody, and both
appeal dates match exactly in appeals. The remaining code
fields show large exact-string mismatch counts that are
entirely representation differences, verified byte by byte
(`gate1_field_check.py`, `gate1_field_check.json`): the
raw export writes a single NUL byte (hex 00) where the
mirror stores null — DEC_CODE 839,552 such rows,
OTHER_COMP 3,163,648, APPEAL_RSVD 4,313,439, DEC_TYPE
583,394, APPEAL_NOT_FILED 43,065, NAT 14,132, IJ_CODE
1,726, ABSENTIA 29, CUSTODY 1 — plus a handful of single
spaces stored as null, and trailing-space padding in LANG
(for example hex 535020, `SP` plus space, stored as `SP`;
12,740 of the 16,199 LANG mismatches). Under
NUL-normalised comparison (strip NUL bytes, trim, empty as
null) every checked field in both tables has **zero**
mismatches. There is no genuine value difference between
the archived original members and the mirror bridge
extract in any checked field.

### Independent count cross-check

An independent publisher of EOIR workload statistics
(https://probativegrowth.com/research/immigration-court-backlog/ )
reports, from EOIR's case-data file of October 1, 2026,
3,037,977 pending proceedings, defined as a removal,
deportation, exclusion, asylum-only, or withholding-only
proceeding with no judge's decision date. Computed here
from the raw proceedings member as case types
RMV/DEP/EXC/AOC/WHO with COMP_DATE null: **3,037,978**
(RMV 3,026,486; AOC 6,808; WHO 3,312; DEP 1,291; EXC 81),
one above the published count. A one-row difference at
3.04 million, consistent with the permissive-parse excess
above, corroborates that the archived member is the same
2026-10-01 file the independent publisher read from the
primary host. It is corroboration, not a substitute for
the primary re-pull the gate requires.

## Representation, charges, and applications extract

Extracted for the bridge proceedings (5,239,370
proceedings, 4,171,922 distinct cases) and saved as hashed
parquet in `data/` (`SHA256SUMS.txt` in this directory).
Attorney numbers and case geography were not saved; only
join keys, codes, dates, and presence flags.

### Representation

- `representatives_for_bridge_cases.parquet`:
  11,525,855 records covering 3,310,761 bridge cases.
  By type and level: respondent-side (ALIEN) court-level
  5,500,179 records, of which 5,500,112 carry an E-28 date
  (67 missing; range 1997-02-06 to 2026-10-01) and
  3,734,628 are flagged primary; respondent-side
  board-level 418,854 records, 418,410 with an E-27 date;
  government-side (INS) court-level 5,606,812 records,
  essentially without E-28 dates (62), as expected.
  Representation timing at completion is therefore
  measurable from the representatives table: the registered
  definition in `GATE1_PLAN.md` is an ALIEN, COURT record
  with E_28_DATE present and on or before COMP_DATE.
- `cases_representation_for_bridge_cases.parquet`:
  4,171,918 case rows matched of 4,171,922 bridge cases
  (4 bridge cases have no readable case-table row,
  consistent with the invalid-UTF-8 skips). The case-table
  snapshot fields are not usable as the primary timing
  measure: 2,201,334 matched cases carry a case E-28 date
  but only 121,269 carry a non-zero attorney number, and
  both are current-snapshot values that can postdate
  completion. They are extracted as a cross-check only.

Represented at completion under the registered timing
definition, by case type: RMV 42.62% of 4,980,170
proceedings; WHO 46.43%; AOC 62.52%; CFR 23.51%; RFR
29.99%; CSR 44.83% (n=87). These are coverage quantities,
not outcome estimates.

### Charges

- `charges_for_bridge_proceedings.parquet`: 5,666,580
  charge records covering 4,948,176 bridge proceedings,
  210 distinct charge codes. Any-charge coverage: RMV
  99.36%; WHO 0.02%; AOC 0.13%; CFR, RFR, CSR effectively
  zero, as expected for fear-review and withholding/asylum
  routes. Charge status: S 3,457,905; O 1,745,202; null
  293,930; N 120,695; W 48,665; NUL byte 183.
- Lookup match (`lu_charges.parquet`, 252 codes): 147 of
  210 extracted codes match `strCode` exactly, covering
  5,631,789 of 5,666,580 rows (99.39%). The unmatched rows
  are dominated by space-padded code variants (for example
  `212a06Ai` plus padding, 21,122 rows), so charge-code
  grouping must trim padding before joining to the lookup;
  untrimmed, 63 codes appear unmatched. No charge-code
  analysis was run.

### Applications

- `applications_for_bridge_proceedings.parquet`:
  4,595,275 application records covering 1,887,018 bridge
  proceedings, 42 distinct application codes, 4,284,625
  records with an application decision code. Any-application
  coverage: RMV 37.26% (37.24% received by completion);
  WHO 67.66%; AOC 73.92%; CFR and RFR effectively zero.
  Largest codes: ASYL 1,534,559; ASYW 1,312,430; WCAT
  1,208,672; 42B 207,266; VD 201,524.
- Lookup match (`lu_application.parquet`, 40 codes): 33 of
  42 extracted codes match `strcode`, covering 4,593,985
  of 4,595,275 rows (99.97%). Unmatched rows are mostly
  the literal code `????` (1,252 rows) plus case variants
  of known codes. Application decision codes were extracted
  for coverage only; no application-outcome analysis was
  run, and charges/applications are not in the registered
  residualisation list for the primary estimand.

## What remains blocked, and the exact next step

Blocked, in order:

1. **Direct primary archive.** Blocked from this machine
   by Akamai (justice.gov, HTTP 401) and Cloudflare
   (fileshare.eoir.justice.gov, HTTP 403) on every route
   tried. This is the sole reason the gate fails for
   outcome purposes. Next step: download the October 2026
   edition (matching the September archive dated
   2026-10-01) by a route the primary host accepts, hash
   it, and reconcile member counts and the bridge filter
   against `gate1_reconciliation.json`. If it reconciles
   as the archived original does, the gate passes on its
   own terms. Alternatively, explicitly accept the
   archived-original reconciliation above as satisfying
   the gate, recording that acceptance where the
   preregistration is kept. Either way, the decision must
   be recorded before the holdout is run, not inferred
   from its result.
2. **Licence at the primary source** remains unverified,
   as in the bridge report: no licence statement was found
   on the FOIA Library page; the mirror states public
   domain for the underlying U.S. government work. Do not
   redistribute the extracts on the strength of this
   report.
3. **Whole-archive hash** was not recomputed (member-level
   identity was checked instead, for every table this
   family uses). If a future publication standard requires
   the whole-archive hash, it is a download, not a design
   problem.

Not blocked: representation timing, charges, and
applications are extracted and joinable; the bridge
extract is reconciled to the archived original exactly at
row, ID, and (NUL-normalised) field level; the holdout
specification is fixed.

## Conditional holdout, ready to run once

Fixed in `GATE1_PLAN.md` before any Family 1 outcome was
computed, implemented in `gate1_holdout.py`, not run.
Summary: RMV proceedings completed 2015-2019, adverse
X/E/Z/V versus favourable R/T/U; correction is BIA remand
or sustain among decided respondent Case Appeals filed
0-90 days after completion, undecided share reported by
year; judge extremity is the training-split mean residual
adverse rate after a penalised logistic model on court,
year, custody, presence, nationality, language, and
representation at completion, shrunk by training count
plus 50, standardised, leave-one-out for training rows;
50/50 proceeding split by fixed hash, seed 20261215;
simpler competitor is custody, presence, and
representation alone; primary quantity is held-out mean
log-loss improvement of simpler-plus-extremity over the
simpler competitor, judge-clustered standard error,
one-sided in the registered direction; Holm correction
across the respondent primary test and the
government-appeal specificity arm at family alpha 0.01;
200 shuffled judge-label permutations within court and
year as the empirical null; no-appeal fear-review classes
not used in this estimand; remand is correction of
process, not final relief; extremity is a labelled proxy
and no result will be stated as measuring capture
directly. A failed primary cannot be rescued by a
secondary, per the registration.

## Files

- `GATE1_PLAN.md` — gate criteria, amendment, and the
  conditional holdout specification, written before any
  outcome.
- `GATE1_DECISION.json` — gate decision record
  (`gate_pass: false`, outcome not run).
- `primary_attempts_head.txt` — verbatim primary-route
  attempt log.
- `gate1_download_members.py`, `member_download.json`,
  `member_download_final.log`, `zip_central_directory.json`
  — archived-member retrieval and identity checks.
- `gate1_reconcile_extract.py`, `gate1_reconciliation.json`,
  `reconcile_final.log` — counts, bridge-filter
  reconciliation, pending cross-check, extraction.
- `gate1_field_check.py`, `gate1_field_check.json`,
  `field_check_final.log` — NUL-normalised field
  reconciliation and lookup match rates.
- `gate1_holdout.py` — preregistered holdout implementation,
  not run; refuses to run while the gate decision stands.
- `Readme.txt`, `Count.txt` — fetched from inside the
  archived archive.
- `mirror_README.md`, `mirror_DICTIONARY.md`,
  `mirror_VALIDATION.md`,
  `mirror_record-reconciliation-2026-11-16.json`,
  `mirror_sources-2026-11-16.json` — mirror provenance
  records as read on 15 December 2026.
- `data/representatives_for_bridge_cases.parquet`,
  `data/cases_representation_for_bridge_cases.parquet`,
  `data/charges_for_bridge_proceedings.parquet`,
  `data/applications_for_bridge_proceedings.parquet`,
  `data/lu_application.parquet`, `data/lu_charges.parquet`
  — hashed extracts, `SHA256SUMS.txt` in this directory.
