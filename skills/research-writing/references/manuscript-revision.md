# Whole-Paper Revision

Use a question-driven self-review to improve the paper, not merely to list
possible objections. Apply this workflow to substantive revision of a full
manuscript; for an excerpt or a narrow edit, adapt only the relevant questions.

## Working process

1. Read the manuscript and available evidence. Identify the central claims,
   contributions, and the scope of the material that can actually be checked.
2. Read the guide and the examples for every section the manuscript contains
   (the table below), before judging any section. This step is not optional
   and does not depend on whether the task is to review or to rewrite: a
   whole-paper pass without the examples misses what the examples show. In
   the findings, name the example each section-level point rests on.
3. Write a tailored self-review question list covering the five groups below.
   For an editable working manuscript, append it as a clearly marked temporary
   section at the end of the paper. Keep a LaTeX document structurally valid;
   if there is an `\end{document}`, place the section before it.
4. Use the questions to prioritize and make the requested revisions. Resolve
   what the supplied material supports; identify missing evidence, proposed
   experiments, or design issues that prose alone cannot fix. Do not invent
   results or treat an unanswered question as an established flaw.
5. Check the whole paper for an end-to-end thread (mapping introduction
   challenges to method solutions, experiment evidence, and conclusion
   responses), flow with explicit connectives, logic consistency, redundancy
   and unnecessary repetition, using [flow review](flow-review.md) and
   [redundancy review](redundancy-review.md).
6. Revisit the questions and tell the author about consequential unresolved
   issues. Keep the working list out of a clean submission-ready deliverable
   if one is requested, while preserving it separately when appropriate.

The guides and examples to read in step 2:

| Section | Guide and examples |
| --- | --- |
| Introduction | [introduction-writing](introduction-writing.md), [technical-challenge-storylines](technical-challenge-storylines.md), [pipeline-introduction](pipeline-introduction.md), [introduction-examples](introduction-examples.md) |
| Related work | [related-work-writing](related-work-writing.md) |
| Method | [method-writing](method-writing.md), [method-examples](method-examples.md) |
| Experiments | [experiments-writing](experiments-writing.md), [experiments-examples](experiments-examples.md) |
| Tables, in the body and the appendix | [research-tables](research-tables.md), [table-examples](table-examples.md) |
| Conclusion and limitations | [conclusion-writing](conclusion-writing.md) |
| Abstract and title | [abstract-writing](abstract-writing.md), [title-writing](title-writing.md) |

If the manuscript is too long to hold with every guide at once, go section
by section: read one section's row, review that section, then move on.

If the user requests review only or does not want embedded notes, present the
questions and findings separately without editing the manuscript. Do not claim
to review material that was not supplied.

## Five question groups

### 1. Contribution and insight

What new knowledge, capability, or meaningful contribution does the reader
gain? Are the approach and its likely improvement already well explored or
predictable from closely related work? If the method is straightforward,
what supported insight, setting, or practical value makes it worth reporting?
Are the failure cases the paper targets common, well-known ones, so that
solving them adds little the reader did not know? Is the technique already
well explored, its improvement predictable, or the method straightforward?
What matters is whether the explanation or solution is new, not how rare the
failure is. Complexity is not novelty: if a simple method effectively solves a
valuable problem, preserve its simplicity instead of adding extra modules or
gratuitous mathematical formality.

### 2. Clarity and reproducibility

Can the intended reader understand and reproduce the relevant method and
experiments from the supplied details, or are technical details missing? Does
every module have a motivation? Are the roles and connections of important
modules clear? Identify missing technical information
instead of guessing it.

### 3. Strength of results

Are the improvements meaningful for the paper's goal and supported relative
to appropriate baselines and variability? Even when a method performs better,
are its absolute results adequate for the intended use? Consider the relevant
setting and tradeoffs; a small numerical gain is not automatically unimportant.
Trace the claims, especially in the abstract and introduction, to the results
and conditions that support them: a wrong or unsupported claim there is
enough for some reviewers to reject the paper; use [claim–evidence checks](claim-evidence.md)
for the detailed process. At the same time, trim dense numerical lists and
uninformative confidence intervals from the abstract and introduction so those
sections carry headline takeaways rather than table dumps.

### 4. Completeness of evaluation

Are important baselines, ablations, evaluation metrics, or sufficiently
challenging data missing? Do the experiments support the core claims and
isolate the contributions or design choices they are meant to test? Separate
analyses already completed from those that would need to be performed; use
[experiments writing](experiments-writing.md) for the detailed guidance.

### 5. Method and experimental design

Are the setting and assumptions realistic for the intended application? Are
the proposed mechanisms technically coherent, and is the method robust rather
than dependent on unexplained per-scene tuning? Do new costs or limitations
materially offset the claimed benefits under the stated conditions? Assess
these questions against the available evidence and relevant constraints.
