<h1>
  <a name="yu-skills"></a>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/readme-cover-compact.webp">
    <img src="./assets/readme-cover.webp" width="1024" alt="YU Skills · Agent workflows. A pixel-art myna on a mint background.">
  </picture>
</h1>

**18 skills for research, writing and software development.** Give your agent
a goal, a deliverable and a way to check the result.

[Install](#installation) · [Sync](#sync-between-computers) · [Skills](#skills) · [PaperDraw](#paperdraw) · [Agent setup](#setup-for-coding-agents)

## Installation

For Codex and Claude Code, install Git, Python 3.10+ and both CLIs. Run once on
each computer. Use `python` on Windows and `python3` on macOS.

```sh
git clone https://github.com/Daveyuwang/YU-skills.git
cd YU-skills
python3 sync.py --agent both --enable-auto-sync
```

Use `--agent all` to include [Antigravity](https://antigravity.google/docs/skills/)
or `--agent antigravity` for its native skills alone. Use `--agent codex` for
Codex alone. Omit `--enable-auto-sync` for a one-time install.
All modes include [shared instructions](docs/personal-defaults.md)
and [anti-defensive-writing](personal/skills/anti-defensive-writing/SKILL.md).

## Sync between computers

Review the new `SessionStart` hook once in **Codex Settings → Hooks** or
`/hooks`. Sign-in and new sessions check for updates in the background.
Use **Codex (YU Sync)** in the Windows Start menu or macOS `~/Applications`
to finish the check before opening the app. Opening Claude Code or
Antigravity alone does not trigger a check. To include Antigravity in an
existing installation, follow [the upgrade steps](docs/sync.md#add-antigravity).

Edit the shared files in this checkout on either computer. Review the diff,
then publish from the same computer.

```sh
python3 sync.py --publish "Clarify figure review criteria"
python3 sync.py --status
```

Publishing tests the installation before pushing. Background checks only
pull. Offline starts keep the local version. Local edits stop an update,
and failed installations roll back. See [sync and recovery](docs/sync.md).

## Plugin only

Ask your agent to install [YU Skills](https://github.com/Daveyuwang/YU-skills)
in your current profile, or run the commands for your CLI.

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

Start a new session. In Claude Code, replace `$` with `/` in this Codex example.

> Use `$yu-skills:research-figures` to plot accuracy against latency from
> results.csv. Deliver the script and a one-column PDF. Check every point
> against the CSV and inspect the labels at print size.

### Install individual skills

Copy one folder from [skills/](skills/), including references and scripts,
to `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code or
`~/.gemini/config/skills/` for [Antigravity](https://antigravity.google/docs/skills).
Skip skills already installed through a plugin.

## PaperDraw

[PaperDraw](https://github.com/xzx34/PaperDraw) is an optional, separate
skill for LaTeX figures and tables. Codex and Claude Code can draft alternatives
on the same machine. You choose one to refine, proofread and insert.

> Use the PaperDraw guide in `research-figures` to connect this machine’s
> Codex and Claude Code accounts. Test both with the built-in sample.
> Report which checks passed. Keep my papers private.

The [connection guide](skills/research-figures/references/paperdraw.md)
covers macOS, Linux and Windows through WSL. Tests use account quota.
A typical Figure 1 uses four long conversations.

## Skills

| Task | Skill |
| --- | --- |
| Choose a question, check novelty or plan an experiment | [Research ideas](skills/research-ideas/SKILL.md) |
| Generate and rank low-compute LLM efficiency ideas | [Efficiency Pareto](skills/efficiency-pareto/SKILL.md) |
| Run baselines and test competing designs | [Research loop](skills/research-loop/SKILL.md) |
| Track a literature search, evidence and contradictions | [Research literature](skills/research-literature/SKILL.md) |
| Audit a paper’s claims against the experiments | [Research integrity](skills/research-integrity/SKILL.md) |
| Tighten English or Chinese prose | [Clear writing](skills/clear-writing/SKILL.md) |
| Draft or revise a paper, table or reviewer reply | [Research writing](skills/research-writing/SKILL.md) |
| Check a draft against Zhuang Liu’s writing guide | [ZLab writing guide](skills/zlab-writing-guide/SKILL.md) · [Rule index](skills/zlab-writing-guide/references/rules.md) |
| Create a plot, method diagram or figure set | [Research figures](skills/research-figures/SKILL.md) |
| Compare figures, captions and layout with published examples | [ZLab figure guide](skills/zlab-figure-guide/SKILL.md) · [Visual index](skills/zlab-figure-guide/references/visuals.md) |
| Generate a method diagram from text and a caption | [PaperBanana](skills/paperbanana/SKILL.md) |
| Decide whether an open-source project is worth building | [OSS ideas](skills/oss-ideas/SKILL.md) |
| Work through a design decision with an agent | [Grill me](skills/grill-me/SKILL.md) |
| Turn visual references into a working interface | [Reference-driven UI](skills/reference-driven-ui/SKILL.md) |
| Implement a focused change and test its behavior | [Pragmatic coding](skills/pragmatic-coding/SKILL.md) |
| Unblock a plan or rethink a whole project | [Zoom out](skills/zoom-out/SKILL.md) |
| Get an independent review from the other CLI | [Cross-check](skills/cross-check/SKILL.md) |
| Leave a brief for the next session or teammate | [Handoff](skills/handoff/SKILL.md) |

`zoom-out` includes the former `adaptive-reflection` workflow.
Cross-check needs Python 3.10+ and both CLIs signed in.

<details>
<summary>Sources, examples and workspace templates</summary>

- Both ZLab skills link the original English and Chinese editions of the
  [writing](https://github.com/zlab-princeton-internal/writing-guide) and
  [figure](https://github.com/zlab-princeton-internal/figure-guide) guides.
  For offline use, check out each pinned revision at the path in its skill,
  including both READMEs and the figure examples.
- See Chen Liu’s [figures4papers](https://github.com/ChenLiu-1996/figures4papers)
  for Matplotlib examples. Agents can share a local
  [PaperBanana](https://github.com/dwzhu-pku/PaperBanana) installation.
- Copy the [experiment template](templates/research-workspace/README.md)
  to `.research/` or the [literature template](templates/literature-workspace/README.md)
  to `.literature/`. The [source notes](docs/) preserve YU’s original guidance.

</details>

## Setup for coding agents

When a user shares this repository alone or asks for YU Skills, use a
local checkout and [sync the current agent](docs/sync.md). Run
`sync.py --agent codex`, `sync.py --agent claude` or `sync.py --agent antigravity`
with Python, then repeat with `--check`. Respect a request for only the
plugin or individual skills.
Report the active profile and any unresolved differences. Start a new
session to load changed instructions. Configure [PaperDraw](#paperdraw)
only when requested. For automatic updates, use [the sync setup](docs/sync.md)
on each requested device. Edit shared instructions and skills in the
checkout and use `--publish` when the user asks to publish them.

## Development and updates

<details>
<summary>Update an installation or use a local checkout</summary>

For a GitHub install, run both commands for your agent. For a local
marketplace, run only the second. Start a new session afterward.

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

For development, use the checkout path in place of `Daveyuwang/YU-skills`
in the marketplace command. Update both plugin versions together.

If Windows cannot find `codex`, open Codex desktop and locate its CLI in PowerShell.

```powershell
Get-Process -Name codex | Where-Object Path | Select-Object -First 1 -ExpandProperty Path
```

</details>

## License

YU’s work uses the [MIT License](LICENSE). Third-party materials retain their
own licenses and copyright notices.
