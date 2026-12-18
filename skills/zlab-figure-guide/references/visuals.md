# Applying the ZLab figure and table guide

These notes follow [Zhuang Liu's original](https://github.com/zlab-princeton-internal/figure-guide) in order. The section
links open the exact lines of either edition. Image links point to files
under `examples/` in the same revision. Figure numbers here belong to the
guide and can differ from those in the cited papers.

Author, scope and related resources · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L1-L9) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L1-L9)

## General principle

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L11-L14) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L11-L14)

Cover the prose and read the key figures and tables as a set. State the
claim they support, what was compared and which result changes the reader's
mind. Then reveal the captions. For a central result, give enough context
to identify the setting, the measure, the relevant comparison and what the
reader should notice. A caption that merely names a dataset leaves work
for the reader.

## Font

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L16-L23) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L16-L23)

Use Arial or Helvetica for the figure's ordinary lettering. Treat another
face as a deliberate design decision. At 100% in the compiled PDF, compare
legends, headings, ticks, axes and annotations to the caption. The lab
allows slightly larger lettering and flags much smaller lettering. A font
size in a plotting script does not establish the size after scaling.

In diagrams, keep category labels at regular weight. Reserve bold for
individual words that need emphasis. Preserve the meaning of mathematical
notation. The guide's reference point is the caption. An absolute minimum
specified by YU or a venue is a separate constraint.

## Workflow and format

Workflow · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L25-L27) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L25-L27)

The lab recommends [Dropbox synchronization with Overleaf](https://www.overleaf.com/learn/how-to/Dropbox_Synchronization)
to keep locally generated figures current. Use the project's authorized
workflow and check which file the paper actually includes.

Format · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L29-L33) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L29-L33)

For paper figures, produce a tightly cropped vector PDF. With Matplotlib,
save the plot directly, for example `fig.savefig("result.pdf", bbox_inches="tight")`.
With HTML, use the browser's print path and crop the resulting PDF. The
source includes a Chrome and `pdfcrop` command pair. A screenshot wrapped
in a PDF loses vector geometry. Photographs and actual model outputs can
remain raster inside a vector layout.

Check that curves and lettering stay sharp at high zoom, that expected
text is selectable and that the crop preserves outer labels, arrowheads
and annotations. A PDF suffix alone cannot establish any of this.

## Visual style

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L35-L62) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L35-L62)

Use pure black as the default for primary text, thin outlines and sharp
arrows without a separate stroke around the arrowhead. Reserve gray for
secondary material. Fit labels comfortably, close to at least one pair of
opposite edges. Keep connectors short enough for a compact layout and long
enough to span their gaps. A dark fill with white lettering is an option.

- **Fig. 1.** [DyT block comparison](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/dyt_diagram.png)
  from [DyT](https://arxiv.org/abs/2503.10622). Inspect the two residual
  paths, the shared purple block and the blue versus orange operation.
  Matching positions expose the replacement. The enlargement explains
  what changed inside it. Compare arrow width, outline weight and inset.
- **Fig. 2.** Compare [open fragments](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/bad_box_no_boundary.png)
  with [closed fragments](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/good_box_with_boundary.png).
  Inspect the bottom of the outgoing page and the top of the next page.
  Each piece of a split box needs its own four edges. The example text
  inside these boxes is sample content.

Use background color to group related content when another divider adds
clutter. The lab removes vertical table rules. Check both gaps around a
caption. Place captions below figures **and tables** unless the venue
specifies otherwise. The lab recommends `\captionsetup{font=footnotesize}`
or `font=small` to distinguish captions from body text. Check the class's
own caption handling before applying an override.

## Diagrams and teasers

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L64-L81) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L64-L81)

Choose one mechanism the reader can trace. Compare the previous method
and the proposal on a shared structure when the difference is the point.
For a new HTML design, the guide recommends comparing several alternatives
side by side, typically three or four on one page. Test layout, color and
positioning. Use normal capitalization and regular black text. For a
small correction, keep the approved arrangement.

- **Fig. 3.** [MoCo mechanism](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/moco_fig1.png).
  Follow the query through the encoder and the keys through the momentum
  encoder and queue. Both branches meet at the similarity calculation.
  This is a model for deciding how little machinery the reader needs.
