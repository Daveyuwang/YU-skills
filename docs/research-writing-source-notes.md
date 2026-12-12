# Research Writing: Source Notes

These notes record how YU's guides and writing notes informed the skill. The
original PDFs are not bundled; page numbers refer to the supplied files.

## PDF guides

**`does-my-writing-flow.pdf`**: *Does My Writing Flow?*, The Writing Center,
edited December 2017, two pages. Page 1 uses a reverse outline to connect the
central claim, paragraph points, and supporting evidence. Page 2 recommends
headings as a drafting aid and transitions that reflect the relationship
between ideas. The adaptation avoids a rigid topic-sentence template.

**`Method写作常见问题.pdf`**: Six pages, with paper excerpts on pages 4–5.
Page 1 identifies unclear organization, missing motivation or overview,
misplaced emphasis, excessive notation, and unexplained value. Pages 2–3
address the sequence and emphasis of ideas; page 4 discusses notation; page 5
contrasts starting with details against giving an overview. Page 6 checks the
line of thought, paragraph purpose, sentence motivation, flow, and consistent
terms, including “一段文字一定要表达好一件事情.” The skill adapts these
points without removing necessary notation or reproducibility details.

On 2026-12-06 YU asked to fill in both guides. Flow review gained the three
reader questions, the signal that a hard-to-write reverse outline means an
unclear claim or topic sentences, the transition words grouped by
relationship, and a worked check on the incoherent paragraph from page 2 of
the method guide. The Methods guide gained the list of common problems from
page 1 and the rule that a symbol no formula uses is not written. The
before-and-after pairs on pages 4 and 5 (notation, overview) and the density
example on page 3 moved into
[method examples](../skills/research-writing/references/method-examples.md)
with their moves; the paper behind the pairs is not named in the slides.

The same day YU asked that agents reach all of this through disclosure and
retrieval, and that writing flow with connectives (hence, thus, therefore, in
addition, so, whereas, though, although, but, despite, not limited to these)
with logic consistency, no redundancy and no unnecessary repetition. The
skill description gained the revision triggers, SKILL.md gained a routing
table that names every file to read for each request and a rule for a bare
mention of the skill, whole-paper revision now reads every section's guide
and examples as a fixed step, and flow review gained the connective rule and
a logic-consistency check. Fresh agents were given seven requests (bare
mention, introduction, method, experiments, related work and limitations,
revise the paper, flow) and their file logs checked.

## YU's writing notes

- **Titles and abstracts:** Start titles from meaningful task, problem, and
  technique keywords. For abstracts, work out the challenge, contribution,
  why it works, advantage, and new insight. YU prefers introducing the insight
  before the technical contribution when the material supports it.
- **Introductions:** Plan backward, then write forward (**倒推，然后正推**).
  For a new setting, introduce the broader application before the setting.
  State the challenge early when natural, but give prior work enough context
  when needed. Present the actual contribution rather than an artificial
  sequence of patches to a naive solution.
- **Introduction examples (2026-12-06):** YU pasted the full introduction note
  again and asked to fill what the first adaptation left out, adding that an
  agent must be able to use the note's examples and apply them. Restored: the
  purpose of the challenge discussion (leave the reader curious how it can be
  solved), the reason against building up from a naive solution, the two
  paragraph plans, and a revise step. The note's excerpts (a 6DoF pose
  estimation chain, ManhattanSDF, Deep Snake, Seeing a Rose in Five Thousand
  Ways, Neural Body, DreamBooth, and an unnamed 3D GAN counterexample) moved
  into [introduction examples](../skills/research-writing/references/introduction-examples.md)
  with the moves each makes and how to apply them. Paper attributions follow
  the note where it names the paper; DreamBooth and the arXiv links were
  matched against arXiv titles and abstracts. The fill-in sentence templates
  were left out so drafts borrow moves rather than wording. A second pass the
  same day, after YU asked whether every note was taken in, added the rule
  that an incremental contribution is not written as patches either, the
  importance marks (重要) on backward questions 1 and 3 and on the advantages
  and insight, the root-cause form of the general-challenge sentence, and the
  full five-step 3D GAN counterexample with the notes' "generally not
  recommended" wording. Two choices stayed as the agent's: the fill-in
  templates are not included, and an earlier use of the insight is framed as
  motivation rather than as backing (the notes: 背书).
