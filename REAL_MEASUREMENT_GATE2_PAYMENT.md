# Gate 2 and Family 2 Holdout: Payment Contingency, SAT India Only

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: gate run first, outcome family run once because the gate
passed. East India excluded in advance, as registered: its recorded
rent failed the bridge as a post-harvest transfer. Nothing below is
a claim of general superiority of either contract form. Selection
into contract, Marshallian input margins, and unrecorded
cost-sharing are named confounds throughout.

## Verdict in one paragraph

The data gate passes cleanly. The cultivation input module is in the
same deposit (doi:10.21421/D2/HDEUKU, Dataverse file 6590,
`6. Cultivation.zip`, nested member
`Data on Cultivation Input Details of SAT India.zip`), and it merges
to 100 percent of SAT leased-in subplot-season units. Same-subplot
contract switching exists but is thin: 64 household-plots ever carry
both fixed-rent (LI) and share (SI) contracts, 54 at
household-plot-season level, with 60 LI-to-SI or SI-to-LI transitions
between consecutive observations. The village-merge unmatched share
in SAT is 4.4 percent, not the 9.7 percent pooled SAT-and-East figure
from the bridge; 91.8 percent of the unmatched units belong to
households whose village is recorded in another year, and every
household in the compiled file maps to exactly one village and state,
so village is recoverable for all but 55 of 15,177 SAT units (8 of
2,057 leased-in units). The preregistered holdout then fails at the
registered standard. On held-out villages the share-by-common-shock
interaction is -0.372 log points per unit shock, in the registered
direction (share retained income falls less in bad common shocks),
but the wild cluster bootstrap p-value is 0.233 and the Holm-adjusted
p-value within the family is 0.466, far from family alpha 0.01. The
training-village interaction is +0.109, the opposite sign. The
companion residual-variance leg points the registered way (variance
ratio SI/LI 0.61) but is likewise not significant after Holm
(adjusted p 0.466). The owned-plot specificity arm shows an
interaction of similar size (-0.308), so the pattern is not specific
to share payment in this sample. Under the preregistration's
falsification rule the common-shock payment-contingency claim is not
supported in this domain at the registered alpha, and no secondary
result below rescues it. This is a failed primary, reported failed.

## 1. Gate: cultivation input module merge

Location found: deposit doi:10.21421/D2/HDEUKU, file 6590
(`6. Cultivation.zip`, already pinned in `data/icrisat_file_6590`),
nested member `6. Cultivation/Data on Cultivation Input Details of
SAT India.zip` (SHA-256 of the nested zip and all merge diagnostics
in `gate2_family2_results.json`), containing
`Data on Cultivation Input Details of SAT India.csv`: 394,815 rows,
748 households, 2009-2014, seasons Kharif/Rabi/Annual/Perennial/
Summer. Columns: household, year, plot code, plot area, season,
operation, labour type, work hours, wage, material name/type/unit,
material quantity/rate/value, material source, remarks. Aggregation
to household-year-plot-season follows the deposit's own
data-management program (file 8995): labour value is the sum of the
row wage field, material cost the sum of material value. Plot codes
and seasons are whitespace-normalised before merging (the raw files
carry padded variants such as `A   ` and `Kharif    `).

Merge coverage against the SAT cropping module aggregated to
household-year-subplot-season-contract (15,177 units: OW 13,120,
LI 1,316, SI 741):

- Input module present for 99.9 percent of all units, 100 percent of
  LI units and 100 percent of SI units, in every year 2009-2014.
- Input-module plot area equals cropping-module plot area wherever
  both are recorded (share 1.00 to the precision recorded), so the
  merge key is the same subplot, not a neighbouring one.
- Only 2 input-module units have no cropping-module counterpart.

