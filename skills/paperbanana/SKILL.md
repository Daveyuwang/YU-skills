---
name: paperbanana
description: >-
  Install, run, or troubleshoot PaperBanana. Use for PaperBanana requests
  or automated method diagram drafts from text and a caption using retrieved
  examples and model critique (用 PaperBanana 生成方法图). Ordinary figure
  design and data plotting are outside this workflow.
---

# PaperBanana

For setup, deliver a usable local runner and report which checks passed.
For generation, deliver an inspected draft that matches the supplied method.

Use the [official runner](https://github.com/dwzhu-pku/PaperBanana/blob/main/skill/run.py)
to produce a draft PNG. Keep the checkout, credentials, and reference data
outside the skill so plugin updates leave them in place.

## Locate or install the runner

Codex, Claude Code, and Antigravity can share the checkout, virtual
environment, and dataset under the same user profile. Use the existing
checkout, defaulting to `~/PaperBanana`. Run commands from its root.
On Windows, substitute `.venv/Scripts/python.exe` for `.venv/bin/python`
in the examples.

For a fresh install with Git and uv, run these commands from the home directory.
Reuse an existing environment and preserve any local model configuration.

```sh
git clone --depth 1 https://github.com/dwzhu-pku/PaperBanana.git PaperBanana
cd PaperBanana
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -X utf8 scripts/prepare_bench.py --tasks diagram
```

The runner checks for PaperBananaBench even with retrieval disabled. If
references are missing, rerun the preparation command and check
`data/PaperBananaBench/diagram/ref.json` and its sibling `images/` directory.

## Check the installation without generating an image

Run these checks in the requesting agent's environment. They use local
files and report whether the default providers are configured without
printing credentials or making a generation request.

```sh
.venv/bin/python -X utf8 skill/run.py --help
.venv/bin/python -X utf8 -c "from skill import run; from utils import generation_utils as g; print('Diagram data:', run.task_dir_usable(run.dataset_task_dir('diagram')), 'OpenRouter:', g.openrouter_client is not None, 'Google:', g.gemini_client is not None)"
```

For shared configuration, copy `configs/model_config.template.yaml` to
`configs/model_config.yaml` only if the latter is missing. Keep this file
in the PaperBanana checkout. A configured client still needs a successful
generation to confirm access to the selected models.

## Generate a draft

1. Identify the method excerpt and the caption or visual intent. Use only the
   text needed to show the steps, labels, and relationships. Save it as UTF-8
   in the working project and choose a fresh output path there.
2. Check that the user authorizes sending the excerpt and caption to the
   selected provider. For the default models, check for `OPENROUTER_API_KEY`
   or `GOOGLE_API_KEY` in the environment or the corresponding lowercase
   fields under `api_keys` in `configs/model_config.yaml`. OpenRouter takes
   precedence if both are set. Check presence without printing secrets.
   If setup is incomplete, explain what is missing and keep the inputs local.
3. Use absolute project paths and adapt the caption and aspect ratio. Start
   with one candidate and one critique round unless the user specifies
   otherwise. The upstream default runs ten candidates in parallel, each
   with multiple billable calls.

```sh
.venv/bin/python -X utf8 skill/run.py --task diagram --content-file "/project/method.txt" --caption "Show how the encoder feeds the classifier" --aspect-ratio 16:9 --retrieval-setting auto --num-candidates 1 --max-critic-rounds 1 --output "/project/figures/method-draft.png"
```

Check the saved paths and open the new PNGs. The runner can exit successfully
without saving an image. Multiple candidates use numbered suffixes such as
`_0.png`. Compare labels, arrow directions, and omitted or invented steps
against the source. Correct local input or export problems and recheck.
Keep any further provider calls within the authorized budget. Return paths
and identify unresolved errors before recommending a draft.
