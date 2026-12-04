# Study: chain4-hidden · `20261204-154856-study-chain4-hidden-structured-0.4-782-m002-root-sel-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0456 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.688 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.688 | – | The best-supported parsimonious dynamics are a linear state-dependent drift plus unmodeled noise: each derivative is an intercept plus current u1,u2,u3. Moving-block bootstrap intervals support positive u2→u1 and negativ |
| 2 | 2 | 0.020 | 0.011 | 0.688 | – | The observed-state dynamics have reproducible conditional linear effects: u2 positively affects u1, u1 and u3 negatively affect u2, u2 positively affects u3, and all three variables have negative self-effects. A pooled l |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (1 open, 6 supported), 6 tests, 0 decisions; 187 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report from report.py: train rows=7500 recordings=3, columns u1,u2,u3; missing each=0; ranges u1=(0.755731,2.86357), u2=(0.001,2.11827), u3=(0.001,1.02715); dt=0.1 dimensionless. Lag-1 autocorr: u1 0.9924959704839144, u2 0.9924919570253428, u3 0.9830650110111044. Lagged correlations source at t | inconclusive |
| H1 | 1 | hypothesis | Conditioning on current u1 and u3, current u2 has a positive direct linear effect on the next derivative of u1 (u2→u1). · predicts: The coefficient of u2 in a pooled linear derivative regression is positive, with a 99% block-bootstrap percentile interval whose lower endpoint exceeds zero. | inconclusive |
| H2 | 1 | hypothesis | Conditioning on current u1 and u2, current u3 has a negative direct linear effect on the next derivative of u2 (u3→u2). · predicts: The coefficient of u3 in a pooled linear derivative regression is negative, with the 99% block-bootstrap percentile interval entirely below zero. | inconclusive |
| T1 | 1 | test | tests H1 with `coef.py`: OLS u2→u1 coefficient=0.186026; 99% within-run moving-block bootstrap CI=[0.123622,0.248804]. | supported |
| T2 | 1 | test | tests H2 with `coef.py`: OLS u3→u2 coefficient=−0.247073; 99% within-run moving-block bootstrap CI=[−0.311904,−0.177656]; printed statistic negative upper endpoint=0.17765622470831513. | supported |
| H3 | 1 | hypothesis | A linear state-dependent derivative model predicts held-out independent recordings better than persistence. · predicts: Leave-one-recording-out mean R² for predicting changes with an intercept and current u1,u2,u3 exceeds 0.005. | inconclusive |
| H4 | 2 | hypothesis | A pooled linear state-dependent derivative model predicts held-out independent recordings better than persistence. · predicts: The mean across variables of leave-one-recording-out pooled R² exceeds 0.005. | inconclusive |
| T3 | 2 | test | tests H4 with `h4_test.py`: per_variable_oof_r2 [0.02057169635702527, 0.019513729374746158, 0.008668156109034153]; mean_oof_r2 0.016251193946935194 | supported |
| H5 | 2 | hypothesis | Conditioning on current u2 and u3, current u1 has a negative direct linear effect on the next derivative of u2. · predicts: The negative of the 99.5th percentile of a within-recording moving-block bootstrap coefficient for u1→u2 is greater than zero. | inconclusive |
| T4 | 2 | test | tests H5 with `coef.py`: u1→u2 99% bootstrap CI [−0.104947, −0.021399]; H5_stat_negative_upper_u1_to_u2 0.021399036770326216 | supported |
| H6 | 2 | hypothesis | Conditioning on current u1 and u3, current u2 has a positive direct linear effect on the next derivative of u3. · predicts: The 0.5th percentile of a within-recording moving-block bootstrap coefficient for u2→u3 is greater than zero. | inconclusive |
| T5 | 2 | test | tests H6 with `coef.py`: u2→u3 99% bootstrap CI [0.007182, 0.084114]; H6_stat_lower_u2_to_u3 0.007181924848895844 | supported |
| H7 | 2 | hypothesis | Each observed quantity has a negative linear self-effect on its own derivative when conditioning on the other observed quantities. · predicts: The minimum across u1→u1, u2→u2, and u3→u3 of the negative 99.5th-percentile block-bootstrap coefficient exceeds zero. | inconclusive |
| T6 | 2 | test | tests H7 with `coef.py`: self coefficient upper 99% endpoints: u1→u1 −0.126546, u2→u2 −0.034826, u3→u3 −0.094477; H7_stat_min_negative_upper_self 0.034825743325117564 | supported |

Sessions: [s01](20261204-154856-study-chain4-hidden-structured-0.4-782-m002-root-sel-r1/s01.md) · [s02](20261204-154856-study-chain4-hidden-structured-0.4-782-m002-root-sel-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What was done
- Continued the episode-1 study; did not repeat the data report (O1 remains the report from `report.py`).
- Registered and tested H4: a pooled linear state-dependent derivative model predicts held-out recordings better than persistence. Leave-one-recording-out pooled R² by variable was [0.02057, 0.01951, 0.00867], mean 0.01625; supported at the preregistered >0.005 criterion. This is predictive evidence, not causal proof.
- Added bootstrap existence tests using `coef.py`, whose length-50 within-recording block bootstrap retains temporal structure: H5, u1→u2 negative (99% interval [−0.10495, −0.02140]); H6, u2→u3 positive ([0.00718, 0.08411]); H7, all three self coefficients negative, with the conservative minimum negative upper endpoint 0.03483. Supported by their registered criteria. H1 (u2→u1 positive) and H2 (u3→u2 negative) were supported in episode 1 using the same framework. Hidden causes, shared trends, state noise, and the low number of independent recordings remain limitations.
- Kept the linear derivative model; degree-2 and higher polynomial models had no convincing leave-one-recording-out advantage, with worse results as degree increased. `equations.json` and `model.py` remain pooled linear OLS coefficients from episode 1.
- `check()` on submitted files: training rollout change R² 0.027 at one step and 0.128 at 10 steps; pushes through 3 SD moved at most 0.21 data ranges; 12 equation terms. Graph listed all 9 including self-pairs (the check reports 9 listed vs 6 non-self ordered pairs).
- Submission #2 validation one-step change R² = 0.0198, matching the provided VAR(1) reference and episode-1 submission; no predictive improvement was achieved. Submitted graph retains all ordered pairs ranked, since absence of edges was not established.

## Next steps / caveats
- This was the final episode. If work continues, first investigate model error and measurement/latent-state effects, and test alternatives on independent recordings before changing the model. Avoid adding polynomial complexity based only on in-sample fit.
- Bootstrap intervals reflect temporal resampling within just three runs, not broad run-to-run uncertainty. Treat findings as conditional predictive dependencies, not intervention-identified causality.
```
