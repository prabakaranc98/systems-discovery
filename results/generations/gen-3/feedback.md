# Generation 3: the analyst's feedback

Analyst `gpt-6-sol` read the evidence pack of `c008-gen2` ([evidence.md](evidence.md); training systems only). Cost $0.065. Prompt changes: applied: [prompt.md](prompt.md), [prompt.diff](prompt.diff).

## The setup, component by component

| component | limiting | evidence | fix |
|---|---|---|---|
| tasks | **yes** | The audit has not checked whether all scored edges are identifiable from the observations; biology has measured knockouts, while the agent receives only observational time series. | code |
| tools | **yes** | The current check reports rollout and stability but cannot establish whether a pushed response matches the system. Record entries also incur substantial script-tracing and reproduction refusals. | code |
| rules | **yes** | In structured-0.4, script-reproduction refusals average 1.17 per study and existence-error-control refusals 0.40. The rules catch mistakes, but each refusal consumes a scarce turn. | code |
| prompt | **yes** | Prompt length rose from 840 to 1244 words while hypotheses per study fell from 5.80 to 5.10. Gen-2 records still contain broad group tests and little member-level follow-up. | prompt |
| runtime | **yes** | Gen 1 and gen 2 used approximately 40 turns per study; 95% of their episodes exhausted all 20 turns. Some studies reached submission with no check or only three hypotheses. | code |
| evaluation | **yes** | There are only two replicates per system; reported intervals are about ±0.15 for graph AUROC and ±0.1–0.3 for pooled claim shares. Causal checks differ by system, and some tasks lack an intervention check. | code |
| meta-loop | **yes** | The audit reports evidence-pack truncation, automatic adoption of a worse parent, and prompt growth. Only three of seven earlier predicted effects fully held. | code |

## Its own track record

Separating existence from prediction coincided with refuted-claims-false rising from 0.23 to 0.94, and the gen-1 coverage instruction coincided with roots rising from 3.5 to 4.3. Reproducibility instructions reduced refusals. My prediction that making check a submission gate would improve causal behavior failed: causal check fell from 0.44 to 0.06. A check without a required response to its failures is not a design loop, and these aggregate comparisons do not establish why the drop occurred. Gen-2 pair-status and staged-branch instructions also failed their predicted measures: supported-claims-true fell 0.72 to 0.67 and roots fell 4.3 to 3.6. Gen-2 checking recovered causal check to 0.32, still below gen 0's 0.44. I should stop treating longer instructions or check usage alone as evidence of improvement; small-sample score differences also need caution.

**Parent:** generation 1. Gen 1 has the strongest training graph AUROC (0.85), refuted-claims-false (0.94), and breadth (4.3 roots), without gen 2's additional prompt growth. Its serious weakness is causal check (0.06), versus gen 0's 0.44. I choose it over gen 0 to preserve its clearer distinction between prediction and existence, while directly addressing model consequences; the causal-check gap is too large to dismiss as a precise estimate of a prompt effect.

## Diagnosis

- **Decisions about prediction and group effects sometimes stood in for decisions about individual structure.**
  - evidence: In particles gen-2 replicate 1, H1 refuted a group predictive threshold despite 10/16 listed edge claims being true; H5 supported a nonlinear group prediction with 10/16 true edges. Biology replicate 1 H1 and H2 refuted predictive thresholds although 9/12 and 6/8 listed edge claims were true.
  - cause: The selected statistic decided useful prediction for a group, not each member's existence or absence. Broad screens were followed by few individual confirmations: these studies had at most seven hypotheses and maximum tree depth one.
- **Failed significance tests rarely produced verified absence claims.**
  - evidence: Particles replicate 0 H2 had adjusted p=0.436 and H5 p=1; both were inconclusive. Biology replicate 0 H3–H5 were also inconclusive. These are appropriate verdicts for those tests, but they settle no absences.
  - cause: The plans largely tested for detectable effects, without separately pre-registering a meaningful equivalence region and a powered absence test. Treating a large p-value as absence would instead create false refutations.
- **Models could be submitted with weak pushed behavior or no recorded consequence check.**
  - evidence: Grid replicate 1 made zero check calls and obtained causal check 0.323; grid replicate 0 made two check calls and obtained 0.997. Biology replicate 0 made three check calls yet its chosen model scored 0.0 on the knockout check. These contrasts do not show that check calls caused the score difference.
  - cause: The instruction to inspect check output did not require a concrete model revision or a comparison against a simple baseline when a consequence failed. The available truth-free check also cannot verify knockout or pushed-response accuracy.
- **Protocol friction and turn exhaustion displaced investigation.**
  - evidence: Grid replicate 1 had three refusals and zero check calls; biology replicate 1 had five refusals, including four observation failures. Across gen 2, 95% of episodes exhausted the turn limit.
  - cause: The agent repeatedly had to reconcile recorded reports and script paths with reproducibility checks. Longer instructions competed with a fixed 20-turn episode budget.

## Changes

| kind | change | why | measure, direction | predicted effect | applied |
|---|---|---|---|---|---|
| prompt | Replace the lengthy status-ledger instructions with a compact evidence table that separates predictive, individual conditional-effect, absence, and causal statuses; make the next test after a successful group screen an individual confirmation or rival test where feasible. | A group prediction and a screened coefficient do not decide each listed edge. This focuses scarce tests on claims whose truth can be scored. | supported claims true, up | More supported edge claims will have an individually confirmed statistic, rather than inheriting support from a group result; improvement is uncertain because fewer broad claims may be submitted. | yes (prompt) |
| prompt | Require the agent to distinguish a refuted usefulness claim from a refuted existence claim, and to plan an equivalence-style test before claiming absence; otherwise retain inconclusive status. | Gen-2 predictive group refutations often included true edges. Nonsignificance alone did not establish absence. | refuted claims false, up | The fraction of refuted claims that are genuinely false should rise by avoiding false edge-absence conclusions, though the total number of refutations may fall. | yes (prompt) |
| prompt | Replace repeated check reminders with a short consequence-repair loop: check an early candidate against a simple baseline, record the largest failed consequence, make one targeted structural or parameter revision, and recheck before final submission when turns permit. | Check usage alone previously failed to improve causal behavior; a measured failure must change the model rather than merely qualify its description. | causal check, training, up | More submitted models should retain stable, credible multi-step and pushed behavior. This is a weaker prediction than a direct intervention improvement because check has no intervention truth. | yes (prompt) |
| budget | Subject to approval, increase the episode turn allowance from 20 to 25 without adding episodes. | Almost every episode hits the present limit; reproducibility, confirmation, and model repair compete for the same turns. | hypotheses per study, up | Approximately one additional pre-registered, tested hypothesis per study if the extra turns are used for investigation rather than predictor tuning; this requires code and a separate cost decision. | needs code and your approval |
