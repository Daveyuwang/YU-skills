# How to find a non-obvious A+B

YU's research preference, 2026-12-19. Look for a connection that becomes
clear once the failure is explained. Credit both sources. Keep the solution
as simple as the evidence allows.

## Work backward from B

1. **Find the failure.** Inspect the strongest available baseline on the
   target task B. Compare similar cases where it succeeds and fails.
   Vary one property, predict when the gap grows and estimate its impact
   on the primary metric. A striking failure can be too rare to matter.
   If only your own errors are available, attribute them to that model.
   A credible gain could still beat the published leader without showing
   that the leader makes the same mistakes.
2. **Explain it.** Describe the missing operation without task-specific
   names. What information should stay fixed, what state should change,
   and which constraint prevents the update? Give a competing explanation
   and the cheapest observation on which the two predictions disagree.
3. **Find A by structure.** Search for a mature field that already solves
   that operation. Map its inputs, state, update, objective and assumptions
   to B. Identify the assumption that breaks. Check previous attempts at
   this transfer, including work using other terms.
4. **Remove the obstacle.** Predict where direct transfer should fail.
   Test it first and change only what is needed to repair it. If the direct
   transfer works just as well, keep the simple version and retire the
   claim that a new bridge was necessary.
5. **Close the argument in B.** Compare B alone, the obvious combination
   and the repaired version at matched resources. Remove the proposed fix
   and check whether the predicted failure returns. Test the easy cases
   too. Explain how the measured local gain can produce a first-place
   result on the full benchmark.

## Four ways to combine

YU orders these from the most laborious search toward deeper integration.
They can overlap. Use the route that explains the bottleneck.

| Route | Design move | What earns it a place |
| --- | --- | --- |
| 1. Improve a strong A₀ | Start from a current leader. Try many candidate B techniques one at a time with cheap paired comparisons. | Identify which change helps, why A₀ leaves that opportunity and what survives equal tuning. An unexplained stack is a search result. |
| 2. Transfer from a mature field | Find a newer B with the same underlying problem as A. Adapt an advanced technique from A and formulate the contribution in B's terms. | Show the correspondence, what B lacked and the improvement over B's best existing solution. |
| 3. Resolve an incompatibility | State precisely why A needs something B cannot supply. Design the smallest change that enables the combination. | Demonstrate the obstacle and its removal. Check earlier combinations before claiming a first. |
| 4. Generalize to C | Find the common operation behind apparently different A and B. Derive both as special cases of a stronger C. | Specify both reductions and show what C can do beyond either case. A shared analogy alone supports a design intuition. |

Start with **2 + 3** when possible. Use **4** to ask which choices in the
same update recover A and B. Use **1** to test components cheaply. The
insight can be difficult to discover even when the fix takes one line.

## One example

In [Pan et al., LoopMap](https://arxiv.org/pdf/2612.10865#page=3)
(§§2–3, 4.2, 5.1), fixed depth limits how far pose information travels.
Looping transfers iterative refinement to feedforward reconstruction.
Earlier loops could degrade beyond training depth. Each update here
reuses the original image features alongside the evolving estimate.
Compare against a deeper network at similar compute and check pose
accuracy as view graphs get harder.

YU reads this as **2 + 3**, with the intuition of **4**. One pass and
continued refinement share an update. That observation alone does not
derive all classical solvers as special cases. Reuse the reasoning
pattern wherever the target problem calls for it.
