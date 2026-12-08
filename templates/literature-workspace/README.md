# Literature Workspace

This starter folder supports an evidence-grounded literature review or
traceable manuscript workflow once a research project has started. Copy it into
your project (for example as `.literature/` or `literature/`) when you need
locked scope, reproducible searches, source-anchored extraction, contradiction
tracking, evidence-gated drafting, and an AI-use audit log.

## Files

1. [protocol.md](protocol.md): Research questions, inclusion/exclusion
   criteria, evidence hierarchy (证据等级), paper outline, and scope-change
   log. Fill and confirm this before searching.
2. [search_log.csv](search_log.csv): Reproducible log of databases, keywords,
   dates, result counts, and screening rationales.
3. [evidence.csv](evidence.csv): Structured extraction table with the exact
   column schema for `evidence.xlsx` (key data, sample size, method, DOI, page
   number, source passage, claim type, evidence level, and human verification
   status). Open and save as `evidence.xlsx` when using Excel or spreadsheet
   tooling for filtering and human review, or keep `evidence.csv` for plain-text
   git diffs.
4. [contradictions.md](contradictions.md): Conflicting conclusions across
   studies, recorded before drafting so disputes are not flattened into false
   consensus.
5. [manuscript.md](manuscript.md): Draft written strictly from human-verified
   rows in `evidence.xlsx` (or `evidence.csv`), with `[EVIDENCE NEEDED]`
   markers wherever verified support is missing.
6. [audit_log.md](audit_log.md): Record of model versions, prompts, human
   edits, fact-checking results, and actual time spent for preparing a
   submission AI-use disclosure (AI 使用声明).

## Wire into a project

To make this workspace discoverable to an agent that reads a project-root
`AGENTS.md`, add an instruction such as:

```text
For this project's literature review and evidence-grounded drafting, follow the
research-literature skill and consult .literature/README.md before searching or
writing.
```

Adjust the path if the folder uses another name. The starter files are blank
templates, not completed searches or verified evidence.
