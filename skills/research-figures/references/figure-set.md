# The Figures of One Paper as a Set

Read this when a paper has more than one figure, when a figure gets a version
for another venue or medium, or when the paper's terms change.

## Give each figure one job

- **Opening figure**: the user's side and the outcomes. One concrete request
  on top, two to four short scenes with the baseline first and the method
  last, one verdict per scene, and a quantity as one number.
- **Scenario or task figure**: what one task contains and what varies
  between the conditions.
- **Method figure**: the modules, what moves between them, and the symbols.

The opening figure does not repeat the method figure. If two figures show
the same thing, one of them has no job.

## One example through all figures

- Take the example in every schematic figure from the same recorded run, and
  read its numbers from the record.
- In the method figure, mark what this run did: counts on the paths it took
  (`6 bills`, `1 bill`), and the rows and branches it did not use drawn
  quietly, in grey or dashed.
- Say in the caption which example it is ("the nine bills of Figure 1") and
  what the quiet parts mean.

## One encoding per meaning

- The figures of one paper share one look. When one of them has been
  restyled after a reference figure, the others follow the same reference.
- Each colour has one meaning in all figures, for example one accent for
  what runs and one for what is asked or withheld.
- In a schematic figure, grey text and grey lines mean not used or
  inherited, so content that matters stays black. A cue word set in grey was
  read as unused and went back to black. Axis ticks and gridlines of a plot
  are a different case and may stay quiet.
- Draw the same object the same way in every figure. Share the drawing
  function between the scripts instead of redrawing the icon.
- One kind of entity keeps one typeface and one size in all figures: labels
  in one face, tool names and tool output in a monospaced one.
- Keep small alignments equal between figures: the gap between a portrait
  and its name, the left edge shared by a request bubble and the items
  under it, and the size of an actor that appears twice.

## The figure uses the paper's words

- Settle the notation and terms of the text first. The figure then uses the
  same words: if the text says default setting, the figure cannot say main
  setting.
- One word keeps one meaning. A status label in the figure must not reuse a
  word that the text uses for something else.
- When a term changes in the text, search the figure scripts and captions
  for the old one.
- Symbols stay legible: put a short plain phrase beside each symbol, and
  draw the members of a set where its symbol first appears. "I cannot read
  S" asks for a legible symbol, not for its removal. Ask when unsure.

## What the caption carries

The caption says what the drawing cannot: who performs a step that has no
actor in the figure, which example is shown, and what dashed lines and grey
rows mean. It stays lean. It does not repeat a sentence of the text, explain
a missing error bar, or warn the reader how to read the figure.

## Versions for a venue or another medium

- Derive a venue version from the same drawing script behind a flag, with
  its outputs in a folder of their own. Do not fork the script.
- Put every argument that only the venue version needs behind the flag.
  After the change, rerun the other versions and compare them with the
  earlier files pixel by pixel. In matplotlib, a keyword such as
  `linespacing` moves even a one-line text.
- Redraw at the venue's width at native size rather than scaling the file,
  and check the type sizes again.
- For a website, slides, or a README, embed the finished figure before
  proposing a redraw. For motion, export layers from the drawing script (one
  `gid` per artist, saved as SVG) and animate those.
- Before changing a figure, list its copies: the paper, the venue version,
  the poster, the website, the repository, and any upload bundle. Say which
  ones were updated and which were not.
