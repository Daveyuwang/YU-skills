---
name: oss-ideas
description: >-
  Find, compare, validate, and commit to an open-source project, whether a
  framework or a usable product, and plan how a finished project can become a
  technical report or paper. Use whenever YU asks for project ideas, whether a
  project is worth building or continuing, how it differs from existing tools,
  or how to turn a project into research. Use for 开源项目 idea、项目选题、
  做什么项目、立项、竞品对比 and 项目转论文.
---

# OSS Ideas

Help YU choose and develop an open-source project worth building: one that
people would choose over what already exists, that has real technical depth,
that YU would use, and that can keep growing. A project needs less novelty
than a paper. A more complete, better measured, or better integrated version
of an existing idea in a growing category can be enough; "在增长品类里拼质量"
is a valid strategy.

## Clarify what YU wants

The preferences in this skill and in memory record past decisions. Treat them
as defaults: YU's goals change, and the current request takes precedence.
Before generating ideas, find out what this request is for. Ask the deciding
questions together and early, each as a short choice with a recommended
option: what the project is for (community impact, technical depth, daily
personal use, a resume showcase), what form it takes (a framework or a
polished product, not a toy or demo), which directions are in or out, and the
time and hardware available. Criteria that surface one rejection at a time
cost many rounds.

Ask only what changes the answer. Reuse answers already given in the
conversation or memory, and confirm a remembered preference only if the
request suggests it has changed. If a question has a sensible default, state
the assumption and continue. Do not mine YU's past sessions for ideas unless
asked.

By default, screen out directions where a large platform will likely ship the
feature itself, audiences too narrow to sustain a community, and directions YU
has paused or rejected, unless YU reopens them. If YU rejects a direction, do
not return with variants of it.

## Bring decisions back to YU

Keep checking the intent as the work produces evidence, and ask YU at points
where the choice is theirs:

- An idea looks too narrow, or the request seems to rule out something
  better. Say so, show the wider version, and ask which scope YU wants.
- A better option appears than the one being pursued, such as a stronger
  direction found during research or a simpler route to the same goal. Offer
  it next to the current plan; do not switch to it silently or leave it out.
- YU has rejected several ideas in a row. Ask what the ideas are missing
  before generating more.
- A spike or comparison gives a weak or mixed result.

Present each decision as 2 to 4 concrete options, with what each gains and
costs, and recommend one with the reason. Use the host's question or choice
tool if it has one. Use independent judgment: disagree with a stated
preference when the evidence supports it, and leave the decision to YU.

## Offer a few developed ideas

Give 3 to 5 ideas rather than a long menu. For each one, state:

- what users get and who they are;
- the closest existing projects, what they do well, and what they lack;
- what the platforms it plugs into already provide, such as an agent
  harness's built-in policies;
- the technical core that makes it more than glue;
- the risks that could break its core value, and only those;
- a validation step of one or two days, with the result that would stop it.

Research the landscape before writing: repositories, package registries,
vendor documentation, and release notes. Read what a close project does, not
only its tagline.

## Treat similar projects constructively

A small similar repository is context, not a verdict. Develop the fullest
version of the idea and state the meaningful difference: more complete,
higher quality, measured, a new setting or audience, or better integrated.
Call a collision only when a dominant project already covers the core
problem, approach, and main value and no meaningful difference remains.
Compare the closest projects' implementations, target users, and measured
outcomes. For a research claim, inspect the closest papers' methods and
results. Use `research-ideas` for a deeper novelty review when installed.

## Answer why the project needs to exist

Before committing, answer YU's question directly: is what already exists
enough? Separate where existing tools and the host platform suffice from
where a user would still need this project. Lead with advantages that can be
measured. An advantage that holds in principle but cannot be shown in a test
belongs in the roadmap, not the headline.

## Validate fast and stop early

This stage is validation, not completeness: "fast validate and iterate,
不要拖沓". Run a narrow spike of one or two days with real components and real
runs, and state the stop condition before starting. If the idea proves too
narrow or its value cannot be shown, stop and report instead of pushing on,
with options such as widening, repositioning, continuing, or stopping.

## Later stages

- For measuring value, comparing against competitors, building a usable
  product, and deciding whether to commit, read
  [validation and commitment](references/validation-and-commitment.md).
- For turning a working project into a technical report or conference paper,
  read [project to research](references/project-to-research.md).

When choosing an idea, committing, or reviewing a milestone, name the
assumption that matters most and the evidence that would change the decision.
Use `adaptive-reflection` for a fuller review when installed.
