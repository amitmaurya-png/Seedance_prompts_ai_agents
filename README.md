# Seedance prompts AI agent

Turns a skit or screenplay PDF into ready-to-run Seedance 2.0 video requests. A LangGraph pipeline reads the script, writes acting profiles and image prompts for the characters and locations, splits every scene into short clips, writes a director-grade prompt for each clip, and builds a curl command per clip.

The LLM is OpenAI (`gpt-5.5` by default). Each LLM step follows the instructions in one or more skill files under [skills/](skills/).

## Run it

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -U -r requirements.txt
echo "OPENAI_API_KEY=sk-..." > .env       # optional: OPENAI_MODEL=...
python main.py                           # uses SKIT_PDF from agent/config.py
python main.py path/to/skit.pdf
```

For a cheap first run, set `MAX_SCENES = 1` in [agent/config.py](agent/config.py).

## The pipeline

```
load_skit → extract_breakdown → profile_characters → asset_prompts → plan_clips → direct_prompts → enhance_prompts → review_prompts → build_curl
```

| Node | Kind | Skills | Writes |
|---|---|---|---|
| `load_skit` | code | – | the scenes, split at INT./EXT. headings |
| `extract_breakdown` | LLM, 1 call per scene | – | `data/breakdown.json`: every scene as shots of action + dialogue, word for word |
| `profile_characters` | LLM, 1 call | acting-system, stylized-3d-film-director | `data/characters.json`: each character's acting profile and locked voice |
| `asset_prompts` | LLM, 1 call | lira-image-prompts, stylized-3d-film-director | `data/asset_prompts.json`: image prompts for character sheets and location plates |
| `plan_clips` | LLM, 1 call per scene | stylized-3d-film-director | clips of 4–15 s and 1–4 shots (checkpoint: `data/clip_plans.json`) |
| `direct_prompts` | LLM, 1 call per scene (up to 8 clips) | cinedance-director, acting-system, stylized-3d-film-director | `data/prompt.json`: each clip's final prompt (checkpoint: `data/clip_prompts.json`) |
| `enhance_prompts` | LLM, 1 call per scene (up to 4 clips) | enhancer-prompt | `data/prompt.json` again, with each prompt sharpened: FOV, camera speed, timestamps, prop states, lighting locks (checkpoint: `data/enhanced_prompts.json`). A clip whose enhanced prompt fails the checks keeps its director prompt. |
| `review_prompts` | LLM, 1 call per scene (up to 4 clips) | prompt-reviewer, enhancer-prompt | `data/prompt_reviews.json`: each final prompt audited for structure, hallucinations and missed details: a PASS / FAIL verdict, `hallucination_detected`, issues (category, CRITICAL / MAJOR / MINOR, evidence, fix directive) and a 10-item checklist. Read-only: prompts are not changed. A clip is PASS only with no hallucination and no CRITICAL or MAJOR issue; FAIL clips are listed in the warnings. |
| `build_curl` | code | follows seedance-curl | `curl/curl_commands.json`: one Seedance API request per clip |

Each LLM reply is checked in code: dialogue and actions copied word for word, clip lengths, reference tags, the locked style line. Problems that code can fix are fixed in code; the rest are sent back to the LLM once (`RETRIES`). Anything still wrong is printed as a warning at the end; the run doesn't stop.

## Reruns don't pay twice

Every LLM step saves its output and reuses it on the next run when its input hasn't changed:

- `breakdown.json`, `characters.json` and `asset_prompts.json` are reused whole when they cover this run's scenes and characters.
- `clip_plans.json`, `clip_prompts.json`, `enhanced_prompts.json` and `prompt_reviews.json` are written after every LLM call and reused scene by scene and clip by clip, so a crashed run resumes where it stopped.

To redo a step, delete its file. Earlier versions of every output are kept in `data/backups/`.

## From prompts to video

1. Generate the images from `data/asset_prompts.json`, host them, and add each URL under its NAME in `skills/seedance-curl/references/image_urls`. Voice samples go in `audio_urls`.
2. Run `main.py` again (only `build_curl` has new work), then check `missing` for the clip in `curl/curl_commands.json`.
3. `export ARK_API_KEY=...` and run the clip's `curl`. When the task finishes, add its `last_frame_url` to `skills/seedance-curl/references/last_frames`, so the next clip can continue from it.

## Code map

```
main.py                  entry point: runs the graph, prints a summary
pyproject.toml           formatter and linter settings (ruff)
agent/
  config.py              paths, skills per node, run settings, project style and constraints
  graph.py               wires the nodes in order
  state.py               the state passed between nodes, and the Scene/Shot/Clip/Profile names
  prompts.py             every instruction sent to the LLM
  llm.py                 OpenAI wrapper; loads the node's skills into its system prompt
  skills.py              reads skills/<name>/SKILL.md and its references/
  retry.py               ask, check the reply, ask again with the problems listed
  errors.py              friendly messages for OpenAI errors (no credits, bad key ...)
  tracing.py             LangSmith tracing: wrapped OpenAI client, run name, tags
  nodes/                 one file per node, in run order
  helpers/               plain code used by the nodes (no LLM calls)
