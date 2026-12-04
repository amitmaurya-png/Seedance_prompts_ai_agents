"""Node 5 (LLM, skill: stylized-3d-film-director): breakdown -> clips.

For each scene, the LLM groups its shots into clips (1-4 shots, 4-15 s each).
Code then repairs the durations and adds the fixed fields (agent/helpers/clips.py).

Every scene's result is saved to data/clip_plans.json as soon as it's done. A
later run reuses a saved scene when its breakdown is unchanged and the plan
still passes the checks, so only new or failed scenes cost an LLM call.
"""

import logging
from functools import partial
from typing import Any

from agent import config
from agent.helpers.checkpoints import ProgressFile, fingerprint
from agent.helpers.clips import MAX_SECONDS, MAX_SHOTS, MIN_SECONDS, finish_clip, repair_durations
from agent.helpers.parallel import run_parallel
from agent.helpers.seedance_request import read_url_file
from agent.helpers.verbatim import check_verbatim, shot_pieces
from agent.llm import OpenAILLM
from agent.prompts import plan_request
from agent.retry import Reply, ask_until_valid
from agent.state import Clip, Node, PipelineState, Scene, StateUpdate

log = logging.getLogger("agent")


def make_plan_clips(llm: OpenAILLM) -> Node:
    def plan_clips(state: PipelineState) -> StateUpdate:
        image_names = sorted(read_url_file(config.IMAGE_URLS))
        progress = ProgressFile(config.CLIP_PLANS_JSON, state["pdf_path"], key="scenes")
        scenes = state["breakdown"]["scenes"]
        clips: list[Clip] = []
        warnings: list[str] = []
        reused = 0

        # 1. The plans: reuse the saved ones that still fit; ask the LLM for the
        #    rest, all at the same time.
        plans: dict[int, tuple[Reply, list[str], bool]] = {}  # number -> (plan, problems, saved)
        todo: list[Scene] = []
        for scene in scenes:
            saved = progress.saved(str(scene["number"]))
            plan = _saved_plan(saved, scene, fingerprint(scene["shots"]))
            if plan is None:
                todo.append(scene)
            else:
                plans[scene["number"]] = (plan, [], True)
                reused += 1

        def ask(scene: Scene) -> tuple[Reply, list[str]]:
            log.info("Clips: scene %d %s", scene["number"], scene["heading"])
            return ask_until_valid(
                llm,
                plan_request(scene, image_names),
                find_problems=partial(_plan_problems, scene=scene),
                repair=repair_durations,
            )

        # Clips are numbered across the whole skit, so scene 2's clips can only be
        # finished once scene 1's are. As each call returns, every scene whose
        # earlier scenes are all done is finished and saved, in order.
        finished = 0
        for scene, (plan, problems) in run_parallel(ask, todo):
            plans[scene["number"]] = (plan, problems, False)
            while finished < len(scenes) and scenes[finished]["number"] in plans:
                clips += _finish_and_save(scenes[finished], plans, clips, progress, warnings)
                finished += 1
        for scene in scenes[finished:]:  # only saved plans left
            clips += _finish_and_save(scene, plans, clips, progress, warnings)

        if reused:
            log.info("Clips: reused %d saved scene(s) from %s", reused, config.CLIP_PLANS_JSON.name)
        return {"clips": clips, "warnings": warnings}

    return plan_clips


def _finish_and_save(
    scene: Scene,
    plans: dict[int, tuple[Reply, list[str], bool]],
    clips: list[Clip],
    progress: ProgressFile,
    warnings: list[str],
) -> list[Clip]:
    """The scene's full clips, numbered after `clips` (the earlier scenes' clips).

    Its plan goes to the checkpoint: written now if new; a reused one is already
    in the file. Its problems are added to `warnings`.
    """
    plan, problems, was_saved = plans[scene["number"]]
    warnings += [f"clips scene {scene['number']}: {p}" for p in problems]
    scene_clips = _finish_scene(
        plan,
        scene,
        first_number=len(clips) + 1,
        previous_id=clips[-1]["id"] if clips else None,
    )
    entry = {
        "heading": scene["heading"],
        "shots_hash": fingerprint(scene["shots"]),
        "problems": problems,
        "reply": plan,  # the LLM's plan, durations repaired
        "clips": scene_clips,  # the same clips after finish_clip
    }
    if was_saved:
        progress.keep(str(scene["number"]), entry)
    else:
        progress.add(str(scene["number"]), entry)
    return scene_clips


def _finish_scene(
    plan: Reply, scene: Scene, first_number: int, previous_id: str | None
) -> list[Clip]:
    """The scene's planned clips as full clips; each later clip hands off from the one before."""
    clips: list[Clip] = []
    for index_in_scene, raw in enumerate(plan.get("clips", [])):
        clips.append(
            finish_clip(raw, first_number + index_in_scene, scene, index_in_scene, previous_id)
        )
        previous_id = clips[-1]["id"]
    return clips


# --- Reuse -------------------------------------------------------------------


def _saved_plan(entry: dict[str, Any] | None, scene: Scene, shots_hash: str) -> Reply | None:
    """The saved plan for this scene, if the scene is unchanged and the plan still passes.

    Entries saved before `shots_hash` existed are checked against the breakdown
    instead (the verbatim check catches a changed scene).
    """
    if not entry or entry.get("heading") != scene["heading"] or not entry.get("reply"):
        return None
    if entry.get("shots_hash") not in (None, shots_hash):
        return None
    plan = repair_durations(entry["reply"])
    return None if _plan_problems(plan, scene) else plan


# --- Checks ------------------------------------------------------------------


def _plan_problems(reply: Reply, scene: Scene) -> list[str]:
    """Breakdown text missing from the clips, text changed or added, and size limits."""
    clips = reply.get("clips", [])
    clip_pieces = [p for clip in clips for p in shot_pieces(clip.get("shot_details", []))]
    breakdown_pieces = shot_pieces(scene["shots"])

    problems = [f"missing, {p}" for p in check_verbatim(breakdown_pieces, " ".join(clip_pieces))]
    problems += [
        f"changed or added, {p}" for p in check_verbatim(clip_pieces, " ".join(breakdown_pieces))
    ]

    for clip in clips:
        name = f"clip {clip.get('source')}"
        seconds = clip.get("duration_seconds", 0)
        shots = clip.get("shot_details", [])
        shot_seconds = sum(s.get("seconds", 0) for s in shots)

        if not MIN_SECONDS <= seconds <= MAX_SECONDS:
            problems.append(f"{name} is {seconds}s (must be {MIN_SECONDS}-{MAX_SECONDS})")
        if not 1 <= len(shots) <= MAX_SHOTS:
            problems.append(f"{name} has {len(shots)} shots (must be 1-{MAX_SHOTS})")
        if shot_seconds != seconds:
            problems.append(f"{name}: shots add up to {shot_seconds}s, not {seconds}s")
    return problems
