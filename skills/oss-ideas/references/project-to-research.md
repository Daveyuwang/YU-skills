# From Project to Technical Report or Paper

A strong project can produce a second deliverable. Build the product or
framework first, then adapt it to a research setting to produce a more
rigorous technical report, which can later become a conference paper. The
working system gives the research a better demo, evaluation in real use, and
artifacts that others can run.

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

Ask what building the project revealed about a failure or a missing
capability. For an AI paper topic, turn that observation into a non-obvious
A+B method with a credible path to first place on a named primary metric
of an established benchmark. Identify the strongest comparable classic
and recent methods under a fair resource budget. Test the smallest proposed
fix against the obvious combination first. A useful diagnostic or new
measurement can stand on its own in a technical report.

Use `research-ideas` for the novelty assessment and experiment plan when
installed. Otherwise check the closest papers and tools for the same
setting, mechanism and evidence. Name the test that would distinguish the
claim. If the claim is already established, revise the question or drop
the claim. The product or technical report may still be valuable.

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
