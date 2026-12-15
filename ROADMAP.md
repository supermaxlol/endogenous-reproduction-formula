# Roadmap

Sequence matters. No automatic extension: each block starts when the
previous gate passes, not when drafting gets ahead of verification.
Drafting ahead is allowed; integration and publication are gated.

## Now: stabilise and publish

1. Continuous integration to green on the development branch:
   fetch verdict, fix per file in parallel, audit before every push,
   resync parallel test lanes, repeat. Verify lane verdicts are real
   code errors, not infrastructure, before trusting them.
2. Integrate stages 1291–1316 in order once the base is green
   (one stage is documentation only), compile, fix to error-free.
3. Publish: manifest and axiom-log synchronisation from a full build
   log, documentation refresh, release notes with every strengthened
   hypothesis and restated statement listed, release checks passing,
   then release. Tell readers only when it is actually out.

## Closure programme 1317–1366

Drafted separate; integration only on the author's word, in
milestone order:

- 1317–1321 deterministic endogenous core: canonical state,
  household and firm optimality binding, factor-price clearing,
  deterministic equilibrium.
- 1322–1326 domain and existence: admissible domain, viability
  bounds, whole-domain successor closure (kernel), correspondence
  regularity, finite-horizon existence. Stopping point 1326.
- 1327–1331 infinite reproduction: uniform bounds, intertemporal
  budget and transversality, claim valuation, stationary
  convergence, infinite reproducing economy. **1331 is the primary
  target and release point.**
- 1332–1336 stochastic closure.
- 1337–1341 governance closure.
- 1342–1346 ESC closure. Stopping point 1346.
- 1347–1351 general productive network.
- 1352–1356 distribution and welfare.
- 1357–1361 robustness and empirical interface.
- 1362–1366 architecture and release. Stopping point 1366.

## Two-sector two-owner sprint

After stabilisation and the 1291–1316 publication: a small complete
model — two sectors, two owners — where state, derived actions,
transition, kernel, and capture can all be exhibited jointly with
numbers. The sprint is the discriminating test of whether the pieces
compose. Design exists; construction has not started.

## TEER programme 1467–1566

Recorded as planning baseline, not started. Milestones: ontology;
physical reproduction; ownership; ESC claims; coordination;
financial closure; institutional reproduction; viability and P8 as
the principal milestone; generality; validation and release. Gates
at 1476, 1496, 1516, 1536, 1546, 1566. Rules: reuse before
rebuilding; supplied-versus-derived tables; preserve negatives;
separate formal proof, simulation, and empirical work; every
milestone independently publishable.

Intermediate recorded roadmaps — general production, human economy,
monetary system, ownership finance, decentralised coordination,
macro and crises, public and ecological, international, empirical,
implementation (1367–1416); post-wage branch with primary stopping
point at its transition milestone (1417–1466) — are planning
baseline in the same sense: recorded, sequenced after the closure
core is stable, not commitments and not started.

## Empirical track, in parallel

- Five-organ ablation: 32 configurations plus alternative
  architectures (FIVE_ORGANS.md).
- One discriminating institutional prediction, stated before looking
  at the data, tested against real arrangements, compared with
  simpler models.
- Calibration and identification limits stated as results, not
  footnotes: what the data cannot distinguish is part of the theory.

## Gates that do not move

Honest labels. Non-vacuity witness for every main result. Negative
result in every stage. Audit system run before every push. Publish
only after green build, axiom audit, and release check. Milestones
closed only after review and release.
