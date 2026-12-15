# Real Measurement: Pinned Public Datasets

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: data pinning and bridge validation only. No prediction
result is claimed. Sources were checked on 15 December 2026.
Where a licence, column, or sample size could not be verified
from the source itself, that is stated rather than filled in.
Downloaded files are hashed in `bridge_results.json`; the
download and computation script is `bridge_validation.py`.

## Summary verdict

- Track A measurement of selective mutant impairment is
  validated on public bacterial fitness data (replicates and
  the Time0 negative control behave as the bridge requires).
  Skin influx, Spotlight allocation, Brake gain/delay, and
  Watcher latency are **not** in that dataset: gene fitness is
  an outcome, not those quantities. Those bridges still need
  the controlled pulse protocol. Calling fitness "Skin" would
  be exactly the hand-mapping failure this programme has
  already paid for.
- Track B audit lag is measurable in public SEC records, but
  the in-quarter amendment flag is not a usable correction
  measure (1 of 7,009 submissions in the pinned quarter).
  Correction must be linked across quarters by registrant,
  period, and amended form. That linkage is registered, not
  yet run.
- Contestability and payment contingency have public
  aggregate or one-sided records only. No public dataset
  found at the required unit granularity with a matched
  no-appeal-route control, or with fixed versus
  state-contingent contracts at matched mean payment. Those
  predictions wait for operator records or a design that
  creates the contrast; they are not replaced by looser data.
- Nested reporting has two feasible public substrates (HMDA
  geography/institution layers; FFIEC Call Report bulk
  files), neither downloaded in this round for the exact
  reasons stated below.

## Track A

### A1. Price et al. bacterial mutant fitness (Keio subset pinned)

- Exact source: "Mutant Phenotypes for Thousands of Bacterial
  Genes of Unknown Function", supplemental data page,
  http://genomics.lbl.gov/supplemental/bigfit/
- Organism page pinned: *Escherichia coli* BW25113 (Keio),
  https://genomics.lbl.gov/supplemental/bigfit/html/Keio
  The page states 207 condition samples, 162 successful,
  statistics version 1.0.3, dated 19 February 2016.
- Files downloaded and hashed (15 December 2026):
  - https://genomics.lbl.gov/supplemental/bigfit/html/Keio/fit_quality.tab
    (56,312 bytes)
  - https://genomics.lbl.gov/supplemental/bigfit/html/Keio/expsUsed
    (60,395 bytes)
  - https://genomics.lbl.gov/supplemental/bigfit/html/Keio/fit_logratios_good.tab
    (11,935,083 bytes)
  SHA-256 hashes are in `bridge_results.json`.
- Archive alternative stated on the source page: all Fitness
  Browser data as of June 2017 at
  https://doi.org/10.6084/m9.figshare.5134840 — access to that
  DOI returned HTTP 403 in this round, so its licence and
  file list are **not verified** and it is not pinned as the
  primary source. The LBL tables above are.
- Licence: no licence statement was found on the pinned LBL
  pages. Use is therefore treated as public download for
  analysis with citation, not as a verified open licence.
  Redistribution of the raw tables is not assumed.
- Access: direct download, no login, no key.
- Granularity: one row per gene (3,789 gene rows in the
  downloaded fitness table) by one column per successful
  experiment (162 columns), fitness as normalised log2 ratio.
  Experiment metadata: 225 rows in the downloaded `expsUsed`
  table with columns including `SetName`,
  `Date_pool_expt_started`, `Media`, `Group`, `Temperature`,
  `pH`, `Condition_1`, `Concentration_1`, `Units_1`,
  `Condition_2`, `Concentration_2`, `Units_2`, `StartOD`,
  `EndOD`, `Total.Generations`, `name`, `short`. Groups in
  the downloaded metadata: carbon source 70, stress 77,
  nitrogen source 34, Time0 18, pH 12, motility 8, lb 6.
  Quality table: 220 rows, columns `name`, `short`, `t0set`,
  `num`, `nMapped`, `nPastEnd`, `nGenic`, `nUsed`, `gMed`,
  `gMedt0`, `gMean`, `cor12`, `mad12`, `mad12c`,
  `mad12c_t0`, `opcor`, `adjcor`, `gccor`, `maxFit`, `u`.
- Mandatory exclusion: the source page warns (note added
  10 September 2021) that sucrose and D-mannitol stock
  solutions in the original publication were problematic and
  that data should be disregarded. The four affected Keio
  columns (`set1IT007`, `set1IT008`, `set1IT043`,
  `set1IT044`) are excluded from every computation here,
  leaving 158 experiment columns.
- What it can bridge: selective impairment of a gene in a
  stated condition (fitness in condition minus the gene's
  median fitness), replicate reliability, and the Time0
  negative control. What it cannot bridge: membrane influx
  (Skin), allocation weights (Spotlight), feedback gain or
  delay (Brake), monitor latency (Watcher), or priming
  dwell (Memory). None of those variables exists in the
  tables.

