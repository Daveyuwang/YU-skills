---
name: cross-check
description: >-
  Request an independent review from the other model family (Claude Code
  or Codex) and verify its findings. Use for explicit second opinions,
  adversarial reviews by another model and reviewer calls from workflows
  such as ARIS. Includes 交叉审查、第二意见 and 让 Codex 或 Claude 审一下.
---

# Cross-check

For an authorized independent review, give the other model enough primary
material to test the claims without seeing your verdict. Return findings
you can substantiate and identify any remaining uncertainty.

## Peer and model

The peer is the other agent: Codex when you run in Claude Code, Claude Code
when you run in Codex. YU's configured defaults take precedence over the
built-ins below.

| Peer | Model | Effort |
| --- | --- | --- |
| Codex | `gpt-6.2-astra` (GPT-6.2 Astra) | `max` |
| Claude Code | `claude-fable-5-2` (Fable 5.2) | `xhigh` |

- Use the defaults without asking YU about models.
- When YU names a model or effort, map it to the exact id, use it for this
  check, and confirm in one line with the served model the script prints. If
  the script exits 2, the served model is unknown or differs from the request,
  or Codex ran at a different effort: tell YU before using the reply. Both
  records come from the CLI, so they show the model it ran with, not a
  backend attestation. Claude Code does not report its effort, so the Claude
  direction confirms the model only. If several models appear in Claude's
  aggregate usage, the script saves the reply with unknown authorship (exit 2).
- When YU changes the default ("use X from now on"), run
  `python <this skill>/scripts/cross_check.py defaults --to <peer> --model <id> --effort <level>`
  and show the output. It validates the choice and writes
  `~/.yu-skills/cross-check.json`.
- A session keeps its model and effort, so a different model needs a new run
  directory.

## Review skills such as ARIS

ARIS reviewer skills are a main use. Keep their prompts, independence rules,
rounds, traces, and verdict formats, and change only the model routing:

- Codex reviewer calls pin the default Codex model in place of the skill's
  model. Use `max` where the skill says `xhigh`, and keep `ultra`, which is
  above `max`.
- The reviewer must come from the other model family. From Codex, send the
  review to Claude through this skill's script, which sets the effort (ARIS's
  `claude-code` bridge cannot), rather than to a native Codex subagent.
- When the skill fixes the reply format, do not add sections to it. Report
  what the reviewer could not check in your own summary.

The same routing applies to any other workflow that asks a second model to
review, audit, or argue against the work.

## Workflow

1. **Define success.** Identify the decision and the acceptance criteria
   the reviewer should try to disprove.
2. **Write** `<project>/.cross-check/<YYYY-MM-DD>-<slug>/brief.md` or use
   the project's trace location. Adapt the [brief template](references/brief.md).
   Quote decisive requirements accurately. Provide reproducible commands,
   primary sources and any constraints the reviewer must respect. Share
   only authorized material. Keep your preferred answer out of the brief.
3. **Check the brief.** A reader without this conversation could do the check
   from the brief and the files. Every path and diff range resolves, and the
   brief describes the files as they are now. No secrets or `.env*` contents.
4. **Send.** A check at max effort can take 10 to 40 minutes, so run it in the
   background or with a long timeout:
   `python <this skill>/scripts/cross_check.py send --to codex --run-dir <dir> --cwd <project>`
   From Codex, use `--to claude` and run it outside the Codex sandbox, since
   it needs network access and the peer's home directory. The script adds the
   reviewer rules and records the model evidence returned by the CLI.
   The Codex peer runs commands in a read-only sandbox, keeps the MCP tools its
   configuration enables, and is told not to write. Claude receives only
   Read, Grep, and Glob, with MCP servers and configurable hooks disabled
   for this run. Organization-managed hooks can still run. Save diffs and
   test output in the run directory and pass `--add-dir` for other directories
   Claude needs to read outside `--cwd`.
5. **Verify the reply.** Check every finding against the primary material.
   Sort findings into confirmed, rejected (with your evidence), and needs YU.
   The peer can be wrong with confidence, and agreement is not proof.
6. **Rebut or confirm fixes if useful.** Write disputed findings with your
   evidence, or the fixes you made, to `round-02.md` and send it with
   `--prompt-file` to continue the same session. Repeat only while new
   evidence can change the decision and the review budget permits.
7. **Report the outcome.** Include the deciding evidence, unresolved issues,
   served model, available effort evidence and run directory. When fixes
   are authorized, verify them against the case that failed.

## When you are the peer

Follow the reviewer rules at the top of the brief and its return format. Do
not hand the task to another agent. If the brief is missing material, say what
is missing first, then check what you can.

## Uses

| Check | Send | Ask the peer to attack |
| --- | --- | --- |
| Code change | diff, requirement, test commands and output | wrong behavior on supported paths, missed callers, untested cases |
| Bug diagnosis | symptom, logs, repro, the hypothesis as a claim | other causes that fit the evidence, a test that separates them |
| Plan or design | plan file, goal, constraints | false premises, missing steps, simpler options, hard-to-undo steps |
| Experiment before a run | spec, config, thresholds, cost estimate | confounds, leakage, thresholds that cannot fail, cost errors |
| Results to claims | claim text, tables, scripts, raw outputs | numbers that do not match, claims beyond the evidence, other explanations |
| Writing | the section and the evidence it relies on | unsupported claims, likely misreadings |
| Skills and prompts | the files, intended behavior, sample tasks | ambiguous or conflicting rules, cases an agent would get wrong |
