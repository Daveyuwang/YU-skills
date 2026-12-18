# Discover and refine designs

Use the baseline table, the agreed objective, and the project's existing run
records. Spend the screening budget on observations that can change the next
design. Scale the search to uncertainty and budget.

1. **Calibrate the fast run.** Try a smaller model, dataset, or training
   horizon. A 5–10 second run is useful if it preserves the relevant behavior
   of the strong comparators. Time a complete run, including evaluation.
   Use the smallest setting that passes the ranking check in Start.
2. **Measure variation.** Repeat the strongest comparator on the search split
   with independent seeds or representative resamples. Record the spread.
   Pair candidate and comparator runs on the same seeds and examples.
   A small change to a training setting measures sensitivity separately.
   Use run variation and the smallest practically useful gain to decide which
   apparent improvements deserve more compute.
3. **Generate a diverse batch.** Inspect where the comparator fails or incurs
   cost. Consider distinct mechanisms. For each,
   name the change, the failure it addresses, and a prediction that could be
   wrong. Group duplicates. Use ordinary parameter tuning to give comparators
   a fair chance and use structural changes to explore new designs.
4. **Screen on validation data.** Two paired runs per idea are a cheap first
   pass. Retire clear losses, repeat borderline cases when worth the budget,
   and retain candidates that meet the quality or cost objective. Log every
   attempted design, including failed runs, with its configuration, seed,
   score, time, peak memory, and raw output where available. Use the observed differences
   to choose the next test. Keep explanations tentative until tested.
5. **Refine survivors.** Try targeted variants of a promising mechanism
   when affordable. Include an ablation or control that could explain a
   surprising result. Follow up on informative failures too. Before an
   expensive scale-up, [check what prior work established](novelty.md)
   and record what remains worth testing.
6. **Confirm finalists.** Advance credible candidates. Lock
   their designs, evaluation procedure, and comparator. Repeat at larger scale
   or longer training with fresh seeds and untouched evaluation data. Compare
   paired differences and their uncertainty against the agreed objective.
   Report how many designs were screened and which gains survived. If a
   confirmation result inspires another design, reserve fresh evidence for its
   confirmation.

Finish with the design you would choose under the stated constraints and why.
A score tie with lower cost can be decisive. If the budget ends with no
credible gain, report that outcome, the most informative failure, and which
test would be worth running next.
