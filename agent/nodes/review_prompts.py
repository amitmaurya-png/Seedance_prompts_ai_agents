"""Node 8 (LLM, skills: prompt-reviewer, enhancer-prompt): final prompts
-> data/prompt_reviews.json.

A read-only audit of every clip's final prompt (the enhanced prompt, or the
director prompt when the enhancer kept it), following the prompt-reviewer
skill: 14-section structure, hallucinations (CRITICAL) and missed details
(MAJOR). Each review is the skill's Verifier Output Contract: a PASS / FAIL
verdict, hallucination_detected, the issues with their evidence and fix
directives, and the 10-item checklist. Prompts are never changed.

- One call reviews up to REVIEWER_CLIPS_PER_CALL clips of the same scene; the
  calls run at the same time (MAX_PARALLEL_CALLS).
- The skill's Strictness rule is enforced in code: a clip is PASS only when the
  reviewer says PASS, finds no hallucination and no CRITICAL or MAJOR issue,
  and the code checks (verbatim dialogue, the clip's own @Image tags) pass.
  Every other clip is listed in the warnings at the end of the run.
- Where the project's rules differ from the skills (no OUTPUT SETTINGS block, no
  music), the project wins; see REVIEWER_PROJECT_RULES in agent/prompts.py.
- Results are saved to data/prompt_reviews.json after every call. A later run
  reuses a saved review when the prompt and the reviewer's instructions are
  unchanged.
- Set REVIEW_PROMPTS = False in agent/config.py to skip this node.
"""

import logging
from functools import partial
from typing import Any

from agent import config
from agent.helpers.checkpoints import ProgressFile, fingerprint
from agent.helpers.clips import scene_batches
from agent.helpers.parallel import run_parallel
from agent.helpers.prompt_repair import prompt_problems
from agent.llm import OpenAILLM
from agent.prompts import (
    REVIEW_CATEGORIES,
    REVIEW_CHECKLIST,
    REVIEW_SEVERITIES,
    reviewer_request,
)
from agent.retry import Reply, ask_until_valid
from agent.state import Clip, Node, PipelineState, StateUpdate

log = logging.getLogger("agent")

# {"verdict", "hallucination_detected", "missing_details_count", "summary", "issues",
#  "checklist_scores", "checks", ...}
Review = dict[str, Any]

VERDICTS = ("PASS", "FAIL")
NOT_REVIEWED = "NOT REVIEWED"


def make_review_prompts(llm: OpenAILLM) -> Node:
    def review_prompts(state: PipelineState) -> StateUpdate:
        clips = state["clips"]
        clip_ids = [clip["id"] for clip in clips]
        progress = ProgressFile(
            config.PROMPT_REVIEWS_JSON, state["pdf_path"], key="clips", order=clip_ids
        )
        # Changing the skill or the reviewer's instructions invalidates saved reviews.
        instructions = fingerprint(llm.system_prompt)
        input_keys = {clip["id"]: _input_key(clip, instructions) for clip in clips}
        reviews: dict[str, Review] = {}

        # 1. Reuse saved reviews of unchanged prompts.
        todo: list[Clip] = []
        for clip in clips:
            entry = progress.saved(clip["id"])
            # A clip the reviewer gave no usable review is asked for again.
            if (
                entry
                and entry.get("input") == input_keys[clip["id"]]
                and entry.get("verdict") in VERDICTS
            ):
                progress.keep(clip["id"], entry)
                reviews[clip["id"]] = entry
            else:
                todo.append(clip)
        if len(todo) < len(clips):
            log.info(
                "Reviewer: reused %d saved review(s) from %s",
                len(clips) - len(todo),
                config.PROMPT_REVIEWS_JSON.name,
            )

        # 2. Ask the LLM for the rest, a batch of one scene's clips per call.
        #    The batches run at the same time; each is saved as soon as it is done.
        batches = scene_batches(todo, config.REVIEWER_CLIPS_PER_CALL)

        def review(batch: list[Clip]) -> tuple[Reply, list[str]]:
            ids = [clip["id"] for clip in batch]
            log.info(
                "Reviewer: call %d/%d, %s (%s)",
                batches.index(batch) + 1,
                len(batches),
                ", ".join(ids),
                batch[0]["scene"],
            )
            return ask_until_valid(
                llm,
                reviewer_request(batch, config.STYLE_LINE),
                find_problems=partial(_review_problems, clip_ids=ids),
            )

        for batch, (reply, problems) in run_parallel(review, batches):
            returned = reply.get("reviews") if isinstance(reply.get("reviews"), dict) else {}
            for clip in batch:
                review = _review_entry(returned.get(clip["id"]), clip)
                if problems:
                    review["reply_problems"] = problems
                review["input"] = input_keys[clip["id"]]
                progress.add(clip["id"], review)
                reviews[clip["id"]] = review

        ordered = {clip["id"]: reviews[clip["id"]] for clip in clips}
        _log_summary(ordered)
        return {"reviews": ordered, "warnings": _warnings(ordered)}

    return review_prompts


# --- The reply ---------------------------------------------------------------