### A2. Nichols et al. Keio chemical-genomics landscape (cross-check)

- Exact source: Nichols et al., "Phenotypic Landscape of a
  Bacterial Cell", *Cell* 144:143-156 (2011),
  https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3060659/
- Stated scale: quantitative growth scores for 3,979 mutant
  strains passing quality control in 324 conditions covering
  114 unique stresses; dataset stated as publicly available
  at http://ecoliwiki.net/tools/chemgen/
- Status in this round: existence and scale verified from
  the article; the flat file itself was not downloaded, so
  columns, licence, and hash are not pinned. It is a
  cross-check substrate for selective impairment, not a
  second chance to fit, and it does not add Skin, Spotlight,
  Brake, or Watcher variables either.

### A3. Yeast holdout candidate (not pinned)

- Saccharomyces Genome Database phenotype annotations:
  `phenotype_data.tab`, described as updated weekly, reached
  via sgd-archive.yeastgenome.org under curation/literature.
  Verified as a described download route only; file, columns,
  licence, and hash not pinned in this round. If used, yeast
  is a cross-species holdout fixed before analysis.

## Track B

### B1. SEC Financial Statement Data Sets (audit lag; pinned and run)

- Exact source: U.S. Securities and Exchange Commission,
  "Financial Statement Data Sets",
  http://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets
  Documentation PDF:
  https://www.sec.gov/files/financial-statement-data-sets.pdf
- Coverage stated by the source: January 2009 to
  September 2026, updated quarterly; numeric information
  from face financials extracted from XBRL filings, presented
  without change from as-filed reports.
- Pinned quarter downloaded and hashed:
  https://www.sec.gov/files/dera/data/financial-statement-data-sets/2025q2.zip
  (78,973,768 bytes; members `sub.txt`, `pre.txt`, `num.txt`,
  `tag.txt`, `readme.htm`). Only `sub.txt` was analysed in
  this round.
