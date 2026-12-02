# Modular Multi-Shot Animation Prompt Engineering Skills (`SKILLS.md`)

This document defines the complete, non-proprietary prompt engineering specification and validation rules for multi-shot 3D animated video generation. It bridges compact JSON orchestration with high-precision production prompt blocks—eliminating token waste while enforcing strict visual, spatial, physical, and audio credibility.

## Core Architecture: 14-Section Benchmark Blueprint

Every compiled multi-shot prompt (and its backing JSON schema) must follow the exact 14-section structure below, separating **invariant static identities** from **timestamped per-shot choreography**:

1. `SCENE CONTEXT`

2. `ACTIVE REFERENCES`

3. `LOCATION MAP`

4. `FIRST FRAME / BLOCKING`

5. `FORMAT MODE`

6. `SHOTS`&nbsp;  
7. `OPTICS`

8. `CAMERA`

9. `PERFORMANCE`

10. `PHYSICS`

11. `LIGHTING`

12. `COLOR GRADE`

13. `AUDIO`

14. `STYLE` \+ `OUTPUT SETTINGS` \+ `POSITIVE LOCKS` \+ `NEGATIVE / AVOID`

## Skill 01: `SCENE CONTEXT` — Narrative Completeness & Fixed Screen Geography

* **Rule:** Never summarize a scene with two vague action lines. Write a complete narrative paragraph establishing time of day, setting, character ages, core dramatic beat, and spatial layout.

* **Mandatory Screen Geography Block:** Immediately follow the narrative paragraph with an explicit `Screen geography, fixed for all [N] shots:` bullet list locking camera orientation and left-to-right placement of every landmark and character.

* **Example Pattern:**

  > Early morning in a small ancient hillside village. Seven-year-old Miri runs down the main dirt lane hugging a small cloth bundle, with her young fox friend Nim bounding beside her... Screen geography, fixed for all 8 shots:

  * Courtyard and oven are frame-left; lane rises frame-right; low curved limestone wall crosses the foreground.

  * Ima is always frame-left; Miri is frame-centre to centre-right; Nim is frame-right of Miri.

## Skill 02: `ACTIVE REFERENCES` — Static Visual & Vocal Anatomy (Zero Scene Verbs)

* **Rule:** Describe **what entities look and sound like permanently**, never *what they are doing in the current clip*. Move voice persona specs here to eliminate cross-clip token repetition.

* **Mandatory Entity Anatomy:**

  * **Environment References:** Full zone-by-zone architectural and prop inventory (`Frame-left:`, `Foreground:`, `Frame-right:`, `Background:`) ending with `"The location 100% matches the reference."`

  * **Human Characters:** Exact age, build, skin tone, facial features, hair, full layer-by-layer wardrobe (tunic, over-dress, sash, pendant, footwear), and `Voice:` timbre/cadence. End with `"She/He 100% matches the reference."`

  * **Animal Characters:** Exact species and gender (*young male fox*), relative height (*child-sized / waist-height*), complete fur color map (*golden-orange fur, cream chest/cheeks/muzzle, oversized upright ears with dark-brown tips and cream insides, dark-brown lower legs, bushy tail with cream-white tip*), eye/brow/nose details, `"He wears no clothing"`, and `Voice:` profile. End with `"He 100% matches the reference."`

  * **Prop References:** Exact material, color, dimensions relative to character hands, and internal item count/geometry (e.g., three small round domed golden honey-date cakes arranged in a tight triangle with glossy amber honey glaze and a single dark date on top).

## Skill 03: `LOCATION MAP` — Depth-Layer Layout Separated from Movement

* **Rule:** Separate static set dressing from character travel paths.

* **Mandatory Structure:**

  * `Foreground:` Tactile ground elements, low walls, scatter, and foreground props.

  * `Midground:` Zone-by-zone structures (`frame-left`, `centre-right`, `frame-right`) and static anchors.

  * `Background:` Distant terrain, rooflines, foliage, smoke wisps, and sky.

  * `Movement path:` Explicit travel vector (e.g., characters enter from upper lane background, run toward camera, and veer frame-left to stop beside the low wall) plus locked sun direction.

