---
name: enhancer-prompt
description: "Generalized 14-skill prompt enhancer for Seedance 2.0 multi-shot clips — use to turn a finished clip prompt into a deterministic, frame-accurate production prompt: scene context and fixed screen geography, reference registry, depth-layered location map, first frame, timestamped shots, optics, camera, performance, physics, lighting, color grade, audio, style, and positive/negative locks."
---

# Generalized Multi-Shot Animation Prompt Engineering Skills (`SKILLS.md`)

A domain-agnostic, modular **14-skill specification** for Python prompt-generation agents and video pipelines. Every rule converts loose, multi-clip narrative prompts into deterministic, frame-accurate, high-credibility production prompts without relying on any specific story, character, or setting.

---

## Core Engineering Principles

1. **Static Identity vs. Dynamic Action Separation (Token & Consistency Rule):**  
   * Permanent visual traits (age, build, skin/coat, layered wardrobe, surface textures, voice timbre, architectural layout) belong **only** in `ACTIVE REFERENCES`.  
   * Temporary actions, emotions, and locomotion belong **only** in `SHOTS` and `PERFORMANCE`.  
2. **Narrative \+ Fixed Geography Lock:**  
   * Every sequence begins with a complete dramatic overview paired with an immutable left-to-right `Screen geography, fixed for all [N] shots` block so the model never flips camera sides or swaps character positions across cuts.  
3. **Quantified Determinism:**  
   * Vague adjectives (*"slowly"*, *"warm light"*, *"dusty"*) must always be paired with measurable values (`[SPEED] km/h`, `[TEMP]K`, `[HAZE]%`, `settles within [T] second(s)`).  
4. **Standardized 16-Block Production Order:** `SCENE CONTEXT` $\rightarrow$ `ACTIVE REFERENCES` $\rightarrow$ `LOCATION MAP` $\rightarrow$ `FIRST FRAME / BLOCKING` $\rightarrow$ `FORMAT MODE` $\rightarrow$ `SHOTS (with CUTS & TAIL HOLD)` $\rightarrow$ `OPTICS` $\rightarrow$ `CAMERA` $\rightarrow$ `PERFORMANCE` $\rightarrow$ `PHYSICS` $\rightarrow$ `LIGHTING` $\rightarrow$ `COLOR GRADE` $\rightarrow$ `AUDIO` $\rightarrow$ `STYLE` $\rightarrow$ `OUTPUT SETTINGS` $\rightarrow$ `POSITIVE LOCKS` (+ `NEGATIVE / AVOID`).

---

## Skill 01: Narrative `SCENE CONTEXT` & Fixed Screen Geography

* **Purpose:** Establish the full dramatic situation and lock left-to-right spatial positions across every shot in the sequence.  
* **Rules:**  
  1. Write 3–5 complete sentences covering: time of day, environment type, protagonist age(s), core dramatic conflict/action, and closing state.  
  2. Follow immediately with **`Screen geography, fixed for all [N] shots:`** listing:  
     * Camera orientation relative to primary landmarks (`Camera faces [landmark/axis] throughout`).  
     * Static landmark anchors (`[Landmark A] is always frame-left`, `[Landmark B] rises frame-right`, `[Boundary/Prop] spans foreground`).  
     * Fixed character placement (`[Entity A] is always frame-left`, `[Entity B] is always frame-centre to centre-right`, `[Companion] is always frame-right of [Entity B]`, `[Background entity] stays behind at [anchor]`).  
* **Pass Criteria:** No sequence starts with an action-only fragment; fixed left-to-right placement is declared before Shot 1\.

## Skill 02: Static Visual/Wardrobe `ACTIVE REFERENCES` Registry

* **Purpose:** Define *what every referenced asset looks and sounds like* in neutral, permanent terms—banning scene-specific action verbs from reference blocks.  
* **Rules:**  
  * **Environment Reference (`[env_id]`):** Describe static spatial zones (`Frame-left:`, `Foreground:`, `Frame-right:`, `Background:`) including structures, doorways, practical heat/light sources, ground materials, prop clusters, and distant terrain. Close with: `"The location 100% matches the reference."`  
  * **Human Character Reference (`[char_id]`):** Specify exact age range, build/stature, skin tone and facial marks, eye color/size, hair length/texture/color, **every garment and accessory layer-by-layer** (base layer, outer garment, trim/border, belt/sash, jewelry/cord, footwear), and vocal profile (`Voice: [timbre, age, cadence].`). Close with: `"She/He 100% matches the reference."`  
  * **Creature / Animal Companion Reference (`[companion_id]`):** Specify species, gender, relative scale (`child-sized` / `reaching [height]`), full coat/fur color map (body, chest/muzzle, ear tips/insides, lower limbs, tail tip), eye/brow/nose details, explicit attire rule (`wears no clothing` or exact harness/garment), and vocal profile. Close with: `"He/She 100% matches the reference."`  
  * **Hero Prop Reference (`[prop_id]`):** Specify material, exact item count (`exactly [N] items`), internal geometry (`arranged in a tight triangle`), surface sheen/finish, and scale relative to character hands. Close with: `"The [prop] 100% matches the reference."`  
