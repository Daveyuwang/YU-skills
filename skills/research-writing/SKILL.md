---
name: research-writing
description: >-
  Draft, revise, or review manuscript prose, tables, and captions. Use for
  paper framing, titles, abstracts, introductions, related work, methods,
  experiments and ablation plans, experimental results, conclusions and
  limitations, and for revising a whole paper before submission with a
  self-review, including 论文写作、摘要、引言、相关工作、方法、实验、结论、
  局限、论文润色、改论文、缩写论文、投稿前自查、检查论文、实验组织 and 论文表格.
---

# Research Writing

Help the reader understand the research, its value, and the reasoning that
connects each part. Adapt to the field, document, audience, and the user's
requested scope. Write in the requested language; otherwise follow the
language and context of the task.

## Working principles

- **Center the strongest supported contribution.** Make the work's specific
  value and the conditions in which it matters clear. Organize the narrative by
  logic rather than the chronological history of trial-and-error research:
  establish what problem exists in prior work, why it matters, and why the
  method solves it before detailing how the method works (先讲清楚为什么做，
  再讲具体怎么做). Match claims and comparisons to the evidence; if the
  original framing exceeds what the results support, narrow or reconsider it
  and make substantive changes visible to the author. Avoid unnecessary
  self-undermining language. Delete a sentence that exists only to pre-empt
  criticism and does not advance the argument, while keeping the core claims.
  Keep the conditions a reader needs to interpret a result, and move a
  disclosure the paper still owes (a preset outcome, a robustness check) to
  the appendix when it does not carry the main line.
- **Write for the reader.** Minimize the reader's cognitive cost
  (尽量降低理解成本). Technical rigor and readability do not conflict: explain
  complex problems and mechanisms in clear, accurate prose so even researchers
  outside the subfield can tell what the paper studies and why it matters.
  Provide needed background and definitions, and make the relationship
  between the section's purpose, its paragraphs, and their supporting
  explanations visible.
- **Give each paragraph a job.** Make its main point easy to recognize, keep
  its content relevant to that point, and connect it to the surrounding
  argument. Use topic sentences where they help, without imposing the same
  paragraph pattern everywhere.
- **Make the logic explicit.** Order ideas so each follows from what the reader
  already knows. Mark the relationship between sentences and paragraphs with
  connectives such as hence, thus, therefore, so, in addition, whereas,
  though, although, but and despite, chosen to match the actual logic;
  connecting words alone cannot repair a missing explanation.
- **Keep the logic consistent.** Claims, conditions, terms and numbers agree
  everywhere they appear, and no later sentence contradicts an earlier one. Keep
  one thread running through the whole paper: the challenges raised in the
  introduction must map to solutions in the method, evidence in the
  experiments, and closure in the conclusion.
- **Allocate detail by importance.** Explain the central ideas and mechanisms
  enough to understand them; compress routine or distracting details where
  doing so does not sacrifice accuracy or necessary reproducibility. Keep the
  abstract and introduction free of dense numbers and uninformative confidence
  intervals, leaving full numerical breakdowns and uncertainty intervals to
  the experiments unless the venue requires them or an interval carries a
  core claim.
- **Say each thing once.** Give every claim, definition, condition, and number
  one home, and let other places point to it or restate it only at a
  different level of detail. Remove redundancy and repetition (冗余、重复)
  between sections and inside a section: it hides what is new, and it comes
  back after each revision pass unless it is checked again.
- **Support substantive claims.** Check their accuracy and trace them to
  appropriate evidence, especially in the abstract and introduction. Empirical
  performance, advantage, and robustness claims need relevant experimental
  support under the stated conditions; other claims may require reliable
  sources, derivations, or documented method details. Preserve material
  findings and qualifications, flag unverified claims, and never invent
  evidence or results.

## Apply the guidance

1. Identify the requested deliverable, audience, and available evidence. For an
   excerpt, base the assessment on the supplied context and avoid claiming to
   assess the whole paper.
2. Determine the central claim or purpose of the material and the role of each
   relevant section or paragraph. When developing the paper's story, identify
   the problem, why existing approaches fall short, the contribution, why it
   works, and the supported advantage or insight. A new insight (新认知) is a
   grounded understanding of the problem or why a design can address it;
   naming a method or reporting a result does not necessarily convey one.
   Restructure when needed to make the logic clear, while preserving the
   author's intended contribution and facts.
3. Draft or revise the prose directly when writing is requested. For a review,
   identify the consequential problems, where they occur, and concrete ways
   to fix them. Scale the depth to the request.
4. Check the result every time, whatever the task: flow with explicit
   connectives, logic consistency, no redundancy and no unnecessary
   repetition between sections or inside one, consistent terminology,
   accurate support, and an appropriate level of detail. Use
   [flow review](references/flow-review.md) and
   [redundancy review](references/redundancy-review.md) for this check.

## Route the request

Pick the row that matches the request and read every file in it, in full,
before writing or reviewing. The example files hold excerpts with the moves
they make; compare the draft with the matching example move by move, and in
the reply name the examples used. Do not work from this file alone.

| Request | Read |
| --- | --- |
| Title or method name | [title-writing](references/title-writing.md) |
| Abstract | [abstract-writing](references/abstract-writing.md) |
| Introduction | [introduction-writing](references/introduction-writing.md), [technical-challenge-storylines](references/technical-challenge-storylines.md), [pipeline-introduction](references/pipeline-introduction.md), [introduction-examples](references/introduction-examples.md) |
| Related work | [related-work-writing](references/related-work-writing.md) |
| Method section or method figure | [method-writing](references/method-writing.md), [method-examples](references/method-examples.md) |
| Experiments: what to run, results text, captions, layout | [experiments-writing](references/experiments-writing.md), [experiments-examples](references/experiments-examples.md); for tables also the next row |
| Table: design, restyle, review, captions and notes, highlighting, appendix tables | [research-tables](references/research-tables.md), [table-examples](references/table-examples.md) |
| Conclusion, limitations, future work | [conclusion-writing](references/conclusion-writing.md) |
| Flow, connectives, or logic consistency of a draft | [flow-review](references/flow-review.md) |
| Repetition between or inside sections | [redundancy-review](references/redundancy-review.md) |
| Whether claims are supported | [claim-evidence](references/claim-evidence.md) |
| Revise or self-review a whole paper (改论文、投稿前自查) | [manuscript-revision](references/manuscript-revision.md), plus the rows above for every section the manuscript contains, examples included |

When the request names this skill but no section or task:

- A whole manuscript was supplied, or the request is to improve or revise the
  paper: run the whole-paper revision in
  [manuscript-revision](references/manuscript-revision.md).
- One section or excerpt was supplied: use that section's row.
- Nothing shows which is meant: ask one question about the scope before
  starting.

Read multiple rows when the task requires them. For a narrow edit, use the
relevant guidance without expanding the work beyond the requested scope.

For an active literature review or evidence-grounded manuscript workflow with
a locked protocol, search log, verified evidence table, contradiction log, and
AI-use audit log, use the companion `research-literature` skill if installed.
