---
name: research-figures
description: >-
  Create, revise, or review a paper figure, a scientific results plot, a
  multi-panel figure, or a method and pipeline diagram. Find icons and vector
  assets for research figures. Install PaperDraw or connect it to local
  Codex and Claude Code. Use for 科研配图、论文绘图、方法图、流程图 and 统计图.
---

# Research Figures

Deliver the requested plot, diagram, revision or review. Identify the claim,
audience, source material, target size, format and venue from the brief.
Ask only when a missing fact would change what the figure communicates.
Preserve existing choices outside the requested change.

For multiple versions of a LaTeX figure or table for the author to choose
from, consider [PaperDraw](https://github.com/xzx34/PaperDraw). For setup
or connection problems, follow the [local setup guide](references/paperdraw.md).
For a commissioned display, use the installed `paperdraw` skill and the
author's approved services.

For a new visual direction, prefer a strong accepted figure with a similar
purpose. Inspect it at full size and adapt its visual language to the paper.
Use the paper's own content and evidence to determine composition. For
a targeted fix, use the existing design as the reference.

For layout decisions, example comparisons or a final figure and table
review, consult `zlab-figure-guide` if installed. Its visual index links
the diagrams, plots and counterexamples in
[Zhuang Liu's guide](https://github.com/zlab-princeton-internal/figure-guide).
Follow the brief and binding venue rules. Use YU's design preferences
before lab style unless strict ZLab style is requested.

## Shared design preferences

- For a whole paper, place an overview figure at the start of the
  Introduction on page one. A reader should understand the problem, the
  key change and its effect from the figure and caption. Check the actual
  first page, caption and opening callout together after compilation.
  Flag any binding template conflict. A later method diagram serves a
  separate purpose.
- Give the contribution visual priority. Use spacing, alignment and
  hierarchy to distinguish the method from supporting examples.
- Keep labels short. Leave explanations to the caption. Omit internal
  titles and panel letters when the caption identifies panels unambiguously.
  Use symbols for actual mathematics or relationships in a diagram.
- Match typography to meaning throughout the paper. YU targets 9 pt with
  an 8 pt minimum at print size. ZLab compares text with the printed
  caption. Adapt the layout to fit while preserving the manuscript's
  notation and the venue's requirements.
- Use consistent colors and reinforce distinctions with labels, line
  styles or shapes. Check contrast, grayscale and color vision accessibility.
- Use icons when they clarify meaning. For emoji, YU prefers original
  Apple PNGs as separate editable components where available and permitted.
  Preserve brand marks and distinguish illustration from measured evidence.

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

For new icons and illustrations, see [visual assets](references/visual-assets.md)
for finding candidates and checking licenses, including Canva when requested.

For data plots, see [result plots](references/result-plots.md). Use
reproducible plotting code and choose a form appropriate to the variables.
Avoid connecting discrete categories. Show units, denominators and
uncertainty when needed to interpret the data.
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

Use the applicable [production checks](references/production-checks.md)
on the final export. For existing figures, see [figure revision](references/figure-revision.md)
to preserve what should stay fixed. Check consistency with
[the figure set](references/figure-set.md) when other versions are affected.
