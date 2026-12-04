# Multi-Shot Prompt Verifier & Anti-Hallucination Agent Skills (`VERIFIER_SKILLS.md`)

This document defines the auditing protocol, hallucination detection rules, and structured output contract for a **Verification Agent**. The agent takes three inputs—(1) the **Reference Generator `SKILLS.md`**, (2) the **Source Scene/Beat Input** (screenplay beat, active entity registry, prop states, and continuity anchor), and (3) the **Generated Prompt**—and determines whether the prompt is **complete, compliant, and hallucination-free** before it is sent to a video generation model.

---

## Core Verification Mandate

The Verifier Agent must **never** rewrite the creative story. Its sole job is to:

1. **Audit Completeness:** Verify that every mandatory section, parameter, and lock from the Reference `SKILLS.md` is present and properly formatted.  
2. **Detect Hallucinations:** Flag any invented characters, off-screen story leaks, unscripted props, contradictory counts/states, lighting/spatial flips, or placeholder leakage.  
3. **Emit Actionable Fix Directives:** Return a deterministic JSON report (`PASS` or `FAIL`) with exact section-level repair instructions so the Generator Agent can self-correct in a closed loop.

---

## Audit Layer 1: 14-Section Structural Completeness Check

Verify that all 14 mandatory sections from the Reference `SKILLS.md` appear in exact order and are non-empty:

1. `SCENE CONTEXT` (complete narrative paragraph \+ `Screen geography, fixed for all [N] shots:` bullet list)  
2. `ACTIVE REFERENCES` (static visual/vocal anatomy only; zero scene-specific action verbs)  
3. `LOCATION MAP` (`Foreground:`, `Midground:`, `Background:`, `Movement path:`, locked key-light direction)  
4. `FIRST FRAME / BLOCKING` (Frame 1 at `0.0s` immediately shows active subjects, key props, and live micro-motion; chained clips bind the continuity opening frame \+ canonical entity IDs)  
5. `FORMAT MODE` (`Timed multishot of [N] shots and [XX.X] seconds. Cuts happen only at the stated points, and the camera does not cut on its own.`)  
6. `SHOTS` (atomic `2.0s–5.0s` shots, explicit cut markers, `km/h` speeds, `"with no drift mid-segment"`, exact dialogue timestamps, silent-beat micro-acting, background life, two-stage `TAIL HOLD`, and 4-part peak emotion breakdowns)  
7. `OPTICS` (shot-by-shot FOV roster, creative angle variety, rectilinear prime closing clause)  
8. `CAMERA` (consistent `180°` operator side, exact heights in meters, smooth motivated motion, highlight roll-off clause)  
9. `PERFORMANCE` (observable physical acting, silent-beat micro-acting, living background, secondary motion, eye-lines \+ catch-lights, `0.2s–1.4s` anticipation beats, `Forbidden readings`)  
10. `PHYSICS` (`1 second` settling timings, prop weight/material physics, environmental micro-motion, `"Every figure casts a soft contact shadow on the ground surface."`)  
11. `LIGHTING` (locked `[XXXX]K` \+ direction, zone-scoped threshold rule if crossing interior/exterior, fill/practicals, haze `%` \+ visibility distance in meters)  
12. `COLOR GRADE` (base environment palette, contrast/accent anchor, brightest focal highlight, painterly soft-contrast closing clause)  
13. `AUDIO` (ambient bed with `%` dips, timestamped SFX, `include_score_cues` toggle compliance, emotional vocal SFX, strict lip-sync & speaker lock)  
14. `STYLE` \+ `OUTPUT SETTINGS` (`16:9, 4K, 24 fps, real-time speed in every shot, [XX.X] seconds total.`) \+ `POSITIVE LOCKS` (all 8 locks) \+ `NEGATIVE / AVOID`

---

## Audit Layer 2: Anti-Hallucination Checks (Critical Failures)

Any violation in this layer triggers an automatic **`FAIL` (`severity: "CRITICAL"`)**:

1. **Off-Screen Character & Backstory Leak Check (Planner-Boundary Violation):**  
   * *Check:* Does the prompt mention characters, past events, or future locations that are **not physically present** in the current clip (e.g., *"Character A remembers Character Z"* or *"will later travel to Location Y"*)?  
   * *Why:* Video models literally render mentioned names and locations on screen.  
2. **Unscripted Prop / Item Count Hallucination:**  
   * *Check:* Does the prompt invent props not in the Source Input, alter item counts (e.g., `3` items becoming `2` or `4`), or expose items that are locked as `hidden` / `closed`?  
3. **Static Reference Contamination (`ACTIVE REFERENCES`):**  
   * *Check:* Does `ACTIVE REFERENCES` contain temporary scene verbs (e.g., *"running"*, *"crying"*, *"holding the newly handed prop"*) instead of permanent anatomy, wardrobe, markings, and voice?  
4. **Template / Cross-Script Bleed Check:**  
   * *Check:* Are there any unresolved template brackets (`[Character A]`, `[XXXX]K`, `[ref_id]`) or leaked names/settings from another script or example?  
