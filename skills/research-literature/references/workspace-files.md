# Literature Workspace Files and Schemas

Use these schemas and rules for the six files in an active literature-review
or evidence-grounded manuscript workspace. Keep each file truthful to observed
work: mark unknown items explicitly rather than filling placeholders with
estimates or memory.

## 1. `protocol.md`

Lock this file with the user before running searches.

Required sections:

- **Research questions:** numbered, concrete questions the review or paper
  answers.
- **Inclusion and exclusion criteria:** topic boundaries, tasks or populations,
  study or method types, date window, languages, and explicit exclusions.
- **Evidence hierarchy (证据等级):** ordered tiers appropriate to the field
  (for example, Tier 1 randomized controlled trials or multi-seed controlled
  benchmarks; Tier 2 observational cohorts or single-seed empirical studies;
  Tier 3 case studies, demos, or position papers).
- **Planned paper structure:** planned sections and the question each section
  serves.
- **Protocol change log:** date, approved change, and rationale. Never alter
  scope quietly during retrieval or extraction.

## 2. `search_log.csv`

Log one row per query execution, including zero-hit or updated runs.

Header:

```csv
search_id,date,database,query_or_keywords,filters,results_count,screened_count,included_count,screening_rationale,notes
```

Rules:

- Record the exact query string or keyword set and any date, venue, or
  document-type filters so the query can be rerun later.
- State concrete screening and exclusion reasons aligned with `protocol.md`.
- For author-supplied seed papers or citation chasing, log `manual_seed`,
  `backward_snowballing`, or `forward_snowballing` in `database` and screen
  them against the same `protocol.md` criteria. If a brief pilot query is run
  to calibrate terms before locking `protocol.md`, mark `pilot` in `notes` and
  rerun formally once the protocol is locked.

## 3. `evidence.xlsx` (or `evidence.csv`)

Maintain one row per extracted claim or finding from each included paper. Pick
one authoritative file per project so human verification never drifts: use
`evidence.xlsx` when spreadsheet tooling (`openpyxl`, Excel, or a spreadsheet
plugin) is available, or keep `evidence.csv` with the exact same columns when
plain-text editing and git diffs are preferred (if opened in Excel for review,
save back to the single authoritative file rather than maintaining two
divergent copies).

Columns:

| Column | Required content |
| --- | --- |
| `evidence_id` | Stable unique ID (for example `E001`) cited in `contradictions.md` and `manuscript.md`. |
| `citation_key` | Short reference key matching the bibliography. |
| `title` | Full paper title. |
| `authors` | Author list or first author et al. |
| `year` | Publication year. |
| `venue` | Journal, conference, or preprint server. |
| `doi` | DOI, or persistent URL/identifier when no DOI exists. |
| `method` | Study design, model, or evaluation methodology. |
| `sample_size` | Participant count, dataset size, or benchmark scale. |
| `key_data` | Specific quantitative or qualitative findings with units and conditions. |
| `page` | Exact page number (or section/table ID if unpaginated). |
| `source_passage` | Verbatim supporting sentence(s) or exact paragraph anchor. |
| `claim_type` | Strictly one of `original_finding`, `secondary_citation`, or `inference`. |
| `evidence_level` | Tier from `protocol.md`. |
| `human_verified` | `no` by default for agent extractions; set to `yes` only after human verification against the original source. |
| `verifier_notes` | Human corrections, caveats, or access limitations. |

Claim-type rules:

- **`original_finding` (原始发现):** result directly measured, proved, or
  established by this paper itself.
- **`secondary_citation` (引用他人结论):** statement this paper attributes to
  another source. Do not cite it as primary evidence until the primary paper is
  retrieved, extracted, and verified.
- **`inference` (自身推断):** interpretation, extrapolation, or synthesis
  drawn by the paper's authors or by the reviewer from the anchored passage
  rather than directly observed data. Keep the source `doi`, `page`, and
  `source_passage` attached, and in `manuscript.md` frame verified `inference`
  rows explicitly as interpretations or hypotheses rather than empirical facts.

## 4. `contradictions.md`

Record every substantive disagreement across extracted papers before writing
prose. Do not reconcile disagreements into apparent consensus unless stronger
verified evidence resolves them.

Template per entry:

```markdown
## C001: <Disputed claim or question>

- **Position A:** <Claim> (Evidence: `E001`, `E004`; setting/conditions)
- **Position B:** <Conflicting claim> (Evidence: `E007`; setting/conditions)
- **Possible reasons for conflict:** <Differences in population, dataset,
  protocol, metric, or definition; mark untested explanations as hypotheses>
- **Manuscript handling:** <Report as unresolved debate / conditional on setting
  / resolved by higher-tier evidence>
```

## 5. `manuscript.md`

Drafting gate:

1. Check `evidence.xlsx` (or `evidence.csv`) before writing each claim and use
   only rows marked `human_verified = yes` (together with verified results from
   the paper's own experiments, when relevant). An outline-only `manuscript.md`
   containing headings and `[EVIDENCE NEEDED]` placeholders may be scaffolded
   early, but substantive claims wait until human verification.
2. Keep inline traceability comments or keys (`[E001]`) during drafting if
   helpful so every statement maps back to its verified row; strip internal IDs
   only when preparing the clean submission copy.
3. Reflect open disputes recorded in `contradictions.md` accurately instead of
   writing disputed claims as settled consensus.
4. Wherever a sentence needs a fact, comparison, statistic, or citation that is
   not yet verified, write `[EVIDENCE NEEDED: what is missing]` directly in
   `manuscript.md`. Never fill gaps with guessed citations, unverified memory,
   or unsupported conclusions.

## 6. `audit_log.md`

Log each substantive session so an accurate AI-use disclosure (AI 使用声明)
can be compiled directly at submission.

Recommended table or session entries:

- **Date and stage:** protocol, search, extraction, contradiction review,
  drafting, or revision.
- **Model and tool version:** exact model/runtime version if known, otherwise
  `unknown`.
- **Prompts or instructions:** verbatim prompt or concise summary of task
  constraints.
- **Human edits and review:** sections revised, rejected, or rewritten by the
  author.
- **Fact-check results:** number of rows verified, errors caught and fixed,
  and remaining `[EVIDENCE NEEDED]` markers.
- **Actual time spent:** author-tracked duration for that stage, or
  `not tracked` (never fabricate elapsed time).

### Compiling the submission AI-use disclosure

When the author asks to draft the venue AI-use statement from `audit_log.md`,
report only recorded facts: which model/tool versions were used, which stages
they assisted with (for example search logging, initial extraction, drafting
from verified notes, or copyediting), how the human verified every source and
revised the prose, and any venue-required items. Flag missing fields in
`audit_log.md` to the author rather than guessing them.
