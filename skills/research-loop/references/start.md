# Start a research project

1. **Frame the task.** Read the supplied papers, code, data, and project notes.
   Work out the input, expected output, metric, available hardware, and run
   budget. Before inspecting candidate scores, fix the primary metric or
   metrics, direction, required constraints and fair comparison class.
   Use an established protocol that independent groups already trust.
   A custom diagnostic, new benchmark or favorable subset cannot replace it.
2. **Find the strongest relevant methods.** Search for recent work on that
   exact setting and follow comparisons back to the original papers. Check
   newer versions against the authors' papers and releases. Record the
   search date, paper, version, official code or its availability, and
   reported score with its protocol.
   A few representative classics and recent leaders suffice. Include the
   strongest known eligible result and explain exclusions. For a 100M model,
   use peers around 100M parameters. No comparison to much larger frontier
   systems is required. Match data access, supervision, external tools,
   tuning and compute as relevant. Parameter count alone may hide a large
   difference in test-time cost.
3. **Choose the benchmark.** Record the data version, split, preprocessing,
   metric implementation, and evaluation budget. Reserve independent data for
   confirmation. Make a small training and validation run that retains the
   cases or sequence lengths the methods were designed for. Document each
   reduction and measure wall time and peak memory on the available machine.
4. **Run the methods.** Prefer official code at a recorded revision. When
   implementing from a paper, document the choices its description leaves
   open and label the local implementation. Include a simple baseline as a
   sanity check. Match the data, tuning opportunity, and relevant compute
   budget. Share a backbone where compatible. If a method changes the model
   itself, match the resource constraint and report the architectural difference.
5. **Build the table from actual runs.** Give each method a row with its
   published score and protocol, local score and protocol, time, memory, and
   raw-result link. Keep unavailable runs visible with the reason. Explain
   known differences and label other possible causes as hypotheses. Choose
   the local comparator among the strong methods with comparable results.
   Keep the strongest verified score under the target protocol as the bar
   for first place, even if the local reproduction is weaker. Separate
   incompatible results. If a leader cannot be compared, flag the gap.
6. **Check the small test.** Compare local rankings with published results
   on matching protocols or with a larger reference run. For an unexpected
   reversal, check code, metric direction, splits, defaults, and the effect
   of reducing scale. Repeat close comparisons. If the small test hides the
   distinction that matters, enlarge it or use it for debugging only. If
   published protocols differ, leave their relative ranking unresolved.
7. **Make the setup reproducible.** Write or update the project's README with
   the question, setup, tested command, expected outputs, and paths to the
   table and raw logs. Preserve configuration, seeds, and revisions with
   results. Pass on the score to beat, baseline deficit, observed failure
   cases, cost per iteration, search protocol and reproduction gaps.

## Full study coverage

Plan this coverage before investing. Use the cheapest informative cell
for the first iteration. Expand surviving designs to the rest. Track
which comparisons are planned, complete, inapplicable or missing.

- Use at least **two distinct, established benchmarks**. Splits, prompt
  versions and difficulty slices of one benchmark count as one.
- Prefer **4–5 representative external baselines**, covering classics and
  the latest eligible leaders. Count methods separately from ablations,
  seeds and scale variants. Explain gaps where fair matches are scarce.
- Test **at least two model sizes** with different parameter counts.
  For **training-free LLM** work, replace the size requirement with
  backbones from **at least two providers**. Two sizes from a single
  provider cannot establish that transfer. Match each model with fair
  peers in its own class.
- Report results per benchmark and model, including regressions. Check
  first place on the declared metrics under their own protocols. A win in
  one setting does not imply a win in every cell.