## Skill 04: `FIRST FRAME / BLOCKING` — Frame-One Readiness & Error-Isolated Chaining

* **Rule:** Frame 1 (`0.0s`) must immediately display active subjects, key props, and ongoing micro-motion (`Every figure is already moving in the first frame`). Never open character clips on blank frames or delayed entrances.

* **Chained-Clip Rule:** When chaining `clip[n]` from `clip[n-1]`'s end frame, anchor Frame 1 to the continuity frame **and** bind all canonical entity reference IDs so minor artifacts do not compound across clips.

## Skill 05: `FORMAT MODE` — Exact Total Runtime & Cut Discipline

* **Rule:** State the exact shot count, total runtime to one decimal place, and strict anti-autonomous-cut guardrail.

* **Mandatory Phrasing:**

  > `Timed multishot of [N] shots and [XX.X] seconds. Cuts happen only at the stated points, and the camera does not cut on its own.`

* **Cut Markers:** Separate every shot explicitly with `X.Xs HARD CUT`, `X.Xs INSERT CUT`, or `X.Xs REVERSE CUT`.

## Skill 06: `SHOTS` — Camera Speeds, Exact Dialogue Timestamps, Silent-Beat Life & Tail Holds

* **Rule:** Decompose multi-line exchanges into atomic 2.0s–5.0s shots (up to 6.0s–8.0s only for continuous physical choreography). Never cram 4–5 rapid dialogue lines into a single uncut shot.

* **Mandatory Shot Elements:**

  1. **Header:** `0.0s to 5.0s — SHOT 1 · [SHORT TITLE]`

  2. **Creative Framing, Elevation, FOV & Speed:** Explicit shot angle/composition type (e.g., *low companion-height heroic/comic angle*, *over-the-shoulder*, *high adult-to-child angle*, *tight expression close-up*, *macro prop insert*), camera height in meters, `FOV`, focus depth, quantified camera speed in `km/h` (`0.3 km/h`, `2 km/h`, `3 km/h`, `6 km/h`, `9 km/h`), and `"with no drift mid-segment"`.

  3. **Timestamped Dialogue:** Exact second offset, speaker name, parenthetical delivery cue, and verbatim line: `8.6s — NIM (eager, sniffing at the bundle): "Is it bread?"`

  4. **Living Non-Dialogue Beats ("No-Still-Frame Rule"):** Whenever a shot or sub-interval (`>= 1.0s`) has **no spoken dialogue**, specify **both** foreground character micro-acting and continuous background  like dynamic motion or ambient motion living-world motion so the video never looks like a frozen still frame.  
  5. **Mandatory `TAIL HOLD` (Alive, Never Frozen):** End the final shot with an explicit continuous hold window (`29.0s to 30.0s — TAIL HOLD (same shot, continuous)`) specifying `"no new dialogue"` and `"no major blocking change"`, while explicitly preserving subtle living motion (breathing, eye catch-light shifts, ear/nose settle, background hens pecking/goat chewing, drifting dust motes).

### Two-Stage Silent-Beat & Hold Discipline

Never leave a silent window (`>= 1.0s` without dialogue) as an empty pause, and never ask for large new actions during the final `1.0s` cut buffer. Split silent moments into two stages:

1. **Active Silent Beat (Before the Final `1.0s`):** Script a readable, character-motivated physical action (e.g., a child tilting their head sideways in quiet skepticism, shifting weight onto one hip, or a small companion striking a deadpan comic-heroic posture—chest puffed, chin lifted, one paw raised, or a slow sideways eye-check).

2. **Living Settle (`TAIL HOLD` — Final `1.0s`):** The active beat must **complete and land** before the final second begins. During the final `1.0s`, hold that landed pose steady with living micro-motion only (natural blinks, breathing, ear/tail settle, and continuous background life) like dynamic motion or ambient motion so the frame feels alive while giving the editor a clean cut point.

## Skill 07: `OPTICS` — Creative Angle Variety, Shot-by-Shot FOV Roster & Prime Lock

