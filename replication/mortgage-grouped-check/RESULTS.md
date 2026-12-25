# Result: mortgage error ranges by whole lender and county

Shehzad Ahmed. Run once on 25 December 2026, after the plan was saved in
commit `d19e12f`. Numbers are in `results.json`.

## Short version

Grouping by lender makes the error ranges about two to five times wider
than published.

- **Study 104 (Maine and Montana).** The main result still passes. Three
  of its other four terms do not. Under the plan, its pass is only partly
  kept.
- **Study 102 (Vermont and Wyoming).** The two terms that had passed no
  longer do. The reading is "cannot tell".
- **F8 (New Hampshire and Idaho).** The same. Only the comparison with
  shuffled labels still passes.
- **The drop from 104 to F8.** It is 1.7 grouped standard errors. The
  reading is "cannot tell". The data do not show that the effect shrank.

The registered outcomes in the record are not relabelled.

## Did the rebuilt tests match?

Yes. All six downloaded files match their recorded SHA-256 values. All
three rebuilt fits match the recorded counts and AUC values within the
limits set in the plan.

## Numbers

"Old error" is the published standard error. "New error" is the largest of
the four described in the plan. In practice that was the lender value or
one very close to it. A corrected p-value below 0.01 passes.

| Test and term | Estimate | Old error | New error | New 95% range | Corrected p | Before | Now |
|---|---|---|---|---|---|---|---|
| 102 crossover | +0.0326 | 0.0103 | 0.0235 | [-0.0151, 0.0803] | 0.186 | Pass | Fail |
| 102 gain in wide problems | +0.0175 | 0.0098 | 0.0241 | [-0.0313, 0.0664] | 0.236 | Fail | Fail |
| 102 advantage of simple model in local ones | +0.0151 | 0.0035 | 0.0096 | [-0.0043, 0.0345] | 0.186 | Pass | Fail |
| 104 crossover | +0.0528 | 0.0055 | 0.0173 | [0.0183, 0.0873] | 0.0064 | Pass | Pass |
| 104 gain in wide problems | +0.0357 | 0.0051 | 0.0161 | [0.0036, 0.0678] | 0.030 | Pass | Fail |
| 104 advantage of simple model in local ones | +0.0171 | 0.0021 | 0.0061 | [0.0049, 0.0294] | 0.0102 | Pass | Fail |
| 104 calibration gain | +0.0102 | 0.0020 | 0.0080 | [-0.0056, 0.0261] | 0.101 | Pass | Fail |
| F8 crossover | +0.0129 | 0.0039 | 0.0160 | [-0.0191, 0.0449] | 0.733 | Pass | Fail |
| F8 gain in wide problems | +0.0082 | 0.0036 | 0.0164 | [-0.0246, 0.0410] | 0.733 | Fail | Fail |
| F8 advantage of simple model in local ones | +0.0047 | 0.0014 | 0.0052 | [-0.0057, 0.0151] | 0.733 | Pass | Fail |
| F8 calibration gain | +0.0012 | 0.0014 | 0.0071 | [-0.0131, 0.0155] | 0.733 | Fail | Fail |

The shuffled-label comparison was not redone. Its recorded p-value stays
in each family. It passes in 104 and F8, and could never pass in 102.

In Study 104, two of the lost terms stay above zero but fall short of the
registered threshold. The calibration gain now has a range that includes
zero.

## Why the ranges grew

Lenders matter far more than counties. Many lenders appear, but a few
handle a large share of the applications. In Study 104, 248 lenders appear
in the wide problems and 544 in the local ones. Allowing for their unequal
sizes, that is worth about 38 and 25 lenders of equal size.

No single lender drives the main result. Leaving out one lender at a time,
the crossover stays between 0.021 and 0.043 in 102, 0.045 and 0.059 in 104,
and 0.005 and 0.018 in F8.

## Two notes added after seeing the result

Neither was planned.

1. **The remaining pass is narrow.** The plan set 71 degrees of freedom
   for Study 104, from its 72 counties. With 24, based on the roughly 25
   lenders of equal size, the corrected p-value would be 0.011 instead of
   0.0064, and the crossover would just miss.
2. **The new errors were checked another way.** A formula that uses no
   redrawing gives 0.0173 for the 104 crossover by lender, the same as
   the resampled value, and 0.0157 for F8, against 0.0160. The script is
   `crosscheck_unplanned.py`.

## Limits

The predictions were held fixed, so the uncertainty from training on one
year of lenders is not covered. The 104 and F8 errors were combined as if
the two tests were independent, although some lenders appear in both.