Cost-sharing: the module records operation, labour type
(family/hired/exchange/bullock), material, quantity, value and
material source (own 1, purchased 2, loan/credit 3, hired 4,
other/gift-exchange 5). It has no field for who bore the cost as
between landlord and tenant and no contractual share rate; remarks
mention "share" in 12 of 394,815 rows and "landlord" in none.
Cost-sharing therefore remains unrecorded, exactly as the
preregistration names it among the confounds. What the merge does
deliver is the input margin itself, per acre by contract
(mean / median, Rs per acre per season unit):

| type | material | labour value | total input | work hr/acre | hired share of labour value |
|---|---|---|---|---|---|
| LI fixed rent | 6,412 / 4,575 | 6,820 / 3,885 | 13,233 / 8,497 | 338 / 188 | 0.40 / 0.40 |
| SI share | 4,455 / 3,502 | 4,615 / 2,500 | 9,071 / 6,163 | 219 / 116 | 0.40 / 0.33 |
| OW own | 5,111 / 3,575 | 5,983 / 3,760 | 11,094 / 7,403 | 295 / 192 | 0.32 / 0.29 |

Share plots use materially less input per acre than fixed-rent plots
(total input mean ratio 0.69), consistent with the Marshallian
margin and/or with poorer tenants and worse plots selecting into
share contracts; the gate descriptives cannot separate those, and
no causal reading is made. Material value by source: purchased is
the largest share in all three types (LI 53 percent, SI 57 percent,
OW 53 percent); loan/credit-financed material is 6.6 percent of
material value on LI plots against 1.2 percent on SI and 1.6 percent
on OW. If landlords share input costs on SI plots, that sharing is
invisible in this module and retained income defined as output minus
payment overstates the tenant's net position differentially; the
net-of-material-cost sensitivity in section 4 is labelled secondary
for exactly that reason.

## 2. Gate: same-subplot contract switching

Household-plot level (4,927 subplots, 2,877 observed in more than
one year, 1,116 ever leased in): 64 subplots ever carry both LI and
SI (63 LI+SI only, 1 LI+OW+SI); 106 ever change contract at all.
Household-plot-season level (7,161 subplots, 3,573 multi-year,
1,421 ever leased in): 54 ever carry both LI and SI. Consecutive
observations of the same household-plot-season give 8,016 transition
pairs: LI-to-LI 398, LI-to-SI 30, LI-to-OW 17; SI-to-SI 176,
SI-to-LI 30, SI-to-OW 11; OW-to-OW 7,342, OW-to-LI 8, OW-to-SI 4.
Sixty LI/SI transitions in either direction is enough to count and
to say plot fixed effects would rest on a thin switcher set; it is
not a basis for a switcher design at this sample size, and none was
registered.

## 3. Gate: village-merge unmatched, characterised

The bridge's 9.7 percent unmatched pooled SAT and East. SAT alone:
direct household-year match to the compiled file covers 95.6 percent
of units (LI 95.7, SI 96.2, OW 95.5 percent). Unmatched share by
year: 2009 9.5 percent, 2010 2.7, 2011 3.5, 2012 3.5, 2013 2.2,
2014 6.1 percent - concentrated in the first and last years, the
pattern of a compiled analysis sample with entry/exit trimming
rather than random key failure. Unmatched leased-in units: 84
(56 LI, 28 SI), 4.1 percent of leased-in units, spread over 207
households of 748. Directly unmatched units have higher median
payment per acre (Rs 5,000 against Rs 3,500 matched) and larger
median plot area (1.5 against 1.25 acres) at similar median output
per acre (Rs 13,333 against Rs 13,860), so dropping them would not
be neutral. Recovery: in the compiled file every household maps to
exactly one village and one state across all its years (0 of 1,161
households map to more than one), and village-year rainfall is
unique within village-year (160 cells). Assigning each household its
recorded village therefore recovers 91.8 percent of unmatched units;
village is then known for 99.6 percent of all SAT units and 99.6
percent of leased-in units. The 55 still-unmatched units (47 OW,
5 LI, 3 SI; households absent from the compiled file entirely) are
excluded from village-level analysis. SAT villages: 18 across
Andhra Pradesh (2), Gujarat (4), Karnataka (4), Madhya Pradesh (2),
Maharashtra (4), Telangana (2); 12 villages contain both leased
contract types among eligible units (16 villages contain any
eligible leased-in unit; two Gujarat villages contribute none).

