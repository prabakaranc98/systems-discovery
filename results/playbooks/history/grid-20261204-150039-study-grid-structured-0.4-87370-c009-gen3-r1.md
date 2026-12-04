## Strategy
- Start with a standalone reproducible report: lengths/ranges/units/missingness, autocorrelation and lagged correlations. Preserve recording boundaries and document cleaning.
- Keep exploratory screens separate from decisions. A broad nonlinear feature screen can rank candidates, but nominal IID F-tests on serial data are only screens; preregister statistics and thresholds, reserve complete recordings for confirmation, and control selection/multiplicity.
- For selected candidates, compare full vs nested predictive models on held-out recordings and use contiguous block bootstrap for dependence. State that conditional predictive value is not an intervention effect; observational controls do not remove hidden confounding.
- Build a compact candidate model early with interpretable terms, then run rollout/stability/term/coverage diagnostics and revise targeted failures before submission. Check generated code for correct variable indexing and smoke-test `predict` shape/finiteness before using the checker.
- Never use validation scores to confirm scientific claims. Rank all graph pairs rather than treating omitted pairs as unknown; distinguish supported edges from provisional screen scores and tested absences.

## Findings
- H1: supported as a broad prediction screen only. On training recordings 0 and 1, adding 20 candidate sine terms reduced pooled RSS from 96006.315 to 70710.026 (screen F=3575.68); nominal inference is not reliable under autocorrelation.
- H2: the six bus pairs {1-2, 1-5, 2-3, 2-4, 3-4, 4-5} each improved held-out conditional prediction of frequency derivatives at both endpoint targets on training recording 2. 5000 moving-block bootstrap replicates, length 100, Bonferroni over 12 tests; smallest lower bound was 0.0246828 SSE units/sample. This does not establish direct causal effects or intervention behavior.
- Not established: absence of the other four candidate bus pairs; direct intervention causality; kinematic dynamics by a formal confirmatory test; model rollout/stability quality (checker not run); validation performance (not submitted).
