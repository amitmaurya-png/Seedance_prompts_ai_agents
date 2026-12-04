"""Paths, per-node skills, and settings, in one place."""

import os
from dataclasses import dataclass, field
from pathlib import Path

# --- Paths -------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = PROJECT_ROOT / "skills"
DATA_DIR = PROJECT_ROOT / "data"

# Input
SKIT_PDF = DATA_DIR / "TSL_teaser.pdf"

# Output of each node, in run order
BREAKDOWN_JSON = DATA_DIR / "breakdown.json"  # extract_breakdown
CHARACTERS_JSON = DATA_DIR / "characters.json"  # profile_characters
ASSET_PROMPTS_JSON = DATA_DIR / "asset_prompts.json"  # asset_prompts
CLIP_PLANS_JSON = DATA_DIR / "clip_plans.json"  # plan_clips checkpoint, after every scene
CLIP_PROMPTS_JSON = DATA_DIR / "clip_prompts.json"  # direct_prompts checkpoint, after every call
ENHANCED_PROMPTS_JSON = DATA_DIR / "enhanced_prompts.json"  # enhance_prompts checkpoint
PROMPT_JSON = DATA_DIR / "prompt.json"  # every clip with its final prompt (after enhancing)
PROMPT_REVIEWS_JSON = DATA_DIR / "prompt_reviews.json"  # review_prompts, after every call
CURL_JSON = PROJECT_ROOT / "curl" / "curl_commands.json"  # build_curl

# Hosted media, one `NAME : url` per line (see skills/seedance-curl/SKILL.md)
CURL_REFERENCES_DIR = SKILLS_DIR / "seedance-curl" / "references"
IMAGE_URLS = CURL_REFERENCES_DIR / "image_urls"  # character sheets, location plates
AUDIO_URLS = CURL_REFERENCES_DIR / "audio_urls"  # voice samples
LAST_FRAMES = CURL_REFERENCES_DIR / "last_frames"  # last frame of each generated clip

# --- Which skills each LLM node loads (folder names under skills/) -----------

EXTRACT_SKILLS: tuple[str, ...] = ()  # plain verbatim copying; no skill needed
PROFILE_SKILLS: tuple[str, ...] = ("acting-system", "stylized-3d-film-director")
ASSET_SKILLS: tuple[str, ...] = ("lira-image-prompts", "stylized-3d-film-director")
PLAN_SKILLS: tuple[str, ...] = ("stylized-3d-film-director",)
DIRECTOR_SKILLS: tuple[str, ...] = (
    "cinedance-director",
    "acting-system",
    "stylized-3d-film-director",
)
ENHANCER_SKILLS: tuple[str, ...] = ("enhancer-prompt",)
# prompt-reviewer says how to review; enhancer-prompt is the standard each prompt
# was written to, so the reviewer can check its blocks.
REVIEWER_SKILLS: tuple[str, ...] = ("prompt-reviewer", "enhancer-prompt")
# build_curl is plain code: it follows seedance-curl/SKILL.md and reads the URL
# files in seedance-curl/references/.

# --- Run settings ------------------------------------------------------------

# Process only the first N scenes (useful for cheap test runs). None = all.
MAX_SCENES: int | None = None
# How many times an LLM node is asked again when its reply fails its checks.
RETRIES = 1
# How many LLM calls a node may run at the same time (scenes in extract_breakdown
# and plan_clips, batches in direct_prompts, enhance_prompts and review_prompts).
# 1 runs them one after another. Lower it if OpenAI answers with rate-limit errors.
MAX_PARALLEL_CALLS = 4
# direct_prompts writes this many clips of one scene per LLM call; larger
# scenes are split evenly (10 clips -> 5 + 5).
DIRECTOR_CLIPS_PER_CALL = 8
# Run the enhance_prompts node, a second pass over every director prompt.
# False skips it (no extra LLM calls); build_curl then uses the director prompts.
ENHANCE_PROMPTS = True
# enhance_prompts rewrites this many clips per LLM call. Lower than the director's
# because the reply carries the full rewritten prompts (~1,000 words each).
ENHANCER_CLIPS_PER_CALL = 4
# Run the review_prompts node: scores every final prompt and lists its issues,
# without changing it. False skips it (no extra LLM calls).
REVIEW_PROMPTS = True
# review_prompts reviews this many clips per LLM call. The reply is short (scores and
# issues), but every prompt is sent in full, so keep it modest.
REVIEWER_CLIPS_PER_CALL = 4
# A prompt passes the review with this score (out of 10) or higher and no major issue.
REVIEW_PASS_SCORE = 7

# --- Project rules -----------------------------------------------------------

STYLE_LINE = (
    "Warm, stylized 3D storybook animation (feature-film CG), soft global "
    "illumination, gentle natural light, rich hand-crafted textures, HD, rich "
    "details, heartfelt tone with light comedy"
)

# Added to every clip's constraints; the director keeps their meaning in each prompt.
BASE_CONSTRAINTS: tuple[str, ...] = (
    "One camera move per shot",
    "Render everything in stylized 3D animation; use the reference images for "
    "character design only, not for their 2D drawing style",
    "Faces and body proportions stay stable without deformation; movements are "
    "slow, natural, and smooth, with no stutter or flicker",
    "Each character appears only once; no duplicate or twin characters",
    "End on a calm, held frame with no new action in the final second",
    "Keep it subtitle-free; avoid generating any text or subtitles; do not "
    "generate a logo; do not generate a watermark",
)


@dataclass(frozen=True)
class SeedanceSettings:
    endpoint: str = "https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks"
    model: str = "dreamina-seedance-2-0-260128"
    ratio: str = "16:9"
    resolution: str = "720p"
    generate_audio: bool = True
    return_last_frame: bool = True
    watermark: bool = False
    max_voices: int = 3


SEEDANCE = SeedanceSettings()


# --- LLM ---------------------------------------------------------------------


@dataclass(frozen=True)
class LLMConfig:
    # Override with OPENAI_MODEL in .env.
    model: str = field(default_factory=lambda: os.getenv("OPENAI_MODEL", "gpt-5.5"))
    # Longest reply the model may write. Override with OPENAI_MAX_COMPLETION_TOKENS
    max_completion_tokens: int = field(
        default_factory=lambda: int(os.getenv("OPENAI_MAX_COMPLETION_TOKENS", "32000"))
    )
    # For reasoning models: "low" | "medium" | "high". None uses the model default.
    reasoning_effort: str | None = None
    system_prompt: str = "You are a helpful assistant."
    skills_dir: Path = SKILLS_DIR
    # Names of the skills to load. () loads none; None loads every skill.
    skills: tuple[str, ...] | None = ()
    # Also load each skill's references/*.md files.
    include_references: bool = True
