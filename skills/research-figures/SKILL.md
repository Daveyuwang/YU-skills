---
name: research-figures
description: >-
  Create, revise, or review a paper figure, a scientific results plot, a
  multi-panel figure, or a method and pipeline diagram. Find icons and vector
  assets for research figures. Use for 科研配图、论文绘图、方法图、流程图 and 统计图.
---

# Research Figures

Design professional, clear, restrained figures around the paper's actual
message and evidence. These are YU's defaults for new figures; adapt them to
the brief, existing manuscript, venue, and explicit task instructions.

## Establish the brief

Before creating a figure, ask which specific claim or question in the paper
it supports. Figures exist to provide evidence or clarify the central
contribution, not to fill space or accumulate extra plots. Identify the main
message, relevant manuscript or source data, intended audience, required
formats, final display size, and venue constraints. Infer what can be inferred
from the supplied context; flag essential missing information rather than
inventing it. For a revision, preserve the useful parts of the existing design
and change what the task calls for.

Look at figures in accepted papers before designing, from the same field and
from other fields. Open them at full size and say what was taken from each.
For the look of a figure (typeface, colours, containers, arrows), follow one
accepted figure that does the same job and apply its treatment as a whole.
What the figure shows and how it is composed come from the current content,
and that is where the originality lies.

## Route the request

Pick every row that matches and read the files in it, in full, before
drawing or reviewing. Reading them is a fixed step, also for a small change.
In the reply, name the files used. Do not work from this file alone.

| Request | Read |
| --- | --- |
| Method, pipeline, or interaction diagram | [pipeline-diagrams](references/pipeline-diagrams.md), [figure-set](references/figure-set.md), [production-checks](references/production-checks.md) |
| Opening figure, scenario figure, or example figure | [figure-set](references/figure-set.md), [pipeline-diagrams](references/pipeline-diagrams.md), [production-checks](references/production-checks.md) |
| Conventional or standardized diagram | [structured-diagrams](references/structured-diagrams.md), [production-checks](references/production-checks.md) |
| Results plot | [result-plots](references/result-plots.md), [production-checks](references/production-checks.md) |
| Redesign, restyle, fix, or review of an existing figure | [figure-revision](references/figure-revision.md), [figure-set](references/figure-set.md), and the files in the row above for its kind of figure |
| Version for another venue, a poster, a website, or slides | [figure-set](references/figure-set.md), [production-checks](references/production-checks.md) |
| Icon or illustration | [visual-assets](references/visual-assets.md) |

## Shared design preferences

- **Give the main idea visual priority.** Allocate space by importance rather
  than making every panel equal. Use alignment, spacing, and whitespace to
  make the core method and key relationships easy to find; examples support
  the method rather than becoming the main visual subject.
- **Keep figure text concise.** By default, omit an internal overall title and
  panel letters such as a, b, c. Refer to positions in the caption when that is
  unambiguous. Avoid commas in figure text and keep long explanations in the
  caption. Preserve exact quoted source text and follow venue or explicit
  labeling requirements when needed.
- **Match typography to meaning.** One kind of entity keeps one typeface and
  one size in all figures of the paper. The label face need not be the
  manuscript's body font, but it is the same in every figure. Keep reading
  text near 9 pt and nothing under 8 pt at the printed size, and let the
  figure's height follow. Use a compatible monospaced font for code,
  tool output, filenames, or paths when useful, and appropriate mathematical
  typography for notation consistent with the manuscript. Keep each role
  consistent and do not squeeze content into tiny or excessively condensed
  text.
- **Use color purposefully.** Assign coordinated roles to the main structure,
  important method elements, entities, and supporting material. Keep related
  elements consistent and supporting elements visually quieter. Reinforce
  important distinctions with shape, line style, or labels. Check text against
  its immediate background, including colored fills, and review grayscale and
  color-vision accessibility.
- **Use symbols for their real meaning.** Do not replace natural-language
  phrases with symbols such as `+`, `±`, `×`, `→`, or `=`. Actual mathematics
  and connections in a flow diagram may use the appropriate symbols.
- **Use icons and illustrations selectively.** When emoji are appropriate,
  YU prefers original Apple emoji PNG assets over improvised line-art icons.
  Keep each emoji independently movable and editable as an image component;
  do not pretend an unavailable asset is original. Keep official brand marks
  faithful to their sources. Generate a conceptual illustration when useful,
  but do not use it to invent experimental evidence or distort data.

## Represent the work faithfully

For method or interaction diagrams, use
[pipeline diagrams](references/pipeline-diagrams.md). Use actual source
material for entities, conditions, examples, model names, and outcomes; keep
family and version identifiers as supplied. Preserve meaningful controls and
comparisons even when simplifying the visual. Quote source text exactly when
used as a quotation; label excerpts and keep summaries unquoted.

For a more systematic or conventional diagram, use
[structured diagrams](references/structured-diagrams.md). Select a formal
notation only when the task or audience calls for it.

For a new icon or illustration, start with a live keyword search. Follow
[visual assets](references/visual-assets.md) to verify and compare candidates,
using the worked example as a reference. The guide also covers Canva when
requested.

For data plots, follow [result plots](references/result-plots.md). Use
reproducible plotting code and choose a form appropriate to the variables. Do not connect discrete categories by default. Show units,
denominators, and uncertainty when they are needed to interpret the data.
Identify material differences in populations or measurements in the figure or
caption, and explain reference lines or thresholds. Do not present a
descriptive proportion as an inferential result without the evidence for it.

## Deliver and review

Keep text, mathematical notation, charts, arrows, and other structure editable
or vector-based when feasible. Retain the source needed to revise the figure;
an illustration may be a separate bitmap component. If an editable PowerPoint
is requested, use native objects for text and structure and keep images as
independent components. Prefer a transparent canvas unless the task, output
format, or venue calls for another background.

Render the figure and inspect it at its intended final size. Check readability,
spacing, overlaps, clipping, connections, visual hierarchy, scientific
fidelity, and grayscale contrast. Review it as a reader of the paper: is the
main contribution understandable, and do the depicted comparisons and flow
match the evidence? Revise the specific problems found and re-render; do not
treat an automated check as a substitute for visual and scientific review.
Report unresolved issues or unavailable assets honestly.

Before reporting a figure as done, run the
[production checks](references/production-checks.md) on the file the paper
includes, not on a preview. When a figure already exists, follow
[figure revision](references/figure-revision.md): name whether the change is
a redesign, a restyle, or a fix, and keep what that kind of change keeps.
For a paper with several figures or versions, keep them consistent with
[the figure set](references/figure-set.md).
