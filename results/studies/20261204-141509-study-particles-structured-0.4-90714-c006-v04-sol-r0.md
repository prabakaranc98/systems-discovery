# Study: particles · `20261204-141509-study-particles-structured-0.4-90714-c006-v04-sol-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-sol` · 2 episodes · $0.8465 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.959 | 100% / 46% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.622 | 0.621 | 0.959 | 100% / 50% | Each position is integrated from own velocity; each acceleration is nonlinear Duffing-like own cubic position restoring force (~-3.9 xi³), positive nearest-neighbor positional coupling (~0.3), own linear position stiffne |
| 2 (chosen) | 2 | 0.623 | 0.622 | 0.959 | 100% / 46% | Each particle is an on-site cubic-restoring oscillator with nearest-neighbor positional coupling, velocity-proportional damping that mildly increases with squared displacement, and position increments dominated by its ow |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 2 decisions; 141 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent 4000-point recordings, sampled every 0.05 s. Eight fully observed columns with position and velocity units. Positions span about [-1.8,1.7], velocities about [-3.1,3.4]; lag-one autocorrelation x ~0.999, v ~0.97. Lagged cross-correlations printed; strongly diagonal, neighboring pos | inconclusive |
| H1 | 1 | hypothesis | The instantaneous velocity vi positively drives the displacement of its own particle xi over one sampling interval. · predicts: A regression of (xi[t+1]-xi[t])/dt on vi[t], controlling other state coordinates, gives vi coefficient positive with a confidence interval excluding zero for all 4 particle | inconclusive |
| T1 | 1 | test | tests H1 with `fit.py`: Own vi coefficients [0.99045,0.99018,0.98983,0.98929]; four p-values printed 0.0 (numerical underflow); max p=0.0. Displacement derivative R² approximately 0.989 each. | supported |
| H2 | 1 | hypothesis | Neighboring particles have positive bidirectional positional coupling in their acceleration equations after adjustment for every coordinate and velocity. · predicts: All six neighbor xj -> dvi/dt coefficients in full linear state regression are positive with p-values below 0.001. | inconclusive |
| T2 | 1 | test | tests H2 with `coupling.py`: Six coefficients [0.3680,0.3383,0.3383,0.3061,0.3247,0.3117] all positive. Largest p=8.4449e-11. Nonneighbor x -> v p-values mostly >0.2, own x and v strongly significant. | supported |
| H3 | 1 | hypothesis | The force law contains cubic nonlinear positional restoring force beyond linear neighbor coupling. · predicts: Add cubic position and neighbor displacement terms to linear force basis and improve the out-of-time held-out velocity-change R², averaged across four velocities, by >0.002. | inconclusive |
| T3 | 1 | test | tests H3 with `nonlinear.py`: Out-of-time mean v change R² linear=0.05956416171219095, cubic=0.26444275889189894, gain=0.20487859717970777. Cubic own x coefficients ~[-3.986,-3.831,-3.781,-4.017]. Extra quadratic, v cubic, sine features do not help held-out. | supported |
| D1 | 1 | decision | Sparse physical stencil (own x/v/cubic plus nearest-neighbor x for each derivative) marginally beats full 16-term cubic regression on held-out training blocks: averaged change R² 0.627687 vs 0.627198. Use sparse stencil and refit all train; one-step noise dominates force changes. Rank all graph pair | inconclusive |
| H4 | 2 | hypothesis | A fifth-power positional force improves out-of-time one-step prediction above the sparse cubic physical stencil. · predicts: Appending own x_i^5 to each target derivative improves held-out average R² of changes. · refines H3 | inconclusive |
| T4 | 2 | test | tests H4 with `fifth.py`: Sparse cubic average R² 0.6276873311139938, with own fifth 0.6275649624141799; gain -0.00012236869981385734. | refuted |
| H5 | 2 | hypothesis | Translation-invariant sharing of local-force coefficients across four particles improves generalization beyond separate particle-specific coefficients. · predicts: Pooling corresponding own x, own v, own x³ and nearest-neighbor position terms across particle equations improves held-out mean velocity | inconclusive |
| T5 | 2 | test | tests H5 with `pooled.py`: Separate held-out velocity R² 0.2654083850215516; pooled 0.26582465141844264; gain 0.0004162663968910185; below preregistered 0.001. | refuted |
| H6 | 2 | hypothesis | Damping of velocities depends on displacement squared, above and beyond constant damping in the cubic restoring force model. · predicts: Adding x_i²v_i terms to sparse force equations yields higher held-out velocity-change R². · refines H3 | inconclusive |
| T6 | 2 | test | tests H6 with `friction.py`: Base velocity R² 0.2654083850215516, with x²v friction 0.2667368637954536, gain 0.0013284787739019643; friction coefficients [-0.1632,-0.1716,-0.3667,-0.3033]. | supported |
| D2 | 2 | decision | Fifth powers and spatially pooled force coefficients failed prespecified prediction gain thresholds; x²v nonlinear damping met its held-out criterion and improved validation from 0.6224 to 0.6229. Retain 48-term sparse cubic-plus-friction model, with 3SD push movement reduced from 4.05 to 2.43 data  | inconclusive |

Sessions: [s01](20261204-141509-study-particles-structured-0.4-90714-c006-v04-sol-r0/s01.md) · [s02](20261204-141509-study-particles-structured-0.4-90714-c006-v04-sol-r0/s02.md)

## The agent's notes at the end

```
Episode 1: O1/H1/H2/H3 all tested and supported; one submission R² 0.6224 on validation, VAR reference 0.5231. Current files generated by build.py, backed by sparse.py, nonlinear.py, coupling.py, fit.py and report.py. Equation dynamics: own linear x ~+3.4, cubic x ~-3.9, neighbor x ~+0.3, own v ~-0.55, and finite-step position changes include small neighbor/cubic corrections. Next try held-out x^5 or modest nonlinear force modifications and stability improvements if useful. Do not read validation CSV; see playbook.md Strategy/Findings.
Episode 2 final: H4 fifth-power positional force refuted on held-out predictive gain (-0.000122 mean R²); H5 pooled local-force coefficients refuted at threshold 0.001 (velocity R² gain 0.000416); H6 x_i²*v_i nonlinear damping supported with withheld-block mean velocity R² gain 0.001328. Modified build.py to include own x²v in the velocity equations only (48 total terms), and check gives 1-step R² 0.642, 10-step 0.854; 3SD push 2.43 data ranges. Submission #2 validation 0.6229, up from 0.6224. Current model.py, equations.json, graph.json represent the latest submission.
Next if further episodes are available: replicate nonlinear friction gain across recordings or with blocked cross-validation, and test whether it captures genuinely state-dependent dissipation versus omitted state-dependent coupling. Screen neighbor velocities and nonlinear neighbor-position forces with preregistered chronological held-out comparisons, without reading validation data. Consider estimates of stochastic force and measurement noise separately if observations allow. Test unsupported graph edges with conditional significance and correction for autocorrelation/multiple comparisons; do not interpret a tiny prediction gain as evidence of zero causal effect. Model/check from episode 2 remain canonical.
```
