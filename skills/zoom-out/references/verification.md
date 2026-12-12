# Verification

> something seen once is an observation, not a rule.

Define success in terms the intended audience can observe. Record the
starting result, comparison conditions, and what must stay true. Look for
a case that would disprove the recommendation.

## Check the obvious first

- Reconstruct the expected cases from an independent source. A system
  that silently drops difficult inputs can pass every check on the outputs
  it produced. Account for missing, duplicated, and unexpected results.
- Reconcile totals and denominators against raw records. Trace consequential
  claims to the passage or observation that supports them. Check units,
  dates, scope, and exceptions.
- For an evaluation, try a known correct answer, a convincing wrong answer,
  and an empty or irrelevant answer. Establish expected results first.
  If the wrong answer scores well, investigate the scoring rule before
  trusting a ranking. Compare empty answers with chance where meaningful.
- Try a case outside the examples used to design the fix. If a dashboard
  reports faster completion, check whether failed or abandoned attempts
  disappeared from the denominator. Compare follow-up periods before
  interpreting changes in repeat visits.

Investigate unexpected results before expanding the run. Read complete
outputs, source material, and execution traces for the cases you inspect.
Find the earliest point where actual behavior diverged from expectations.

## Compare fairly

Run the old and new versions on the same inputs under comparable conditions.
Start from a clean state and follow the real path without shortcuts. Include
a new user, unfamiliar example, or failure path. For a document, read it
cold and try to make the intended decision using only what it provides.

For subjective comparisons, hide version identities, vary presentation
order, and keep reviewers independent when practical. When available and
authorized, ask a fresh agent to perform the original task with only the
materials a real user would receive. Withhold prior discussion, suspected
defects, expected answers, and other reviewers' findings. Compare the
observed choices and errors with the acceptance criteria. If you must
review your own work, report that limitation.

For large collections, inspect a random sample, perhaps 100 items, alongside
rare or high-impact cases. Keep targeted cases separate from the random
sample when estimating frequency. Run applicable automated checks over the
full collection. State exactly what received human or model inspection.

## Report the limits

Give counts with denominators and the period observed. Distinguish measured
results, estimates, and unknowns. Explain confidence using evidence quality
and coverage. For example, “All 240 links resolved. I read 20 randomly
selected sources and found two that failed to support the claim.” The link
check establishes reachability. Only the inspected claims have been assessed
for support.

If a result is inconclusive, say what evidence would settle it. Recheck the
original failure after each fix and report any loss in correctness, speed,
clarity, or reliability alongside the gain.