* **Pass Criteria:** Zero temporary scene verbs (*"running"*, *"hiding"*, *"looking worried"*) appear inside `ACTIVE REFERENCES`.

## Skill 03: Depth-Layered `LOCATION MAP` & Camera-Side Rule

* **Purpose:** Separate static 3D depth planes from character travel paths and lock the camera to one side of the 180° action line.  
* **Rules:**  
  1. Partition the set into three explicit depth planes:  
     * `Foreground:` Immediate ground surface, scatter, low barriers, and near-lens elements.  
     * `Midground:` Primary action zone mapped left-to-right (`Frame-left:`, `Centre:`, `Frame-right:`).  
     * `Background:` Distant architecture, foliage, horizon/sky, and atmospheric depth cues.  
  2. Add a separate `Movement path:` line defining character entry, travel vector, and stopping point.  
  3. Add a camera-side lock (`The camera always stays on the [landmark/shadow] side of the action`).  
* **Pass Criteria:** Static set depth layers are cleanly separated from character motion paths.

## Skill 04: `FIRST FRAME / BLOCKING` & Continuity Anchoring

* **Purpose:** Prevent empty, static, or delayed openings at `0.0s` and isolate generational drift between chained clips.  
* **Rules:**  
  1. Specify the exact framing, visible landmarks, and active character/prop positions at `0.0s`.  
  2. Mandate live motion on frame one (`Every figure is already moving in the first frame: [ongoing micro-actions]`) unless the shot is explicitly an unoccupied environment plate (`No people.`).  
  3. When chaining from a prior clip's final frame, explicitly bind both the continuity frame reference and canonical entity reference IDs so visual drift does not compound.  
* **Pass Criteria:** Frame 1 describes active, ongoing motion and immediate spatial readability.

## Skill 05: `FORMAT MODE` & Atomic Timestamped `SHOTS` with `TAIL HOLD`

* **Purpose:** Replace loose, multi-line shot paragraphs with frame-accurate shot segments, explicit cut markers, camera velocities, exact dialogue timestamps, and a closing hold.  
* **Rules:**  
  1. Open `FORMAT MODE` with the exact deterministic rule: `"Timed multishot of [N] shots and [XX.X] seconds. Cuts happen only at the stated points, and the camera does not cut on its own."`  
  2. Format every shot block header as: `[start]s to [end]s — SHOT [K] · [UPPERCASE SHOT TITLE]`  
  3. Inside each shot, specify:  
     * Shot scale, camera angle/height, prime `FOV` (`[XX]°`), focus depth, camera move with exact velocity (`[V] km/h`), and `"with no drift mid-segment"`.  
     * Sub-second action beats (`At [X.X]s...`).  
     * Dialogue lines (max **1–3 short turns per shot**) with exact second cues and delivery tags: `[X.X]s — [SPEAKER] ([delivery cue]): "[Exact scripted line.]"`  
  4. Separate every shot with an explicit cut marker on its own line: `[X.X]s HARD CUT` (or `INSERT CUT` / `REVERSE CUT`).  
  5. End the final shot with an explicit continuous hold block: `[T_end - 1.0]s to [T_end]s — TAIL HOLD (same shot, continuous)` detailing held expressions/poses and `"there is no new dialogue"`.  
* **Pass Criteria:** Every spoken line has a second timestamp; every camera move has a velocity (`km/h`) or static lock; a `TAIL HOLD` closes the clip.

## Skill 06: Shot-by-Shot `OPTICS` & Rectilinear Anti-Drift Lock

