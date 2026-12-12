---
name: zoom-out
description: >-
  Reassess an existing project from first principles. Use for a project-wide
  rethink, recovering intent from raw history, challenging major decisions,
  or removing accumulated complexity (回到初衷、整体复盘、化繁为简). Applies to
  software, research, documents, presentations, and processes.
---

# Zoom Out

If we started today, knowing what we know now, how much of this project
would we still need? Find the simplest way to deliver the outcome people
care about. Show what got easier and what still works.

> often the best answer is the one that makes most of the work disappear.

Three things deserve particular skepticism. A series of reasonable fixes
can leave the project organized around the wrong idea. Your favorite
solution may reflect what you know how to build. A passing test may reward
the same mistaken assumption that shaped the design. Try to expose each
failure before you recommend a direction.

Use judgment about which questions matter. The counts below guide the depth
of a broad review. Stop adding items when they stop changing the decision.

## Recover the user's intent

Start with all accessible project conversations, raw prompts, transcripts,
notes, and comments. Use summaries as indexes to the originals. If the
history is incomplete, say which sources you saw and where the gaps matter.

Give recent corrections the most weight. A newer instruction usually
supersedes an older one. Check whether it applied to one example. Look for
repeated frustrations, rejected attempts, and moments when the user said
something finally worked. A casual suggestion can reveal a preference
without committing anyone to that solution.

In a few sentences, use the user's own words to describe who will see the
result, what they should understand, feel, or decide, and why. Separate
explicit constraints from your interpretation. Question the goal itself
if meeting it would leave the underlying problem unsolved. Explain any
conflict and propose a better direction without silently overriding the user.

## Reconsider the whole design

Sketch the simplest solution you would choose from scratch before defending
the current design. Then follow one real case through the existing project.
Inspect the main objects, sections, decisions, and handoffs. Assume the
core structure may have outlived its purpose. Trace several workarounds
back to the earliest decision they share. Try describing the user's task
without the project's current terminology. Which concepts disappear?

For each major decision, ask what evidence justified it, whether the need
still exists, and what would break if you reversed it. Check whether the
success metric can improve while the user's experience gets worse. Look for
capabilities everyone assumes exist and failures that the examples hide.
Rank challenges by their effect on the outcome, including ones the user
may disagree with.

> thinking harder about one option is not the same as considering more options.

Search prior work for something reusable. In a full review, research how
others solve the problem, including approaches outside the current field.
Start with primary sources and working examples. Seek out failure reports
and complaints about the leading approach. Check which constraints match
this project. Follow leads until new sources stop changing the options
or the decision. If research is restricted, explain the gap.

For a broad problem, explore roughly ten distinct approaches, from keeping
the current design to eliminating the need for it. Changing a parameter
rarely counts as a new approach. Include the cheapest credible solution
and one that removes a whole category of work.

Group options by what makes them work. If they all rely on the same
assumption, set it aside and look again. Make the strongest case for a
rival to your preferred solution. Identify a result that would make you
switch, then look for it. Apply the same standard to keeping the project
as it is.

For example, if teams keep reconciling two lists, compare a better matching
algorithm with keeping a single shared record. First check whether the lists
serve different purposes, such as a live view and a historical record.

Read [Simplification](references/simplification.md) when deciding what to
remove or redesign. Use [Verification](references/verification.md) to choose
checks before recommending a change and to compare the results afterward.

## Give the first assessment

Lead with the main conclusion in one plain sentence. Ground it in examples,
short quotes, dates, and counts from this project. Explain unfamiliar ideas
in everyday language before naming them. For a full review, cover these
points in order. Give each decision the user might answer a unique number.

1. **Intent.** State the outcome in the user's terms and flag your inferences.
2. **Decisions to revisit.** Rank the five most consequential challenges.
   Explain what could change your judgment.
3. **Gaps.** Distinguish missing work, assumed capabilities, poor results,
   and blind spots nobody has raised.
4. **Options.** Present the five strongest distinct directions. Compare
   outcome, effort, and risk on the same basis. Account for available
   automation and the work needed to verify it. Pick one and explain why.
5. **Simplification.** Identify what to remove, keep, or change. Give a
   measured baseline and label projected gains as estimates.
6. **Evidence.** Report the first checks, what surprised you, what the
   evidence supports, and what remains uncertain.
7. **Questions.** Group unresolved choices that genuinely affect the result.
   Give your preferred answers. If execution is still open, offer to proceed
   with those defaults in one line.

## Change the smallest complete case first

Continue independent work while awaiting answers. Respect a review-only
request. If implementation is authorized, proceed without asking again.
Confirm any destructive action, external commitment, or substantial spend
that the user has yet to authorize.

Preserve the baseline. Choose a small case that exercises the full path,
such as one customer from intake to resolution or one claim from raw data
to the final slide. Try removal first, then revision. Add only what solves
a demonstrated problem. Fix the source of repeated failures, rerun the
case, and check a different case before scaling up.

Apply the change to the agreed scope and verify it from a fresh start.
After the expected checks pass, actively search for a failure they would
miss. Try the case most likely to overturn the recommendation. If it
exposes a new class of failures, fix the shared cause and broaden the
check. Stop when the agreed outcome is supported and further checks
are unlikely to change the decision, or identify the missing evidence.

Report measured gains and regressions, including work shifted to someone
else. If blocked, name the exact obstacle and finish independent checks.
Close with the remaining uncertainty that matters most to the decision.
