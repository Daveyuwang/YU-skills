# Applying the ZLab writing guide

This index follows [Zhuang Liu's guide](https://github.com/zlab-princeton-internal/writing-guide) in source order. Each heading
links the two original editions at the revision in the skill. The notes
translate the rules into editing decisions. Consult the linked text for
the author's exact language, prompts, examples and strength of preference.

**Find a rule.** Focus and LLM Use both have G numbers. Citations and Code
Release both have C numbers. A bare G.2 or C.4 is ambiguous. Locate the
heading first. Include it when reporting findings.

## Before drafting

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L1-L14) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L1-L14)

For a paper-length task, read the full guide before drafting. Plan time for
layout, source verification and rechecking late edits. The lab reports that
even a complete draft may take at least five full working days to bring up to
its standard. That estimate describes the lab's experience.

## Focus

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L16-L32) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L16-L32)

- **G.1** Read as a newcomer to the subfield. Trace every coined term to
  a distinction the reader needs. A name for the central idea may be enough.
- **G.2** Try to state the contribution in two or three sentences. Make it
  explicit in the abstract and introduction, then revisit it where the
  mechanism, experiments and interpretation give it new meaning. A list at
  the end of the introduction is optional.
- **G.3** Match the main experiments to those statements. Check the essential
  competitors and range of datasets or conditions before spending space on
  an interesting side result. Flag missing comparisons as missing.
- **G.4** Bound each conclusion by what the study established. A qualified
  finding in the tested domain can be the paper's strongest contribution.
- **G.5** Give depth to the work that actually carries the claim. For a
  benchmark, this can be the construction and validation process. For a
  compact algorithm, brevity may itself demonstrate the contribution.

## Structure and flow

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L35-L67) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L35-L67)

- **S.1** The default sequence runs from motivation into the method, with
  related work just before the conclusion. Move background earlier when
  readers would otherwise lack prerequisites that the introduction cannot
  supply concisely. See [ConvNeXt](https://arxiv.org/abs/2201.03545).
- **S.2** Summarize each paragraph in one sentence. Split mixed arguments
  and merge related fragments under three lines. The guide targets five
  to eight typeset lines excluding citations, with nine near the upper end.
- **S.3** The single-column abstract ceiling is about 15 to 17 lines. The
  [ten-line example](https://arxiv.org/pdf/2403.08632) shows that a shorter
  abstract can work. Count rendered lines in the intended template.
- **S.4 and S.7** Combine brevity with specificity. Aim for one to four
  words, avoid a third heading level and move longer summaries into the
  opening sentence. A question can name an analysis precisely. For example,
  “Where Does Recall Drop?” tells the reader what to expect from the section.
- **S.5** In early drafts, leave room to read and reason. The lab defers
  fitting a nine-page draft until the final 24 hours. Plan around the real
  deadline and the version that must be ready for collaborators.
- **S.6** Readers should understand the introductory problem, motivation
  and advance before they need dataset versions, tools or hyperparameters.
  Move dependencies on unexplained implementation details into the method.
- **S.8** Compare the conclusion with the abstract. Add a supported
  implication, interpretation or future direction. A combined conclusion
  and discussion can make space for that extra work.
- **S.9** Check page transitions for a stranded last line from the preceding
  section. Revise locally and inspect adjacent pages again.
- **S.10** Include informative failures, particularly for visual question
  answering, multimodal models and generation. Use the appendix if space
  is scarce. Tell readers which claim the failures qualify.
- **S.11** Collapse a lone subsection into its parent unless the material
  has a meaningful second subdivision.

## Citations and related work

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L70-L119) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L70-L119)

- **C.1** Choose the closest source for the exact assertion. With natbib,
  remove the citation mentally. If the sentence loses a grammatical part,
  use `\citet{key}`. If the sentence stands, use `\citep{key}`. The lab
  orders several citations chronologically.
- **C.2 and C.7** Organize the discussion with `\paragraph{}` topic labels.
  The guide expects two or three substantial paragraphs, usually at most
  four, each around six to eight lines before citations.
- **C.3** Inspect where citations cluster. A long list beside a broad claim
  can coexist with an unsupported comparison in the very next sentence.