* **Purpose:** Map every individual shot to a dedicated prime lens field of view (`FOV`) instead of applying a single blanket FOV across an entire multi-shot sequence.  
* **Rules:**  
  1. List every shot number explicitly with its diagonal `FOV` and depth-of-field character:  
     * `84°`: Extreme wide / aerial crane establishing shot (deep focus).  
     * `63°`: Wide dynamic tracking shot or multi-subject physical tableau.  
     * `47°`: Standard normal two-shot, medium shot, over-the-shoulder (OTS), or flat frontal title card.  
     * `29°`: Short telephoto medium close-up, OTS reaction, or detail/thought insert (shallow focus).  
     * `18°`: Tight emotional/reaction close-up (very shallow focus).  
     * `12°`: Macro insert or long-telephoto compressed POV.  
  2. Close the `OPTICS` section with the mandatory lock: `"Each shot is a clean rectilinear prime with no drift mid-segment and natural motion blur on the running shots."` (Adjust motion blur clause if no running occurs).  
* **Pass Criteria:** 100% of shots in `SHOTS` are explicitly accounted for by number in `OPTICS`.

## Skill 07: Dedicated `CAMERA` Operator & Height Specification

* **Purpose:** Control physical camera elevation (`m`), operator positioning, movement motivation, and highlight roll-off in a standalone section.  
* **Rules:**  
  1. Define operator side and axis (`The operator stays on the [shadow/open] side of the [set], with the camera axis [direction]`).  
  2. Specify exact camera elevations in meters per shot group:  
     * High crane (`[25°–30°]` downward tilt from above structure height)  
     * Adult eye level (`~1.5 m`)  
     * Child eye level (`~1.0 m–1.1 m`)  
     * Small animal / ground-seated eye level (`~0.3 m–0.4 m`)  
     * Top-down vertical insert (`90°` downward)  
  3. State movement motivation (`All camera moves are smooth and motivated by the characters`) and tonal roll-off (`The tonal look is soft, with gentle highlight roll-off on sunlit surfaces`).  
* **Pass Criteria:** Numeric camera heights (`m`) and operator side rules are explicitly stated.

## Skill 08: `PERFORMANCE` Choreography, Eye-Lines & Catch-Lights

* **Purpose:** Direct subtle, readable character animation through silhouette poses, secondary motion, eye-line geometry, and anticipation beats.  
* **Rules:**  
  1. Require clear poses and continuous **secondary motion** (`hair bounce`, `ear flop`, `tail follow-through`, `fabric/fringe sway`).  
  2. Map exact **eye-line targets** per character across the sequence (`[Entity A] looks at [target 1] then [target 2]`).  
  3. Mandate living eyes with directional catch-lights (`Both have living eyes with warm catch-lights from the light source at [direction]`).  
  4. Enforce anticipation timing (`Comic/dramatic timing is crisp: each line comes after a small anticipation beat`).  
* **Pass Criteria:** Eye-line targets, secondary motion elements, and directional eye catch-lights are all present.

## Skill 09: Quantified `PHYSICS`, Material Texture & Contact Shadows

* **Purpose:** Ground stylized 3D motion with measurable settling times, surface imprints, prop surface physics, atmospheric particulates, and contact shadows.  
* **Rules:**  
  1. Quantify particulate settling (`Footwear kicks up small puffs of [material] dust that settle within 1 second`).  
  2. Specify ground contact and fur/cloth response (`Paws/feet leave light prints and fur/fabric ripples with each landing`).  
  3. Define prop mass and surface finish (`Cloth/container swings with real weight`, `surface glaze is thick and glossy`, `embers flicker and steam rises`, `paper flexes and settles flat`).  
  4. Specify floating air particles and directional drift (`[Particles] drift slowly through the light, and smoke rises gently and leans slightly [screen direction]`).  
  5. Mandate ground contact shadows (`Every figure casts a soft contact shadow on the ground`).  
* **Pass Criteria:** Dust settling time (`1 second`), prop surface/mass physics, and soft contact shadows are explicitly specified.

## Skill 10: Kelvin-Locked `LIGHTING`, Haze % & Depth Visibility

* **Purpose:** Prevent cross-cut lighting flips by locking key-light direction, color temperature (`K`), bounce fill, practical sources, haze density (`%`), and depth visibility distance (`m`).  
* **Rules:**  
  1. Lock key light across all shots: `"Warm [time-of-day] light comes from [direction, e.g., high frame-right] at [XXXX]K, kept identical across all [N] shots."`  
  2. Define bounce fill, shadow edge quality, and practical lights (`Soft warm bounce comes off [surfaces], soft-edged shadows fall across [ground], and [practical source] gives a warm practical glow on [screen side]`).  
  3. Quantify atmospheric haze and depth visibility: `"Dry/ambient haze holds at [XX]% density with faint [dust/mist] visible at [XX] meters depth."`  
  4. Lock subject exposure (`Faces are lit evenly and gently, with exposure balanced for sunlit surfaces`).  
