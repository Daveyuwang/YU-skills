---
name: research-ideas
description: >-
  Select an AI research topic with a credible path to first place, develop
  an A+B mechanism, assess novelty or plan fast validation. Use for
  "has anyone done this?", 科研选题、研究动机、方向探索、文献撞车 and 实验规划.
---

# Research Ideas

For a new AI research direction, start with the result a reviewer could
recognize in the main table. YU wants a method that can take first place
on at least one named primary metric. Novelty, an interesting diagnosis or
a successful pilot alone cannot qualify a topic for investment.

## Select the comparison before the method

- Require an established benchmark with independent adoption, a trusted
  evaluation protocol, quantitative metrics and mature prior work. Name
  the version, split, scorer, metric direction and strongest comparable
  score with a primary source. Keep gaps explicit. An unverified target
  stays a lead. Do not create a benchmark or pick a convenient slice to win.
- Define the comparison class from the intended use before seeing results.
  A few representative classics and recent strong methods suffice.
  Include the strongest known eligible result. Match the relevant data,
  supervision, parameter scale and training or inference budget. For a
  100M-parameter model, compare with credible peers around 100M. Frontier
  models outside that class need no run. Explain consequential mismatches.
- Name the score to beat, the errors or costs that leave room to beat it,
  and how much of that gap the proposed change could recover. Prefer a
  result that would be clear in the first table. If even an optimistic
  estimate falls short, change the approach or drop the candidate.
- A target is a prediction. Reserve a first-place claim for a strict win
  under the stated protocol. If coverage is incomplete, say which methods
  were beaten and what remains unknown. A quality tie qualifies only if
  cost was a primary metric and the method wins on cost at the required
  quality. Never switch the main metric after seeing the scores.

Before committing, check that a full study is feasible on at least two
distinct established benchmarks. Aim for 4–5 representative external
baselines. Plan at least two model sizes, or for training-free LLM work,
backbones from at least two different model providers. Plan an individual
removal test and predicted loss for each remaining method component,
including heuristics and benchmark-specific rules. Start with one cheap
comparison and budget the full study separately.

## Choose the task

- **Explore LLM efficiency.** For a batch of ideas or a specific cost-quality
  tradeoff, use `efficiency-pareto` when installed. Screen combinations
  against the tuned baseline before spending compute. Apply the novelty
  and full-study checks here to the survivors.
- **Discover or develop ideas.** Use [combining methods](references/combining-methods.md)
  for every proposed core innovation. Look for a non-obvious A+B in the
  target task. Explain how the problem was found, why it occurs, which
  simple change could resolve it and where the main metric should move.
  Test what the obvious combination already achieves. Give the fastest
  check of the explanation and the end-to-end comparison needed for a win.
  Challenge each arbitrary step or benchmark-specific rule with deletion
  and a simpler alternative. After simplifying, express the core idea in
  one sentence.
- **Assess novelty.** When evaluating a newly proposed idea, or when novelty
  matters to the decision, use [prior-work assessment](references/prior-work-assessment.md)
  by default. Investigate close work deeply, then articulate a defensible
  distinction or identify a substantive collision. For preliminary
  brainstorming, label unverified novelty as a hypothesis and defer the full
  assessment when appropriate.
- **Advance a chosen direction.** When the idea, method, or story is already
  provisionally chosen and the task is implementation or experiments, use
  [implementation and experiment planning](references/implementation-planning.md).
  Treat the direction as a working hypothesis instead of restarting a general
  novelty review.

For each recommendation, lead with the benchmark, metric, current leader,
score to beat and fair scope. Then give the mechanism, evidence, cheapest
paired test, estimated time per iteration and stop rule. If too few qualify,
report the shortfall. For actual runs, pass these choices and the evidence
already checked to `research-loop` if installed.

Follow the user's requested scope and any later change of direction. Separate
facts from hypotheses, proposed tests from completed results, and verified
literature from material that could not be inspected. Do not invent citations,
results, or novelty claims.
