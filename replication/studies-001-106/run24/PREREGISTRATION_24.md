# Study 24 Pre-registration: Economic Nested Layers, Ownership vs Debt, Global-Shock Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 24 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-economy, market, life,
or consciousness claim.

## Question
Studies 18-23: flat local coupling won where signal was locally
visible; nested layers won once roughly a fifth of signal variance
was shared global signal seen by sparse sensors (crossover a*=0.202).
Study 13: ownership kernels exceeded debt kernels under volatility
in a predecessor-iteration model. Registered question: in one
economic system with nested sector/region/market layers, does the
ownership-vs-debt ordering cross over as the global share a of shock
variance rises? Mechanism stated before running: debt carries a
fixed payment but higher mean retained income (investors in the
ownership arm take a larger expected share); pooling and reporting
diversify/inform local shocks, so debt's mean advantage should win
at low a, but no pool diversifies a common shock and the fixed
payment should kill buffers at high a, where state-contingent
ownership payments fall with income. Predicted crossover of
D(a) = score(ownership,stack,a) - score(debt,stack,a) inside
[0.1, 0.7], D(0.1) < 0, D(0.7) > 0, slope of D in a positive.
Also: at a=1 under ownership, nested stack beats flat and shuffled
(Study 23 signature in economic dress), and every layer ablation
hurts.

## System
400 paired replicates, horizon 200, shared streams across arms and
sweep values, fresh seed base 20271224. 64 firms, 8 sectors of 8,
2 regions of 4 sectors, 1 market. Sweep a in {0,0.1,...,1.0}.
Shock target for firm i: sqrt(1-a)*L_i(t) + sqrt(a)*G(t) + sector
offset (+0.3 even sectors, -0.3 odd); G and L_i piecewise constant,
redrawn N(0,1) every 10 steps. Income y = 1 + 0.5*(shock target).
Payments: debt arm pays fixed 0.80 per step; ownership arm pays
0.85*max(y,0) (state-contingent, higher expected payment, lower
retained variance). Consumption/upkeep 0.10 per step. Buffer x
starts 1.2, capped at 2.5 (excess distributed), firm dies
(absorbing, score 0 thereafter) if x < 0.
Architecture, two disclosed channels at equal total across flat and
stack: (i) reporting/estimate channel exactly as Study 23 - sparse
sector sensors (first firm per sector, dropout 0.25 per 10-step
block, observation noise sd 0.3, sensor estimate update rate 0.5),
layer states update rate 0.80 toward sensor reports / means of
lower layers, estimate feedback flat ring 0.30 vs sector/region/
market 0.18/0.08/0.04; production-plan mismatch cost
0.03*(estimate - shock target)^2 per step for alive firms.
(ii) risk-sharing transfer channel: flat ring neighbour buffer
equalisation 0.15 vs sector/region/market pool-mean equalisation
0.09/0.04/0.02 (total 0.15), alive firms only.
Outcome score: mean over firms of clipped buffer (dead = 0),
averaged steps 50-200, per replicate. Secondary outcomes: survival
fraction at horizon, mean shortfall. Executed as radCAD
Model/Simulation state-update blocks, replicates vectorised in
state arrays, one radCAD run per arm per sweep value.

## Arms
Ownership: stack, flat, shuffled (stack with firm-to-sector
assignment permuted for feedback and pools), no_sector, no_region,
no_market (ablations, no rescale, disclosed), isolated.
Debt: stack, flat, isolated. 10 arms x 11 sweep values.

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired per replicate; composite
p = max of legs. D(a) as above.
P1 Endpoint reversal: D(0) < 0 AND D(1) > 0.
P2 Monotone sweep: per-replicate least-squares slope of D(a) on a
   positive.
P3 Crossover location: D(0.1) < 0 AND D(0.7) > 0; crossover a*
   estimated by linear interpolation of mean D, bracket reported.
P4 Architecture at global end (ownership, a=1): stack beats flat
   AND stack beats shuffled.
P5 Ablation at global end (ownership, a=1): stack beats no_sector,
   no_region, and no_market (lower total coupling, disclosed).

## Secondary (BH FDR q=0.05, exploratory)
Adjacent D increments (10); ownership-vs-debt under flat at each a
(11); stack-vs-flat under ownership at each a (11); stack-vs-flat
under debt at each a (11); shuffled vs stack ownership each a (11);
ablations vs stack ownership at a=0.5 (3); survival ownership-vs-
debt stack at a=0 and a=1 (2). 59 contrasts.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. The
reporting channel and payment parameters are built in by
construction: this tests whether the conditional signature
(crossover geometry, locality, ablation) appears in an economic
nested-layer system, not that any real economy, firm, or market
behaves this way, and not that ownership is superior in general
(Study 13's no-general-ranking caution stands). Saturation,
ceiling, or floor reported as found.
