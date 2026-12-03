"""Graph wiring:

START -> load_skit -> extract_breakdown -> profile_characters -> asset_prompts
      -> plan_clips -> direct_prompts -> enhance_prompts -> review_prompts
      -> build_curl -> END

enhance_prompts and review_prompts are left out when ENHANCE_PROMPTS or
REVIEW_PROMPTS is False in agent/config.py.
"""

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph
from openai import OpenAI

from agent import config, prompts, tracing
from agent.config import LLMConfig
from agent.llm import OpenAILLM
from agent.nodes import (
    build_curl,
    load_skit,
    make_asset_prompts,
    make_direct_prompts,
    make_enhance_prompts,
    make_extract_breakdown,
    make_plan_clips,
    make_profile_characters,
    make_review_prompts,
)
from agent.state import PipelineState


def build_graph(client: OpenAI | None = None) -> CompiledStateGraph:
    """The pipeline as a LangGraph graph, nodes chained in run order."""
    # All LLM nodes share one OpenAI client; each loads only its own skills.
    # The client is wrapped for LangSmith, which records its calls when tracing is on.
    client = client or tracing.traced_client(OpenAI())

    def llm(system_prompt: str, skills: tuple[str, ...]) -> OpenAILLM:
        return OpenAILLM(LLMConfig(system_prompt=system_prompt, skills=skills), client)

    extract_llm = llm(prompts.EXTRACT_SYSTEM, config.EXTRACT_SKILLS)
    profile_llm = llm(prompts.PROFILE_SYSTEM, config.PROFILE_SKILLS)
    asset_llm = llm(prompts.ASSET_SYSTEM, config.ASSET_SKILLS)
    plan_llm = llm(prompts.PLAN_SYSTEM, config.PLAN_SKILLS)
    director_llm = llm(prompts.DIRECTOR_SYSTEM, config.DIRECTOR_SKILLS)
    enhancer_llm = llm(prompts.ENHANCER_SYSTEM, config.ENHANCER_SKILLS)
    reviewer_llm = llm(prompts.REVIEWER_SYSTEM, config.REVIEWER_SKILLS)

    # Nodes in run order.
    pipeline = [
        ("load_skit", load_skit),
        ("extract_breakdown", make_extract_breakdown(extract_llm)),
        ("profile_characters", make_profile_characters(profile_llm)),
        ("asset_prompts", make_asset_prompts(asset_llm)),
        ("plan_clips", make_plan_clips(plan_llm)),
        ("direct_prompts", make_direct_prompts(director_llm)),
        ("enhance_prompts", make_enhance_prompts(enhancer_llm)),
        ("review_prompts", make_review_prompts(reviewer_llm)),
        ("build_curl", build_curl),
    ]
    skipped = {
        name
        for name, on in (
            ("enhance_prompts", config.ENHANCE_PROMPTS),
            ("review_prompts", config.REVIEW_PROMPTS),
        )
        if not on
    }
    pipeline = [(name, node) for name, node in pipeline if name not in skipped]

    graph = StateGraph(PipelineState)
    for name, node in pipeline:
        graph.add_node(name, node)

    # START -> first node -> ... -> last node -> END
    names = [name for name, _ in pipeline]
    for current, following in zip([START, *names], [*names, END], strict=True):
        graph.add_edge(current, following)
    return graph.compile()