* **Creative Angle & Lens Variety Rule (No Consecutive `47°` Eye-Level Monotony):**

  * Never default consecutive shots in a multi-shot clip to a flat `47°` eye-level medium shot when an emotional, comic, or spatial shift occurs. Pair camera elevation, angle geometry, and focal length to the character's point of view:

    * **Low Creature / Heroic-Comic Angle (`0.30 m–0.45 m` looking slightly up, `63°` or `29°` FOV):** Use for Nim's deadpan proclamations, belly pats, nose twitches, paw-to-chest gasps, or Tav's seated perspective beside his broken toy cart.

    * **High Adult-to-Child Angle (`1.35 m–1.55 m` looking down, `29°` or `47°` FOV):** Use from Ima's standing eye height onto Miri or from Miri's standing height onto seated Tav to emphasize scale and vulnerability.

    * **Over-the-Shoulder (`OTS`) & Reverse OTS (`29°` or `47°` FOV):** Use during bargaining, hiding props behind the back, or quiet refusal exchanges to heighten conversational tension while keeping both parties spatially anchored.

    * **Tight Expression Close-Up (`18°–29°` FOV, shallow DOF):** Use on silent reaction beats (Miri's glistening eyes and swallow, Nim's slow door-hinge head turn and narrowing eyes) so subtle facial acting reads clearly.

    * **Macro / Long-Tele Insert & POV (`12°–29°` FOV):** Use for tactile prop details (hands gripping cloth, three honey-date cakes, thought vignette) or a compressed `12°` over-the-shoulder glance back down the lane.

* **Full Prime Lens Roster:**

  * `84°`: Extreme wide / rooftop crane establishing (deep focus).

  * `63°`: Wide / dynamic running lane / low-angle comic tableau.

  * `47°`: Standard normal (dialogue medium shots, OTS pairs, profile two-shots, frontal title cards).

  * `29°`: Short telephoto (shallow-focus close-ups, OTS reactions, thought vignettes).

  * `18°`: Tight expression close-up (very shallow focus for gasps or unspoken emotion).

  * `12°`: Macro top-down prop insert or compressed long-telephoto POV.

* **Mandatory Closing Clause:**

  > `Each shot is a clean rectilinear prime with no drift mid-segment and natural motion blur on the running shots.`

## Skill 08: `CAMERA` — Operator Axis, Exact Heights & Tonal Highlight Roll-Off

* **Rule:** Always include a dedicated `CAMERA` section defining:

  1. **Operator Side Rule:** Keep camera on the shadow side of the lane / one side of the line of action so left-to-right screen geography never flips.

  2. **Exact Camera Heights & Angles:** Specify height and angle per shot (`rooftop crane ~30° down`, `adult standing eye height ~1.5 m looking down`, `child eye level ~1.0–1.1 m`, `kneeling shared eye level`, `low creature/ground height ~0.30–0.45 m looking slightly up`, `top-down insert`).

  3. **Motion & Tonal Roll-Off:** Confirm moves are smooth and character-motivated, ending with `"The tonal look is soft, with gentle highlight roll-off on the sunlit clay."`

## Skill 09: `PERFORMANCE` — Living Silent-Beat Micro-Acting, Eye-Lines & Secondary Motion

* **Rule:** Replace vague emotional labels with observable physical acting, eye-line targets, anticipation beats, and continuous background life so silent intervals never appear lifeless.

* **Mandatory Components:**

  * **Secondary Motion:** Hair bounce, ear flop, tail follow-through, shawl fringe sway, frayed tunic movement.

  * **Exact Eye-Lines & Living Eyes:** Explicit look-at sequences per character plus warm specular catch-lights matching the key sun direction.

  * **Comic & Emotional Timing:** Precede dialogue lines with a `0.2s–1.4s` physical anticipation beat.

### Silent-Beat Storytelling & Living Background ("No-Still-Frame Rule")

Whenever a shot or beat contains no spoken dialogue (`>= 1.0s`), keep the video engaging and alive by pairing two layers of restrained motion:

