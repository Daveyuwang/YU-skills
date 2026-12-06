# Start a research project

1. **Frame the task.** Read the supplied papers, code, data, and project notes.
   Work out the input, expected output, metric, available hardware, and run
   budget. Name the comparison that would answer the user's question.
2. **Find the strongest relevant methods.** Search for recent work on that
   exact setting and follow comparisons back to the original papers. Aim for
   3–5 strong methods when available. Check newer versions against the
   authors' papers and releases. Record the search date, paper, version,
   official code or its availability, and reported score with its protocol.
   A newer release earns its place through evidence on the target task.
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
   An unavailable published leader leaves a gap in any claim to beat it.
6. **Check the small test.** Compare local rankings with published results
   on matching protocols or with a larger reference run. For an unexpected
   reversal, check code, metric direction, splits, defaults, and the effect
   of reducing scale. Repeat close comparisons. If the small test hides the
   distinction that matters, enlarge it or use it for debugging only. If
   published protocols differ, leave their relative ranking unresolved.
7. **Make the setup reproducible.** Write or update the project's README with
   the question, setup, tested command, expected outputs, and paths to the
   table and raw logs. Preserve configuration, seeds, and revisions with
   results. Hand the comparator, usable search protocol, and remaining
   reproduction gaps to Discovery.
