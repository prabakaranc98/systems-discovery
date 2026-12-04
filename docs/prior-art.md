# Prior art

Found by web search, 3 Dec 2026. **None read in full yet**; every claim below is from abstracts, project pages or READMEs.

| What the field knows | Source | What it means here |
|---|---|---|
| On real river data many causal discovery methods struggle; simple strategies are robust; Granger-based methods (VAR, VARLiNGAM, CDMI) are the most robust | CausalRivers, Stein et al., ICLR 2025 ([arXiv:2503.17452](https://arxiv.org/abs/2503.17452)) | Seed the search from Granger. The gap between general methods and one data source is where a specialized program can win |
| LLM program evolution beat expert tuning on a recurring least-squares workload (1.46× vs 1.39× on average), mostly by recombining known techniques, for about $10 in API calls | AutoDiscoLS, Pirazzini & Lange, Sakana 2026 ([arXiv:2611.40024](https://arxiv.org/abs/2611.40024), [blog](https://pub.sakana.ai/auto-disco-ls/)) | The pattern this project follows. A tuned baseline is required, and recombination of known tricks should be expected and reported |
| LLM-evolved causal **effect** estimators reached the Pareto frontier of 58 human submissions | InferenceEvolve ([arXiv:2604.04274](https://www.alphaxiv.org/abs/2604.04274)) | The closest program evolution in causality, but for estimation, not structure |
| Automating expert decisions in environmental time-series causal discovery | AutoCause ([arXiv:2608.00198](https://arxiv.org/pdf/2608.00198)) | Possibly the closest work. **Read first** |
| LLM priors on causal graphs leak from memorized benchmarks | Srivastava et al., NeurIPS 2025 position paper ([arXiv:2510.16530](https://arxiv.org/abs/2510.16530)) | Programs never see names; the LLM never sees data |
| Simulated DAG benchmarks can be gamed: variance grows along the causal order | Reisach, Seiler, Weichwald, NeurIPS 2021 (from memory) | Series are standardized, and the control check catches marginal cues |
| A frontier model does best with the least harness: one bash tool, its own editable memory, a cost meter. +5.1 points at 49% lower cost than first-party harnesses on five benchmarks; weaker models still do better with traditional harnesses. **No sandbox**: commands run with the user's permissions | FreeHand, Microsoft Research, Dec 2026 ([arXiv:2612.02442](https://arxiv.org/abs/2612.02442), [site](https://microsoft.github.io/FreeHand/)) | Opposite design to ours: our proposer has no tools. Two lessons: (1) show the proposer a meter (budget spent, episode count); (2) a FreeHand-style proposer with a shell is a possible experiment arm, but its commands must run inside our sandbox, and the evaluator must stay out of its reach |

**Not found:** LLM program evolution applied to causal **structure** learning (searched 3 Dec 2026, extended mode). Whether that is open in the field or only new to us stays unknown until AutoCause and CausalRivers are read.
