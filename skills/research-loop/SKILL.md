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

## 1. How | Choose what would count as progress

1. Explain the problem in one plain sentence and give one input/output example.
   Identify the benchmark, its metric and which direction is better. If the
   topic is broad, choose a tractable question grounded in the user's goal.
2. Define a win against the strongest relevant published comparator. It might
   mean higher quality at the same cost, or lower latency or memory at an
   acceptable quality loss. Set the tolerance and the local compute or time
   budget before screening. Record which evidence would change the decision.
3. Identify the missing evidence. Start with a reproducible baseline table.
   Use it to search, use surprising results to design the next test, then check
   the surviving contribution against prior work and independent evidence.
   Reuse a trustworthy table or run history when resuming.

## 2. Start | Build the comparison

Follow [Start a research project](references/start.md) to find current papers
and benchmarks, run the methods, and check whether a small local test preserves
the comparison. Deliver a runnable README, raw results, and a table with the
strongest comparable method identified.

## 3. Idea discovery and refinement | Search against the table

Follow [Discover and refine designs](references/discovery.md) to measure
variation, test distinct mechanisms, refine survivors, and repeat the strongest
comparisons at a meaningful scale. Deliver the run history and the evidence
for advancing or retiring each finalist.

## 4. Create novelty | Develop the contribution

Follow [Create and test a contribution](references/novelty.md) to generate
directions, compare their mechanisms with the closest prior work, and design
a test that distinguishes the proposed advance. This stage also works before
experiments when the user wants ideas. Carry the resulting prediction back
to Start or Discovery. Finish when the evidence answers the question or the
budget runs out, and state what the researcher can explain from the results.

Adapted from YU's notes on SOTA-first research and the supplied
[How to start research](https://www.skool.com/become-ai-researcher-2669/classroom/fbb858ad?md=470bd8173a1c44edbc86b4fb585d154f) lesson.
