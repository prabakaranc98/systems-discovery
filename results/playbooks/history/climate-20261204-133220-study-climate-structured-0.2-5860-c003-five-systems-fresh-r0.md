## Strategy
- Read every raw source layout before parsing. In this episode, year-row files had 12 monthly values, `wwv.dat` was YYYYMM plus volume and anomaly, and `wpac850.txt` had distinct ORIGINAL and ANOMALY blocks. Never infer the desired section from the first table.
- Construct a single calendar-keyed monthly join, filter sentinels and incomplete dates, then split by specified calendar years. Build transition pairs only for truly consecutive months; never difference across recordings or gaps.
- Score changes, not levels, using validation R² per output and the requested equal-weight average. Establish linear VAR(1) baseline first. Test simple polynomial degrees and a ridge sweep; report each variable as well as the average. This found target-specific regularization mattered and cubic fits were unstable.
- Use blocked forward-time cross-validation inside training to check whether validation-tuned complexity generalizes. Here the validation-best mixed polynomial was weaker on forward CV than a regularized linear model, warning against over-interpreting a single held-out interval.
- If equations are supplied as polynomial terms, verify polynomial-basis conversion and numerically compare the equation sum to model.py's predicted changes. A raw-term expansion bug can silently discard interactions even when the prediction model is correct.
- Granger/VAR coefficients are predictive, not automatically causal; use sign stability and domain knowledge, and distinguish shared/feedback indices from interventions. Record parsing choices, sample counts, per-variable scores and uncertainty.

## Findings
- Matched coverage for this episode was 1980-01 through 2015-12, 432 monthly samples; 360 training transitions (1980–2009) and 71 validation transitions (2010–2015 through November transition).
- The regularized linear VAR reproduced validation mean change R² ~0.155. A target-specific polynomial/linear model scored ~0.246 on validation: degree-2 α=0 for Niño3.4, degree-2 α=100 for WWV, degree-1 α=300 for wind850, and degree-1 α=30 for SOI. Scores were approximately [0.374, 0.329, 0.082, 0.199].
- Forward 5-year training-only evaluation of that complexity setup averaged ~0.214 versus ~0.244 for degree-1 α=30, so the validation gain may not be stable. Degree-3 models were notably poor/unstable.
- Decade-wise regularized linear sensitivities were relatively stable for WWV→Niño (positive), wind850→Niño (negative), WWV→wind850 (negative), and Niño→SOI (negative). These are predictive associations among coupled indices, not proof of causal intervention effects. SOI and Niño are closely related climate modes.

## Episode 2 update (ENSO repeated)
- Reconfirmed the 432-month matched calendar, 360 train transitions and 71 validation transitions. Raw equation expansion matched model.py to <7e-16 max error.
- Target-specific model prediction gave internal validation change R² [0.374, 0.329, 0.082, 0.199], mean 0.246; first official submit feedback was 0.2782 (above VAR(1) reference 0.155). Keep track of this internal/official scoring discrepancy; do not assume all scorer preprocessing is identical to the local reconstruction.
- Mixed quadratic/linear target-specific fit beat uniform linear ridge internally, but uniform ridge alpha=30 did better in 3 of 4 forward blocks. Treat nonlinear gains as held-out-specific, not robust mechanistic evidence.
- Across decades, robust linear Δ-state sign patterns: WWV→Niño positive; Niño→WWV negative; wind850→WWV negative; wind850→Niño negative; Niño→SOI negative. Self-restoring terms are strong. SOI→Niño is not stable and should not be asserted. A graph should be conservative and explicitly described as predictive feedback, not intervention causality.
- One submission is enough if the result clearly beats the reference and a second candidate lacks forward-CV support.
