# Conclusions, Limitations, and Future Work

Close with the problem, the paper's central contribution, and the significance
supported by its evidence. For a complete paper, include a concise account of
relevant limitations in the conclusion or in a separate section as the venue
and document require: reviewers often count a missing limitations discussion
as a weakness. Add a concrete future direction when it follows from the
work. For a narrow edit, keep to the user's requested scope.

## Identify a meaningful limitation

- Write limitations that come from the task goal or the task setting, close
  to a discussion of future work. Do not list the method's technical defects
  as limitations (**不要写技术上存在的缺陷**). Explain the practical
  consequence and the open problem it leaves.
- Check what is established: a limited experimental range is not by itself
  proof that the method cannot operate beyond that range. Distinguish the
  intended setting, what was tested, and observed failure.

YU's notes give this example (from
[Dynamic MLP Maps](https://arxiv.org/abs/2304.06717)):

> Common videos are more than a few minutes. However, this work only deals
> with videos of 100 to 300 frames, which are relatively short, thus limiting
> the applications. How to model a long volumetric video remains an
> interesting problem.

**Moves.** A fact about the target use (common videos are minutes long). The
scope this work covers, stated as what it deals with rather than what it
cannot do. The consequence (limits the applications). The open problem,
phrased as future work.
**Apply it.** Check each limitation in a draft for these four parts. Rewrite
a limitation that reads as a defect of the method into the scope it sets and
the problem it leaves open, when that is accurate.
- A field-wide constraint shared by strong prior methods may be a meaningful
  boundary of the task rather than a regression unique to this method. Assess
  it against relevant comparable work instead of treating every boundary as
  a distinctive weakness.
- A material technical limitation or tradeoff that changes how a claim
  should be read still has to be reported, but not as a Limitations entry:
  state it as a condition where the claim is made, or in the appendix, in
  precise terms rather than self-undermining language. Do not invent either
  a limitation or a reassuring comparison when evidence is missing.

## Assess metric tradeoffs in context

YU's preference is to strengthen a task-relevant metric without materially
degrading other central metrics when feasible. Compare the method with relevant
baselines using the task's customary evaluation measures and the paper's
actual goals. A tradeoff can be valuable under an appropriate constraint: for
example, lower memory use may be worth longer training in some settings.
Its importance depends on the magnitude, the intended use, and the evidence;
do not classify it as severe or negligible solely because a particular metric
is conventional or because a baseline is called state of the art.

## Keep future work distinct

A future direction is a possible extension; it is not automatically an
observed limitation. Connect one to a real boundary when the evidence supports
that link. Avoid an unrelated wish list, unsupported promises, or conclusions
that introduce new results.
