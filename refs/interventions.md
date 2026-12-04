# Interventions

**Idea.** Observational data identify the causal graph only up to equivalence, and leave hidden confounding unresolved. An intervention that sets one variable, such as a knockout or a forced input, breaks its incoming edges. Variables that change in response are downstream of it; variables that do not change are not.
**Use.**
1. Compare each intervened state with the unperturbed (wildtype) state, measuring every variable's change relative to its natural variability.
2. A large change in j after intervening on i is evidence for a directed path i → j, though possibly indirect.

**Distinguish direct from indirect.** Combine with conditional tests, or with several interventions.
**Check.** A model of the dynamics that is causal should predict the effect of an intervention it was not fitted on.
