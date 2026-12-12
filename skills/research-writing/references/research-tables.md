# Research Tables

Use these as YU's default preferences for paper tables. Adapt them to the
content, accessibility, and the venue's instructions; preserve the underlying
data and requested deliverable. Before designing, restyling, or reviewing a
table, in any section of the paper, also read the
[table examples](table-examples.md) and compare the table with the matching
example. For a request about tables alone, these two files are the whole
reading. The flow and redundancy reviews are for prose.

## What goes in a table

- **A table answers one question.** Keep the columns the claim needs. A
  quantity that a figure already shows does not get a column as well.
- **Keep a table only if the text uses it.** In the appendix too, remove a
  table no sentence points to. A table whose cells all say the same thing
  (every p value below 0.001) becomes one sentence. A small table that adds
  one quantity to the rows of another becomes a column of that table.
- **A table of conditions stays a table.** Do not redraw the list of
  compared settings as a graphic. Improve the table instead.
- **Give the summary the text quotes.** If the text states a mean, the table
  has a mean row.
- **Order rows the way the paper does.** List the models in one order in
  every table and figure. Group the comparisons in the order of the results
  section.

## Structure and alignment

- **Use few rules.** Avoid vertical and double horizontal lines. Use whitespace
  and necessary single horizontal rules to distinguish the header, groups,
  and table end.
- **Make columns explicit.** Name metrics, units, and relevant aggregation or
  statistical conventions so readers can interpret the values. Write the
  unit of a difference in its header, such as `Gain (pts)` for percentage
  points. Present configuration, conditions, or component choices in
  separate columns when useful rather than packing them into method names.
  Define symbols clearly.
- **A header has to fit every cell under it.** Read each cell as
  "header: cell". A column named for a judgment made before the call
  contradicted the cell `none` in a row where the agent did judge. The
  header became the component, `Checker`, and `none` was true.
- **Use the paper's names.** A metric keeps one name in every table and
  figure, with its short name first, as in
  `Protection: unwanted items left unprocessed (%)`. Cells use the terms of
  the text. When a term changes in the text, search the table sources too.
- **Align consistently.** Left-align text; align comparable numerical values
  on their decimal points and use consistent precision for the same metric.
  Short integer or simple numeric columns may be centered. Coordinate each
  heading with its column and preserve the underlying values when rounding.
  Compute from unrounded values and round last.
- **Group by meaning.** Organize rows or columns by research question, method
  family, or experimental setting. Use group labels, whitespace, or fine
  horizontal rules to communicate the hierarchy.
- **Spacing means something.** Space rows evenly. An extra gap between rows
  says that they form groups, so use it only for groups the table names or
  for the pairs it compares. Unlabelled gaps between model families read as
  an error.
- **Direction arrows are all or none.** Put an arrow on every column that
  has a better direction, or on none. An arrow on a group header covers the
  columns under it. A column with no better direction, such as a count,
  takes none.

## A table of compared conditions

For the table that lists what the experiments compare:

- Make the default method the first row and mark it as the reference.
- In the other rows, write only what differs from that row. Mark an
  inherited cell with one sign, such as a grey dash, and explain it once in
  the caption.
- Choose that sign once. One table went from blank cells to the word
  `same` to a dash in three rounds, and each round cost a review.
- Keep grey for the inherited sign alone. Words that carry content, such as
  `none`, stay black.
- Split a cell that holds two facts into two columns (scenarios and models).
  A row that runs two arms may keep both in one cell with a slash, explained
  once.
- Keep citations out of the cells. Cite in the sentence that introduces the
  row.
- A fill may mark structure here: the reference row or a group label.

## Caption, notes, and emphasis

- Place the table caption above the table unless the venue specifies
  otherwise. Briefly state what is compared, or the takeaway in a short bold
  first sentence. Avoid repeating a long discussion from the main text.
- Define in the caption only what the reader needs to read this table and
  cannot find stated once in the text: a formula for a derived column, what
  a dash stands for, the rule for bold. Do not repeat the definition of a
  metric in every caption.
- A note below the table holds the facts stated nowhere else, in as few
  sentences as carry them. Remove a note sentence the text already says. Do
  not shrink the note's type to make room.
- Explain each sign once. A sign used throughout the table (the dash, the
  rule for bold) goes in the caption. A sign used in one row (a dagger, a
  slash) goes in the note.
- **Highlight with bold on single cells.** Bold the number the claim rests
  on, or the best value in each row or column, and state the rule once. One
  bold cell in a summary row needs no stated rule. No cell fills on
  results. YU moved from a filled column, to
  single filled cells, to plain bold after comparing with the tables of an
  accepted paper in the area. Count what accepted papers in the area do
  before defending a style.
- **Bold follows the data.** Ties are all bold. A row or column with no
  difference gets none. The best value is bold also when it is not the
  paper's method.
- **Appendix tables carry no bold data and no fills.** Bold stays on the top
  header level and on the header of the first column.

## What the text does with the table

The paragraph states the finding and one bound, and the table holds the
range. Do not walk through the table cell by cell. Point to each table once.

## Editable and legible output

Use consistent typography and render mathematical notation as text or LaTeX
math as appropriate. Retain a native editable table or reproducible source;
avoid replacing it with a raster image when editable output is required.
Do not invent missing values, settings, or statistical details.

- **Generate and verify.** A script writes the table from the results file,
  and a second script recomputes every cell and compares.
- **Fit by design, not by scaling.** Do not wrap a table in `\resizebox`.
  Measure the table and stop the build when it is wider than the text (see
  the examples). To gain room, break a long header into two lines, shorten
  a cell, or reduce the column gap. The body of a table has one type size,
  and a note is set at the caption's size or the body's.
- **Keep names whole.** A model name does not break at its hyphen.
- **State that a table fits only after compiling it** in the venue's class
  at the real width. Size commands differ between classes: one that gives
  8 pt in a 12 pt report class can give 7 pt in a conference class.
- **Venue versions come from the same source.** Derive the venue's table
  from the report's table file by a script that stops if the caption, the
  label, or a row of numbers differs.
- **Read it as a reader.** Check the final display size for readable type,
  spacing, wrapping, and overflow. Then look for what a reader will ask
  about, such as many identical values. If the cause is simple (the same
  agent appears in two rows, or values near the ceiling fall on a coarse
  grid), be ready to say so in one clause.
