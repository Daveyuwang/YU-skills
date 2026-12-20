# Whole-Paper Revision

Use a question-driven self-review to improve the paper, not merely to list
possible objections. Apply this workflow to substantive revision of a full
manuscript; for an excerpt or a narrow edit, adapt only the relevant questions.

## Check the complete argument

Trace the main claims through the supplied sections and evidence. Use the
questions below to prioritize gaps that affect interpretation, reproducibility
or the paper's contribution. Consult section guides and examples in the
skill's [reference list](../SKILL.md#references-by-task) where useful.

For a review, return findings with locations and evidence. For a revision,
make supported fixes and recheck the argument, numbers, terminology and
cross-references after editing. Keep working questions outside the
manuscript unless annotations were requested. Identify any unresolved
issues or missing material. Never invent results.

For a full draft or submission check, also follow the
[final PDF checks](submission.md). Review-only work should report issues
in the supplied file and leave the original unchanged.

## Five question groups

### 1. Contribution and insight

Can a reader state the essential idea in one sentence after the first
page? Check whether the opening figure, algorithm and main result support
that same sentence. Use [simplification and organization](method-writing.md#simplify-first-then-organize)
to identify unexplained choices and details that belong in the appendix.

What new knowledge, capability, or meaningful contribution does the reader
gain? Are the approach and its likely improvement already well explored or
predictable from closely related work? If the method is straightforward,
what supported insight, setting, or practical value makes it worth reporting?
Are the failure cases the paper targets common, well-known ones, so that
solving them adds little the reader did not know?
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