Gate criteria (the preregistration states no numeric threshold; these
operational criteria were fixed in the script before any outcome was
estimated): input merge at least 95 percent of leased-in units
(actual 100 percent); village known or recoverable for at least 95
percent of leased-in units (actual 99.6 percent); both contract
types in at least 8 villages (actual 12). Gate passes. Had it
failed, no outcome would have been estimated.

## 4. Family 2 holdout, as registered

Design as run, once. Sample flow: 2,049 leased-in SAT units with
known village; 1,886 with positive output, payment and shock;
90 with non-positive retained income excluded from the log outcome
(58 LI, 32 SI, reported because exclusion is itself contract-related);
1,796 primary-eligible units (1,209 LI, 587 SI). Outcome: log
retained income per acre, retained defined as output minus payment
per acre as in the bridge. Shock: leave-one-out village-year mean
log output per acre over all contract types, centred at 9.598.
Villages split once, stratified by state, seed 20261215: holdout
Aurepalle, Belladamadugu, Chatha, Kalman, Kanzara, Pamidipadu,
Rampur Kalan, Tharati (785 LI, 343 SI units); training Dokur,
JC Agraharam, Kapanimbargi, Kinkhed, Makhiyala, Markabbinahalli,
Papda, Shirapur (424 LI, 244 SI). Reweighting: exponential tilting
within year-season strata so each contract group's weighted mean
payment equals the stratum pooled mean, done separately within each
split; effective sample sizes holdout LI 578 of 785, SI 238 of 343
(training LI 354 of 424, SI 209 of 244); maximum weight 10.5 in the
holdout, driven by small Summer strata; 8 holdout stratum-groups
(Annual/Perennial/Summer cells with one or two units, mostly
single-contract strata where tilting has nothing to match against)
could not be tilted to target and kept weight 1, all listed in the
results file. Within strata containing both contract types the
matched-mean target is met; overall weighted mean payment still
differs (holdout LI Rs 4,110, SI Rs 4,556) because SI units are
concentrated in Annual strata with higher payments, which the
year-season fixed effects absorb. Specification: weighted least
squares of log retained on SI, centred shock, SI-by-shock, and
year-season fixed effects; village-clustered standard errors;
primary p-value by wild cluster bootstrap (999 Rademacher
replications, null imposed), because 8 held-out village clusters is
few for cluster asymptotics. Holm correction over the four family
tests at alpha 0.01.

Results:

| test | estimate | SE / basis | raw p | Holm p | reject at 0.01 |
|---|---|---|---|---|---|
| Primary SI x shock, holdout | -0.372 | cluster SE 0.179, 95% CI [-0.796, 0.052] | 0.233 (wild bootstrap); 0.076 (cluster t, 7 df) | 0.466 | no |
| Companion residual variance ratio SI/LI, holdout | 0.615 (log ratio -0.486) | permutation within village-year, 999 | 0.376 | 0.466 | no |
| Rainfall-proxy SI x rain-z, holdout | -0.184 per SD | cluster SE 0.060 | 0.019 | 0.075 | no |
| Owned-arm OW x shock control, holdout | -0.308 | cluster SE 0.105 | 0.022 | 0.075 | no |

Training villages, same specification: SI x shock +0.109 (cluster
SE 0.280). The sign flip between training and holdout villages is
itself the finding about stability: whatever slope difference exists
is village-set-dependent at this scale. Shock main effect in the
holdout is 1.096 (SE 0.103) for fixed-rent plots, so the implied
share-plot slope is 0.72; SI main effect at the centred shock is
-0.125 (SE 0.100). Weighted R-squared: full model 0.212; simpler
competitor contract-main-effect-no-interaction 0.209; village-year
mean output alone 0.206. The interaction adds 0.003-0.006 of
weighted R-squared over the named simpler competitors - it does not
survive them in any substantive sense, whatever its sign.

