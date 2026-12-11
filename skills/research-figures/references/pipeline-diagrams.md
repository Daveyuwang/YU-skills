# Pipeline and Interaction Diagrams

Start from the actual mechanism, evidence, and figure brief. Identify the
participants, modules, inputs, outputs, decisions, branches, and feedback
only when they exist in the work. Draw the general process clearly; use
specific examples as local explanations rather than substitutes for the
method itself.

## Show what is new

For a paper's method figure, YU's notes give the figure a different job from
the text: the figure shows the novelty, and the Methods text makes the reader
understand. Draw it so it does not look like prior methods' pipeline figures,
with the difference coming from what is actually new. If the pipeline as a
whole is not very novel, make the novel module the visual focus. Several
small figures can replace one large figure, at some cost to the paper's look.
Reused parts stay recognizable as reused, and the rules below still apply:
the figure must match the method and read correctly.

## Establish the flow

1. Map the starting point, main path, important dependencies, and any real
   branches or loops. Make the principal flow more prominent than supporting
   inputs, and keep an entity recognizable from stage to stage.
2. Label branch conditions near the relevant exits and show mutually exclusive
   outcomes as alternatives, not simultaneous events. Do not introduce a
   decision module, actor, or edge that the method does not contain.
3. Put participants in a feedback exchange near one another when practical.
   Connect arrows to the actual objects, reduce unnecessary crossings and
   bends, and make labels easy to associate with their own paths.

## Group and connect

- Group phases, subsystems, or related items with whitespace and one quiet
  treatment, such as a light dashed outline or a light fill without an
  outline, when that helps reading. When the look follows a reference
  figure, take the grouping treatment from it. Give group names their own
  space; do not draw a group around every word.
- Within a figure, use one grouping treatment consistently. Give
  feedback, optional actions, or other relationships distinct and clearly
  labeled connectors. A boundary does not replace a real flow connection.
- Keep repeated objects in consistent order, shape, and identity. Change only
  the parts that represent a real state change and put short explanations
  next to the corresponding objects.

## Preserve the scientific comparison

Use the actual inputs, conditions, and recorded outcomes. If the argument
depends on a shared input, alternative conditions, a baseline, or different
correct outcomes, make those relationships visible instead of removing them
to save space. Generalize module labels where useful, but do not invent or
alter the supporting example. After rendering, check whether the method is
understandable without relying on the example alone.

## Keep the example and the symbols readable

The design is the subject and the example illustrates it. Show the example
as a few small notes in one colour and as counts on the paths it takes, and
draw the branches this example does not use quietly. Keep the paper's
symbols in the figure with a short plain phrase beside each one. The
[figure set](figure-set.md) reference covers the example, the encodings, the
wording, and the caption for all figures of a paper.
