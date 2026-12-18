---
name: research-loop
description: >-
  Run a benchmark-driven AI research project from a topic or paper. Reproduce
  current strong methods, search and refine designs, and test what the best
  candidate contributes. Use for "SOTA first, then search", 建科研基线、跑方法搜索
  and 从实验找创新点.
---

# Research Loop

Use the full loop when the user wants experiments run. For a single stage,
start with its inputs and return its deliverable. A topic, paper, repository,
or surprising result is enough to begin. Inspect existing work before setting
up new experiments.

## Define progress

Identify the benchmark, metric direction, strongest relevant comparator,
useful gain or acceptable tradeoff and available budget. Choose a tractable
question when the topic is broad. Reuse credible run history. When a run
fails, preserve the failure record, diagnose and retry within budget. Keep
valid negative results and the original comparison criteria.

## Build the comparison

Follow [Start a research project](references/start.md) to find current papers
and benchmarks, run the methods, and check whether a small local test preserves
the comparison. Deliver a runnable README, raw results, and a table with the
strongest comparable method identified.

## Search against the table

Follow [Discover and refine designs](references/discovery.md) to measure
variation, test distinct mechanisms, refine survivors, and repeat the strongest
comparisons at a meaningful scale. Deliver the run history and the evidence
for advancing or retiring each finalist.

## Test the contribution

Follow [Test a contribution from runs](references/novelty.md) to turn a
measured difference into a prediction and run the comparison that could
refute it. Finish when the evidence answers the question or the budget
runs out. For ideas, a literature-based novelty assessment or a plan alone,
use `research-ideas` when installed. Leave proposed runs clearly marked.

Adapted from YU's notes on SOTA-first research and the supplied
[How to start research](https://www.skool.com/become-ai-researcher-2669/classroom/fbb858ad?md=470bd8173a1c44edbc86b4fb585d154f) lesson.
