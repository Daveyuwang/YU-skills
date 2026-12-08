---
name: research-literature
description: >-
  Run an evidence-grounded literature review and traceable manuscript workflow
  after a research project has started. Locks scope in protocol.md, logs
  searches in search_log.csv, extracts source-anchored claims into
  evidence.xlsx, tracks conflicts in contradictions.md, drafts manuscript.md
  strictly from human-verified evidence with [EVIDENCE NEEDED] markers, and
  logs AI assistance in audit_log.md for submission disclosure. Use for 文献综述、
  系统综述、循证文献梳理、文献证据表、矛盾文献记录、可追溯论文写作 and
  AI使用声明.
---

# Research Literature

Use this skill **after a research or literature-review project has started**
to run a disciplined, auditable pipeline from literature retrieval to
evidence-grounded drafting. Do not impose this six-file workflow on early
open-ended ideation (`research-ideas`) or routine single-section prose edits
(`research-writing`).

Read [workspace files and schemas](references/workspace-files.md) before
creating or updating any of the six project files. Reuse existing project files
when equivalents already exist, and enter at the stage the user needs without
redoing completed work.

## Six-file workflow and gates

Work through these six artifacts in order, respecting every gate:

1. **`protocol.md` (Freeze scope before searching).** Define the research
   questions, literature inclusion and exclusion criteria, evidence hierarchy
   (证据等级), and planned paper structure before running searches. Do not
   let the search process silently widen or narrow the research scope; any
   scope change requires user approval and a dated entry in the protocol's
   change log.
2. **`search_log.csv` (Make retrieval reproducible).** Record every search run
   with its database, keywords or query string, date, hit count, screened and
   included counts, and screening rationale so later literature updates can
   reuse and extend the exact search strategy.
3. **`evidence.xlsx` (Anchor and classify every extracted claim).** Extract
   each included paper's key data, sample size, research method, DOI, exact
   page number, and corresponding source passage or paragraph. Explicitly
   classify every extracted row into one of three types: the author's
   **original finding** (`original_finding`), a **cited conclusion from other
   work** (`secondary_citation`), or an **inference** (`inference`). Mark
   agent-extracted rows `human_verified = no` by default until a human verifies
   the primary source. Use `evidence.xlsx` when Excel or spreadsheet tools are
   available; use `evidence.csv` with identical columns when plain-text editing
   or git diffing is needed, and open or export it as `evidence.xlsx` for human
   review.
4. **`contradictions.md` (Preserve disagreements).** Log conflicting
   conclusions across studies before drafting prose, recording both sides,
   supporting `evidence_id` rows, and candidate methodological explanations.
   This prevents LLM synthesis from smoothing contested questions into false
   consensus.
5. **`manuscript.md` (Draft strictly from verified evidence).** Draft prose
   only from `human_verified = yes` rows in `evidence.xlsx` (plus verified
   project results, when applicable). Wherever verified evidence is missing,
   insert `[EVIDENCE NEEDED]` directly in the text (optionally naming what is
   needed). Never invent conclusions, numbers, or citations to bridge a gap,
   and never treat an unverified `secondary_citation` as primary proof.
6. **`audit_log.md` (Maintain an AI-use disclosure trail).** Log model version,
   substantive prompts, human edits, fact-check outcomes, and actual time
   spent (record `not tracked` rather than guessing if duration was not
   measured), so the author can write an accurate AI-use disclosure
   (AI 使用声明) directly from the log at submission.

## Companion skills

- For manuscript framing, section structure, flow, connectives, tables, and
  redundancy checks on drafted prose, pair with `research-writing` if
  installed.
- For an independent consistency or artifact audit of a completed draft and its
  workspace files, pair with `research-integrity` if installed.
- For early research-question discovery or novelty brainstorming before
  locking a protocol, use `research-ideas` instead.
