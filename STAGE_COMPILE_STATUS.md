# Stage compile status 1147-1416 — 2026-12-15

Snapshot from latest fetched CI lane logs (runs 09:59-11:17 UTC, 15:59-17:17 Asia/Dhaka) and main branch run at d754b78 (failure, 31 formal error lines in 4 files: 1244, 1249, 1269, 1287). Local lean-work has an unpushed head 5f9528d plus uncommitted edits to those 4 files; those fixes are not CI-verified.

## Definitions (no clean invented)

- VERIFIED CLEAN: explicit CLEAN verdict (audited declarations, 0 sorryAx, 0 errors) in the named lane at the named head.
- FAILING: verdict FAIL with audited declarations and own-module errors.
- BLOCKED / UNKNOWN: verdict FAIL with 0 audited — a dependency failed first, own code never reached. Not evidence the stage is wrong, and not evidence it is right.
- UNKNOWN: no lane verdict exists (1291-1316 have no dedicated lane; 1391-1416 have no lane yet).
- DOC-ONLY: 1315, no Lean module by design.

## Totals (270 stages)

- VERIFIED CLEAN: 139
- BLOCKED / UNKNOWN: 62
- UNKNOWN: 51
- FAILING: 14
- BLOCKED: 2
- DOC-ONLY: 1
- UNKNOWN (current file): 1

- 1147-1290 (Integrated branch stages): VERIFIED CLEAN 108, BLOCKED / UNKNOWN 32, FAILING 4
- 1291-1316 (Drafts, no lane): UNKNOWN 25, DOC-ONLY 1
- 1317-1366 (Closure drafts): BLOCKED / UNKNOWN 30, VERIFIED CLEAN 15, FAILING 4, BLOCKED 1
- 1367-1416 (Next-50 drafts): UNKNOWN 26, VERIFIED CLEAN 16, FAILING 6, UNKNOWN (current file) 1, BLOCKED 1

## Failing stages (own errors, fix these first)

- 1244 FiniteHorizonComputeEquilibriumExistence — lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 9, sorryAx 1, errors 2
- 1249 EndogenousIncomeExpenditureSaving — lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 14, sorryAx 0, errors 5
- 1269 ConstitutionalSafeguards — lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 20, sorryAx 0, errors 1
- 1287 MarkovGovernance — lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 17, sorryAx 4, errors 23
- 1319 FirmOperatorJointOptimality — lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 14, sorryAx 1, errors 1
- 1353 HeterogeneousHouseholdWelfare — lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 31, sorryAx 1, errors 2
- 1359 BenchmarkEconomicModels — lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 60, sorryAx 1, errors 2
- 1365 EndToEndEconomicCaseStudy — lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 55, sorryAx 2, errors 1
- 1380 PriceLevelAndInflationDynamics — lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 35, sorryAx 1, errors 1
- 1381 DebtIndependentMonetaryEquilibrium — lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 32, sorryAx 1, errors 1
- 1383 FinancialScreeningAndMonitoring — lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 43, sorryAx 5, errors 2
- 1385 OwnershipBasedFinancialIntermediation — lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 57, sorryAx 1, errors 1
- 1386 CompetitiveOwnershipFinanceEquilibrium — lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 38, sorryAx 2, errors 4
- 1389 IncentiveCompatibleAllocation — lean-ci-test/draft-h@b476e5c 10:00 UTC; audited 32, sorryAx 0, errors 3

## Blocked by import duplicate

- 1325 EquilibriumCorrespondenceRegularity and 1371 GeneralProductionEquilibrium: import fails, environment already contains SetValuedGND.priceAdjust from ArrowDebreuGeneral. Dedup validation lane lean-ci-test/blocker-check@9a91a82 succeeded; fix not yet landed on main or resynced into draft lanes.

## Full stage-by-stage table

