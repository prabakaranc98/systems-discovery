## Strategy
- Start with a reproducible standalone data report: per-recording lengths, units, missing codes, ranges, within-recording autocorrelations and lagged cross-correlations. Never difference across recording boundaries.
- Divide independent recordings into discovery and confirmation roles before screening. Broad screens are useful for generating candidates, but state explicitly whether a group result means at least one or every member; do not promote an at-least-one result to individual edges.
- For existence claims, preregister a meaningful conditional estimand, controls, comparison family, threshold, and multiplicity adjustment. Confirm selected candidates on unused recordings. Use HAC/block-aware uncertainty for serial data and account for all selected candidates; nominal IID OLS p-values can be severely overconfident.
- Distinguish prediction, conditional association, and identified causation. Full-state adjustment helps but does not rule out shared unobserved drivers, thermal noise, model misspecification, or residual serial dependence. Do not call an unconfirmed or nonsignificant edge absent; absence needs a powered equivalence/comparable test.
- After a successful group or predictor screen, test an individual candidate or a rival explanation instead of only optimizing the same score. Explore distinct driver classes when feasible.
- Fit an early simple dynamics model, then run `check` for rollout, push stability, term count, and graph coverage before submission. Revise/simplify if consequences fail. A strong one-step score or fitted coefficient does not verify causality. Reserve time for checks and a submission.
- Keep graph status ledger explicit: supported conditional edge, predictive association, screened only, inconclusive, absence tested, or identified causal effect. Rank untested pairs provisionally; leave none out unless absence was tested. Cite only supported hypotheses in submit.

## Findings
- The preceding episode studied a four-particle physical system with positions and velocities. Its system-specific findings, hypothesis IDs, data split, caveats, model diagnostics, and submission score are in `notes.md`; do not treat those findings as generic strategy or transfer their graph to a new system.

## Episode 2 closeout
- Carry forward the pair ledger in `notes.md`. H1 only supports an at-least-one cross-position group; H3 supports x2→v1 as a full-state/HAC conditional association; H2 and new cross-velocity group H5 are inconclusive; do not claim absences or identified causation.
- Full linear model passed short-horizon training checks (one/ten-step change R² .533/.537, pushes .48/.70 data range for 1/3 SD over ten steps), but 40 terms and no independent nonlinear rival check limit mechanistic confidence.
- Final graph must retain all 56 ordered distinct pairs, ranked provisionally; don't omit untested pairs. Validation submission remained .5228, essentially VAR reference, so stop tuning rather than overfit validation.