* **Foreground Silent Micro-Acting (Expressive & Comic-Heroic):** Assign at least one clear, in-character silent beat—such as a sideways head tilt, a subtle brow raise, a weight shift, a protective hand adjustment, or a deadpan comic-heroic pose (small companion sitting upright, puffing its chest, or nodding gravely). Keep it grounded in character logic rather than exaggerated cartoon mugging.

* **Continuous Staggered Background Life:** Include at least one subtle, non-distracting background world action already established in the scene (e.g., two background birds/hens pecking scattered grain, livestock chewing and flicking ears, distant villagers shifting baskets, or woodsmoke curling) so the frame never freezes like a still photograph.

## Skill 10: `PHYSICS` — Settling Timings, Micro-Details & Contact Shadows

* **Rule:** Specify measurable settling times, surface textures, environmental particles, and ground contact shadows.

* **Mandatory Components:**

  * **Dust & Impact Settling:** Sandals kick up small puffs of ochre dust that **settle within 1 second**; animal paws leave light prints in dust and fur ripples on each landing.

  * **Prop & Material Physics:** Cloth bundle swings with real weight; honey glaze is thick and glossy; wicker basket has weight and folded linen holds its shape; parchment flexes and settles flat.

  * **Environmental Micro-Motion:** Oven embers flicker, steam rises off fresh bread, straw motes drift slowly through sunbeams, and woodsmoke rises gently and leans slightly frame-left.

  * **Grounding:** `"Every figure casts a soft contact shadow on the packed earth."`

## Skill 11: `LIGHTING` — Kelvin Lock, Zone-Scoped Thresholds, Haze % & Visibility Distance

* **Rule:** Lock exact color temperature, sun direction, practical lights, atmospheric haze percentage, and depth visibility across exterior sunlit shots in a scene.