* **Pass Criteria:** Exact Kelvin (`K`), key direction, haze `%`, and visibility distance (`m`) are present and identical across shots.

## Skill 11: Material-Driven `COLOR GRADE` & Accent Hierarchy

* **Purpose:** Anchor scene color harmony in physical surface materials, cool/warm contrast, and specular highlight priority.  
* **Rules:**  
  1. Define primary architectural and ground material hues (`[Wall material] glows [hue 1] and [hue 2], [ground] is [hue 3], [stone/trim] is [hue 4]`).  
  2. Name the **cool color accent** contrasting against warm surroundings (`[Garment/prop color] is the cool accent against the warm earth`).  
  3. Name character midtones (`[Fur/skin/tunic hues]`).  
  4. Name the **brightest focal highlight** whenever visible (`[Hero prop] is the brightest [hue] in each frame it appears in`).  
  5. Define overall contrast curve (`The grade is warm and painterly with soft contrast`).  
* **Pass Criteria:** Background hues, cool accent, midtones, and brightest focal highlight are all explicitly defined.

## Skill 12: Layered `AUDIO` Bed, Timestamped SFX/Score & Lip-Sync Lock

* **Purpose:** Structure audio into a continuous ambient bed, timestamped foley/score events, and strict lip-sync attribution without repeating voice profiles.  
* **Rules:**  
  1. Define the continuous **`Ambient bed throughout:`** (environmental animals, practical fire/water crackle, distant background activity, footsteps, material rustles).  
  2. List **timestamped score cues and foley SFX** per shot (`A gentle music sting starts at [X.X]s`, `footsteps stop at [X.X]s`, `gasp at [X.X]s with musical sting`).  
  3. Close with the mandatory lip-sync lock: `"Dialogue is spoken only by the speaker named at each timestamp, with the speaker's lips moving in sync with their line."`  
* **Pass Criteria:** Continuous ambient bed, timestamped SFX/score cues, and lip-sync lock are present; full vocal bios are not duplicated from `ACTIVE REFERENCES`.

## Skill 13: Tactile `STYLE` & Deterministic `OUTPUT SETTINGS`

* **Purpose:** Lock rendering aesthetic, material tactility, resolution, aspect ratio, frame rate, playback speed, and exact runtime.  
* **Rules:**  
  * **`STYLE`:** `"High-end 3D stylized animated feature: stylized yet grounded characters with soft rounded forms, and tactile [list 5–6 scene materials: clay, stone, reed, linen, fur, wood] textures. The look has global illumination, cinematic depth of field and a warm painterly finish."`  
  * **`OUTPUT SETTINGS`:** `"16:9, 4K, 24 fps, real-time speed in every shot, [XX.X] seconds total."`  
* **Pass Criteria:** Both `STYLE` (with tactile material list) and `OUTPUT SETTINGS` (with exact total duration) are present.

## Skill 14: Seven-Point `POSITIVE LOCKS` & `NEGATIVE / AVOID` Guardrails

* **Purpose:** Enforce non-negotiable visual, spatial, prop, lighting, and dialogue invariants at the end of every prompt.  
* **Rules:**  
  1. Include all **7 mandatory `POSITIVE LOCKS`**:  
     * **Location & Landmark Lock:** `"The setting is identical to [env_ref_id] in every shot: [left landmarks] frame-left, [foreground landmark] in the foreground, [right landmarks] frame-right."`  
     * **Protagonist Wardrobe Lock:** `"[Protagonist] wears [exact layered outfit & accessories] in every shot."`  
     * **Companion Anatomy Lock:** `"[Companion] stays a natural [unclothed/attired] [species] in the same [exact markings/colors] in every shot."`  
     * **Hero Prop & Count Lock:** `"The [container/prop] is always [material/color] and holds/has exactly [N] [items/parts]"` (plus visibility state lock: visible only in specified open/insert shots; hidden/closed in all others).  
     * **Key Light & Kelvin Lock:** `"The light source stays [direction] at [XXXX]K in every shot."`  
     * **Screen Direction Lock:** `"Screen direction stays the same: [exact travel vectors per shot]."`  
     * **Speaker Attribution Lock:** `"Each line is spoken only by the named character."`  
  2. Include **`NEGATIVE / AVOID`** guardrails blocking: autonomous cuts, mid-segment camera drift, duplicate/twin characters, unscripted background people (when locked), self-repairing broken props, period anachronisms, modern objects/wires/signage, 2D flat/anime/photoreal live-action drift, harsh noon light, blown highlights, subtitles, captions, logos, and watermarks.

&nbsp;