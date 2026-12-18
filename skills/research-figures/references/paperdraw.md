# Connect PaperDraw to Codex and Claude Code

[PaperDraw](https://github.com/xzx34/PaperDraw) is an optional skill for
LaTeX figures and tables. Install it once per execution environment. The
agent organizing the work can use both local CLIs, even if only one agent
loads the skill.

## Find the local clients

Run these checks in the shell that will run PaperDraw. On macOS and Linux,
use a local terminal. On Windows, upstream supports WSL. Check the Linux
clients and logins inside WSL. A Windows login alone does not establish
that a WSL client is signed in.

```sh
python3 --version
command -v codex
codex login status
command -v claude
claude auth status --text
```

Report only sign-in status and billing mode, omitting account identifiers.
If a desktop agent cannot find a client, check a login shell on the same
machine. Use its absolute executable path below. If missing, follow the
[Codex CLI](https://developers.openai.com/codex/cli/) or
[Claude Code setup](https://code.claude.com/docs/en/setup) instructions.
For an unsigned client, let the account owner complete `codex login` or
`claude auth login`. Keep credentials in each client.

Use the requested accounts. If undecided, explain which clients are
available and ask which to connect. The self-test sends a synthetic image
and short prompts to each service. Subscriptions use quota and API calls
may incur charges. A typical Figure 1 uses four long conversations.

## Prepare the installation

Look for an existing `paperdraw/SKILL.md` in the active skill directories.
Reuse a working installation and inspect its own `INSTALL.md`. For a new
installation, use the [upstream instructions](https://github.com/xzx34/PaperDraw/blob/main/INSTALL.md).
The following example assumes Git, Python 3.10+, Chrome or Chromium, and
either `tectonic` or `latexmk` with the paper's TeX engine.

```sh
(
set -e
PD="$HOME/.local/share/PaperDraw"
git clone https://github.com/xzx34/PaperDraw.git "$PD"
cd "$PD"
git rev-parse HEAD
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
test -e interface/installed.py || cp interface/installed.example.py interface/installed.py
)
```

If the system Python lacks `venv` or `ensurepip`, use a Python installation
that includes them, or run `uv venv --python 3.12 --seed .venv` in place
of the venv command if `uv` is available.

If Chrome is outside the search path, set `CHROME` to the browser
executable in the launch environment. On macOS the standard Chrome path
is `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.

## Connect both accounts

In the local `interface/installed.py`, keep the example's imports and
model settings. Set each `PROGRAM` from the paths found above. For example,
when both CLIs are on the agent's PATH, use these lines after the imports.

```python
from shutil import which

codex.PROGRAM = which("codex")
claude_code.PROGRAM = which("claude")
FAMILIES = {"claude": claude_code, "gpt": codex}
```

Confirm both paths resolve. If the desktop agent has a different PATH,
substitute the absolute paths as Python strings. Set `codex.HOME` only
for a nonstandard Codex profile. Choose each `MODEL` from the account's
available models and set `PLACES` to its concurrency budget. Keep this
file local. If only one family was requested, omit the other entry. If
both were requested, report any missing client or login explicitly.

## Verify and expose the skill

Enter the PaperDraw directory (`cd "$HOME/.local/share/PaperDraw"` for
the example), list the clients and run the authorized test.

```sh
.venv/bin/python scripts/models.py
.venv/bin/python scripts/models.py check
```

Require `writes yes`, `sees yes` and `continues yes` for each requested
family, plus `prints yes` when enabled. If only browser launch fails in
a sandbox, set that family's `PRINTS = False` to use the outside printer.
Test it with `scripts/printpage.py` on a sample HTML page and inspect the
PDF and PNG. For other failures, check login, model access, paths and CLI
flags against local `--help`. Fix the cause and rerun affected checks.

Link the working folder into the requested agent profiles. For example,
with both default profiles on macOS, Linux or WSL, run the following from
the installation directory. Skip any existing entry and verify its target.

```sh
for root in "${CODEX_HOME:-$HOME/.codex}/skills" \
            "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
do
  mkdir -p "$root"
  if [ ! -e "$root/paperdraw" ] && [ ! -L "$root/paperdraw" ]; then
    ln -s "$PWD" "$root/paperdraw"
  fi
  ls -ld "$root/paperdraw"
  test -f "$root/paperdraw/SKILL.md" || echo "Check $root/paperdraw"
done
```

Report the installed revision, skill paths, connected models, billing
mode if known and test outcomes. In a new session, use `$paperdraw` in
Codex or `/paperdraw` in Claude Code. Before sending a paper or its data,
follow the permission step in [ORGANIZER.md](https://github.com/xzx34/PaperDraw/blob/main/ORGANIZER.md).
The setup test covers only synthetic material.
