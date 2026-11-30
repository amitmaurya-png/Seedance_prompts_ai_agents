"""LangSmith tracing.

Off unless .env sets LANGSMITH_TRACING=true and LANGSMITH_API_KEY (see
.env.example). When on, every run is one trace in LANGSMITH_PROJECT:

    skit-to-seedance                    the graph run (name, tags, metadata below)
      extract_breakdown ...             one child per node, with its state in and out
        ask_until_valid                 an LLM step and its retries (agent/retry.py)
          ChatOpenAI                    each OpenAI call: messages, reply, tokens, cost

Set LANGSMITH_HIDE_INPUTS / LANGSMITH_HIDE_OUTPUTS=true to keep the script
text and prompts out of LangSmith while still recording timings and tokens.
"""

import os
from pathlib import Path
from typing import Any

from langchain_core.tracers.langchain import wait_for_all_tracers
from langsmith import utils as langsmith_utils
from openai import OpenAI

from agent import config

RUN_NAME = "skit-to-seedance"


def is_enabled() -> bool:
    """True when LANGSMITH_TRACING (or the older LANGCHAIN_TRACING_V2) is on."""
    return bool(langsmith_utils.tracing_is_enabled())


def traced_client(client: OpenAI) -> OpenAI:
    """The OpenAI client, wrapped so every call is recorded as an LLM run.

    The wrapper only records while tracing is on, so it is always safe to use.
    """
    from langsmith.wrappers import wrap_openai

    return wrap_openai(client)


def run_config(pdf_path: str) -> dict[str, Any]:
    """Name, tags and metadata for one graph run, so runs are easy to filter."""
    llm = config.LLMConfig()
    return {
        "run_name": RUN_NAME,
        "tags": [Path(pdf_path).stem, llm.model],
        "metadata": {
            "pdf": pdf_path,
            "model": llm.model,
            "max_scenes": config.MAX_SCENES,
            "retries": config.RETRIES,
            "enhance_prompts": config.ENHANCE_PROMPTS,
        },
    }


def project_name() -> str:
    return os.getenv("LANGSMITH_PROJECT") or os.getenv("LANGCHAIN_PROJECT") or "default"


def flush() -> None:
    """Wait until every trace is uploaded; call before the process exits."""
    if is_enabled():
        wait_for_all_tracers()