- **Technical challenges:** The notes distinguish established tasks with prior
  methods, earlier versions of an insight, and new tasks or settings. Explain
  limitations with their technical causes and credit related work. The
  [storyline reference](../skills/research-writing/references/technical-challenge-storylines.md)
  retains the patterns and supplied example papers.
- **Pipeline introduction:** YU supplied patterns for one contribution with
  multiple advantages, related contributions, a new module in an existing
  pipeline, and an observation-led contribution. Explain the actual steps,
  including for simple pipelines, rather than relying on abstract or novel
  labels. Use a real figure reference and separate intended benefits from
  observed results.
- **Methods:** Sketch the pipeline, organize subsections around its modules,
  and distinguish each module's motivation, design, and technical advantages.
  Draft the design first, then add the other elements. The final order can
  differ. The overview connects the setting and core contribution to the
  figure and module roadmap.
- **Method examples (2026-12-06):** YU pasted the full method note. Added to
  the [Methods guide](../skills/research-writing/references/method-writing.md):
  the importance mark on planning each subsection's three parts, the
  problem-driven motivation, the two-part design (structures, then the
  forward process from input to output), an implementation-details section,
  the method figure's job (show the novelty, leave understanding to the text),
  and the paragraph and sentence checks. The overview excerpts moved into
  [method examples](../skills/research-writing/references/method-examples.md)
  with their moves. Neural Scene Flow Fields and Dynamic MLP Maps are
  attributed by content and arXiv abstracts; the note does not name them. The
  note links a private flow document, which the skill does not include;
  [flow review](../skills/research-writing/references/flow-review.md) covers
  sentence flow.
- **Experiments:** Plan relevant comparisons, component and design-choice
  ablations, and applications or demos. Captions should identify settings and
  notation. YU prefers single-column figures and tables on the right of a
  two-column layout when practical. A demo shows capability in its conditions;
  it does not by itself establish general performance or an upper bound.
