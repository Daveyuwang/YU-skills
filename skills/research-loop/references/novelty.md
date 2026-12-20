# Test a contribution from runs

1. **Explain the observation.** Start with a gain, failure or surprising
   tradeoff in the run table. Identify plausible explanations and a condition
   where their predictions differ. A known mechanism may reveal something
   new about when it works or what it costs.
2. **Check what is already established.** Reuse the prior-work assessment.
   For a missing or disputed novelty claim, use `research-ideas` if installed.
   Trace both ingredients, prior combinations and equivalent formulations
   in adjacent fields. Compare the closest original method and experiments
   with the proposed mechanism, cite sources and mark unresolved overlap.
   Retire claims already established. A better score alone establishes
   performance under the tested conditions.
3. **Run the distinguishing test.** Add a newly relevant comparator to the
   baseline table. Record the result that would overturn the explanation
   before testing at the scale the claim requires. Keep a simple solution
   when it suffices. For a planning request, stop at the prediction and test.
4. **State what the researcher can defend.** Lead with the benchmark,
   protocol, primary metric, rank and margin over the strongest comparable
   baseline. Say “best among the methods tested” when coverage is limited.
   Explain the observed failure, its cause, the minimal fix and the control
   that links it to the gain. Link raw evidence. Separate unverified causes
   from results and distinguish a promising target from achieved SOTA.

## Simplify before framing the paper

**First simplify the method.** Freeze the best verified development
configuration as a reference. Walk through the implementation. List each
step that invites “Why do this?” or “Why not do the obvious thing?”
Include thresholds, exceptions, extra passes, preprocessing and choices
that appear tailored to a particular dataset, benchmark or evaluator.
For each, name the need it serves and the simplest alternative.

1. On development data, test one change at a time. Remove the step,
   substitute the direct solution or merge it with a neighboring operation.
   Replace dataset-specific rules with one shared rule and test across
   benchmarks without tuning it on each test set.
2. Compare with both the current design and the original reference at
   matched resources. The default is **no drop in the primary scores**.
   Preserve all constraints. Remaining in first place after a loss is
   insufficient. Never turn run-to-run variation into an allowed loss.
   If the comparison is inconclusive, keep the reference and mark the
   simplification unverified.
3. Adopt a simpler version when performance holds. Repeat from the new
   version, checking interactions and cumulative losses. Recheck the
   combined changes on fresh data. Two safe deletions can fail together.
4. Continue until every remaining choice follows naturally from the task
   or has evidence that the direct alternative loses. If time runs out,
   flag unexplained choices and open tests. Keep necessary complexity and
   record why it survived.

**Then organize the paper.** Express the obstacle and the operation that
resolves it in one natural sentence. Check it against the final code and
ablations. If it reads like a list of tricks, revisit the design. Move
residual implementation complexity to a referenced appendix. Keep the
mechanism, material assumptions, costs and limitations visible.

## Component removal

Remove each remaining method component individually from the final full
method. Include heuristics, auxiliary steps and benchmark-specific rules
even when the paper makes no novelty claim for them. Predict the affected metric,
direction and comparison conditions before testing. Keep inputs, tuning
opportunity and evaluation fixed. Retrain comparably when the component
affects training. Use paired runs or resampling where appropriate.

YU's acceptance target is that **every removal worsens performance** on
the specified measure. Record full and ablated scores, signed change and
uncertainty. A tie, reversal or unresolved difference leaves that component
unsupported. Check implementation and interactions. Simplify or redesign
and confirm the revised method on fresh evidence. Retain all valid outcomes.
Never switch metrics, omit a variant or search seeds to manufacture a drop.
