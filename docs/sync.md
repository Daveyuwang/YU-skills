# Sync YU profiles on Windows and macOS

Use a dedicated checkout of `main` on each computer. Both computers can
publish to the same GitHub repository. Automatic updates only receive
changes. Edit [shared instructions](personal-defaults.md), [plugin skills](../skills/)
and [personal skills](../personal/skills/) in the checkout. Keep credentials
and device preferences in local profiles.

## First setup

Install Git, Python 3.10+ and the CLI for each selected plugin client
(Codex or Claude Code). Antigravity uses native files and needs no CLI.
Check that Git can read the repository without prompting. Publishing also
needs write access. Use `--agent codex` for Codex alone.

**macOS**

```sh
git clone https://github.com/Daveyuwang/YU-skills.git
cd YU-skills
python3 sync.py --agent both --enable-auto-sync
```

**Windows PowerShell**

```powershell
git clone https://github.com/Daveyuwang/YU-skills.git
Set-Location YU-skills
python sync.py --agent both --enable-auto-sync
```

With an existing checkout, skip cloning. Before first enablement, check
`git status`, reconcile any local changes and run `git pull --ff-only`.
Use the checkout registered as the `yu-workflows` marketplace. If either
CLI is missing from PATH, set `CODEX_BIN` or `CLAUDE_BIN` to its path.

Review the new `SessionStart` command in **Codex Settings → Hooks** or
`/hooks`. [Codex requires review](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)
before it runs a new hook. The command points to a local copy of the
updater in `~/.yu-skills/auto/`. Re-run enablement after reviewing changes
to the updater itself, or when changing interpreter or client paths.

For manual installation, omit `--enable-auto-sync`. Verify with
`python3 sync.py --agent both --check`. This checks active instructions,
personal skills, plugin contents, version and enabled state without model
calls. Use `python` for the remaining commands on Windows.

## Add Antigravity

`--agent both` keeps Codex and Claude Code in sync. Use `--agent all`
for all three clients or `--agent antigravity` for Antigravity alone.
Each machine keeps its own selection. Existing installations keep their
selection when they pull an update.

On a computer already running automatic sync, use the registered checkout.
First run `python3 sync.py --update` to receive the new installer. Review
any differences reported by `python3 sync.py --agent all --check`, especially
earlier manual copies. Then install and enable the three clients together.

```sh
python3 sync.py --agent all
python3 sync.py --agent all --check
python3 sync.py --agent all --enable-auto-sync
```

Antigravity reads [global skills](https://antigravity.google/docs/skills/)
from `~/.gemini/config/skills/` and [global rules](https://antigravity.google/docs/rules/)
from `~/.gemini/config/AGENTS.md`. The installer copies the YU skill
folders with their references and scripts. It records managed files in
`~/.yu-skills/antigravity.json` to retire unchanged files on later updates.
Unrelated skills and files stay in place. A local edit to a retired file
stops the update for review.

## When updates run

| Event | Behavior |
| --- | --- |
| Sign in to Windows | A per-user scheduled task runs once. A Startup shortcut handles machines where task registration is unavailable. |
| Sign in to macOS | A user LaunchAgent runs once at login. |
| Start or resume a Codex session | The trusted hook checks in the background. Open another session to load changes if the current one has already read its instructions. |
| Open **Codex (YU Sync)** | The shortcut checks first, then opens the desktop app even if the check failed. Find it in the Start menu or `~/Applications`. |

The original app icon is unchanged. Use the shortcut for the first session
after a change, or run `python3 sync.py --update` before the CLI. A desktop
app already in memory may need a new session. Opening Claude Code or
Antigravity alone does not trigger a check. WSL is a separate profile.
On Linux, automatic setup installs only the Codex session hook.

## Publish from either computer

1. Run `python3 sync.py --update` before editing. Edit the source files in
   the checkout. Stage new shared files explicitly with `git add`.
2. Inspect `git diff HEAD`. The publish command includes tracked changes to
   the shared instructions, both skill folders and both plugin manifests.
   Separate unrelated tracked edits first.
3. Run the following from that checkout.

```sh
python3 sync.py --publish "Clarify figure review criteria"
```

The command checks the remote tip and installed profiles, validates the
sources, bumps both patch versions for changed plugin skills when needed,
commits, installs locally, verifies and pushes. It never force-pushes.
Each client's managed instructions, personal skills and enabled plugin
must match either the published revision or the complete candidate.
If testing the candidate locally before publishing, bump both manifests
first and install from this checkout. Mixed revisions or other local
changes stop publication. Rollback preserves preinstalled candidates.
If installation fails, the edits return to the index for correction.
If the push fails, the verified commit stays local. Inspect `git status`
and `git log --oneline origin/main..HEAD`, reconcile remote changes and
retry a normal push. The other computer can receive only pushed commits.

## Status and recovery

```sh
python3 sync.py --status
python3 sync.py --update
python3 sync.py --disable-auto-sync
```

- **Status** shows the local revision, selected clients, most recent result
  and pending recovery. The background check records its outcome locally
  in `~/.yu-skills/auto/last.json`. An unreachable remote leaves the last
  installation usable. The next launch retries.
- **Conflict** stops the update on local tracked edits, new untracked shared
  files, a diverged branch or changed managed profile contents. Compare your
  edits with the checkout and preserve anything you want to keep. To repair
  an installed copy from the reviewed checkout, run `python3 sync.py --agent both`
  (or the selected target shown by `--status`). Retry `--update` after reconciliation.
- **Rollback** restores the previous checkout, profile files and plugin
  versions if installation or verification fails. An interrupted update
  leaves `~/.yu-skills/auto/pending.json` for the next run to recover.
  A concurrent edit may prevent recovery. Keep the journal and backups,
  inspect the reported paths and resolve the conflict before retrying.
- **Disable** removes the managed login trigger, launch shortcut and hook
  entry. Installed skills, user instructions and backups remain available.

## What stays local

| Item | Behavior |
| --- | --- |
| Codex | Updates the YU section in `~/.codex/AGENTS.md` or an active nonempty `AGENTS.override.md`. Respects `CODEX_HOME`. Installs personal skills under `~/.agents/skills/`. |
| Claude Code | Updates the YU section in `~/.claude/CLAUDE.md` and personal skills in `~/.claude/skills/`. Respects `CLAUDE_CONFIG_DIR` for both. |
| Plugin | Registers a missing marketplace from this checkout. Automatic updates require this checkout as the local marketplace. |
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
