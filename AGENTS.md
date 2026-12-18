# Repository guidance

If YU shares this repository on its own or asks to install or use YU Skills,
follow [Setup for coding agents](README.md#setup-for-coding-agents) for the
current profile.

For PaperDraw setup, follow the [connection guide](skills/research-figures/references/paperdraw.md)
using the Codex and Claude Code clients on the target machine.

Keep reusable defaults in [personal defaults](docs/personal-defaults.md).
Use the relevant [skills](README.md#skills) from this checkout when working
on the repository. Check the actual files and run applicable tests with
`python -B -m unittest discover -s tests`.

Write skills in English, retaining Chinese where it improves precision.
Consolidate overlapping guidance. Preserve explicit preferences, meaningful
distinctions, source provenance and licenses. Keep examples illustrative.
A skill should work when installed alone, with its local links intact.
Update both plugin versions together when releasing skill changes.
