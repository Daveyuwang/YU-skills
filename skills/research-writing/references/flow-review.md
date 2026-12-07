# Flow and Coherence Review

Flow combines clarity, coherence, and concision. Review the reasoning from the
intended reader's perspective: can they understand the terminology, follow
the sequence, and see how each part advances the section's purpose?

## Read as the reader

A draft makes sense to its author because the author wrote it. Technical
rigor and readability do not conflict: lower the reader's effort by stating
complex problems in plain, precise prose. Before any other check, reread the
draft as someone who knows less about the topic, and ask:

- Would someone outside the subfield understand what the paper studies, why
  it matters, and what each key term means as used here?
- How does each paragraph connect back to the central claim, and is that
  connection easy to see?
- Where does notation, jargon, or buried structure force the reader to guess
  what could be stated directly?

## Reverse outline (反向提纲)

For a substantial draft, or when the argument's structure is unclear:

1. State the paper's central claim or the section's purpose, using only what
   the available material supports.
2. For each paragraph, record its actual main point and the evidence or
   explanation that supports it. Use the topic sentence if it expresses that
   point; otherwise summarize the paragraph as written.
3. Check whether each paragraph has a clear role in the argument, whether its
   supporting details serve that role, and whether the sequence makes sense.
4. Revise, move, combine, or remove material as appropriate. Preserve content
   needed for accuracy or for the author's purpose; a paragraph may be needed
   even if its connection is currently implicit.

How hard the outline is to write is itself a signal. If the central claim and
each paragraph's point are easy to write down, the draft is probably well
organized. If they are hard to state, the claim or the topic sentences are
unclear, and that is the first thing to fix.

For a short excerpt, use a lighter version and identify relationships that
cannot be judged without the surrounding text. If a full reverse outline is
unnecessary, temporary headings or short labels can reveal the structure;
keep headings in the final text only when they suit the document and venue.

## Sentence and paragraph transitions

- Look for missing premises, abrupt topic changes, repeated points, and terms
  that shift meaning. Repair the underlying relationship first. Use the
  [redundancy review](redundancy-review.md) when repetition is the main
  problem.
- Mark the relationship with a connective wherever two sentences or two
  paragraphs are logically linked: a consequence (hence, thus, therefore,
  so), an addition (in addition), a contrast (whereas, but), a concession
  (though, although, despite). YU wants these used, and the list is not
  limited to them. The reader should not have to infer whether the next
  sentence follows from the last one, opposes it or adds to it.
- Choose the connective that matches the logic, and vary them: the same word
  three sentences in a row reads as a tic. A connective where no such
  relationship holds is worse than none, so fix the logic first when a pair
  of sentences has no nameable relationship.

Connectives are guideposts for the relationship between two thoughts. Decide
the relationship first, then pick a word from that row.

| Relationship | Words that signal it |
| --- | --- |
| Cause and effect | because, since, as a result, consequently, hence, so, therefore, thus |
| Comparison | also, in the same way, likewise, similarly |
| Contrast | but, however, whereas, in contrast, instead, on the other hand |
| Concession | though, although, even though, despite, nevertheless |
| Example | for example, for instance, such as, in fact |
| Addition | in addition, furthermore, moreover, also |
| Time or sequence | first, before, after, then, meanwhile, later, finally |
| Summary or conclusion | in short, in brief, in other words, on the whole, to summarize |

A project's own style rules win over this list when they ban a word.

## A worked check

YU's method notes give this paragraph as what a broken line of thought looks
like. Every sentence is fine, and no two belong together:

> 昨天我去了超市。太阳很大，我买了一顶帽子。晚上我做了一道菜，味道很好。
> 我的朋友小明昨天也去了超市，他买了一辆自行车。我最近在学习法语，觉得
> 挺难的。昨天的电影很精彩，我推荐你也去看。

**Run the check.** Try to write the paragraph's point in one sentence: it
cannot be done, which is the signal above. Then label the relationship
between each pair of neighboring sentences with a row of the table: no row
fits, so no transition word can repair it. The fix is to choose the one point
the paragraph is for and cut or move the rest.
**Apply it.** Do the same on a draft paragraph: write its point in one
sentence, then name the relationship between each pair of neighboring
sentences. A pair with no nameable relationship is a break: report it and its
cause. A pair with a clear relationship and no connective gets one from the
matching row.

## Logic consistency

A paper must not contradict itself. Check the whole manuscript, not only
neighboring sentences:

- **Claims.** The abstract, introduction, results and conclusion state the
  same claims with the same strength. A claim that is hedged in one place and
  flat in another is an inconsistency.
- **Conditions.** A condition stated as a default in one place is not
  presented as a fixed property in another. Each number carries the same
  condition wherever it appears.
- **Terms and definitions.** One name per concept, with one definition. Two
  names for one thing, or one name for two things, breaks the logic even when
  each sentence reads well.
- **Numbers.** The same quantity has the same value and the same unit in the
  abstract, text, tables and captions.
- **End-to-end thread (主线闭环).** Across a full paper, check that one
  thread connects all sections: each challenge posed in the introduction has a
  matching solution in the method, supporting evidence in the experiments, and
  an answer in the conclusion. Flag orphaned challenges, extra modules that
  address no stated problem, or experiments that test unrelated questions.
- **Reasoning.** Each conclusion follows from what was stated before it. A
  step the reader has to supply is a gap; a later sentence that undoes an
  earlier one is a contradiction.

Report each inconsistency with both locations. Then remove redundancy and
unnecessary repetition with the [redundancy review](redundancy-review.md):
a consistent paper says each thing once.

For reviews, report the most consequential issues and their effects on the
reader. When revising, preserve the intended meaning and evidence. If accuracy
requires a substantive change to a claim, flag the issue and explain any
proposed narrowing to the author; do not add unsupported results.