def _review_problems(reply: Reply, clip_ids: list[str]) -> list[str]:
    """What is missing or malformed in the reviewer's reply (the skill's output contract)."""
    reviews = reply.get("reviews")
    if not isinstance(reviews, dict):
        return ['the reply has no "reviews" object']

    problems = []
    for clip_id in clip_ids:
        review = reviews.get(clip_id)
        if not isinstance(review, dict):
            problems.append(f"{clip_id}: no review was returned")
            continue
        if review.get("verdict") not in VERDICTS:
            problems.append(f'{clip_id}: "verdict" must be "PASS" or "FAIL"')
        if not isinstance(review.get("hallucination_detected"), bool):
            problems.append(f'{clip_id}: "hallucination_detected" must be true or false')
        if not isinstance(review.get("checklist_scores"), dict):
            problems.append(f'{clip_id}: "checklist_scores" must be an object')
        issues = review.get("issues")
        if not isinstance(issues, list):
            problems.append(f'{clip_id}: "issues" must be a list')
            continue
        for number, issue in enumerate(issues, start=1):
            if not isinstance(issue, dict):
                problems.append(f"{clip_id}: issue {number} is not an object")
            elif issue.get("severity") not in REVIEW_SEVERITIES:
                allowed = ", ".join(REVIEW_SEVERITIES)
                problems.append(f"{clip_id}: issue {number} severity must be one of {allowed}")
            elif issue.get("category") not in REVIEW_CATEGORIES:
                allowed = ", ".join(REVIEW_CATEGORIES)
                problems.append(f"{clip_id}: issue {number} category must be one of {allowed}")
            elif not str(issue.get("fix_directive", "")).strip():
                problems.append(f"{clip_id}: issue {number} has no fix_directive")
    return problems


def _review_entry(returned: Any, clip: Clip) -> Review:
    """The saved review of one clip: the reviewer's contract plus the code checks."""
    review = returned if isinstance(returned, dict) else {}
    issues = [
        issue
        for issue in review.get("issues") or []
        if isinstance(issue, dict) and issue.get("severity") in REVIEW_SEVERITIES
    ]
    hallucination = review.get("hallucination_detected")
    hallucination = hallucination if isinstance(hallucination, bool) else None
    scores = review.get("checklist_scores")
    checklist = (
        {name: scores.get(name) for name in REVIEW_CHECKLIST if isinstance(scores.get(name), bool)}
        if isinstance(scores, dict)
        else {}
    )
    missing = review.get("missing_details_count")
    checks = prompt_problems(clip["prompt"], clip)
    entry: Review = {
        "scene": clip["scene"],
        "verdict": _verdict(review.get("verdict"), hallucination, issues, checks),
        "hallucination_detected": hallucination,
        "missing_details_count": missing if isinstance(missing, int) else None,
        "summary": str(review.get("summary", "")).strip(),
        "issues": issues,
        "checklist_scores": checklist,
        "checks": checks,
    }
    if review.get("verdict") in VERDICTS and review["verdict"] != entry["verdict"]:
        entry["reviewer_verdict"] = review["verdict"]  # overruled by the Strictness rule
    return entry


def _verdict(
    said: Any, hallucination: bool | None, issues: list[dict[str, Any]], checks: list[str]
) -> str:
    """The skill's Strictness rule: PASS only with no hallucination, no CRITICAL or
    MAJOR issue and clean code checks; FAIL otherwise."""
    if said not in VERDICTS or hallucination is None:
        return NOT_REVIEWED
    serious = any(issue["severity"] in ("CRITICAL", "MAJOR") for issue in issues)
    passed = said == "PASS" and not hallucination and not serious and not checks
    return "PASS" if passed else "FAIL"


def _input_key(clip: Clip, instructions: str) -> str:
    """A fingerprint of everything the review is based on."""
    return fingerprint(
        {
            "prompt": clip["prompt"],
            "references": clip["references"],
            "shot_details": clip["shot_details"],
            "style": config.STYLE_LINE,
            "instructions": instructions,
        }
    )


# --- Reporting ---------------------------------------------------------------


def _warnings(reviews: dict[str, Review]) -> list[str]:
    warnings = []
    for clip_id, review in reviews.items():
        if review["verdict"] == "PASS":
            continue
        counts = [
            f"{n} {severity.lower()}"
            for severity in REVIEW_SEVERITIES
            if (n := sum(1 for issue in review["issues"] if issue["severity"] == severity))
        ]
        details = ", ".join(
            counts
            + (["hallucination"] if review["hallucination_detected"] else [])
            + ([f"{len(review['checks'])} failed check(s)"] if review["checks"] else [])
        )
        warnings.append(
            f"review {clip_id}: {review['verdict']} ({details or 'no usable review'})"
            f" - see {config.PROMPT_REVIEWS_JSON.name}"
        )
    return warnings


def _log_summary(reviews: dict[str, Review]) -> None:
    verdicts = [r["verdict"] for r in reviews.values()]
    hallucinations = sum(1 for r in reviews.values() if r["hallucination_detected"])
    log.info(
        "Reviewed %d prompt(s): %d PASS, %d FAIL, %d with hallucinations%s -> %s",
        len(reviews),
        verdicts.count("PASS"),
        verdicts.count("FAIL"),
        hallucinations,
        f", {verdicts.count(NOT_REVIEWED)} not reviewed" if NOT_REVIEWED in verdicts else "",
        config.PROMPT_REVIEWS_JSON,
    )