| Stage | Module | Status | Evidence (lane@head, time) | Note |
|---:|---|---|---|---|
| 1147 | ComputeCapitalTransition | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1148 | ComputeAssetRegister | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1149 | ComputeFirmBudgetPath | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 16, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1150 | ComputeReplacementPolicy | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 15, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1151 | ComputeCapacityUtilisation | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1152 | ComputeWorkloadScheduling | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1153 | HeterogeneousComputeOperators | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1154 | CostBasedComputeDispatch | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1155 | DynamicOperatorMarketClearing | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1156 | ComputeProjectViabilityPath | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1157 | ComputeOperatorEntryExit | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1158 | StrategicComputeCompetition | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1159 | ComputeCapacityRationing | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 15, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1160 | TiedBottleneckRentAllocation | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1161 | OperatorCapacityInvestment | VERIFIED CLEAN | lean-ci-test-2/main@eccd309 2026-12-15 11:14 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1162 | ComputeCapacityCycles | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1163 | LongRunComputeIndustryEquilibrium | VERIFIED CLEAN | lean-ci-test-4/main@24c3f69 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1164 | ComputeDemandGrowthCapacity | VERIFIED CLEAN | lean-ci-test-2/main@eccd309 2026-12-15 11:14 UTC; audited 16, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1165 | OperatorValueBounds | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1166 | ComputeCompetitionWelfare | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1167 | ComputeAugmentedProduction | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1168 | NetOutputAfterComputeCosts | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1169 | FirmOptimalComputeDemand | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1170 | ComputeFactorSubstitution | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1171 | GoodsComputeResourceConstraint | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1172 | HouseholdComputeDemand | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1173 | FirmComputeInvestmentFunding | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1174 | JointGoodsLabourComputeClearing | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1175 | StationaryProductiveComputePath | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1176 | ProductiveComputeEquilibrium | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 5, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1177 | PartialDepreciationHouseholdSaving | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1178 | CRRAComputeHouseholds | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 7, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1179 | TransitionDividendLabour | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1180 | WorkerSavingPartialDepreciation | VERIFIED CLEAN | lean-ci-test-3/batch-e@c573e79 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1181 | UnequalPatienceComputeGE | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1182 | HouseholdPortfolioComputeEquilibrium | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1183 | NoBorrowingComputeEquilibrium | VERIFIED CLEAN | lean-ci-test-3/batch-e@c573e79 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1184 | StationaryPartialDepreciationComputeGE | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1185 | ComputeTransitionStability | VERIFIED CLEAN | lean-ci-test-3/batch-d@a9b3296 11:15 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1186 | EndogenousReproducingEconomy | VERIFIED CLEAN | lean-ci-test-3/batch-e@c573e79 11:16 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1187 | ComputeDemandMarkovProcess | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1188 | ComputeTechnologyMarkovShocks | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1189 | CorrelatedComputeShockLaw | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1190 | StochasticComputeCapitalPolicy | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1191 | StochasticComputeDispatch | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1192 | StochasticComputeSolvency | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1193 | StochasticWorkerOwnerGEPartialDepreciation | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1194 | ComputeIncomeRiskSharing | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1195 | StationaryDistributionComputeGE | BLOCKED / UNKNOWN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1196 | StochasticProductiveComputeGE | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1197 | StateContingentComputeClaims | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1198 | VoluntaryComputeRiskPool | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1199 | ComputeReserveOptimization | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1200 | IncompleteMarketsComputeGE | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1201 | ComputeLossIncidence | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1202 | CommonModeComputeFailures | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1203 | ComputeNetworkShockPropagation | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1204 | ComputeSystemViability | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 20, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1205 | PostShockComputeRecovery | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1206 | ComputeResilienceWelfareBoundary | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1207 | EndogenousComputeSubscriptions | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1208 | ComputeEquityIssueClearing | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1209 | ComputeInvestmentFundingClearing | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1210 | RiskAdjustedComputeEquityValuation | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1211 | ComputeLiquidityCapitalCallEquilibrium | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1212 | OptimalComputeRetentionPayout | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1213 | ComputeSecondaryOwnershipMarket | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1214 | ComputeSupplierOwnerLossPriority | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 17, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1215 | ComputeEnterpriseResolution | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1216 | MultiProjectComputePortfolioGE | VERIFIED CLEAN | lean-ci-test/batch-a@9a3ef3c 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1217 | ComputeEventRevenueLedger | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 8, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1218 | EndogenousComputeEvidenceQuality | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1219 | DynamicComputeRecognitionAppeals | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1220 | ComputeAuditBudgetEquilibrium | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1221 | ComputeCommonModeAttestationEquilibrium | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1222 | ContingentComputePaymentRights | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1223 | ComputeEscrowReserveWaterfall | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1224 | ComputeSettlementReplayConsistency | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1225 | ComputeClaimsFinanceabilityBridge | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1226 | ESCDerivedComputeFinanceEquilibrium | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1227 | RepeatedComputeIssuanceVoting | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1228 | UnequalPatienceComputeVoting | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1229 | ComputeGovernanceCoalitions | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1230 | ComputeConstitutionalAmendments | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1231 | DynamicOwnershipVoteCaps | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1232 | ComputeControllerPrivateBenefits | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1233 | ComputeParticipationAccessGovernance | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1234 | ComputeGovernanceAppeals | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1235 | StateContingentComputeGovernance | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1236 | SeparationOfComputePowers | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1237 | DynamicComputeEquilibriumState | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 15, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1238 | ComputeFeasibleStateInvariant | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1239 | OperatorBestResponseCorrespondence | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1240 | HouseholdBestResponseCorrespondence | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1241 | ContractGovernanceCorrespondence | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1242 | ComputeMarketClearingMap | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1243 | ComputeBudgetWalrasConsistency | VERIFIED CLEAN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1244 | FiniteHorizonComputeEquilibriumExistence | FAILING | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 9, sorryAx 1, errors 2 | own-module errors in verdict |
| 1245 | ComputeEquilibriumMultiplicityBoundaries | BLOCKED / UNKNOWN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1246 | ComputeEquilibriumViability | BLOCKED / UNKNOWN | lean-ci-test/batch-b@b93d36a 11:13 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1247 | SuppliedConsistencyAudit | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1248 | EndogenousLabourAndHours | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 12, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1249 | EndogenousIncomeExpenditureSaving | FAILING | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 14, sorryAx 0, errors 5 | own-module errors in verdict |
| 1250 | OperatorSupplyAttainability | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1251 | FundingPortfolioAndGoodsClosure | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1252 | ESCBookBudgetDynamics | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 23, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1253 | GovernanceFeedbackAndAmendment | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1254 | InvariantDomainAndTruncation | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1255 | EndogenousDateConsistency | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1256 | EndogenousFiniteHorizonExistence | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1257 | OwnershipShareMap | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1258 | EqualPatienceFrozen | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1259 | UnequalPatienceLimit | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1260 | ZeroCapitalExit | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1261 | LeviesAndInheritance | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1262 | ConcentrationBounds | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1263 | OwnershipCapstone | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1264 | ConstitutionMenu | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1265 | VotingRulesOnMenu | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 18, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1266 | AmendmentBackwardInduction | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 35, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1267 | AmendmentCycles | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 13, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1268 | EndogenousAccess | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 24, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1269 | ConstitutionalSafeguards | FAILING | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 20, sorryAx 0, errors 1 | own-module errors in verdict |
| 1270 | GovernedEconomyFinite | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1271 | FiniteToInfinite | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1272 | TransversalityNoBubble | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1273 | StationaryIntegratedPath | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1274 | IntegratedConvergence | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1275 | ViabilityForever | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1276 | InfiniteCapstone | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1277 | FixedPointToolkit | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 9, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1278 | StochasticFiniteCRRA | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 23, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1279 | StochasticContextFromChoices | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1280 | StochasticCRRAInfinite | VERIFIED CLEAN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 10, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1281 | ComputeCapitalInvariantLaw | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1282 | StochasticOwnershipLimit | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1283 | CRRAMultiplicity | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1284 | StochasticCapstone | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1285 | IssuanceFloorFixedPoint | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1286 | FloorDesignCosts | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1287 | MarkovGovernance | FAILING | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 17, sorryAx 4, errors 23 | own-module errors in verdict |
| 1288 | InfiniteAmendmentCycles | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1289 | Entrenchment | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1290 | FinalCapstone | BLOCKED / UNKNOWN | lean-ci-test/batch-c@73ea05e 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1291 | DebtContractPrimitive | UNKNOWN | no lane | no lane verdict fetched |
| 1292 | DebtRegimeEquilibrium | UNKNOWN | no lane | no lane verdict fetched |
| 1293 | RegimeComparisonFrame | UNKNOWN | no lane | no lane verdict fetched |
| 1294 | InvestmentEquivalence | UNKNOWN | no lane | no lane verdict fetched |
| 1295 | CollateralConstraint | UNKNOWN | no lane | no lane verdict fetched |
| 1296 | LossIncidenceRegimes | UNKNOWN | no lane | no lane verdict fetched |
| 1297 | OwnershipDynamicsRegimes | UNKNOWN | no lane | no lane verdict fetched |
| 1298 | DefaultFragility | UNKNOWN | no lane | no lane verdict fetched |
| 1299 | WelfareComparison | UNKNOWN | no lane | no lane verdict fetched |
| 1300 | R0DominanceConditions | UNKNOWN | no lane | no lane verdict fetched |
| 1301 | EvidenceLayerLink | UNKNOWN | no lane | no lane verdict fetched |
| 1302 | OwnershipDebtCapstone | UNKNOWN | no lane | no lane verdict fetched |
| 1303 | ExitPrimitive | UNKNOWN | no lane | no lane verdict fetched |
| 1304 | IndividualLockIn | UNKNOWN | no lane | no lane verdict fetched |
| 1305 | CoordinationLockIn | UNKNOWN | no lane | no lane verdict fetched |
| 1306 | BufferStarvation | UNKNOWN | no lane | no lane verdict fetched |
| 1307 | GovernanceExit | UNKNOWN | no lane | no lane verdict fetched |
| 1308 | LockInCapstone | UNKNOWN | no lane | no lane verdict fetched |
| 1309 | ObservableMap | UNKNOWN | no lane | no lane verdict fetched |
| 1310 | ComparativeStaticsCollateral | UNKNOWN | no lane | no lane verdict fetched |
| 1311 | ComparativeStaticsConcentration | UNKNOWN | no lane | no lane verdict fetched |
| 1312 | ComparativeStaticsRevaluation | UNKNOWN | no lane | no lane verdict fetched |
| 1313 | IdentificationLimits | UNKNOWN | no lane | no lane verdict fetched |
| 1314 | ParameterBounds | UNKNOWN | no lane | no lane verdict fetched |
| 1315 | (doc only) | DOC-ONLY | — | no Lean module by design |
| 1316 | BridgeCapstone | UNKNOWN | no lane | no lane verdict fetched |
| 1317 | CanonicalEconomicState | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1318 | HouseholdOptimalityBinding | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1319 | FirmOperatorJointOptimality | FAILING | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 14, sorryAx 1, errors 1 | own-module errors in verdict |
| 1320 | EndogenousFactorPriceClearing | VERIFIED CLEAN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 14, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1321 | DeterministicEndogenousEquilibrium | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1322 | EconomicallyAdmissibleDomain | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1323 | ViabilityAndDomainBounds | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1324 | WholeDomainSuccessorClosure | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1325 | EquilibriumCorrespondenceRegularity | BLOCKED | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 1 | import duplicate SetValuedGND.priceAdjust (base blocker, dedup lane blocker-check@9a91a82 success, not yet landed/resynced) |
| 1326 | FiniteHorizonEndogenousExistence | BLOCKED / UNKNOWN | lean-ci-test/draft-a@4acdcf3 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1327 | UniformFiniteHorizonBounds | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1328 | IntertemporalBudgetAndTVC | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1329 | FundamentalClaimValuation | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1330 | EndogenousStationaryConvergence | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1331 | InfiniteReproducingEconomy | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1332 | CompactStochasticCapitalState | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1333 | InvariantLawRefinementLimit | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1334 | PathwiseSolvencyAndRiskSharing | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1335 | StochasticHouseholdFirmOptimality | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1336 | StochasticEndogenousEquilibrium | BLOCKED / UNKNOWN | lean-ci-test/draft-b@ced5e3b 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1337 | MarkovPerfectGovernanceExistence | BLOCKED / UNKNOWN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1338 | EndogenousParticipationAndVoting | BLOCKED / UNKNOWN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1339 | GovernanceProductionFeedback | BLOCKED / UNKNOWN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1340 | ConstitutionalIntegrityAndSafeguards | BLOCKED / UNKNOWN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1341 | StochasticGovernedEconomy | BLOCKED / UNKNOWN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1342 | EconomicEventRecognition | VERIFIED CLEAN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 39, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1343 | AdversarialEvidenceAndTruth | VERIFIED CLEAN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 33, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1344 | StateContingentContractFormation | VERIFIED CLEAN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 44, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1345 | DisputeAppealAndResolution | VERIFIED CLEAN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 35, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1346 | ESCIntegratedSettlementEquilibrium | VERIFIED CLEAN | lean-ci-test/draft-c@0338c9f 09:59 UTC; audited 41, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1347 | MultiSectorProductionNetwork | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 53, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1348 | EndogenousFactorAndGoodsPrices | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 24, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1349 | FirmEntryExitAndCapacity | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 26, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1350 | NetworkClearingAndBottlenecks | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 11, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1351 | ProductiveProjectPortfolioEquilibrium | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 24, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1352 | EndogenousWealthDistribution | BLOCKED / UNKNOWN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1353 | HeterogeneousHouseholdWelfare | FAILING | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 31, sorryAx 1, errors 2 | own-module errors in verdict |
| 1354 | SocialChoiceAndWelfareCriteria | BLOCKED / UNKNOWN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1355 | AccessParticipationAndProtection | BLOCKED / UNKNOWN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1356 | DistributionalIncidenceAndLossAllocation | VERIFIED CLEAN | lean-ci-test-2/draft-d@8be3de2 11:14 UTC; audited 39, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1357 | UnifiedBoundaryAndFailureAtlas | BLOCKED / UNKNOWN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1358 | ComparativeStaticsAndSensitivity | BLOCKED / UNKNOWN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1359 | BenchmarkEconomicModels | FAILING | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 60, sorryAx 1, errors 2 | own-module errors in verdict |
| 1360 | EmpiricalIdentificationAndCalibration | BLOCKED / UNKNOWN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1361 | ReproducibleEconomicExperiments | VERIFIED CLEAN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 27, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1362 | CanonicalModelArchitecture | VERIFIED CLEAN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 62, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1363 | GlobalAssumptionAndDependencyAudit | BLOCKED / UNKNOWN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1364 | FullFormalVerificationFreeze | VERIFIED CLEAN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 54, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1365 | EndToEndEconomicCaseStudy | FAILING | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 55, sorryAx 2, errors 1 | own-module errors in verdict |
| 1366 | EndogenousReproducingEconomyRelease | BLOCKED / UNKNOWN | lean-ci-test-2/draft-e@deefde5 11:14 UTC; audited 0, sorryAx 0, errors 0 | FAIL with 0 audited: dependency failed first, own code not reached |
| 1367 | GeneralProductionTechnology | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 28, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1368 | HeterogeneousFirmTechnology | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 20, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1369 | InputSubstitutionAndComplementarity | UNKNOWN (current file) | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 28, sorryAx 0, errors 0 | CLEAN at draft-f@1f20269 10:00 UTC, but draft edited afterwards (11:47 UTC); current file unverified |
| 1370 | EndogenousInnovationAndRND | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 28, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1371 | GeneralProductionEquilibrium | BLOCKED | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 0, sorryAx 0, errors 1 | import duplicate SetValuedGND.priceAdjust (base blocker, dedup lane blocker-check@9a91a82 success, not yet landed/resynced) |
| 1372 | LifecycleHouseholdEconomy | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 29, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1373 | EndogenousHumanCapital | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 39, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1374 | LabourSearchAndMatching | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 32, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1375 | DemographyAndMigration | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 44, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1376 | IntergenerationalOwnershipReproduction | VERIFIED CLEAN | lean-ci-test/draft-f@1f20269 10:00 UTC; audited 28, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1377 | RealAndNominalEconomy | VERIFIED CLEAN | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 40, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1378 | EndogenousLiquidityDemand | VERIFIED CLEAN | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 36, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1379 | PaymentMediaAndSettlementEquilibrium | VERIFIED CLEAN | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 35, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1380 | PriceLevelAndInflationDynamics | FAILING | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 35, sorryAx 1, errors 1 | own-module errors in verdict |
| 1381 | DebtIndependentMonetaryEquilibrium | FAILING | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 32, sorryAx 1, errors 1 | own-module errors in verdict |
| 1382 | StateContingentOwnershipContracts | VERIFIED CLEAN | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 32, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1383 | FinancialScreeningAndMonitoring | FAILING | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 43, sorryAx 5, errors 2 | own-module errors in verdict |
| 1384 | AgencyAndMoralHazardEquilibrium | VERIFIED CLEAN | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 47, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1385 | OwnershipBasedFinancialIntermediation | FAILING | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 57, sorryAx 1, errors 1 | own-module errors in verdict |
| 1386 | CompetitiveOwnershipFinanceEquilibrium | FAILING | lean-ci-test-2/draft-g@26be5e4 11:15 UTC; audited 38, sorryAx 2, errors 4 | own-module errors in verdict |
| 1387 | DecentralisedEquilibriumImplementation | VERIFIED CLEAN | lean-ci-test/draft-h@b476e5c 10:00 UTC; audited 29, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1388 | EndogenousPriceDiscovery | VERIFIED CLEAN | lean-ci-test/draft-h@b476e5c 10:00 UTC; audited 37, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1389 | IncentiveCompatibleAllocation | FAILING | lean-ci-test/draft-h@b476e5c 10:00 UTC; audited 32, sorryAx 0, errors 3 | own-module errors in verdict |
| 1390 | CoalitionStabilityAndMarketEntry | VERIFIED CLEAN | lean-ci-test/draft-h@b476e5c 10:00 UTC; audited 28, sorryAx 0, errors 0 | explicit CLEAN verdict |
| 1391 | MarketPlannerEquivalenceAndLimits | UNKNOWN | no lane | no lane verdict fetched |
| 1392 | AggregateEconomicFluctuations | UNKNOWN | no lane | no lane verdict fetched |
| 1393 | BusinessCycleRiskSharing | UNKNOWN | no lane | no lane verdict fetched |
| 1394 | SystemicCrisisAndContagion | UNKNOWN | no lane | no lane verdict fetched |
| 1395 | DebtIndependentMacroeconomicStabilisation | UNKNOWN | no lane | no lane verdict fetched |
| 1396 | MacroeconomicViabilityAndResilience | UNKNOWN | no lane | no lane verdict fetched |
| 1397 | PublicGoodsAndCollectiveInvestment | UNKNOWN | no lane | no lane verdict fetched |
| 1398 | EndogenousFiscalAndLevySystem | UNKNOWN | no lane | no lane verdict fetched |
| 1399 | ExternalitiesAndCommonResources | UNKNOWN | no lane | no lane verdict fetched |
| 1400 | NaturalCapitalAndClimateTransition | UNKNOWN | no lane | no lane verdict fetched |
| 1401 | IntergenerationalSocialWelfare | UNKNOWN | no lane | no lane verdict fetched |
| 1402 | InternationalTradeAndSpecialisation | UNKNOWN | no lane | no lane verdict fetched |
| 1403 | ExchangeRateAndCurrencyEquilibrium | UNKNOWN | no lane | no lane verdict fetched |
| 1404 | CrossBorderOwnershipAndSettlement | UNKNOWN | no lane | no lane verdict fetched |
| 1405 | SovereignAndCurrencyRisk | UNKNOWN | no lane | no lane verdict fetched |
| 1406 | OpenEconomyProductiveEquilibrium | UNKNOWN | no lane | no lane verdict fetched |
| 1407 | ObservableImplicationsOfOwnershipEconomies | UNKNOWN | no lane | no lane verdict fetched |
| 1408 | StructuralIdentificationAndCalibration | UNKNOWN | no lane | no lane verdict fetched |
| 1409 | InstitutionalEconomicEvidenceDataset | UNKNOWN | no lane | no lane verdict fetched |
| 1410 | ComparativeFinancialArchitecture | UNKNOWN | no lane | no lane verdict fetched |
| 1411 | OutOfSampleEconomicValidation | UNKNOWN | no lane | no lane verdict fetched |
| 1412 | ComparativeConstitutionalEconomics | UNKNOWN | no lane | no lane verdict fetched |
| 1413 | LegalContractEnforceabilityFramework | UNKNOWN | no lane | no lane verdict fetched |
| 1414 | OperationalIntegrityAndAdversarialResilience | UNKNOWN | no lane | no lane verdict fetched |
| 1415 | ProductiveFinanceTransitionPilots | UNKNOWN | no lane | no lane verdict fetched |
| 1416 | GeneralProductiveOwnershipTheoryRelease | UNKNOWN | no lane | no lane verdict fetched |

## Caveats

- Lane verdicts describe the lane head, not later local edits. Stage 1369 was CLEAN at draft-f@1f20269 then edited; counted UNKNOWN for current file.
- BLOCKED stages may contain their own errors that only appear once dependencies compile; error surface rotates downstream.
- Main branch is not green: d754b78 failed. Nothing in this table is a publication claim.

