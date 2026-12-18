# Sync YU profiles on Windows and macOS

Use one checkout on each computer. The repository supplies the
[global instructions](personal-defaults.md), the [plugin skills](../skills/)
and the [English and Chinese paper-writing skill](../personal/skills/anti-defensive-writing/SKILL.md).
The sync command installs them in the selected local profiles and verifies the
result. It never pushes edits from a profile to GitHub.

## First setup

Install Git, Python 3.10 or later and the CLI for each agent you use. Choose
`--agent codex` (the default), `--agent claude` or `--agent both`.
Run these commands from the parent of your projects. Skip cloning if you
already have the checkout.

**macOS**

```sh
git clone https://github.com/Daveyuwang/YU-skills.git
cd YU-skills
python3 sync.py --agent both
python3 sync.py --agent both --check
```

**Windows PowerShell**

```powershell
git clone https://github.com/Daveyuwang/YU-skills.git
Set-Location YU-skills
python sync.py --agent both
python sync.py --agent both --check
```

For an existing checkout, update it first with `git pull --ff-only`.
If the command fails, resolve the local Git changes before installing.
An open Codex desktop app can supply the CLI on Windows. Set `CODEX_BIN`
or `CLAUDE_BIN` to an executable path if the CLI is unavailable on PATH.

Open a new session after changes. In Codex try `$yu-skills:clear-writing`.
In Claude Code try `/yu-skills:clear-writing`. A successful `--check` exits
with code 0. It checks the selected instruction section, personal skill files,
plugin version, enabled state and installed skill contents. It reports drift
without applying changes. It does not run a model or test paid services.

## Update another device

Commit changes to the source files here and push. When plugin files change,
bump the version in both plugin manifests. On each receiving device, run
the following from its checkout. Use `python` in place of `python3` on Windows.

```sh
git pull --ff-only && python3 sync.py --agent both
```

A Git pull updates the checkout. Running `sync.py` applies it to the clients.
If you only use Codex, omit `--agent both` throughout. Run separately for
each user or environment, including WSL.

## What stays local

| Item | Behavior |
| --- | --- |
| Codex | Updates the YU section in `~/.codex/AGENTS.md` or an active nonempty `AGENTS.override.md`. Respects `CODEX_HOME`. Installs personal skills under `~/.agents/skills/`. |
| Claude Code | Updates the YU section in `~/.claude/CLAUDE.md` and personal skills in `~/.claude/skills/`. Respects `CLAUDE_CONFIG_DIR` for both. |
| Plugin | Registers a missing marketplace from this checkout. Reuses an existing matching installation. A different registration must point to the same GitHub repository to refresh automatically. |
| Local settings | Keep device-specific rules outside the YU section. Accounts, credentials, permissions, reasoning mode, chat history, third-party tools and model caches stay local. |

The managed section starts at `## YU's workflow defaults` and ends at
`<!-- end yu-skills -->`. On older installations the next level-one or
level-two heading bounds the section. The personal skill at the matching
path is replaced in full. An exact copy of the superseded English-only
skill is backed up and retired. A locally edited English copy is kept.

Before replacing an existing file, the command saves a copy under
`~/.yu-skills/backups/` and prints the path. Restore that file to its original
location to undo a profile edit. To roll back shared instructions or a
skill, revert the relevant change in the repository and sync the intended
revision. Never commit the backup directory or an entire client profile.