* **Mandatory Parameters:**

  * **Key Light:** `Warm early-morning sun from high frame-right at 4200K, kept identical across all exterior shots.`

  * **Zone-Scoped Lighting & Threshold Transition Rule:** When a subject transitions between a **low-light interior enclosure** (such as a doorway, covered passage, or shaded interior) and an exterior lit zone, never force a single uniform Kelvin temperature across both zones. Define two distinct light zones—**(a) Interior Shadow Zone** (low-key ambient occlusion, local bounce, or dim practical fill) and **(b) Exterior Key-Lit Zone** (locked to the scene's target Kelvin, e.g., `4200K`–`4300K`, and directional sun axis)—and describe the **threshold transition beat** (rim light catching hair/shoulders at the boundary before full exposure wraps onto the subject).

  * **Fill & Practicals:** Soft warm bounce off pale clay walls, soft-edged shadows across the lane, warm practical ember glow from the clay oven mouth on frame-left.

  * **Haze & Depth Visibility:** `Dry morning haze holds at 15% density with faint flour dust visible at 10 meters depth` (rising to `25%` in compressed `12°` long-tele POVs).

## Skill 12: `COLOR GRADE` — Material-Driven Palette & Focal Highlight Hierarchy

* **Rule:** Always include a dedicated `COLOR GRADE` section anchoring colors to physical materials rather than generic filters:

  * **Warm Earth Base:** Pale tan and rose-beige sun-baked clay walls, warm ochre packed lane, creamy sand limestone wall.

  * **Cool Accent Anchor:** Name the single cool contrast color tying subjects against warm earth (e.g., Miri's dusty indigo over-dress and Ima's dusty-blue shawl).

  * **Brightest Focal Highlight:** Explicitly designate the highest-luminance golden focal point whenever visible (e.g., golden-orange fur and the three golden honey-date cakes).

  * **Contrast Profile:** `"The grade is warm and painterly with soft contrast."`

## Skill 13: `AUDIO` — Ambient Bed, Timestamped SFX/Score Toggle & Lip-Sync Lock

* **Rule:** Structure audio into three synchronized layers without duplicating voice biographies inside every clip:

  1. **Ambient Bed Throughout:** Continuous environmental soundscape (goat bleating and nosing straw, hens pecking softly, clay oven crackling, low distant adult chatter, bread handling, sandals on packed earth, baskets rustling), with explicit `%` dips during intimate moments (`softens to 50%` or `dips to near silence`).

  2. **Timestamped SFX & Optional Score Stem Mode:** Exact second marks for every sound effect (`0.5s`, `16.5s`, `22.3s`). Support a pipeline toggle (`include_score_cues: true | false`): when `true`, include subtle timed musical stings/swells; when `false` (post-production stem mode), emit `"no background music"` while keeping rich timestamped foley and ambience.

  3. **Strict Lip-Sync & Speaker Lock:**

     > `Dialogue is spoken only by the speaker named at each timestamp, with the speaker's lips moving in sync with their line.`

## Skill 14: `STYLE`, `OUTPUT SETTINGS`, `POSITIVE LOCKS` & `NEGATIVE / AVOID`

* **`STYLE`:** Specify high-end 3D stylized animated feature aesthetic with soft rounded forms, tactile material list (`clay, stone, reed, linen, fur and wood textures`), global illumination, cinematic depth of field, and warm painterly finish.

* **`OUTPUT SETTINGS`:** Mandatory technical delivery line:

  > `16:9, 4K, 24 fps, real-time speed in every shot, [XX.X] seconds total.`

* **`POSITIVE LOCKS` (8-Point Mandatory Checklist):**

  1. **Location Identity Lock:** Village/environment is identical to `[ref_id]` in every shot, with fixed landmark positions.

  2. **Human Wardrobe Lock:** Full list of tunic, over-dress, border, sash, pendant, headscarf/apron, and laced sandals in every shot.

  3. **Animal Anatomy Lock:** Natural unclothed fox with exact fur colors, dark ear tips, dark lower legs, and cream tail tip.

  4. **Prop State & Count Lock:** Exact bundle/basket state (`open` vs. `folded shut` vs. `covered in linen`) and exact count (`three round golden honey-date cakes` or `three-wheeled hand-held toy cart with one wheel off`).

  5. **Zone-Scoped Kelvin Lock:** Exterior sunlit zones stay locked to `[XXXX]K` from `[sun_direction]` across all exterior shots, while low-light interior enclosures preserve natural shadow depth and threshold rim-light transitions.

  6. **Screen Direction Lock:** Explicit movement and left-to-right placement lock across cuts.

  7. **Living Frame & Creative Angle Lock:** Shots vary camera elevation/angle purposefully for emotional and comic beats, and all silent beats and tail holds preserve subtle character micro-acting and staggered background life (never a frozen statue frame).

  8. **Speaker Attribution Lock:** `Each line is spoken only by the named character.`

* **`NEGATIVE / AVOID`:** Explicit blocklist covering autonomous cuts, mid-segment drift, repetitive flat framing, frozen statue holds, duplicate characters, unscripted props/cakes, period anachronisms, modern objects, 2D flat/anime/photoreal drift, harsh noon light, blown highlights, subtitles, logos, and watermarks.

## Credibility & Quality Linter (Pre-Generation Validation Checklist)

Run these automated checks on every compiled prompt/JSON before rendering:

* \[ \] **No-Still-Frame Check:** Every shot containing a non-dialogue gap `>= 1.0s` specifies both a foreground `silent_beat_action` (e.g., sideways head tilt, weight shift, or deadpan comic-heroic posture) and a subtle `background_life_action` (e.g., background animals or villagers moving).

* \[ \] **Two-Stage Tail-Hold Check:** Any active silent beat or comic-heroic pose finishes landing *before* the final `1.0s` `TAIL HOLD`, leaving only living micro-motion (blinks, breathing, settle, ambient background life) in the final second.

* \[ \] **Creative Angle Check:** Consecutive shots vary elevation/FOV purposefully rather than repeating flat `47°` eye-level medium framing across emotional or comic shifts.

* \[ \] **Zone-Scoped Lighting Check:** Exterior shots lock to the scene's target Kelvin (`4200K`–`4300K`) and sun axis, while low-light interior enclosures preserve shadow depth and threshold rim-light transitions.

* \[ \] **Prop State & Speaker Parity Check:** All prop visibility states (open vs. closed bundle, hidden cakes, loose cart wheel) match across cuts, and every dialogue line has an exact timestamp and named speaker.