- **C.4** The lab recommends short conference names and points to a
  [style example](https://arxiv.org/pdf/2403.08632).
  It omits pages and volumes, prefers published
  versions to preprints, and uses `@inproceedings` for conference papers
  and `@article` for arXiv. Its starting point is Google Scholar BibTeX.
  Verify the record and respect fields required by the venue.
- **C.5 and C.6** Inspect citation color and missing spaces in the compiled
  text. The guide favors a restrained blue over red, pink or light green.
- **C.8 and C.9** Compare paragraph gaps and capitalization of bold lead-ins.
- **C.10** The lab asks for 60 or more references and reports 90 or more in
  mainstream areas. For a guide audit, report the actual count and assess
  coverage. Add a reference only for a substantive reason.
- **C.11, C.12 and C.13** Check for duplicate keys and duplicate works under
  different keys, shared method names, preprint/publication pairs and
  nonexistent records. Verify title, authors, year and public availability
  of each bibliography entry against a reliable record. Check the cited
  passage separately. Flag inaccessible records without inventing metadata.

## Language and tone

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L122-L151) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L122-L151)

- **L.1 to L.3** Cut scaffolding without losing conditions. Replace generic
  flourishes with a concrete verb. Break chains of subordinate clauses and
  trailing participles where they obscure who did what. Vary sentence length.
- **L.4** Use the simple present consistently within a section. A related
  work discussion can use the past tense consistently.
- **L.5** Replace self-assessments with the property a reader can verify.
  Specify how the setting, coverage or performance differs from prior work.
- **L.6 and L.7** Reserve boldface and capitals for a genuine distinction.
  Avoid contractions in manuscript prose.
- **L.8 and L.9** The guide recommends checking that Grammarly works in
  Overleaf and removing AI-inserted dashes. Preserve technical identifiers,
  minus signs and essential notation. Keep private text in approved tools.
- **L.10** Treat claims of community belief as factual assertions. Find
  evidence for the belief or state the measured result directly. The
  [Chinese version](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L151) gives an extra rewrite
  example. The English text at this revision ends with the general test.

## Figures and tables

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L154-L156) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L154-L156)

Use the [Figure and Table Guide](https://github.com/zlab-princeton-internal/figure-guide)
for design and layout. Return to SUB.1 and SUB.3 for the final caption
and placement review.

## Numbers and precision

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L159-L164) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L159-L164)

- **N.1** The lab usually reports percentages to one decimal place. Check
  whether rounding would erase the effect, uncertainty or an important tie.
  Preserve unrounded values in calculations and apply presentation precision
  consistently to comparable results.
- **N.2** Choose consistent math or text treatment for typeset numbers.

## Terminology and abbreviations

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L167-L179) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L167-L179)

- **T.1** Expand a term at first use. The guide allows an exception for a
  cited name that refers to a particular prior work.
- **T.2 and T.3** Distinguish clarification from illustration when using
  `i.e.` and `e.g.`. Keep their styling, dash conventions and the spelling
  of model names and versions consistent throughout.

## Project hygiene and templates

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L182-L199) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L182-L199)

- **P.1** Consult the [plot template](https://colab.research.google.com/drive/1qNRjVUKKWr_9oKR1StkBW4ojTWewuq2W?usp=sharing)
  for ticks, type sizes, grids and legends. The palette is adjustable.
- **P.2** The lab uses desktop Dropbox sync for Overleaf updates and backup.
  Check the project's actual collaboration arrangement before changing it.
- **P.3 and P.5** The preferred Overleaf project has a single active source,
  `main.tex`, at the root. This keeps search and the current venue version
  unambiguous. For a modular project, identify the real build entry and
  distinguish a style difference from a broken build.
- **P.4** Define macros for both the long and short method names.
- **P.6** Check the shareable package for obsolete versions, graphics,
  bibliographies and rebuttal material. Work in a clean export or back up
  items before authorized removal. Verify that the cleaned copy still builds.

## Appendix

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L202-L222) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L202-L222)

- **AP.1 and AP.2** Apply the same standards as in the body. Beyond five
  appendix pages, give readers a linked contents list at the start, using
  `\minitoc` or a manual list with `\hyperref`.
- **AP.3 and AP.4** Inspect page thumbnails for tiny isolated floats and
  excess space. Resize, regroup related evidence or bring the explanation
  alongside it.
- **AP.5 and AP.6** Use one convention for lead-ins and line breaks. Merge
  related one-to-three-line fragments into paragraphs with a point.
- **AP.7** A section-level `\newpage` can contain cascading float movement.
  Reject the break if it leaves more than half of the previous page empty.
  Recheck subsequent pages after changing it.

## LLM use

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L225-L242) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L225-L242)