- **Fig. 4.** [MoCo comparison](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/moco_fig2.png).
  Hold the query and loss positions constant. Inspect how the keys and
  gradient paths differ among the three panels. The caption states which
  detail was omitted. [MoCo](https://arxiv.org/abs/1911.05722) illustrates
  composition here. Its gray arrows do not override the guide's black-arrow
  preference.
- **Fig. 5.** [Wanda worked comparison](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/wanda_fig1.png)
  from [Wanda](https://arxiv.org/abs/2306.11695). The same weights lead
  to different pruning decisions. Trace a cell through the importance
  calculation and mask. Both activation weighting and grouping change, so
  this picture alone cannot establish the isolated effect of either one.

## Content

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L83-L90) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L83-L90)

For generation papers, include actual generated samples alongside the
metrics. For dataset or environment work, show representative inputs,
screenshots or outputs. Make the selection procedure and any material
failures clear when they affect interpretation.

**Fig. 6.** [WorldBench examples](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/colorbox_example.png)
from [WorldBench](https://arxiv.org/abs/2606.06538). Each colored region
binds an image to its question, choices and domain. The layout repeats,
so readers can scan the differences without extra rules. Inspect the
contrast of answer marks against each fill before adapting the palette.

## Pseudocode and code

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L92-L99) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L92-L99)

**Fig. 7.** [Wanda algorithm](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/wanda_algo.png).
The inputs, score calculation, row-wise sorting and zeroing operation
fit in a short PyTorch function. Compare it with Fig. 5 to check the axis
and grouping. Use executable code for a compact implementation and
pseudocode when the key point is conceptual. Verify shapes and operations
against the actual method.

## Layout

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L101-L114) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L101-L114)

- Give a central figure a full row. A companion panel should answer the
  same question. A pair of secondary analyses can share a row. Use
  `wrapfigure` when a narrow visual works best beside text.
- From experiments onward, aim to keep the figure within half a page of
  its first mention. The introductory teaser or second figure may appear
  earlier to frame the work.
- For a pair, compare the gap with the page center after accounting for
  y-axis labels. Balance visual centers including titles and annotations.
  Align the first lines of separate captions and keep their lengths
  comparable. Center a shared caption relative to the page.
- [Sparse-page counterexample](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/bad_sparse_figure.png).
  Look at the unused space around the chart at the top of the page.
  Try a mid-page position or wrap nearby text before enlarging it.
- The lab disallows two consecutive pages with no figure or table and
  wants single such pages to be rare. Evaluate this on the paper spread.
  If material is missing, flag the gap rather than inventing a result.

## Variety and rhythm

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L116-L121) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L116-L121)

Look at page thumbnails in order. Interleave quantitative and qualitative
evidence, diagrams and tables where they support the argument. Repeated
colored tables can still be monotonous. Let comparisons determine the plot
type and table size. The guide points to [Cambrian-1](https://arxiv.org/abs/2406.16860)
for a paper-level example.

## Plots

[English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L123-L140) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L123-L140)

Matplotlib is the lab default. Use a slightly landscape canvas for line
and scatter plots. Consider a subtle dashed grid for lines. Give bars
square corners. Evaluate colors in the final page context. The guide's
starting palette includes `#483e8c`, `#1b76d2` and `#dc8969`. Figs. 1
and 6 offer alternatives. Compare the lighter fills at print size.

- **Tick counterexample.** [Automatic tick labels](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/bad_yaxis_ticks.png).
  The endpoints produce awkward intermediate values. The English guide
  asks for round y ticks with integer examples. The Chinese text explicitly
  asks for integers. Change tick positions, never the observations. For
  a fractional metric, a correctly labeled percentage scale may help.
  If integer ticks hide meaningful variation, explain the deviation and
  keep a truthful scale. Check that no values are clipped.
- **Fig. 8.** [WorldBench heatmap](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/heatmap_example.png).
  Read a printed value against the red, yellow and green scale. The
  unfilled triangle represents omitted pairs in this example. Do not
  imply missing cells are zero. The palette is a reference. Verify
  legibility with color removed and use direct values or other cues when
  hue alone would lose information.

## References, tools and AI use

References · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L142-L144) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L142-L144)

Find a real callout for every figure and table, including those in the
appendix. Check numbering after a rebuild.

Tools · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L146-L149) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L146-L149)

The lab prefers reproducible HTML/CSS or Python diagrams made with coding
assistance, and keeps the source alongside the PDF. It suggests PowerPoint
or Keynote for manual placement and discourages Google Slides. If the
deliverable is editable slides, preserve native structure and verify how
the requested file renders.

AI use · [English](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README.md?plain=1#L151-L154) · [中文](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md?plain=1#L151-L154)

Iterate on code or editable artwork. Avoid relying on an image generator
to draw technical structure. Use observed samples for scientific evidence.
The original guide's example PNGs document design decisions. They are
separate from the vector exports it recommends for submission.