Controls, reported with the primary as registered. Owned plots:
within-village-year log payment-output correlation in holdout
villages is OW 0.288 (n 5,262), LI 0.387 (n 818), SI 0.649 (n 358) -
payment covariation on owned plots stays at the fixed-rent level, as
in the bridge, and well below share plots. But the owned-by-shock
interaction in the retained-income specification is -0.308, close
to the share interaction -0.372, with raw p 0.022. Retained income
for owned plots subtracts a stated rental valuation, not a payment,
so the two interactions are not the same quantity; still, a slope
difference of this size on the no-contract arm means the holdout
pattern cannot be read as specific to state-contingent payment. It
is consistent instead with fixed-rent plots being selected on plot
quality whose returns load more on village-year conditions.
Shuffled contract labels within village-year-season (999
permutations, weights held at their unit values): permutation
interaction mean -0.077, SD 0.109, 2.5-97.5 percentiles
[-0.280, 0.141]; 0.2 percent of permutations reach the observed
magnitude. The permutation distribution is not centred exactly at
zero because many village-year-season cells contain one contract
type only and cannot shuffle, and because tilting weights stay
attached to units; the observed interaction is extreme against that
distribution even though it is not significant against village-level
sampling variation, which is the variation the holdout design must
answer to. Rainfall cross-check: interaction -0.184 per rainfall SD
(338 mm), same sign as the output-shock interaction, but the
rainfall main effect is -0.082 (SE 0.032) - more rain, lower
retained income on fixed-rent plots - so rainfall is not behaving
as a good-times proxy here (irrigated SAT villages; village-year
rainfall correlated only 0.12 with mean log output in the bridge).
Agreement of the interaction sign under a proxy whose main effect
disagrees is weak corroboration at best, and it does not survive
Holm in any case.

Secondary sensitivities, none of which can rescue the primary:
season-rent-period units only (n 359 holdout), interaction +0.393
(SE 0.649), wrong-signed; net of material cost per acre (log of
output minus payment minus material cost, n 1,003), interaction
-0.564 (SE 0.252); village-year-season fixed effects, interaction
+0.112 (SE 0.145), with the shock main effect not interpretable
because the leave-one-out shock is near-constant within cell. The
spread of these signs is the honest summary of robustness: there is
none at this scale.

## 5. What this closes and what it does not

Registered falsification: interaction zero or wrong-signed on
held-out villages at the registered alpha closes the common-shock
payment-contingency claim in this domain. The interaction is
right-signed but indistinguishable from zero at family alpha 0.01
under village-level inference, opposite-signed on training villages,
and matched in size by the no-contract arm. The claim is therefore
not supported in the VDSA SAT domain and is closed there as a
prediction result; the bridge result stands separately - share
payments do covary with realised output far more than fixed rents
(within-village-year log correlation 0.64 against 0.33), which is a
measurement fact about the contract, not evidence that retained
income is insulated at matched mean payment once village-level
variation is priced in. Power was registered in advance as large
interactions only (roughly 0.15-0.30 log points per unit shock after
clustering); the holdout point estimate is inside that range and the
cluster standard error (0.179, 8 clusters) is what defeats it. A
design that could settle this needs many more villages or a
randomised fixed-versus-share arm, not re-analysis of these 16
villages. No tuning after this outcome run will be done on this
family; any future attempt is a new registration on new data.

## Files

- `gate2_family2.py` - gate computations, gate criteria, and (only
  on gate pass) the holdout family exactly as run.
- `gate2_family2_results.json` - every number above,
  machine-readable, including per-stratum tilting diagnostics,
  switching matrices, and unmatched characterisation.
- Inputs are the already-pinned downloads in `data/` (ICRISAT
  Dataverse files 6590 and 8992, SAT cropping workbook); the input
  module was read from inside file 6590, no new download was needed.
  VDSA data are CC BY 4.0; acknowledge ICRISAT through
  doi:10.21421/D2/HDEUKU.