5. **Spatial & `180°` Screen-Direction Flip:**  
   * *Check:* Do character left-to-right positions or travel vectors in `SHOTS` contradict `SCENE CONTEXT` (`Screen geography`) or `LOCATION MAP`?  
6. **Runtime & Timestamp Math Mismatch:**  
   * *Check:* Does the sum of all shot durations equal the exact runtime declared in `FORMAT MODE` and `OUTPUT SETTINGS`? Are all dialogue and SFX timestamps strictly inside their parent shot's `[start_s, end_s]` window?  
7. **Autonomous Cut / Drift Contradiction:**  
   * *Check:* Does any shot omit `"with no drift mid-segment"`, omit explicit cut markers (`HARD CUT` / `INSERT CUT` / `REVERSE CUT`) between shots, or introduce unstated angle changes inside a single shot?

---

## Audit Layer 3: Missed-Detail & Quality Regression Checks

Violations in this layer trigger **`FAIL` (`severity: "MAJOR"`)** and must be repaired before generation:

1. **Creative Angle Monotony Check (`Skill 07`):**  
   * Flag if 3 or more consecutive dialogue/reaction shots repeat flat `47°` eye-level medium framing when an emotional, scale, or comic shift occurs.  
2. **No-Still-Frame & Silent-Beat Check (`Skill 06` & `Skill 09`):**  
   * For every silent interval (`>= 1.0s` without dialogue), verify **both** a foreground `silent_beat_action` (e.g., sideways head tilt, weight shift, deadpan posture) **and** a subtle `background_life_action` (ongoing background world motion).  
3. **Two-Stage `TAIL HOLD` Check (`Skill 06`):**  
   * Verify the final `1.0s` of the last shot is marked `TAIL HOLD (same shot, continuous)`, contains `"no new dialogue"`, has the active beat land *before* the final second, and preserves living micro-motion (blinks, breathing, settle, ambient background life) rather than freezing like a statue.  
4. **4-Part Peak Emotion Check (`Skill 06` & `Skill 09`):**  
   * Flag vague one-word emotion labels (e.g., *"Character is excited"*, *"looks sad"*) during major emotional beats. Verify decomposition into **(a) Eyes**, **(b) Facial/Head Features**, **(c) Posture & Limbs**, and **(d) Hold/Release**, plus a `Forbidden readings` guardrail in `PERFORMANCE`.  
5. **Zone-Scoped Lighting & Threshold Check (`Skill 11`):**  
   * If a subject crosses between a **low-light interior enclosure** and an **exterior lit zone**, verify that lighting is split into Interior Shadow Zone, Threshold Rim-Light Beat, and Exterior Locked Kelvin Zone—never forcing one uniform Kelvin across both.  
6. **Audio Toggle & Emotional Vocal SFX Check (`Skill 13`):**  
   * If `include_score_cues == false`, verify `"no background music"` is present and zero musical stings/swells appear.  
   * If a peak physical reaction occurs in `SHOTS`, verify a matching timestamped non-verbal vocal SFX (gasp, exhale, breath catch, sigh, sniff) in `AUDIO`.  
   * Verify the exact lip-sync lock sentence is present and that no unnamed speaker talks.

---

## Mandatory Verifier Output Contract (JSON)

The Verifier Agent must output **only** a valid JSON object matching this schema:

```json
{
  "clip_id": "string",
  "verdict": "PASS | FAIL",
  "hallucination_detected": true,
  "missing_details_count": 0,
  "summary": "1-2 sentence audit summary.",
  "issues": [
    {
      "id": "ERR-01",
      "category": "HALLUCINATION | MISSING_DETAIL | FORMAT_VIOLATION | CONTINUITY_CONFLICT",
      "severity": "CRITICAL | MAJOR | MINOR",
      "skill_ref": "Skill 06",
      "section": "SHOTS",
      "evidence": "Exact quote or timestamp from the generated prompt.",
      "reason": "Why this violates the Reference SKILLS.md or Source Input.",
      "fix_directive": "Exact, minimal instruction telling the Generator Agent how to fix it."
    }
  ],
  "checklist_scores": {
    "structure_14_sections": true,
    "zero_offscreen_leaks": true,
    "prop_state_and_count_exact": true,
    "runtime_and_timestamp_math": true,
    "creative_angle_variety": true,
    "no_still_frame_silent_beats": true,
    "two_stage_tail_hold": true,
    "peak_emotion_4_part": true,
    "zone_scoped_lighting": true,
    "audio_toggle_and_lipsync": true
  }
}
```

---

## Execution Rules for the Verifier Agent

* **Strictness:** Return `"verdict": "PASS"` **only** when `hallucination_detected == false` and there are **zero** `CRITICAL` or `MAJOR` issues.  
* **No Guessing:** If a detail is absent from the Source Input, never tell the Generator Agent to invent new story plot points—only enforce the structural, optical, physical, and continuity rules in the Reference `SKILLS.md`.  
* **Loop Limit:** When integrated into an automated Python pipeline, feed `issues[].fix_directive` back to the Generator Agent for up to `2` self-correction passes before flagging the clip for human review.