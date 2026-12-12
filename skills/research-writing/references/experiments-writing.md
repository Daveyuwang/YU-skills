# Experiments Writing and Organization

Treat experiments as evidence for the paper's contribution. Organize the
evaluation around the questions the paper needs to answer, and adapt the
depth to the task, available results, field, and venue.

## Plan the evidence

Experiments exist to supply evidence for the core thesis, not to accumulate
results. Before designing an experiment or planning a figure, ask: what
specific question does this experiment answer, and which claim in the paper
does this figure support? Keep only analyses that advance or test the central
argument.

Consider three complementary questions:

1. **Comparison:** How does the method perform against relevant alternatives
   under the conditions that matter to its claimed contribution?
2. **Ablation:** What do the key contributions, modules, and design choices
   contribute, and under which conditions?
3. **Applications and demos:** Which meaningful or challenging cases reveal
   the method's capabilities and practical value, and how far can the method
   be pushed?

Select the questions and experiments that fit the actual work; not every
paper needs all three forms. Distinguish experiments that have been completed
from proposed ones, and do not invent data, results, or claims.

## Comparisons

- Compare against strong, relevant methods, including suitable recent work and
  established baselines. Use a fair evaluation protocol and explain material
  differences in data, training, tuning, or computational resources.
- If there is no directly comparable baseline, consider defensible adaptations
  of related methods and informative variants or simplified versions of the
  proposed method. Explain what each comparison can establish. A comparison
  among the paper's own variants does not by itself establish superiority over
  external methods.
- Choose metrics and settings that reflect the actual contribution, and state
  results under their measured conditions rather than claiming blanket
  superiority.

## Ablations and sensitivity

A paper has a few core contributions and a number of design choices inside
each module. Readers care most about how the core contributions affect
performance, and they wonder whether the design choices really help. The
ablations usually answer both, in two parts.

- Test the core contributions and important components against the complete
  method. A central table, optionally paired with qualitative comparisons, can
  show their effects together.
- Follow with focused analyses of important module choices when useful: for
  example, a component's alternative designs, hyperparameter sensitivity, or
  sensitivity to input quality. Smaller tables or figures can make these
  results easy to read.
- Change the factor of interest while keeping the evaluation comparable where
  practical; document relevant changes and interpret interactions carefully.
  Use the number and form of analyses needed for the claims, not a fixed set
  of tables or figures.

## Applications and demonstrations

YU's notes tie demos and applications closely to a paper's impact. Aim them at
the downstream research community and work out what that community cares
about. Once the method works on its target data, try it on more, newer and
harder data to find its limits: readers want to see how far a method can go,
and showing that is a real contribution. An interactive demo, for example on
Hugging Face, also draws attention to the paper.

Choose meaningful applications or challenging cases that expose the method's
distinctive capabilities. Describe the input, conditions, and any selection
needed to interpret the example. Demos can show potential under those
conditions, but a few examples do not establish typical performance or a
formal upper bound. Connect the demo to the paper's main contribution.

## Results, captions, and layout

- In the main text, explain the result's significance and the evidence behind
  it. Keep claims aligned with the reported comparisons and conditions.
- Make each figure or table caption concise and interpretable: identify the
  experiment or setting, with relevant notation, variants, metrics, units, or
  visual markings explained in the caption or accompanying notes. Include a
  brief takeaway when useful; leave extended interpretation to the main text.
- In a two-column layout, YU prefers placing a single-column figure or table
  in the right column when practical, so text can begin at the upper left.
  Defer to the venue's format, figure readability, and placement near the
  relevant discussion; do not force a brittle layout.

For table design, read [research tables](research-tables.md) and the
[table examples](table-examples.md): a table of compared conditions with
one reference row, a results table, highlighting, and appendix tables.

## Use the examples

Before planning experiments or reviewing an experiments section, read
[experiments examples](experiments-examples.md): variants of the method when
no baseline exists, main and per-module ablation tables, and demos on harder
data. Compare the plan with the matching example and name the example a
suggested experiment follows. The examples illustrate organization; they are
not required templates or citations for unrelated work.
