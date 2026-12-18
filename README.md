<h1>
  <a name="yu-skills"></a>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/readme-cover-compact.webp">
    <img src="./assets/readme-cover.webp" width="1024" alt="YU Skills · Agent workflows. A pixel-art myna on a mint background.">
  </picture>
</h1>

YU’s workflows for writing, research, and software development. Use them with
your agent to turn design references into a working interface, plan an
experiment, or check whether a paper’s evidence supports its claims.

[Task prompts](#giving-the-agent-a-task) · [Browse the skills](#skills) · [Installation](#installation) · [Agent setup](#setup-for-coding-agents)

## Giving the agent a task

State the outcome, the deliverable and what would convince you it works.
Add context, constraints or a budget only where the project leaves them open.
Use as much of this example as you need.

```text
Goal       Let a new contributor run the tests from a fresh checkout.
Context    They have Python and Git. Keep the existing test framework.
Deliver    A tested README command and any missing setup instructions.
Accept     From the root, the command finds the expected tests and they pass.
```

For a review, specify the decision the findings should support.

> Review the proposed fix without editing files. Can a fresh checkout still
> collect zero tests and report success? Show the evidence and any gaps.

For a mid-task change, give the new condition and keep the existing goal.

> Also support Windows PowerShell. Keep the working Linux command and the
> original deadline. Verify both documented paths.

The [workflow defaults](docs/personal-defaults.md) cover execution, error
recovery and verification. Host reasoning mode, permissions and spending
limits remain separate.

## Skills

The collection has 17 skills. Choose by the deliverable. For a proposed
experiment, start with Research ideas. For results from actual runs, use
Research loop. For a product decision, use OSS ideas.

### Design and development

- [Grill me](skills/grill-me/SKILL.md) works through a design with you, asks about the decisions that matter, and records them when requested.
- [Reference-driven UI](skills/reference-driven-ui/SKILL.md) finds visual references, interaction patterns, and assets, then uses them to build and test an interface.
- [Pragmatic coding](skills/pragmatic-coding/SKILL.md) keeps code changes focused and checks the behavior people rely on.
- [OSS ideas](skills/oss-ideas/SKILL.md) helps you choose and validate an open-source project, then plan a technical report or paper from the result.

### Writing and research

- [Clear writing](skills/clear-writing/SKILL.md) revises English or Chinese prose for clarity and concision.
- [Research ideas](skills/research-ideas/SKILL.md) turns a research question into a novelty assessment and an experiment plan.
- [Research loop](skills/research-loop/SKILL.md) builds a runnable baseline table, searches for better designs, and checks what the strongest candidate contributes. Try `$yu-skills:research-loop` with a topic, paper, or existing run table.
- [Research literature](skills/research-literature/SKILL.md) runs a six-file evidence-grounded literature review and traceable manuscript workflow (`protocol.md`, `search_log.csv`, `evidence.xlsx`, `contradictions.md`, `manuscript.md`, `audit_log.md`) once a project has started.
- [Research writing](skills/research-writing/SKILL.md) shapes manuscript sections, tables, and claims around the evidence.
- [Research figures](skills/research-figures/SKILL.md) develops scientific plots and method diagrams.
  For Matplotlib examples from published papers and the companion `scientific-figure-making` skill, see Chen Liu’s [figures4papers](https://github.com/ChenLiu-1996/figures4papers).
- [PaperBanana](skills/paperbanana/SKILL.md) drafts a method diagram from text and a caption using retrieved examples and model critique.
  Codex (`$yu-skills:paperbanana`), Claude Code (`/yu-skills:paperbanana`), and Antigravity (`/paperbanana`) can share one [PaperBanana installation](https://github.com/dwzhu-pku/PaperBanana) and provider configuration.
- [Research integrity](skills/research-integrity/SKILL.md) checks a manuscript for inconsistent claims and gaps in its experimental evidence.

### Zhuang Liu Lab guides

These two skills apply Zhuang Liu's guides at Princeton. Each links the
original English and Chinese editions at a specific revision, so an agent
can check the wording, examples and exceptions behind a recommendation.

- [ZLab writing guide](skills/zlab-writing-guide/SKILL.md) covers manuscript revision, citations, the appendix, submission and release. Its [rule index](skills/zlab-writing-guide/references/rules.md) distinguishes repeated rule numbers by section. [Writing guide upstream](https://github.com/zlab-princeton-internal/writing-guide)
- [ZLab figure guide](skills/zlab-figure-guide/SKILL.md) covers plots, diagrams, tables, captions and layout. Its [visual index](skills/zlab-figure-guide/references/visuals.md) links all eleven images and explains what to inspect. [Figure guide upstream](https://github.com/zlab-princeton-internal/figure-guide)

> Use `$yu-skills:zlab-writing-guide` to check my introduction and conclusion.
> Link the relevant original rules and distinguish evidence gaps from style.

> Use `$yu-skills:zlab-figure-guide` to compare my teaser with the MoCo
> examples. Check the exported PDF at its final size.

For offline use, keep the original files under the personal source path
in each skill. Check out the indicated Git revision there, preserving
`README.md`, `README_CN.md` and, for figures, `examples/`. The originals
stay outside the plugin. Without a local copy, agents can use the pinned
GitHub links. Ask for the latest version to compare with upstream.

### Planning and review

- [Zoom out](skills/zoom-out/SKILL.md) checks a plan or unblocks a decision. For a broader review, it recovers the goal from project history and tests what can be removed.
  In version 1.8, replace calls to `adaptive-reflection` with `zoom-out`.
  The [planning prompts](docs/adaptive-reflection-source-notes.md) and
  [original project review prompt](docs/zoom-out-original-prompt.txt) remain available.
- [Cross-check](skills/cross-check/SKILL.md) asks the other coding agent for an adversarial review, including ARIS reviews. It requires Python 3.10+ and both the `codex` and `claude` CLIs signed in under the same profile.
- [Handoff](skills/handoff/SKILL.md) writes a Markdown brief that another session, agent, or teammate can pick up.

## Installation

Install the collection as a plugin in Codex or Claude Code, or
[install individual skills](#install-individual-skills) in Antigravity and
other agents that support `SKILL.md` folders.

### Install in Codex and Claude Code

Run the commands for your agent in each profile you use, including separate
Windows and WSL profiles.

**Codex**

```sh
codex plugin marketplace add Daveyuwang/YU-skills
codex plugin add yu-skills@yu-workflows
```

**Claude Code**

```sh
claude plugin marketplace add Daveyuwang/YU-skills
claude plugin install yu-skills@yu-workflows --scope user
```

Start a new session. To try a skill, ask it to tighten a paragraph. Use
`$yu-skills:clear-writing` in Codex or `/yu-skills:clear-writing` in Claude
Code, followed by the paragraph. For automatic skill selection, apply the
[workflow defaults](docs/personal-defaults.md) as described below.

### Install individual skills

Copy a folder from [`skills/`](skills/), including its references and
scripts, into your agent’s skills directory. For example, in Antigravity the
entry point for Reference-driven UI is
`~/.gemini/config/skills/reference-driven-ui/SKILL.md`.

| Agent | User skills directory |
| --- | --- |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills/` |
| Codex | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |

For another compatible agent, use its documented skills directory. Choose one
installation method per skill to avoid duplicates.

## Setup for coding agents

If the user shares this repository link on its own or asks to use YU Skills,
set up the current agent in the current user profile. For standalone installs,
use the [individual skill instructions](#install-individual-skills). For the
Codex or Claude Code plugin, follow these steps.

1. Check for the `yu-workflows` marketplace and the `yu-skills@yu-workflows`
   plugin with the agent’s `plugin marketplace list` and `plugin list`
   commands. Reuse a working registration and run any missing
   [install commands](#install-in-codex-and-claude-code). To enable a disabled
   plugin, rerun `codex plugin add yu-skills@yu-workflows` or run
   `claude plugin enable yu-skills@yu-workflows --scope user`.
2. Merge the [workflow defaults](docs/personal-defaults.md) into the user’s
   instructions, replacing any existing YU section in place. For Codex, use
   `AGENTS.md` under `CODEX_HOME` (default `~/.codex`), or
   `AGENTS.override.md` if active. For Claude Code, use `CLAUDE.md` under
   `CLAUDE_CONFIG_DIR` (default `~/.claude`).
3. Verify that the plugin is enabled and the defaults are saved. Report which
   profile is ready and any step that needs the user’s help. Ask the user to
   start a new session. If the Codex desktop plugin list needs to refresh,
   restart the app.

<details>
<summary>Find the Codex CLI on Windows</summary>

If `codex` is missing from `PATH`, run this in PowerShell while Codex desktop
is open to locate its bundled CLI.

```powershell
Get-Process -Name codex | Where-Object Path | Select-Object -First 1 -ExpandProperty Path
```

</details>

## Development and updates

To refresh a GitHub installation, run both commands for your agent. If the
marketplace points to a local checkout, run only the second command. Start a
new session after updating.

**Codex**

```sh
codex plugin marketplace upgrade yu-workflows
codex plugin add yu-skills@yu-workflows
```

**Claude Code**

```sh
claude plugin marketplace update yu-workflows
claude plugin update yu-skills@yu-workflows --scope user
```

Both plugins load skills from [`skills/`](skills/). For local development,
run the [install commands](#install-in-codex-and-claude-code) from the
checkout with `"$PWD"` as the marketplace source. Bump the version in both
plugin manifests when releasing skill changes.

The [source notes](docs/) record YU’s original guidance and references. To
start an experiment-driven research project, copy the
[research workspace template](templates/research-workspace/README.md) to
`.research/` in the project; to start a traceable literature review or
evidence-grounded manuscript, copy the
[literature workspace template](templates/literature-workspace/README.md) to
`.literature/`.

## License

YU’s original code and skill documentation use the [MIT License](LICENSE).
Third-party materials retain their respective licenses and copyright notices.
