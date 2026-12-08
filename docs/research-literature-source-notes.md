# Research Literature: Source Notes

Source: YU's six-file evidence-grounded literature review and traceable
manuscript workflow supplied on 2026-12-07.

The [research-literature skill](../skills/research-literature/SKILL.md) and its
[workspace file schemas](../skills/research-literature/references/workspace-files.md)
isolate this workflow into a dedicated skill intended for use **after a
research or literature-review project has started**, rather than imposing six
files on early brainstorming (`research-ideas`) or routine prose editing
(`research-writing`).

The six required artifacts follow YU's specification:

1. `protocol.md`: research questions, inclusion and exclusion criteria,
   evidence hierarchy (证据等级), and paper outline locked before searching so
   scope does not drift silently during retrieval.
2. `search_log.csv`: database, keywords, date, result counts, and screening
   rationale so search strategies can be reproduced and updated later.
3. `evidence.xlsx`: per-paper extraction of key data, sample size, method, DOI,
   exact source page number, and supporting passage, explicitly separating
   original findings (`original_finding`), secondary citations
   (`secondary_citation`), and inferences (`inference`), with a
   `human_verified` gate before drafting.
4. `contradictions.md`: dedicated record of conflicting findings across studies
   to counter the LLM tendency to turn contested topics into false consensus.
5. `manuscript.md`: drafted strictly from human-verified evidence rows, with
   `[EVIDENCE NEEDED]` inserted wherever verified support is missing and no
   invented claims or citations.
6. `audit_log.md`: record of model versions, prompts, human edits, fact-check
   outcomes, and actual time spent (or `not tracked`, never invented) to
   compile a venue AI-use disclosure (AI 使用声明) at submission.

Because this repository keeps starter templates plain-text and git-diffable,
the matching [literature workspace template](../templates/literature-workspace/README.md)
ships `evidence.csv` with the exact `evidence.xlsx` column headers so it can be
opened and saved directly as `evidence.xlsx` for Excel filtering and human
verification, or edited directly in plain text when spreadsheet tools are not
installed.