- Licence/access: direct download, no login. The SEC states
  government-created content on sec.gov and EDGAR public
  filing content are free to access and reuse
  (https://www.sec.gov/files/about/webmaster-faq.htm);
  scripted access is allowed with a maximum of 10 requests
  per second.
- Granularity: one row per submission. 2025Q2 `sub.txt`:
  7,009 rows, 6,081 distinct `cik` values. Columns:
  `adsh`, `cik`, `name`, `sic`, `countryba`, `stprba`,
  `cityba`, `zipba`, `bas1`, `bas2`, `baph`, `countryma`,
  `stprma`, `cityma`, `zipma`, `mas1`, `mas2`, `countryinc`,
  `stprinc`, `ein`, `former`, `changed`, `afs`, `wksi`,
  `fye`, `form`, `period`, `fy`, `fp`, `filed`, `accepted`,
  `prevrpt`, `detail`, `instance`, `nciks`, `aciks`.
  Form counts include 10-Q 5,224; 10-K 624; 20-F 538;
  10-K/A 80; 10-Q/A 33; 20-F/A 29.
- Bridge variables: audit/reporting lag in days
  (`filed` minus `period`); amended-form indicator (`/` in
  `form`); `prevrpt` flag as supplied. The recorded-versus-
  reconciled gap itself requires `num.txt` values for the
  same registrant, tag, and period across original and
  amended submissions; that is registered, not run here.

### B2. HMDA Snapshot National Loan-Level Dataset (nested reporting)

- Exact source: FFIEC/CFPB HMDA Data Publication, Snapshot
  National Loan-Level Dataset 2023,
  https://ffiec.cfpb.gov/data-publication/snapshot-national-loan-level-dataset/2023
  Static-dataset documentation:
  https://ffiec.cfpb.gov/documentation/faq/static-dataset-faq
  (Snapshot typically one month after the timely filing
  deadline; 2023 Snapshot freeze date 1 May 2024; Snapshot
  years 2017-2025 listed.)
- Contents stated by the source: Loan/Application Records
  (LAR, one line per covered loan or application),
  Transmittal Sheet Records, Reporter Panel, MSA/MD
  Description, ARID2017 to LEI Reference Table. Dataset
  filtering documentation states 99 public data fields and
  a 5.8 GB nationwide file:
  https://ffiec.cfpb.gov/documentation/tools/data-browser/data-browser-filters
  Verified filter variables include `action_taken`
  (1 originated, 2 approved but not accepted, 3 denied,
  4 withdrawn, 5 closed for incompleteness, 6 purchased
  loan, 7 preapproval denied, 8 preapproval approved but
  not accepted) and `loan_type`, `loan_purpose`,
  `lien_status`, `construction_method`, `total_units`.
- Access: public platform, no login stated for downloads.
  Licence: not verified from the pages read; do not assume.
- Blocker in this round: the 2023 Snapshot page's file links
  rendered as "File not found" in text fetch, and the
  nationwide file is multi-gigabyte. No HMDA rows were
  downloaded and no HMDA quantity is claimed. Next step is a
  filtered state-level pull through the Data Browser route
  with the exact request URL recorded before outcomes.

### B3. FFIEC Central Data Repository Call Reports (nested reporting)

- Exact source: FFIEC CDR Public Data Distribution,
  https://cdr.ffiec.gov/public/HelpFiles/WelcomeAdditionalInfo.htm
- Stated access: Call Report data for individual
  institutions downloadable in PDF, semicolon-delimited, or
  XBRL format; bulk files for all institutions from
  45 calendar days after the report date, tab-delimited or
  XBRL for a single quarter, regenerated monthly to capture
  amendments. The public web service requires an account
  and token renewal
  (https://cdr.ffiec.gov/public/HelpFiles/PWSInfo.htm).
- Status: existence and access routes verified; no bulk file
  downloaded in this round, so columns and sample size are
  not pinned. Amendment regeneration makes this a second
  audit-lag/correction substrate if the bulk route is used.

### B4. UK PIP and tribunal statistics (contestability; aggregate only)

- Exact sources: Department for Work and Pensions,
  "Personal Independence Payment statistics to October 2026",
  https://www.gov.uk/government/statistics/personal-independence-payment-statistics-to-october-2026
  (data to 31 July 2026; mandatory reconsiderations,
  clearance times, and customer-journey tracking from initial
  decision through Mandatory Reconsideration and appeal;
  Stat-Xplore detailed breakdowns delayed at publication),
  and Ministry of Justice, "Tribunal Statistics Quarterly:
  July to September 2026",
  https://www.gov.uk/government/statistics/tribunals-statistics-quarterly-july-to-september-2026/tribunal-statistics-quarterly-july-to-september-2026
- Licence: tribunal publication licensed under the Open
  Government Licence v3.0.
- Granularity: published quarterly aggregates and ODS/CSV
  tables (receipts, disposals, open caseload, outcomes,
  clearance times), not unit-level decision records. There
  is no matched class of decisions with no appeal route by
  rule at unit level, and no gatekeeper-capture contrast.
  These sources can measure appeal volume, reversal share at
  aggregate level, and time-to-clear, but they cannot run
  the registered contestability-under-capture prediction.
  That prediction waits for unit records.

### B5. SBA PPP FOIA loan-level data (payment contingency; one-sided)

- Exact source: U.S. Small Business Administration,
  "Paycheck Protection Program (PPP) FOIA",
  https://data.sba.gov/dataset/ppp-foia
  Stated: loan-level data on all disbursed PPP loans;
  resources include `PPP Data Dictionary.xlsx`,
  `public_150k_plus_240930.csv`, and
  `public_up_to_150k_1_240930.csv` through
  `public_up_to_150k_12_240930.csv`; last modified
  21 October 2024.
- Variables verified from secondary description of the same
  release include `CurrentApprovalAmount`,
  `ForgivenessAmount`, `ForgivenessDate`, and `LoanStatus`;
  the data dictionary itself was not downloaded, so the full
  column list is not pinned.
- Why it does not run the prediction: forgiveness is a
  state-contingent conversion of debt to grant, but there is
  no fixed-payment comparator at matched mean payment, no
  realised-output series per unit, and no common-versus-
  idiosyncratic shock design in the file. It can describe
  contingent payment; it cannot estimate the registered
  interaction. Not downloaded in this round.

### B6. USDA RMA Summary of Business (payment contingency; aggregate)

- Exact source example: Federal Crop Insurance Summary of
  Business reports, Risk Management Agency,
  https://www.rma.usda.gov/sites/default/files/2024-08/sobrpt2022-2025.pdf
  Variables in the historical layout include policies sold,
  policies earning premium, policies indemnified, liability,
  total premium, subsidy, indemnity, and loss ratio
  (indemnity divided by total premium), summarised to
  state/county/crop level.
- Why it does not run the prediction: indemnity is
  state-contingent payment, but aggregation removes the
  unit, the contract terms, and the fixed-payment
  comparator. Descriptive only for this programme.

## What is still missing, plainly

1. A controlled bacterial protocol measuring influx/leakage,
   allocation, feedback gain/delay, monitor latency, and
   priming dwell in stated units. Public fitness tables do
   not contain these quantities.
2. Cross-quarter SEC linkage (original to amended submission,
   same `cik` and `period`) with `num.txt` gap sizes. The
   data are public; the linkage is work, not access.
3. Unit-level contestability records with a no-appeal-route
   control class, and unit-level fixed versus
   state-contingent contracts with realised output. No
   public dataset at that granularity was verified. Operator
   records remain first choice, as registered.
4. A filtered HMDA pull or FFIEC bulk file with recorded
   request, hash, and columns, for nested-reporting geometry
   with shuffled grouping.
