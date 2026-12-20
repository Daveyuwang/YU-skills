# Methods Writing

Make the method understandable as a connected solution. The guiding idea is
**先给全貌，再讲细节**: give readers the overall picture before the details.
Adapt the guidance to the field, the material, and the requested scope.

## Simplify first, then organize

1. **Simplify the design.** Which step would make a reader ask why it
   exists, why the direct solution would fail, or whether it was tailored
   to a benchmark? Check removal and replacement results, including a
   shared rule across datasets. Keep simplifying while the original scores
   and constraints hold. Use `research-loop` for authorized experiments.
   When editing alone, preserve the evaluated design and identify any
   missing tests separately.
2. **Find the one-sentence idea.** From the simplest supported design,
   name the obstacle, the observation that makes a solution natural and
   the key operation. Write one short sentence in the task's own terms.
   Avoid a list of modules or a chain of clauses. Can a reader infer why
   the obvious alternative falls short? If the sentence fits several
   competing methods, make the decisive difference concrete.
3. **Organize around that idea.** Let the opening figure show it, the
   method explain it and the main comparison test it. Keep the essential
   algorithm, assumptions, consequential special cases, costs and contrary
   evidence visible. Put remaining complex machinery, derivations and
   full implementation settings in a referenced appendix when permitted.
   If an appendix is unavailable, follow the venue's supplement policy
   and preserve what the main text needs for evaluation.

## Common problems

- The line of thought is unclear: paragraphs or sentences do not connect.
- Information density is wrong: unimportant content is long and important
  content is brief.
- Notation is overused.
- Artificial complexity: extra modules, steps, or formal mathematics added to
  make a simple solution look novel. Complexity does not equal novelty; if a
  simple mechanism solves a valuable problem well, explain it directly.
- The text dives into technical details with no overview. Before readers see
  the whole, details are like the blind men and the elephant (盲人摸象).
- Motivation is missing: the reader cannot tell why the design is this way.
- The advantage discussion is missing, so the technical contribution does
  not stand out.
- The English needs work.

## Plan a Methods section

1. Identify the method's modules or stages and how they relate. For each,
   work out its workflow, why it is needed, and why its design can work. A
   brief table or mind map can help distinguish these answers.
2. Sketch the pipeline, or use a suitable existing figure, as a planning aid.
   Show the inputs, outputs, components, and important flows between them,
   including branches or feedback when relevant. Organize subsections around
   the resulting conceptual or operational structure.
3. Plan each important module around its motivation, design, and technical
   advantage. Draft the **module design first** to establish the concrete
   process; then add the motivation and advantages. In the final prose, a
   useful order is motivation → design → advantage, adapted to the material.
   Working out these three parts for each subsection before writing matters
   most for a clear module (**对写清楚pipeline module非常重要**).

For an excerpt or a narrow edit, reuse the available context and apply only
the relevant steps. Do not impose a new diagram, overview, or module structure
when the task does not call for one. When a figure is useful but does not yet
exist, a sketch can be a working aid or a proposal; do not invent a figure
number or imply that a finished figure already exists.

## Overview

Briefly state the setting and objective, including inputs and outputs when
relevant. Give the central idea in one sentence. Refer to the pipeline
figure and walk through the major components, showing how they connect.
Adapt the order to the material and use actual figure and section numbers.

## Explain each important module

- **Motivation:** What problem or need makes the module useful? Write it
  problem-driven: because this problem exists, the module is designed to
  solve it (因为存在问题，所以我们要设计xx解决). Explain its role in the
  pipeline and the specific difficulty it addresses. Use prior limitations
  when relevant and supported, rather than inventing a problem.
- **Design:** It usually has two parts. First, describe the data structures,
  representations, network structure, or other components that matter. Then
  describe the module through its forward process: given this input, the
  first step does this, the second step does this, and the output is this.
  Include enough detail for understanding and, when required, reproduction.
- **Technical advantage:** Explain why the design can address the difficulty
  and what benefit it provides. Connect the mechanism to that benefit;
  distinguish an intended effect from an experimentally established result.

These elements can be integrated naturally rather than given fixed headings
or repeated mechanically for every routine step. Allocate detail to the
contribution-bearing choices; compress conventional material only when doing
so preserves accuracy and necessary reproducibility.

## Implementation details

State any setting that defines the mechanism or changes how to interpret
the comparison. Refer readers to the appendix for the full configuration,
routine transforms, engineering decisions and reproduction details.

## The method figure

The pipeline figure matters a great deal (**Method figure很重要**), and its
job differs from the text's: the figure shows what is new, and the text makes
the reader understand (**Pipeline图不是为了让读者看懂，是为了突出novelty的。
Method文字部分才是让读者看懂的**).

- The figure should not look like the pipeline figures of prior methods, or
  the reader takes the method as not novel. The difference has to come from
  what is actually new, drawn so that it stands out.
- If the pipeline as a whole, from input to output, is not very novel,
  make the novel module the visual focus of the figure.
- Several small figures in place of one large one also work, at some cost to
  the paper's look.
- Highlighting is not misrepresenting: reused parts stay recognizable as
  reused, and the figure must still match the method.

For drawing, use the `research-figures` skill and its pipeline-diagram
guidance.

## Review clarity

Check three levels after drafting.

- **Line of thought.** After the paper is written, summarize the Methods
  section's line of thought and check that it flows. Extract the main point
  of each paragraph and read the sequence. For a deeper review, use
  [flow review](flow-review.md).
- **Paragraphs.** The first sentence of a paragraph tells the reader what the
  paragraph is about, and each paragraph does one thing well
  (**一段文字一定要表达好一件事情**).
- **Sentences.** The reader should always know why a sentence's content is
  being done: check that every sentence's purpose is clear. Check that
  consecutive sentences connect.
- Use a consistent name for the same concept, and explain terminology changes
  when a genuine distinction is intended.
- Introduce notation when it does useful work, define necessary symbols at an
  appropriate point, and use them consistently. A symbol that no formula uses
  is generally not written at all: it only makes the text harder to read
  (符号如果没被某个公式用到，一般不会写出来). Prefer plain language when a
  symbol adds complexity without helping. Before removing or changing a
  symbol, check its use elsewhere and preserve the technical meaning.

## Use the examples

See [method examples](method-examples.md) for ways to connect an overview
to a module's rationale and implementation.

If a rationale, implementation detail, or other information essential to the
requested task cannot be recovered from the material, flag the gap to the author
rather than creating it.
