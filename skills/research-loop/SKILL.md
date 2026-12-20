---
name: research-loop
description: >-
  Run AI research loops targeting first place on established benchmarks.
  Reproduce strong baselines, rapidly test A+B designs and confirm results.
  Use for "SOTA first, then search", fast validation, 建科研基线、跑方法搜索
  and 从实验找创新点.
---

# Research Loop

Use the full loop when the user wants experiments run. For a single stage,
start with its inputs and return its deliverable. A topic, paper, repository,
or surprising result is enough to begin. Inspect existing work before setting
up new experiments.

## Define progress

For topic selection and method search, require an established, widely
accepted benchmark and mature baselines. Aim for first place on one or
more named primary metrics under a fair protocol. Start the main table
with the eligible leader, score to beat and comparison conditions. If these
are missing, resolve them or move to a better supported topic. Preserve
the scope of a reproduction, diagnosis or other single-stage request.

Build the core innovation from a non-obvious A+B. Find a failure in the
target task, explain it, then test the simplest change that addresses it.
Use the fastest informative iteration. A diagnostic can eliminate a
candidate. It cannot establish benchmark leadership.

Plan the [full study](references/start.md#full-study-coverage) at selection.
Require at least two distinct benchmarks. Use two or more model sizes,
or for training-free LLM work, backbones from at least two providers.
Aim for 4–5 representative external baselines. Screen cheaply first.
Before calling the study complete, [ablate each remaining method component](references/novelty.md#component-removal)
individually, including heuristics and benchmark-specific rules.

## Build the comparison

Follow [Start a research project](references/start.md) to find current papers
and benchmarks, run the methods, and check whether a small local test preserves
the comparison. Deliver a runnable README, raw results, and a table with the
strongest comparable method identified.

## Search against the table

Follow [Discover and refine designs](references/discovery.md) to measure
variation, test combinations, refine survivors and repeat the strongest
comparisons at the target scale. Recommend investment only with a credible
route past the leader, paired evidence on the task metric and a clear cost
to confirm it. Keep a pilot pass, an investment decision and a verified
first-place result distinct. Return fewer candidates if necessary.

## Simplify, then explain

Before final confirmation, [simplify the method](references/novelty.md#simplify-before-framing-the-paper).
Test deletions, obvious alternatives and shared rules in place of benchmark
exceptions. Keep simplifying while performance holds. After checking the
final design, explain its central idea in one sentence and move remaining
implementation detail to the appendix.

## Test the contribution

Follow [Test a contribution from runs](references/novelty.md) to turn a
measured difference into a prediction and run the comparison that could
refute it. Report the rank, margin and scope that the evidence supports,
including unsuccessful searches when the budget runs out. For ideas,
a literature-based novelty assessment or a plan alone,
use `research-ideas` when installed. Leave proposed runs clearly marked.

Adapted from YU's notes on SOTA-first research and the supplied
[How to start research](https://www.skool.com/become-ai-researcher-2669/classroom/fbb858ad?md=470bd8173a1c44edbc86b4fb585d154f) lesson.
