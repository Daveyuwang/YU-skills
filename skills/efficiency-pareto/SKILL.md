---
name: efficiency-pareto
description: >-
  Generate, screen and rank batches of low-compute LLM efficiency ideas,
  or test one candidate. Find where spending a little more restores quality
  and where an existing algorithm or systems technique can save the cost.
  Use for efficiency 选题、批量生成效率 idea、低算力快科研、效率方向 A+B,
  token pruning, sparse attention, early exit and light post-training.
---

# Efficiency Pareto

Find two places where the same unit of budget buys different amounts of
quality. Relax an algorithmic efficiency method A₀ where it loses the most
quality per unit saved. Call the relaxed variant R. Recover the cost with
an existing method B that sacrifices less quality. The candidate is R+B.
Explain why it could beat simply tuning A₀ or adding B directly.

Check project exclusions, closed ideas and reusable evidence first.
For open-ended discovery, generate a batch before implementing anything.
For a supplied A₀, vary the relaxation and B within that scope. For a
specific proposal, screen it directly. Keep brainstorming and planning
requests free of experiments. Aim for weeks on local hardware with at
most light post-training.

## Fix the comparison

For each task, name an established benchmark, split, scorer, eligible
leader, number to beat and workload. Choose one primary cost C and one
quality metric Q. Record directions and tolerances. The rules below assume
lower cost and higher quality. For throughput, use its reciprocal at fixed
concurrency for cost calculations and report the original metric.

- **Quality at a cost cap.** Beat the best eligible Q within the same C cap.
- **Cost at a quality floor.** Beat the lowest eligible C meeting the same
  Q requirement. Cost is the ranking metric in this case.

Report both algorithmic work (e.g. FLOPs, retained tokens, training steps)
and measured resources (e.g. latency, throughput, memory, GPU-hours).
Only the declared cost axis must pay back the extra spend. Report regressions
on other axes and respect hard limits such as available memory. More FLOPs
can be acceptable for a latency claim. Define the workload, units and
direction, including the latency statistic or throughput target. Freeze
the claim, metrics and accounting before seeing candidate results.

## Generate a batch cheaply

Use the requested scope and count. For a broad first pass, try four A₀
methods across different bottlenecks, two distinct relaxations per A₀ and
two ways to recover each spend. This gives up to 16 raw combinations.
These are search defaults. Leave unsupported combinations empty. Reuse
one evidence record per source and one baseline curve per matched setup.

1. **Find A₀.** Start from the project's frontier year, otherwise the current
   year. Favor strong reproducible methods with public cost-quality curves.
   Search primary papers, ablations, code and performance traces for
   a quality cliff, a costly failure or uneven sensitivity to a budget knob.
   Record the first public date, what changed, the remaining gap and a
   controllable knob. A₀ changes the computation, as in token pruning,
   sparse attention, early exit, cache compression or selective updates.
   FlashAttention, fusion and kernel tuning belong on the recovery side.
2. **Find the expensive mistake.** Ask which discarded tokens, skipped
   layers, compressed states or omitted updates matter most, and when.
   Use neighboring budget points, breakdowns or cached errors to estimate
   recoverable quality and affected frequency. Propose the smallest local
   relaxation and predict where it should help and where it should not.
   Different thresholds on the same signal are one idea. Count the cost of
   detecting the cases that deserve more compute.
3. **Find B by the actual bottleneck.** Search for a named, credited method
   that can remove work with little quality loss elsewhere, and a systems
   method that can execute the relaxed computation more efficiently. Try
   both routes where plausible. Search by operation and constraint across
   fields, including older work. Explain why B preserves the information R
   restores and how much it could save end to end.
4. **Search in reverse when useful.** Start with a fast implementation
   and ask which costly approximation could be relaxed while making that
   implementation applicable or more effective. Identify the shape, reuse
   or regularity it needs. Check whether simply tuning A₀ already yields it.

| Signal to investigate | Possible local spend | What to search for to recover it |
| --- | --- | --- |
| Errors cluster after an early pruning stage | Retain ambiguous tokens one stage longer | Later redundant-token merging or a fused gather |
| Sparse attention loses an important interaction | Restore selected blocks | Reallocate low-value blocks or exploit a regular block layout |
| Early exits hurt uncertain examples | Run those examples deeper | Earlier easy exits or efficient active-batch compaction |
| Selective updates miss a sensitive layer | Restore updates there | Reduce rank elsewhere or fuse the update path |

These are search prompts. A combination needs evidence and a prediction.
For each raw row, capture **A₀ and failure → R → B → why the pair helps →
cheapest disproof**. Mark every estimate as reported, measured, inferred
or unknown. Never invent a speedup to fill a row.

## Screen before spending compute

1. **Merge duplicates.** Strip model, benchmark and method names. Group by
   failure, intervention, saving mechanism and prediction. Keep parameter
   variants as controls. Discard incompatible pairs and known repeats.
