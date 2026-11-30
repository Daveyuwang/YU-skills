# From Project to Technical Report or Paper

A strong project can produce a second deliverable. Build the product or
framework first, then adapt it to a research setting to produce a more
rigorous technical report, which can later become a conference paper. The
working system gives the research a better demo, evaluation in real use, and
artifacts that others can run.

The risk is overlap. Product features alone rarely make a research
contribution, so the move needs its own novelty check and, where needed,
changes to the project or the study that create a distinct contribution.

## Prepare while building

These cost little during development and much to reconstruct later:

- Keep the evaluation reproducible: datasets, fixed seeds, scripts that
  regenerate every reported number, and the raw results.
- Record design decisions, failed attempts, and negative results as they
  happen. They become the method and analysis sections.
- Keep baselines and ablations runnable, for example with switches that turn
  off one component at a time.
- Keep tuning data separate from held-out evaluation data.

## Find the research contribution

Ask what building the project revealed that others do not know. A
contribution can be a new problem framing, a benchmark or measurement that
exposes something unmeasured, a mechanism with evidence for why it works, or
an analysis of a failure mode. State it as a claim that an experiment can
support or refute.

## Check novelty, then adapt

For each research claim, find the closest papers and tools. Compare the
problem setting, mechanism, and evidence. State the difference and how an
experiment could demonstrate it. If prior work already supports the same
claim, revise the question or evaluation. Drop the claim if no meaningful
difference survives. Use `research-ideas` for a deeper review when installed.

## Choose the deliverable

- **Technical report:** the system, its design rationale, and a full
  evaluation. It has value even with modest novelty and can appear first.
- **Workshop paper:** one focused finding with solid evidence.
- **Conference paper:** a clear research contribution, strong baselines,
  ablations, and held-out evaluation. Choose the venue by the type of
  contribution, such as systems, security, or machine learning.

Build the text and figures around the supported claims. Before submission,
trace the claims, numbers, and captions to the experiment outputs. If
installed, `research-writing`, `research-figures`, and `research-integrity`
can guide these steps.

## Keep the two deliverables consistent

Generate the numbers in the README and the report with the same scripts and
versions. Make product claims and paper claims agree. Bring work done for the
paper back into the product if it improves the product.
