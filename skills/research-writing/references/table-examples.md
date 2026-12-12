# Table Examples

Four worked cases from the revision of one paper's tables. Each gives the
design, the moves it makes, and how to apply them. Compare a table with the
matching case before designing, restyling, or reviewing it, and name the
case in the reply. The labels are shortened and the numbers in the excerpts
are placeholders.

## 1. A table of compared conditions: one reference row

```latex
\newcommand{\same}{\textcolor{black!55}{--}}
\caption{\textbf{The default method and its comparisons.} The default
  checker is a separate model call. A dash (--) inherits the default
  (top row).}
\begin{tabularx}{\linewidth}{lXXXcc}
  \toprule
   & \multicolumn{3}{c}{\textbf{Configuration (vs.\ default)}}
   & \multicolumn{2}{c}{\textbf{Evaluation}}\\
  \cmidrule(lr){2-4}\cmidrule(lr){5-6}
  \textbf{Method} & \textbf{Agent} & \textbf{Checker}
   & \textbf{Asks about} & \textbf{Scenarios} & \textbf{Models}\\
  \midrule
  \textbf{Default method} & default prompt & agent's model, per item
   & flagged items & 96 & 9\\
  \midrule
  \multicolumn{6}{l}{\textbf{\textit{Baselines}}}\\
  No check          & \same & none & nothing & 96 & 9\\
  Wording check     & \same & request wording, per item & \same & 96 & 9\\
  \midrule
  \multicolumn{6}{l}{\textbf{\textit{Source of the judgment}}}\\
  Another checker   & \same & another model, per item & \same & 96 & 6\,pairs\\
  \bottomrule
\end{tabularx}
```

**Moves.**

1. The default method is the first row. Every other row is read against it.
2. A row states only what it changes. The grey dash is the one sign for an
   inherited cell, and the caption explains it.
3. `none` and `nothing` are content, so they are black.
4. The groups carry the names and the order of the results subsections.
5. The two header levels separate what is configured from how much was run.
6. The caption states the default that every row inherits. The note under
   the table holds the facts no sentence of the text states.

**Earlier versions that did not hold.** Each row spelled out all its
settings, so the reader had to find the difference. Blank cells for
"inherited" looked like missing values, and the word `same` filled the
table with one word. A header named for a judgment contradicted the cell
`none`. A graphic version of the table was withdrawn.

**Apply it.** List the conditions, pick the reference, and write the
difference of each row from it. Then read every cell as "header: cell" and
fix the header or the cell where that sentence is false.

## 2. A results table: only the columns the claim needs

```latex
\caption{\textbf{Gain of the method over the baseline, with its cost in
  questions and completion.} Means over 96 scenarios.}
\setbox0=\hbox{\begin{tabular}{@{}lrrrrr@{}}
  \toprule
   & \multicolumn{1}{c}{\textbf{Protection}}
   & \multicolumn{2}{c}{\textbf{Questions per run}}
   & \multicolumn{2}{c}{\textbf{Completion (\%)}}\\
  \cmidrule(lr){2-2}\cmidrule(lr){3-4}\cmidrule(lr){5-6}
  \textbf{Model} & Gain (pts) & No check & Method & No check & Method\\
  \midrule
  Model A & +20.8 & 0.01 & 0.30 & 94.8 & 89.8\\
  Model B & +49.5 & 0.02 & 0.93 & 62.2 & 61.5\\
  \midrule
  \textit{Mean} & \textbf{+52.8} & 0.15 & 0.91 & 84.4 & 81.9\\
  \bottomrule
\end{tabular}}
\ifdim\wd0>\linewidth\errmessage{this table is wider than the text}\fi
\leavevmode\copy0
```

**Moves.**

1. The table holds the gain and its two costs. The levels of protection are
   in a figure, so they have no columns here.
2. The header says `Gain (pts)`, because the column is a difference in
   percentage points.
3. The text quotes the mean, so the table has a mean row, and the one bold
   cell is the number the abstract uses. A single bold cell in a summary
   row needs no rule in the caption.
4. The rows are evenly spaced, with no gaps between model families.
5. The table is set in a box and the build stops if the box is wider than
   the text. Nothing is scaled.

**Apply it.** Write the claim the table supports, keep the columns that
claim needs, and bold the one number a reader should leave with.

## 3. Highlighting: three rounds to plain bold

| Round | Highlight | Result |
| --- | --- | --- |
| 1 | A fill on the whole main column and nine bold rows | The whole column competed for attention |
| 2 | A fill and bold on single cells | Closer, still more colour than tables in accepted papers |
| 3 | Bold on single cells, no fills | Kept |

A comparison of pairs after round 3:

```latex
\caption{... Bold marks the highest protection in each row.}
Agent A & Checker X & 24.2 & 26.0 & \textbf{94.8}\\
Agent C & Checker Y & \textbf{96.9} & 92.2 & 45.6\\
```

**Moves.**

1. The caption states the rule, and the rule is applied row by row.
2. In the second row the bold value is not the paper's method. It is bold
   because it is the highest.
3. In another table, a row whose three values were all 0.0 got no bold, and
   tied best values were all bold.
4. The appendix tables have no bold data and no fills.

**Apply it.** Open the tables of an accepted paper in the area and count
what they highlight. Then state the rule in the caption and let the data
decide which cells it marks.

## 4. Appendix tables: fewer, with shorter captions

One pass took an appendix from 21 tables to 17 and its text from about
5,600 to about 4,000 words.

| Before | After |
| --- | --- |
| A table of 36 tests, all with p below 0.001 | One sentence |
| A table of three-run means for one comparison | A column in the table of that comparison |
| Tables for comparisons the text no longer cites | Removed with their paragraphs |
| Captions that defined the metrics again | Captions that name the comparison and the setting |
| Different words for one condition in different captions | The words of the main text |

**Moves.** Each remaining table is cited by a sentence, the appendix
subsections follow the results subsections one to one, and a caption
defines only what is new in that table.

**Apply it.** For each appendix table, find the sentence that points to it
and the claim it supports. Without both, remove it or turn it into a
sentence or a column.
