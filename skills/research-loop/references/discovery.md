# Discover and refine designs

Use the baseline table and existing runs. Focus on the shortest time from
a proposed change to a decision about the primary metric. Inspect errors
and costs on the search split. Estimate how much fixing the suspected
bottleneck could recover under the actual scoring rule. If even a perfect
fix cannot close the gap to first place, redirect the search.

## Find a combination worth testing

Start with a failure you can observe. Attribute it only to the methods
checked. The published leader still sets the score to beat when its
per-example errors are unavailable. Predict the cause, when it should
disappear and what a direct combination should achieve. Choose the
simplest remedy using one or more of YU's four A+B routes.

1. **Strong starting point.** Start from A₀, often the leader. Screen
   candidate B techniques individually against the same A₀. Keep only
   useful changes and isolate their interactions under equal tuning.
2. **Transfer.** Match a newer problem B to a mature A by shared structure.
   Map inputs, states and assumptions. Transfer an advanced technique from
   A, then explain and evaluate the change in B's terms.
3. **Enable a blocked combination.** Reproduce the precise obstacle to
   using A with B. Remove that obstacle and compare with the direct
   combination at equal cost. Check prior attempts before claiming a first.
4. **Unify.** Formulate a stronger C. Show exactly which settings recover
   A and B, and test a prediction or capability neither offers alone.

Prefer combining 2 and 3. Let 4 guide the search even when only an analogy
is justified. Credit both sources. A list of added modules without a
tested explanation is insufficient.

## Shorten each iteration

1. **Calibrate the fast run.** Diagnose from saved outputs first when
   available. Try a smaller model, fewer examples or a shorter horizon.
   Isolate one module and cache unchanged upstream work. A 5–10 second
   cycle is useful if it preserves the relevant failure and comparator
   ordering. Time the whole cycle through scoring. Use unreliable proxies
   for debugging only.
2. **Measure variation.** Repeat the strongest comparator on the search split
   with independent seeds or representative resamples. Record the spread.
   Pair candidate and comparator runs on the same seeds and examples.
   A small change to a training setting measures sensitivity separately.
   Use run variation and the smallest practically useful gain to decide which
   apparent improvements deserve more compute.
3. **Fix the decision rule.** Before inspecting candidate outcomes, state
   the mechanism, simplest rival explanation, matched comparator, predicted
   effect, primary metric, time limit and stop rule. Keep the declared
   limit for controls, failed attempts and retries. Respect project caps.
4. **Screen on validation data.** Run the smallest paired test that could
   reject the mechanism. Stop a version that misses its rule. A new version
   needs a changed hypothesis or intervention. Mark missing evidence at
   the cap as incomplete. Log attempts, negative results, configurations,
   seeds, score, time, peak memory and raw output where available.
5. **Refine survivors.** Reconnect the modules. Require an end-to-end
   gain on the task metric on fresh examples before recommending serious
   spend. Test the obvious combination and remove the proposed fix. Check
   whether gains survive the simplest competing explanation. Record the
   remaining distance to the leader on comparable runs and the cost to
   close it. [Check prior work](novelty.md) and
   [simplify without losing performance](novelty.md#simplify-before-framing-the-paper)
   before freezing the final design.
6. **Confirm finalists.** Freeze the design and comparators. Complete the
   [benchmark and model comparisons](start.md#full-study-coverage) and
   [component removals](novelty.md#component-removal) under the target
   protocol with untouched data and fresh seeds as applicable.
   Report the number screened, all declared metrics, rank, margin, uncertainty
   and constraints. A redesign after confirmation needs fresh evidence.

Count first place only for a strict win on a declared primary metric
against the eligible leaders. A quality tie at lower cost qualifies only
when cost itself wins a preselected primary comparison at the required
quality. A proxy win, a tie or a missing key comparison does not establish
SOTA. If no design qualifies, say so and preserve the most useful failure.
