## Strategy
- Start by reading any existing playbook and inspect data formats; make the first notebook entry a reproducible data report including per-recording lengths, ranges, missingness, time step, autocorrelation, and lag correlations.
- Treat recordings as independent runs and never difference across recording boundaries.
- On autocorrelated observations, avoid interpreting state lag correlations directly as causal. Model within-record changes/finite-difference derivatives conditional on measured contemporaneous states, and use per-record HAC/Newey-West errors to reduce serial-dependence inflation.
- Pre-register the test and threshold before running it. Test one edge at a time, and record inconclusive outcomes honestly; a failure to cross an existence-test threshold is not evidence of absence.
- A quadratic state basis provides a practical initial nonlinear screen. Keep scripts self-contained and repeatable. A quadratic test can miss other functional forms; hidden variables and measurement error still limit causal interpretation.
- High-degree unregularized polynomials overfit badly, especially with only a few independent recordings. Prefer held-out-recording comparisons, sparse/regularized fits, and inspect derivative prediction, not only state autocorrelation.
- Use `check` before submission to test multi-step rollout and stability; one-step fit alone does not ensure a plausible model. Keep equations.json, graph.json and model.py consistent and evaluate validation R² if possible.
- Rank graph pairs by evidence, but omit only edges whose absence has actually been tested. Cite only supported hypotheses in submit.

## Findings
- In this episode, data report script `report.py` found train/validation with 3/2 recordings, 2500 points each, dt=0.1, no missing values, all observed quantities positive. Changes had moderate-to-low lag-1 autocorrelation (u1 0.222, u2 0.040, u3 0.007).
- H2 supported u2 -> u1: conditional quadratic derivative block HAC Wald p=8.031e-10.
- H3 supported u1 -> u2: conditional quadratic derivative block HAC Wald p=5.681e-5.
- H5 supported u3 -> u2: conditional quadratic derivative block HAC Wald p=1.820e-22.
- H1 u1 -> u3 and H4 u3 -> u1 were inconclusive, p=.0425 and p=.293 respectively against pre-registered p<.01; u2 -> u3 remains untested. These results indicate conditional effects but do not eliminate hidden confounding.
- A full quadratic OLS model is stored in equations.json/model.py, with all directed pairs ranked in graph.json. It was not checked or submitted due to the episode limit; no validation performance or stability claim is available.
- When continuing an episode, treat the prior report and supported hypotheses as established notebook state; do not recreate them. Focus on unresolved edges and independent replication.
- A conditional quadratic HAC screen can be close to the cutoff (e.g., p=.013 versus .01); preserve this as inconclusive rather than converting it into a non-edge. Leave unresolved pairs in graph.json with lower scores.
- Include whole-recording holdout checks when feasible. They guard against within-record autocorrelation-driven apparent fit, but with only a few recordings report fold variation and avoid overstating tiny mean gains.
- Compare candidate derivative models on validation before committing. A regularized quadratic may be a small predictive improvement over an unregularized fit, but the advantage should be reported honestly and equations remain approximate.