- **Notes pasted again (2026-12-06):** YU pasted the experiments, related
  work, conclusion and revision notes. Added: the ablation rationale (readers
  care about core contributions and wonder whether design choices help), the
  demo principles (aim at the downstream community, push to newer and harder
  data, interactive demos), and
  [experiments examples](../skills/research-writing/references/experiments-examples.md)
  that describe the linked papers' experiment designs from their experiments
  sections (NeRF in the Wild, NeRF, Dynamic MLP Maps, the dynamic-humans-in-
  minutes paper, Vid2Avatar); the Neural Body and AniNeRF remarks are kept as
  the notes' own assessments. Related work: the closest-papers step is marked
  most important, since reviewers reject papers that miss them. Conclusion:
  the reason to write limitations (reviewers count their absence as a
  weakness), the rule to write task-goal or setting limitations rather than
  technical defects, and the notes' limitation example from Dynamic MLP Maps,
  which the first adaptation had used as a caution and now serves as the
  model with its moves. A technical limitation that changes how a claim reads
  is still reported, as a condition at the claim or in the appendix (the
  agent's reconciliation with the claim-evidence rule). Revision: the
  contribution question again asks whether the targeted failure cases are
  common and well known, reversing the first adaptation, and the claim check
  notes that a wrong claim in the abstract or introduction can be enough to
  reject a paper. The notes link several private Notion pages and a demo
  video, which the skill does not include.
- **Related work and conclusion:** Discuss the closest papers first, then
  organize them by relevant topics. Consider meaningful limits of the task or
  setting. The linked [limitations discussion](https://github.com/pengsida/learning_research/issues/12)
  compares task goals and customary metrics; the adaptation also reports
  material technical limitations and tradeoffs accurately.
- **Revision and evidence:** For substantive paper revision, use a self-review
  covering contribution, clarity, result strength, evaluation completeness,
  and method design. Check claims against appropriate evidence, especially in
  the abstract and introduction, and flag missing support.
- **Tables:** The [table reference](../skills/research-writing/references/research-tables.md)
  consolidates YU's preferences for sparse rules, clear labels and alignment,
  grouping, explicit attributes, captions and notes, selective highlighting,
  and editable output.
  On 2026-12-11 YU asked for the lessons from the table revisions of early
  December 2026 to go into this skill (「把表格的经验也写进 research-writing」).
  The table reference gained what belongs in a table, the table of compared
  conditions, the header check, spacing, and production rules, and
  [table examples](../skills/research-writing/references/table-examples.md)
  holds four worked cases with their moves. The highlighting rule changed:
  the earlier text allowed restrained colour, and the reference now asks for
  bold on single cells with no fills on results, after YU compared the
  tables with those of an accepted paper in the area and settled on plain
  bold (2026-12-08). YU's words behind other points: 「表1还是不要图形化了，
  换回table吧。然后在table 1的基础上改进。」 (2026-12-08), 「table底部的note
  要不要concise and clear. or even remove?」 (2026-12-01), and 「appendix的
  写作和表格的captions. be concise and easy to understand. no redundancies」
  (2026-12-08). YU also pointed out that the gaps between model families
  looked odd (2026-12-08). The checks on width, type size, venue versions,
  and repeated values come from the assistant's own misses and from one
  question YU asked about a table (「为什么很多数值是相同的？」, 2026-12-11),
  not from rules YU stated.

- **Redundancy:** On 2026-12-03 YU asked for guidance on avoiding redundancy
  and repetition between sections and inside a section, calling it a very
  important problem. The [redundancy reference](../skills/research-writing/references/redundancy-review.md)
  states the rule and lists the overlaps met while revising a full paper
  draft with YU: which restatements serve the reader, where sections tend to
  repeat one another, and what repeats inside a section. The list of cases is
  the agent's consolidation, not YU's wording.
- **Dense numbers and confidence intervals (2026-12-07):** YU asked to add the
  rule that the abstract and introduction should avoid dense numbers and
  uninformative confidence intervals. Added this guidance to
  [SKILL.md](../skills/research-writing/SKILL.md),
  [abstract writing](../skills/research-writing/references/abstract-writing.md),
  [introduction writing](../skills/research-writing/references/introduction-writing.md),
  [redundancy review](../skills/research-writing/references/redundancy-review.md),
  and
  [manuscript revision](../skills/research-writing/references/manuscript-revision.md),
  keeping exceptions when the venue requires intervals or an interval carries
  a core claim.
- **Paper story, thread, simplicity, evidence, and readability (2026-12-07):**
  YU added five core principles: logic-driven presentation answering why before
  how instead of research chronology; an end-to-end thread aligning
  introduction challenges, method solutions, experiments, and conclusion; no
  artificial method or mathematical complexity to look novel; experiments and
  figures serving specific questions and claims rather than piling up results;
  and lowering the reader's cognitive cost without sacrificing rigor. Added to
  [SKILL.md](../skills/research-writing/SKILL.md),
  [flow review](../skills/research-writing/references/flow-review.md),
  [manuscript revision](../skills/research-writing/references/manuscript-revision.md),
  [method writing](../skills/research-writing/references/method-writing.md), and
  [experiments writing](../skills/research-writing/references/experiments-writing.md).

The contribution-focused framing also reflects YU's global
`anti-defensive-writing` preference. The skill contains the operational
guidance; these notes document its origins.

## Examples and unavailable material

YU supplied [Seeing a Rose in Five Thousand Ways](https://arxiv.org/html/2212.04965)
and the [NeRF in the Wild CVPR PDF](https://openaccess.thecvf.com/content/CVPR2021/papers/Martin-Brualla_NeRF_in_the_Wild_Neural_Radiance_Fields_for_Unconstrained_Photo_CVPR_2021_paper.pdf)
as introduction examples. The skill links to the latter's arXiv copy.

Experiment examples were [NeRF in the Wild](https://arxiv.org/pdf/2008.02268)
for comparisons, [NeRF](https://arxiv.org/pdf/2003.08934) for component and
sensitivity ablations, [Dynamic MLP Maps](https://arxiv.org/html/2304.06717)
for contribution and design-choice ablations, and
[Dynamic Humans in Minutes](https://arxiv.org/pdf/2302.12237) for component,
input-design, and parameter ablations.

The linked Method example images and editable illustrations, and the Notion
page on demos and applications, were inaccessible when consulted. The
adaptation uses the supplied text and PDF instead of assuming their contents.