skills/                  the skill files the LLM steps follow
data/                    the input PDF and every output above
```

## Tracing with LangSmith

Every run can be traced in [LangSmith](https://smith.langchain.com). Add to `.env` (see [.env.example](.env.example)):

```bash
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=lsv2_...
LANGSMITH_PROJECT=seedance-prompts
```

Each run is then one trace named `skit-to-seedance`, tagged with the PDF name and model:

```
skit-to-seedance
  extract_breakdown ... build_curl     one step per node, with its state in and out
    ask_until_valid / ask_for_prompts  an LLM step with its retries
      ChatOpenAI                       each OpenAI call: messages, reply, tokens, cost
```

Steps that reuse saved files show no OpenAI calls, so a trace shows exactly what a run paid for. Traces include the script and every prompt; set `LANGSMITH_HIDE_INPUTS=true` and `LANGSMITH_HIDE_OUTPUTS=true` to keep only timings and token counts. The code is in [agent/tracing.py](agent/tracing.py); with `LANGSMITH_TRACING` unset nothing is sent.

## Formatting

The code is formatted and linted with [ruff](https://docs.astral.sh/ruff/); settings are in [pyproject.toml](pyproject.toml).

```bash
pip install -r requirements-dev.txt
ruff format .          # format every file
ruff check --fix .     # sort imports, modernize syntax, catch mistakes
```

## Settings worth knowing ([agent/config.py](agent/config.py))

| Setting | What it does |
|---|---|
| `MAX_SCENES` | Process only the first N scenes (None = all) |
| `RETRIES` | How often a reply that fails its checks is sent back to the LLM |
| `MAX_PARALLEL_CALLS` | How many LLM calls a node runs at the same time (1 = one after another); lower it if OpenAI returns rate-limit errors |
| `DIRECTOR_CLIPS_PER_CALL` | Clips per director call; lower it if replies get cut off |
| `ENHANCE_PROMPTS` | Run the enhance_prompts pass (False skips it and its LLM calls) |
| `ENHANCER_CLIPS_PER_CALL` | Clips per enhancer call |
| `REVIEW_PROMPTS` | Run the review_prompts pass (False skips it and its LLM calls) |
| `REVIEWER_CLIPS_PER_CALL` | Clips per reviewer call |
| `*_SKILLS` | Which skills each LLM node loads |
| `STYLE_LINE`, `BASE_CONSTRAINTS` | The film's locked style and the rules every clip carries |
| `SEEDANCE` | Seedance model, ratio, resolution and other API settings |

Keys stay out of the repo: `OPENAI_API_KEY` lives in `.env` (git-ignored), and the curl commands read `$ARK_API_KEY` from your shell.