2. **Check payback.** At a cost cap, the net saving required from B is
   `C(R) − cap`. The final quality must beat the best score under that cap.
   At a quality floor, B can lose at most `Q(R) − floor` and must make R+B
   strictly cheaper than the best eligible method meeting the floor. Count
   detection, routing, transfers and amortized setup. Bound latency savings
   by removable work on the critical path. Avoid double-counting savings.
   Estimate tail latency from paired whole requests. Component percentiles
   cannot be added to predict an end-to-end percentile.
   Drop a row only when a defensible bound rules it out. Flag unknowns.
3. **Give B to the baseline.** B can help both methods. Compare R+B with
   the best feasible A₀ and A₀+B, including retuning. If B needs structure
   absent from A₀, explain why, check the simplest way to supply it and use
   the best available baseline implementation. Never require exclusivity.
4. **Rank and verify.** Prioritize important failures, distinct predictions,
   a credible margin over the strongest comparator and short time to a
   decisive test. Check the cheapest uncertainty shared by several ideas
   first. Then verify the top three distinct mechanisms by default. Inspect
   primary sources for A₀, B, the leader and closest combinations under
   other names. Check methods, settings, results and relevant code. State
   what remains open. Stop a substantive collision. Replace rejected rows
   from the remaining pool before generating more.
5. **Refill selectively.** If many rows fail for the same reason, change
   the responsible search axis. For insufficient savings, seek a larger
   bottleneck. For weak quality recovery, change the failure or A₀. For a
   known pairing, require a materially different prediction. Default to
   one targeted refill. Stop earlier at the requested limit, exhausted
   evidence or a pass with no new mechanisms. Report a shortfall.

**Example with hypothetical latency in ms.** A₀ goes from 100 to 95 with B.
R goes from 110 to 88 with the same B. At a 95 ms cap, R+B qualifies for
the quality comparison even if FLOPs rise. Had R+B taken 98 ms, it would
miss that cap despite beating the original 100 ms. Neither timing alone
proves a quality win. Compare against the best score attainable under
the cap.

## Return the search result

- Report the raw and duplicate counts. Classify each distinct idea as
  **ruled out**, **lead** (open evidence or unchecked), or **shortlisted**
  (sources and novelty checked, feasible route past the leader). Count
  each once. Rank leads for verification separately from the shortlist.
  Show a compact table with mechanism, cost and quality estimates, evidence
  links, decisive test, decision and reason. Never pad the shortlist.
- For each finalist, give the benchmark and target, the strongest fair
  comparison, source dates and code, what is new, a one-sentence prediction,
  the simplest rival explanation, the cheapest paired test and stop rule.
  Include hardware, model size, precision, time, compute and full-study
  feasibility. Point to the first candidate to test and explain why.
  If none qualify, give the most informative missing check or stop reason.
- Check that a full study can fit the available resources across two
  distinct established benchmarks and two model sizes, or for training-free
  LLM work, two providers. Aim for 4–5 strong external baselines. Use
  `research-ideas` when installed for deeper novelty checks. Follow project
  logging rules at actual shortlist and decision events.

## Test only the survivors

Use `research-loop` when installed. Before inspecting outcomes, record the
mechanism, rival explanation, matched budget, primary metric, minimum gain,
time cap and stop rule. Start with the smallest paired comparison that can
reject the claim. Use cached outputs for diagnosis and share identical
controls across candidates. Run on common examples and seeds. Reuse timing
only for identical workloads and environments.

- **Pilot.** Compare A₀, R, R+B and A₀+B when applicable. Test the strongest
  direct alternative early. Use the project's 15- or 30-minute cap per
  comparison. If no cap is set, use 30 minutes. Count controls, failures
  and retries toward the cap. Log setup separately. Stop failed versions
  and preserve results. Mark missing evidence at the cap incomplete. Only
  a pass earns fresh examples and a full sweep. A pilot cannot establish
  first place.
- **Confirmation.** Reproduce a published point. Sweep A₀ and applicable
  A₀+B over at least three budget settings each. Include the dense reference,
  R, B alone where meaningful, and the strongest eligible external methods.
  Test R+B at two or more budgets or quality targets. Require the declared
  advantage over the best feasible curve beyond run and timing variation.
- **Fair accounting.** Match hardware, runtime, batch, precision, inputs
  and tuning opportunity. Share applicable optimizations. Profile end to
  end, check output agreement for systems changes and include calibration
  or adapter costs. Give baselines comparable data and adaptation budgets.
- **Attribution.** If tuning A₀ matches the result, stop. If A₀+B matches
  R+B, retire the relaxation claim. If R alone matches R+B, drop B. Report
  a systems gain as such when a shared implementation erases the apparent
  algorithmic advantage. Keep contrary results and all prespecified metrics.

## Write what the evidence shows

Test simpler alternatives. Remove each remaining method component individually,
including heuristics and benchmark-specific rules. Keep only components
whose removal hurts the prespecified objective. Explain where A₀ saves
too much, why the fix works and when it fails. Show the cost-quality curve
on page one. Credit A₀ and B. Include theory when it makes a testable
prediction, and move implementation details to the appendix.

Adapted from a 快科研 recipe supplied by YU on 2026-12-21. This skill adds
shared-stack comparisons, explicit cost accounting and component ablations
to test whether the proposed gain survives fair comparison.
