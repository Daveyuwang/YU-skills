---
name: research-writing
description: >-
  Draft, revise, or review manuscript prose, tables, and captions. Use for
  paper framing, titles, abstracts, introductions, related work, methods,
  experiments and ablation plans, results, reviewer replies, conclusions and
  limitations, and for revising a whole paper before submission with a
  self-review, layout and PDF checks, including 论文写作、摘要、引言、相关工作、方法、实验、结论、
  局限、论文润色、改论文、缩写论文、投稿前自查、检查论文、实验组织 and 论文表格.
---

# Research Writing

Deliver the requested manuscript text, table, caption or reviewer reply
in the requested language. For review only, locate the consequential gaps
and suggest concrete fixes. Limit conclusions to the supplied material.

## What the reader should understand

For a method paper, [simplify first, then organize](references/method-writing.md#simplify-first-then-organize).
State the core insight in one natural sentence that connects a concrete
problem to the operation that resolves it. Build the opening figure and
main argument around that sentence. Put residual implementation complexity
in a referenced appendix when allowed. In writing-only work, flag untested
simplifications as proposals and describe the method actually evaluated.

Center the strongest supported contribution. Connect the problem and gaps
in prior work to the proposed solution, why it works and the evidence for
its value (先讲清楚为什么做，再讲具体怎么做). State the insight that explains
a result or motivates a design. Give technical detail where needed for
interpretation or reproduction. Keep numerical breakdowns in experiments
unless a headline claim or venue needs them earlier.

Use consistent terms and explicit transitions where the logic needs them.
Cut repetition and defensive language that adds no information. Preserve
qualifications, contrary findings and required disclosures. For reviewer
replies, address each concern with evidence and identify actual changes
separately from proposed work.

## Check the deliverable

For a full AI method paper, apply [YU's experimental requirements](references/experiments-writing.md#full-study-requirements)
and [submission checks](references/submission.md). Reserve a figure at the
opening of the Introduction on page one. Fill the main-text allowance
exactly through the last usable line. Before submission, remove hashes,
filenames and paths from the body and strip PDF metadata from the final
copy. Verify the rendered file. Report conflicts with binding venue rules.

Trace material claims to the relevant sources, derivations or results.
Verify numbers, comparisons, conditions and citations against available
evidence. Narrow overstated claims and flag substantive changes or missing
support. Never invent results. For a full paper, check that challenges in
the introduction map to methods, experiments and conclusions. For an
excerpt, check its local role and any available surrounding context.

## References by task

For manuscript structure, citation checks or submission review, consult
`zlab-writing-guide` if installed. It links each section of
[Zhuang Liu's guide](https://github.com/zlab-princeton-internal/writing-guide)
in English and Chinese. Follow the brief and binding venue rules, then
YU's preferences before lab style unless strict ZLab style is requested.
Select citations for relevance and coverage. A numerical target alone
does not justify adding a reference.

Use the relevant sections to resolve writing or review questions. Examples
illustrate choices that worked in their original setting.

| Request | Resources |
| --- | --- |
| Title or method name | [title-writing](references/title-writing.md) |
| Abstract | [abstract-writing](references/abstract-writing.md) |
| Introduction | [introduction-writing](references/introduction-writing.md), [technical-challenge-storylines](references/technical-challenge-storylines.md), [pipeline-introduction](references/pipeline-introduction.md), [introduction-examples](references/introduction-examples.md) |
| Related work | [related-work-writing](references/related-work-writing.md) |
| Method section or method figure | [method-writing](references/method-writing.md), [method-examples](references/method-examples.md) |
| Experiments: what to run, results text, captions, layout | [experiments-writing](references/experiments-writing.md), [experiments-examples](references/experiments-examples.md) |
| Table: design, restyle, review, captions and notes, highlighting, appendix tables | [research-tables](references/research-tables.md), [table-examples](references/table-examples.md) |
| Conclusion, limitations, future work | [conclusion-writing](references/conclusion-writing.md) |
| Flow, connectives, or logic consistency of a draft | [flow-review](references/flow-review.md) |
| Repetition between or inside sections | [redundancy-review](references/redundancy-review.md) |
| Whether claims are supported | [claim-evidence](references/claim-evidence.md) |
| Revise or self-review a whole paper (改论文、投稿前自查) | [manuscript-revision](references/manuscript-revision.md), [submission checks](references/submission.md) |

For an active literature review or evidence-grounded manuscript workflow with
a locked protocol, search log, verified evidence table, contradiction log, and
AI-use audit log, use the companion `research-literature` skill if installed.
