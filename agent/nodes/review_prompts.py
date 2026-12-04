"""Node 8 (LLM, skills: prompt-reviewer, enhancer-prompt): final prompts
-> data/prompt_reviews.json.

A read-only review of every clip's final prompt: the enhanced prompt saved in
data/enhanced_prompts.json, or the director prompt when the enhancer kept it.
The reviewer scores each prompt from 1 to 10 and lists its issues, each with
the words it is about and a concrete fix. Prompts are never changed.

- One call reviews up to REVIEWER_CLIPS_PER_CALL clips of the same scene.
- A clip passes with a score of REVIEW_PASS_SCORE or more and no major issue;
  every other clip is listed in the warnings at the end of the run.
- The code checks (verbatim dialogue, the clip's own @Image tags) are run again
  and saved with each review, so the file shows both.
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
from agent.prompts import reviewer_request
from agent.retry import Reply, ask_until_valid
from agent.state import Clip, Node, PipelineState, StateUpdate

log = logging.getLogger("agent")

Review = dict[str, Any]  # {"score", "verdict", "strengths", "issues", "summary", "checks"}

SEVERITIES = ("major", "minor")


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
            # A clip the reviewer left unscored is asked for again.
            if entry and entry.get("input") == input_keys[clip["id"]] and entry.get("score"):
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
    """What is missing or malformed in the reviewer's reply."""
    reviews = reply.get("reviews")
    if not isinstance(reviews, dict):
        return ['the reply has no "reviews" object']

    problems = []
    for clip_id in clip_ids:
        review = reviews.get(clip_id)
        if not isinstance(review, dict):
            problems.append(f"{clip_id}: no review was returned")
            continue
        score = review.get("score")
        if not isinstance(score, int) or isinstance(score, bool) or not 1 <= score <= 10:
            problems.append(f"{clip_id}: score must be a whole number from 1 to 10")
        issues = review.get("issues")
        if not isinstance(issues, list):
            problems.append(f'{clip_id}: "issues" must be a list')
            continue
        for number, issue in enumerate(issues, start=1):
            if not isinstance(issue, dict):
                problems.append(f"{clip_id}: issue {number} is not an object")
            elif issue.get("severity") not in SEVERITIES:
                problems.append(f'{clip_id}: issue {number} severity must be "major" or "minor"')
            elif not str(issue.get("problem", "")).strip():
                problems.append(f"{clip_id}: issue {number} has no problem text")
    return problems


def _review_entry(returned: Any, clip: Clip) -> Review:
    """The saved review of one clip: the reviewer's verdict plus the code checks."""
    review = returned if isinstance(returned, dict) else {}
    score = review.get("score")
    score = score if isinstance(score, int) and not isinstance(score, bool) else None
    issues = [
        issue
        for issue in review.get("issues") or []
        if isinstance(issue, dict) and issue.get("severity") in SEVERITIES
    ]
    checks = prompt_problems(clip["prompt"], clip)
    return {
        "scene": clip["scene"],
        "score": score,
        "verdict": _verdict(score, issues, checks),
        "summary": str(review.get("summary", "")).strip(),
        "strengths": [str(s) for s in review.get("strengths") or []],
        "issues": issues,
        "checks": checks,
        "prompt": clip["prompt"],
    }


def _verdict(score: int | None, issues: list[dict[str, Any]], checks: list[str]) -> str:
    """ "pass" with a good score, no major issue and clean code checks; else "revise"."""
    if score is None:
        return "not reviewed"
    major = any(issue["severity"] == "major" for issue in issues)
    return "pass" if score >= config.REVIEW_PASS_SCORE and not major and not checks else "revise"


def _input_key(clip: Clip, instructions: str) -> str:
    """A fingerprint of everything the review is based on."""
    return fingerprint(
        {
            "prompt": clip["prompt"],
            "references": clip["references"],
            "shot_details": clip["shot_details"],
            "style": config.STYLE_LINE,
            "pass_score": config.REVIEW_PASS_SCORE,
            "instructions": instructions,
        }
    )


# --- Reporting ---------------------------------------------------------------


def _warnings(reviews: dict[str, Review]) -> list[str]:
    warnings = []
    for clip_id, review in reviews.items():
        if review["verdict"] == "pass":
            continue
        major = sum(1 for issue in review["issues"] if issue["severity"] == "major")
        score = f"{review['score']}/10" if review["score"] is not None else "no score"
        warnings.append(
            f"review {clip_id}: {review['verdict']} ({score}, {major} major issue(s), "
            f"{len(review['checks'])} failed check(s)) - see {config.PROMPT_REVIEWS_JSON.name}"
        )
    return warnings


def _log_summary(reviews: dict[str, Review]) -> None:
    scores = [r["score"] for r in reviews.values() if r["score"] is not None]
    passed = sum(1 for r in reviews.values() if r["verdict"] == "pass")
    average = f", average score {sum(scores) / len(scores):.1f}/10" if scores else ""
    log.info(
        "Reviewed %d prompt(s): %d pass, %d to revise%s -> %s",
        len(reviews),
        passed,
        len(reviews) - passed,
        average,
        config.PROMPT_REVIEWS_JSON,
    )
