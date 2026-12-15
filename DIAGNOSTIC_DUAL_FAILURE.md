# Diagnostic (exploratory, unregistered): why dual-rate memory loses to single EMA

Date: 2026-12-15. ** Exploratory analysis only** — no new registered
claim. Sources: registered evidence from Studies 109–111
(`EMPIRICAL_RESULTS_MEMORY_TWORATE.md`, `..._ADAPTIVE.md`,
`..._MIXED.md`) plus the local diagnostic simulations described in
§2 (new seeds, not part of any registered run; oracle variants use
true switch times unavailable to any agent and serve only as bounds).

## 1. Decomposition from registered evidence (exact)

Dual policies carry upkeep 0.04/step vs single 0.02/step. In both
Study 109 (fixed weights) and Study 110 (expert weights), the
dual−single **net** gap decomposes exactly as

\[
\text{net gap} = \text{gross gap} - 0.0200 \quad\text{at every } D.
\]

| D | 109 gross gap | 109 net gap | 110 gross gap | 110 net gap |
|---:|---:|---:|---:|---:|
| 2 | +0.0621 | +0.0421 | +0.0369 | +0.0169 |
| 5 | +0.0633 | +0.0433 | +0.0674 | +0.0474 |
| 10 | +0.0516 | +0.0316 | +0.0590 | +0.0390 |
| 25 | +0.0149 | −0.0051 | +0.0180 | −0.0020 |
| 50 | −0.0082 | −0.0282 | −0.0170 | −0.0370 |
| 100 | −0.0209 | −0.0409 | −0.0338 | −0.0538 |
| 250 | −0.0194 | −0.0394 | −0.0266 | −0.0466 |
| 1000 | −0.0103 | −0.0303 | −0.0065 | −0.0265 |

So: (a) upkeep alone (−0.02) flips D = 25 from gross-win to net-loss;
(b) at D ≥ 50 the dual also loses **gross**, increasingly to D = 100,
then recovering toward D = 1000. Any successful dual story must beat
single on gross by > 0.02 — none of the three registered combination
rules does anywhere at D ≥ 25.

## 2. Diagnostic simulation: where dual errors live

Local diagnostic (Study 108 generator, hidden arm, seeds
999000+D, 200 episodes/D ∈ {100, 250}; gross accuracy by
steps-since-last-regime-switch bins; policies: single α=0.1, dual
0.5/0.5, slow-only α=0.02, fast-only α=0.3, oracle-weighted variants
using *true* switch times, α = 0.05/0.15/0.20 singles):

| D=100 | Overall | 0–4 | 5–9 | 10–19 | 20–39 | 40–79 | 80+ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Single α=0.1 | **0.9303** | 0.230 | 0.678 | 0.925 | 0.982 | 0.989 | 0.990 |
| Dual 0.5/0.5 | 0.9097 | 0.447 | 0.744 | 0.832 | 0.895 | 0.950 | 0.980 |
| Slow-only | 0.8152 | 0.207 | 0.254 | 0.351 | 0.679 | 0.979 | 1.000 |
| Fast-only | 0.8770 | 0.636 | 0.864 | 0.892 | 0.890 | 0.891 | 0.891 |
| Oracle w@20 | 0.9131 | 0.636 | 0.864 | 0.892 | 0.679 | 0.979 | 1.000 |
| **Oracle w@40** | **0.9448** | — | — | — | — | — | — |
| α=0.05 / 0.15 / 0.20 | 0.896 / 0.929 / 0.916 | | | | | | |

(D=250 pattern identical in shape: single 0.9651 best non-oracle;
dual 0.9466; oracle@40 0.9755.)

Findings:

1. **Transient drag is the failure site.** Dual beats single only in
   the first ~9 steps after a switch (fast store crosses quickly).
   From 10–79 steps post-switch dual trails badly (e.g. D=100,
   20–39 steps: 0.895 vs 0.982) because the slow store (α=0.02)
   needs ~35–50 steps to cross 0.5 and holds the *combined* estimate
   on the wrong side meanwhile. At D=100, 56% of all steps lie within
   80 steps of a switch (geometric durations), so the transient
   dominates the episode score.
2. **Steady state is nearly tied** (80+ steps: dual 0.980 vs single
   0.990; slow-only 1.000, fast-only 0.891 = the q=0.75 noise ceiling).
   Averaging a perfect-but-late estimate with a mediocre-but-fast
   one degrades the near-perfect steady state of the compromise
   store only slightly — the gross deficit is transient, not noise.
3. **Single α=0.1 is the near-optimal compromise in this family**
   (diagnostic α grid: 0.05 → 0.896/0.952, 0.15 → 0.929/0.953,
   0.20 → 0.916/0.933 at D=100/250): crosses in ~10 steps *and*
   filters to 0.99 steady-state. The dual stores are polar
   (fast: crosses in ~3, ceilings at 0.89; slow: crosses in ~50,
   perfect steady) and no convex combination recovers the
   compromise trajectory, because the threshold action
   \(\mathbf1[m\ge0.5]\) makes the combined crossing time a
   nonlinear function of the two stores.
4. **Oracle bound:** with true switch times and slow-weight only
   after 40 steps, dual gross reaches 0.9448/0.9755 — beats single
   gross by only +0.0145 (D=100) / +0.0104 (D=250), **less than the
   0.02 upkeep penalty** (dual carries two stores). Even perfect
   combination timing loses net in this parameterization. The
   registered expert weighting (Study 110/111) additionally cannot
   recover switch times from next-cue accuracy (manipulation checks:
   \(w_{slow}\) only 0.34–0.58 at D=100/250), so it sits below the
   oracle bound, as observed.
5. **Mixed environment (Study 111) is the same arithmetic per
   block:** duals win fast blocks (+0.04 vs single: transient
   advantage never expires because switches keep coming) and lose
   slow blocks (−0.04…−0.05: transient drag + noise dilution), so
   episode totals tie or lose. Mixing timescales does not create
   the missing gross edge; it averages the two failure/success
   regions.

## 3. Conclusion of the diagnostic

The dual-rate failures (109–111) are overdetermined — two
independent deficits, either sufficient alone at D ≥ 50:

- **Upkeep:** −0.020 net at every D (two stores charged).
- **Transient drag:** −0.01…−0.03 gross at D = 50…250 from slow-store
  lag in the 10–79-step post-switch window, where single α = 0.1 has
  already crossed and filtered.

Combination-rule improvements (equal → expert weights, 109 → 110 →
111) attack neither term: weights cannot make the slow store's
*state* less stale, and upkeep is structural to carrying two stores.
A dual design could only win with (i) near-zero marginal upkeep for
the second store, or (ii) stores whose trajectories are not polar
extremes (e.g. α = 0.05 + 0.2), or (iii) switch-time estimation
approaching oracle@40 quality from cues alone. Each is a different
policy class requiring its own registration; none is pursued here —
the dual-EMA line in this task family is closed (Studies 109–111),
and single-rate timescale matching (Study 108) stands.