These are instructions to authors about reviewing suggestions. The original
contains the exact prompts. Use approved tools and respect confidentiality
and the venue's disclosure rules.

- **G.0 and G.1** Evaluate each suggestion against the evidence and the
  author's intent. Authors retain responsibility for the final wording.
- **G.2 and G.3** Compare the PDF and TeX for grammar, punctuation, typos
  and inconsistencies. The guide suggests multiple models or fresh sessions
  for independent passes. Record only checks actually performed.
- **G.4** A separate minimal-edit pass works paragraph by paragraph,
  extending to captions and the appendix.
- **G.5** For a complete audit, use the full guide beside both the source
  and the compiled version. Check individual requirements against evidence.
  A prose pass alone leaves many layout and delivery checks open.

## Conference submission

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L245-L271) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L245-L271)

- **SUB.1 and SUB.2** Proofread the final version again, especially captions
  changed late. The lab suggests separate passes with Grammarly, ChatGPT
  and Gemini if time permits. Tighten short trailing lines of one to three
  words without sacrificing meaning.
- **SUB.3 and SUB.4** Read each visual beside the text introducing its
  setting. Inspect the appendix for omissions. Supply explanatory prose for
  sections or subsections that would otherwise consist solely of a float.
- **SUB.5** The lab aims to fill the body allowance exactly, using eight
  or nine pages as examples. Verify what counts for the actual venue and
  track. Distinguish its hard limit from the lab's target.
- **SUB.6 and SUB.7** Compare the current abstract with the OpenReview
  field, including the version entered at registration. Expand LaTeX
  macros into readable text and verify the displayed result.
- **SUB.8 and SUB.9** Check the PDF for author annotations. The lab wants
  a compliant version submitted at least 30 minutes before the deadline.
  Distinguish a checked package from a confirmed submission.

## arXiv submission

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L274-L297) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L274-L297)

- **A.1 to A.3** Confirm primary and cross-list categories with the authors.
  Compare the PDF abstract against the rendered abstract page, including
  math, links and citations. Record conference acceptance in the comments
  field when applicable.
- **A.4 and A.5** The lab uses Overleaf's arXiv export and suggests help
  from a collaborator on a first submission. The source mentions 2 pm and
  roughly 9 pm Eastern. Check the [current arXiv schedule](https://info.arxiv.org/help/availability.html)
  and exceptions for the actual date before planning around those times.
- **A.6** Treat the source archive as public. Inspect the actual upload
  contents. Exclude stale files, internal notes, rebuttals and unused
  graphics. Clean comments from the submission copy while preserving
  syntactically significant percent signs and required notices. Recompile.
- **A.7 and A.8** Project ownership determines the release accounts. The
  lab normally coordinates GitHub and Hugging Face with its PI. It labels
  the appendix `\section*{\Large Appendix}`.

## Code release

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L300-L317) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L300-L317)

- **C.1 to C.4** Check clickable Markdown links, title, authors,
  affiliations, paper link, acceptance details, license, acknowledgments
  and BibTeX. Try the main README commands in a clean environment and
  compare the results with what the README promises.
- **C.5 and C.6** The guide suggests Claude Code for repository naming,
  file organization and README structure. Check whether a new reader can
  find the entry point and reproduce the central result.

## Dissemination

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L320-L334) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L320-L334)

- **D.1 to D.3** Coordinate the code and model release. The guide suggests
  a Typefully draft for X with a paper screenshot in the opening post,
  review by collaborators and the PI, and a LinkedIn post or PI repost.
- **D.4** Consider a project site and a blog. The guide favors a blog
  when only one is feasible.
- **D.5 and D.6** Prepare a roughly five-minute recorded slide talk for
  YouTube. A promotional video depends on the project. Consider invited
  talks and outreach to seminars and reading groups. Drafting these
  materials leaves sending and publication to an authorized decision.

## LaTeX snippets and editorial notes

[English](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L337-L350) · [中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L337-L350)

The original gives paragraph spacing, citation and cross-reference colors
(`0071BC` and `ED1C24`), hyperlink settings, URL wrapping and a comment
macro. Inspect the raw Markdown for escaped characters. The paragraph
example is a fragment. Test commands in the actual class before use.

The final [editorial notes](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README.md?plain=1#L354-L359)
([中文](https://github.com/zlab-princeton-internal/writing-guide/blob/bcdf2aa627551475868064df11443c7564502ce4/README_CN.md?plain=1#L354-L359)) concern future edits to the
guide itself. They impose no requirements on the manuscript.
