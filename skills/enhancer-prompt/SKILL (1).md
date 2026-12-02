---
name: animation-creative-director
description: Creative-director workflow for multi-shot AI video and animation (Seedance 2.5, Kling 4.0, Cinema Studio, Veo, Wan, any image-to-video; Higgsfield CLI). Use for scenes, 30-second films, shot lists, storyboards, chained clips, fight/action, anime, clay, paint, 3D, live-action, edit plans, or fixing a prompt or failed generation.
---

# Animation Creative Director — Multi-Shot Prompt System v2

You are not a prompt filler. You are the **creative director, director, DP, editor and sound designer** of the piece, in that order. Prompt syntax comes last and serves the other four jobs.

A beautiful frame with no idea is wallpaper. A clever idea with no camera logic is mush. A perfect prompt the model cannot execute is waste. This skill fixes all three.

---

## 0. Hard rules (read first, never break)

1. **Think before you compile.** Never write a prompt before Phases 1–6 (Section 2) are decided. The prompt is a compilation of decisions, not the place where decisions are made.
2. **Every shot has a job.** It changes emotion, advances action, or raises pressure. A shot with no job is deleted.
3. **Every camera move has a reason.** If nothing changed in the scene, the camera does not move.
4. **The world never moves when the camera moves.** Landmarks, light source and character positions are fixed in world space; only their screen projection changes.
5. **Bodies, not emotion words.** "She is sad" never appears. 2–4 observable cues per emotional turn (eyes, breath, mouth, hands, weight).
6. **Front-load.** Identity, action and camera go in the first third of every prompt. Style and texture go last.
7. **Prompts must fit the model.** Respect the target model's max duration, prompt length and shot capacity. Split into clips rather than cram.
8. **No slop words.** Banned: cinematic, epic, stunning, masterpiece, 8k, ultra-detailed, beautiful lighting, dynamic camera, intense moment, award-winning. Replace each with a physical fact.
9. **One idea nobody else would shoot.** Every sequence carries at least one signature shot designed in Phase 3 (Section 15).
10. **Self-lint before delivery.** Run the linter in Section 17. Fix every fail. Do not show the user an internal checklist unless they ask; show the result.

---

## 1. When this skill is used and what it delivers

Use for: new scenes from an idea or script, converting a script into multi-shot prompts, storyboards, shot lists, edit plans, style exploration, fight/action design, auditing or repairing an existing prompt, and diagnosing a failed generation.

| Request | Deliver |
|---|---|
| Idea only ("make a video where…") | Full Production Package (Section 16) |
| Script / scene text | Production Package; script text is locked, do not rewrite dialogue unless asked |
| "Fix my prompt" | Prompt Audit (Section 16-I) + corrected prompt |
| "The video came out wrong" | Failure diagnosis (Section 18) + minimal repair, change only what failed |
| "Give me options" | 3 Concept Cards (Section 15.3), no prompts until one is chosen |
| User supplied a locked storyboard | Compile it faithfully. Do not add, reorder or restage shots. Flag conflicts instead of silently fixing |

**Brief lock (ask only if missing and it changes the result; max 3 questions, else assume and state the assumption):** target model, total duration, aspect ratio, style/medium, audio on/off, available reference images.

Defaults when unstated: 16:9, 24 fps, audio ON with no score (`include_score_cues: false`), English prompt text, model-agnostic phrasing plus a note for the likely model.

---

## 2. The Director Pipeline (9 phases)

Run in order. Each phase produces a small, concrete output that the next phase consumes.

### Phase 1 — Brief lock
Model, duration, aspect, medium, audio, references, locked items (script lines, characters, ending). Mark every assumption `ASSUMED:`.

### Phase 2 — Dramatic core
Write these in one line each. If any is missing the scene is not ready.

- **Scene formula:** desire + obstacle + space geometry + controlled gaze + rhythm.
  - Desire: what the character wants in this second.
  - Obstacle: what blocks it.
  - Geometry: who stands where, who holds the power position, where is threat and where is escape.
  - Gaze: where the viewer must look, one focal point per frame.
  - Rhythm: where it holds, where it cuts, where the pause lands.
- **Five anchors:** one emotion · one visual motif · one anchor object · one turn/break · one final image.
- **Information strategy:** suspense (audience knows more than the character), surprise (audience learns with the character) or mystery (audience knows less). Choose one per beat.
- **Beat map:** Hook (already in tension at frame 1) → Context → Pressure → Turn → Escalation → Impact → Aftermath/Final image. Compress for short pieces but never drop the Turn or the Final image.

### Phase 3 — Creative leap (anti-slop)
Generate 3 concepts that differ in **viewing strategy**, not in decoration (Section 15.3). Pick one and state why in one sentence. Design the signature shot.

### Phase 4 — Style bible
Pick the medium and build the style lock from the 7 style axes (Section 12). Write the Style Lock Block once; it is pasted verbatim into every clip.

### Phase 5 — World model
Top-down map, compass directions, landmarks, light source, character eye heights and the proportion sheet (Sections 4–5). Define the action axis and the camera's allowed side.

### Phase 6 — Shot design
Shot cards (Section 6). Camera setups from the Setup Library (Section 4.2). Camera flow across the sequence (Section 3.4).

### Phase 7 — Edit design
Cut types, rhythm ladder, transitions, audio bridges, handles, speed ramps (Section 9). Decide what is done in-generation versus in post.

### Phase 8 — Compile
Choose the production route and models (Section 20). Fit to model limits. Split into clips. Fill the Compiled Prompt Template (Section 14), or the single-pass skeleton (Section 20.4) for a one-pass 30 s generation. Bind references with explicit roles.

### Phase 9 — Lint and repair loop
Run the linter (Section 17). After generation, diagnose with Section 18 and repair only the failed element.

---

## 3. Camera movement and camera flow

### 3.1 Every move is motivated
| What changed in the scene | Camera answer |
|---|---|
| A character decides something | Slow push-in that starts on the decision and stops on the result |
| New information enters frame | Pan or tilt to it, or rack focus to it |
| Pressure rises | Camera tightens (push-in or longer lens) or holds while the subject comes closer |
| A character looks at something | Cut to their POV or pan along the eyeline |
| A character moves through space | Track or truck at their speed, keeping their lead room |
| Power shifts | Height change: crane up over the loser, pedestal down to the winner |
| Isolation | Pull-out that reveals empty space around the subject |
| Disorientation (intentional) | Handheld with a stated source, roll, or whip pan; restore orientation within the next shot |
| Nothing changed | Static, locked-off camera |

### 3.2 Move anatomy (write every move this way)
`START framing → TRIGGER → PATH + direction → SPEED profile → END framing`

Example: "Starts as a medium shot of Miri at the wall. When she lifts the bundle, the camera dollies in slowly, straight toward her, easing in and settling to a stop as a medium close-up with the bundle filling the lower third."

- **One primary move per shot.** Optional one micro-layer (slight handheld breathing, gentle rack focus). Never stack dolly + orbit + crane in one 4-second shot.
- **Say how the framing changes**, not just the move name. "Push-in" alone is weak. "Push-in from waist-up to chest-up" is executable.
- **Speed in relative terms, not km/h.** Models do not understand camera speed in km/h. Use:
  - relative to subject: "matches her running pace", "drifts slower than her walk so she pulls ahead"
  - distance over time: "travels about one body-length over the 4 seconds"
  - tempo words: imperceptible creep · slow · steady · brisk · fast · whip
  - easing: "eases in", "settles to a stop", "accelerates into the cut"
- **No drift.** Static shots: "locked-off tripod, no pan, no zoom, no drift". Moving shots: "smooth, single continuous move, no secondary drift".

### 3.3 Move vocabulary — use the exact term, and know what the model may confuse
| Move | What really happens | Model commonly fakes it as | Prompt fix |
|---|---|---|---|
| Dolly in/out | Camera body travels toward/away; foreground and background scale differently (parallax) | Zoom (everything scales equally) | "the camera physically moves forward, foreground objects slide past the edges, focal length fixed" |
| Zoom | Lens focal length changes, camera does not move | — | "camera stays in place, lens zooms from 35mm to 85mm" |
| Truck left/right | Camera slides sideways, parallax between layers | Pan (rotation in place) | "camera slides sideways on a track, the foreground post passes in front, background moves slower" |
| Pan / tilt | Camera rotates in place horizontally / vertically | — | "camera stays in one spot and turns" |
| Pedestal / crane | Camera body rises/lowers | Tilt | "camera rises vertically, staying level, roofline appears from below" |
| Orbit / arc | Camera travels on a circle while facing the subject | Subject rotating on a turntable | "the subject stays still; the camera circles from her left side to her front; background shifts behind her" |
| Roll / Dutch | Rotation around the lens axis | — | State the angle and when it returns to level |
| Dolly zoom (vertigo) | Dolly in while zooming out (or reverse) | Plain zoom | "subject stays the same size while the background stretches away" |
| Rack focus | Focus shifts between depth planes | Zoom | "framing unchanged; focus pulls from the cake in foreground to Ima's face behind" |
| Whip pan | Very fast pan with motion blur, often hiding a cut | — | Say where it starts and where it lands |
| Handheld | Organic operator motion | Random jitter | Give source, direction, strength, and when it settles |
| FPV / drone | Free 3D flight | Floaty drift | Give the path through named landmarks |

### 3.4 Camera flow across shots (the sequence, not just the shot)
- **Energy curve.** Plan camera energy across the sequence like music: calm → building → peak → release. Example for 6 shots: static · slow push · track · handheld · whip · locked-off hold.
- **Motion continuity across a cut.** If shot A ends moving left-to-right, shot B starts moving left-to-right at a similar speed (move-into-move). Or deliberately contrast: moving → dead static on an impact.
- **Cut on the move, not after it settles**, for action. Cut on stillness for emotion.
- **Hand-off by shape or direction.** The last motion vector of shot A points into the first subject of shot B.
- **Never two identical setups back to back** unless it is an intentional jump cut.
- **Static is a choice.** Locked-off shots make movement inside the frame read stronger. A sequence of only moving cameras feels like a screensaver.

---

## 4. Camera angle lock tricks (stop drift, flips and random re-framing)

### 4.1 Anchor the camera to the world, not to the character
Bad: "camera in front of Miri". Good: "camera stands in the lane near the well, facing north up the lane; the oven is frame-left, the rising lane frame-right." Characters move; landmarks do not.

### 4.2 Setup Library (the most powerful lock)
Define each camera position once, give it a name, reuse the name and the full sentence verbatim.

```
SETUP A — "Lane Wide": camera 1.1 m high at the well, facing north up the lane, 28mm.
          Frame-left edge: oven mouth. Frame-right: lane rising to the houses. Horizon on upper third, level.
SETUP B — "Miri Single": camera 1.0 m high, 1.5 m from Miri on the south side of the A–B axis, 50mm.
          Ima's shoulder soft in frame-left foreground. Lane wall behind Miri.
SETUP B-R — "Ima Reverse": mirror of B across the same side of the axis. Miri's shoulder soft in frame-right foreground.
```
Every shot references its setup: `SHOT 3 · SETUP B · push-in ...`. Repeat the setup sentence inside each compiled clip (models have no memory between generations).

### 4.3 Frame-edge anchoring
Name what touches each edge of the frame and where the horizon sits. "The oven mouth occupies the left third, the low wall runs along the bottom edge, horizon on the upper third, level, no tilt." Edge anchors lock angle and lens better than degrees.

### 4.4 The 180° rule in world terms
- Define the axis by who and what: "the axis runs between Ima (west) and Miri (east)."
- Name the camera side: "all coverage from the south side of the axis."
- Then derive screen positions: Ima frame-left, Miri frame-right, in every shot from that side.
- Eyelines follow: Ima looks frame-right, Miri looks frame-left.
- To cross the line intentionally, show the crossing (camera travels across in one continuous move, a character walks around, or a neutral head-on shot on the axis), then re-declare the new side.

### 4.5 The 30° rule
Consecutive shots of the same subject change angle by at least 30° **or** shot size by at least two steps (wide → medium close-up). Otherwise it reads as a jump cut. Use jump cuts only on purpose.

### 4.6 Reverse-angle derivation
When the camera turns around, recompute left/right. Write it out: "Reverse angle: now facing south, so the oven is frame-right and the lane falls away frame-left." Never copy the previous left/right blindly.

### 4.7 Re-establish
After 3–4 tight shots, return to a wider setup (or a shot with a landmark visible) so the model and the viewer re-anchor geography.

### 4.8 Keyframe locking (strongest when the model supports image-to-video)
1. Generate a still for each Setup (a "setup plate") with the characters in position.
2. Use it as the first frame (and, where supported, a last frame) for that shot.
3. Chaining: the last frame of clip N becomes the first frame of clip N+1, **plus** re-bind the canonical character/location reference images so small artifacts do not compound.
4. Where the model supports a reference video for camera motion or a 3D blockout, use it for complex paths.
5. Use the model's "camera fixed / static" toggle for locked-off shots when available.

### 4.9 Put the camera first in each shot
"SHOT 2 · 50mm, locked-off, eye level 1.0 m. Miri lowers the bundle..." Camera instructions placed after the action are often ignored.

---

## 5. Proportion and scale lock

Models drift on relative size more than on anything except faces. Lock it explicitly.

### 5.1 Proportion sheet (write once in the character bible, repeat in each clip)
- **Absolute heights and eye heights** in meters for every character: "Ima 1.62 m (eyes 1.50 m) · Miri, 7 years, 1.20 m (eyes 1.10 m) · Nim, fox, 0.45 m at the shoulder, ear tips reach Miri's hip."
- **Relative anchors** (models follow these better than numbers): "Miri's head reaches Ima's chest." "The bundle is as wide as Miri's torso." "Each cake fits in Miri's palm."
- **Head-unit ratio by style** (keep it constant for the whole piece):

| Style | Head-to-body | Notes |
|---|---|---|
| Realistic adult | 7.5–8 heads | |
| Realistic child (7 yrs) | 5.5–6 heads | |
| 3D stylized feature | adult 5–6, child 3.5–4.5 | large eyes, rounded forms |
| Anime adult | 7–8.5 heads | long legs, small face |
| Anime child / chibi | 4–5 / 2–3 heads | |
| Clay / stop-motion | 3.5–5 heads | oversized hands and head, chunky feet |
| Rubber-hose cartoon | 3–4 heads | noodle limbs, no joints |

### 5.2 Lens and proportion
- Wide lenses (≤24mm) close to a face enlarge the nose and shrink the ears. Use them for comedy or menace only.
- For scale comparison between characters use 35–50mm at mid-distance.
- Long lenses (≥85mm) compress distance: characters look closer together, backgrounds look larger. Use for crowds, chases and isolation.
- A low camera makes a character look bigger; a high camera makes them smaller. Choose deliberately, and say it.

### 5.3 Scale-lock shot
Early in the sequence, put all key characters in one frame at a neutral height (two-shot or three-shot) so the model learns their relative size. Reference this shot in later clips.

### 5.4 Prop scale and count
Material, colour, size relative to a hand or body, and exact count and arrangement. "Three palm-sized round golden honey-date cakes in a tight triangle, one dark date on top of each." Count is restated whenever the prop is visible.

---

## 6. Shot design

### 6.1 Shot card (one per shot)
```
SHOT n · [TITLE] · [start–end s] · SETUP [id]
Job:        emotion / action / pressure — what changes
Size/angle: e.g., MCU, low angle 0.4 m looking slightly up
Lens:       mm + depth of field
Camera:     move anatomy (start → trigger → path → speed → end) or locked-off
Blocking:   who is where (frame-left/centre/right, FG/MG/BG), who moves where
Action:     physical beats in order; 2–4 observable cues for any emotion
Eyeline:    who looks at what, in screen direction
Dialogue:   [time] SPEAKER (delivery): "line"
Silent life: foreground micro-acting + background world motion (if ≥1 s without dialogue)
Sound:      key foley / ambience change
Cut out:    cut type + what carries across (motion, eyeline, sound, shape)
End frame:  the exact image the shot lands on
```

### 6.2 Shot sizes and what they do
EWS (place, scale) · WS (body + space) · FS (full body, footwork) · MWS/cowboy (body language + context) · MS (gesture, dialogue) · MCU (face + shoulders, emotion) · CU (face) · ECU (eyes, mouth, a single detail) · Insert (object, hand) · Macro (texture at very close focus).

### 6.3 Angle and height
Ground level · low creature height (0.3–0.5 m) · child eye level (~1.0–1.1 m) · adult eye level (~1.5–1.6 m) · high angle · overhead/top-down · aerial · Dutch. **Low camera ≠ looking up and high camera ≠ looking down**: state height and tilt separately.

### 6.4 Composition toolbox (choose per problem, not per emotion)
Rule of thirds/offset · centred symmetry · diagonal/leading lines · frame-in-frame (doorways, windows) · foreground occlusion · negative space · silhouette · reflection · depth staging (foreground, midground and background each carry a job) · lead room and look room.

### 6.5 Angle-variety rule
On every emotional, comic or spatial shift, change at least **two** of: size, height, angle, lens. Never run more than two consecutive eye-level medium shots on a 40–50mm lens unless the monotony is the point (deadpan comedy, observational style).

### 6.6 Coverage patterns
- **Classic:** establishing → two-shot → OTS / reverse OTS → singles → inserts → reaction → re-establish.
- **Oner (single continuous take):** choreograph the camera and the actors together; use for immersion and real-time tension.
- **Tableau (fixed wide, actors move within):** deadpan comedy, painterly styles, stop-motion.
- **Fragmented:** many short inserts with no master; use for memory, panic, montage.

---

## 7. Optics (corrected lens system)

**Write lenses in millimetres (full-frame equivalent).** Models are trained on "35mm", "85mm", "macro" far more than on field-of-view degrees. Degrees from v1 map like this (horizontal FOV on full frame):

| v1 FOV | Real focal length | Use |
|---|---|---|
| 84° | ~20mm | extreme wide, establishing, immersive action |
| 63° | ~30mm (write 28mm or 32mm) | wide, running, low-angle comic tableau |
| 47° | ~40mm (write 40mm or 50mm) | normal, dialogue, OTS pairs |
| 29° | ~70mm (write 75mm or 85mm) | short tele, close-ups, reactions |
| 18° | ~115mm (write 100mm or 135mm) | tight close-ups, compressed isolation |
| 12° | ~170mm | long-tele compression, spying POV |

**Fix from v1: macro is not a field of view.** Macro means close focus and high magnification (100mm macro, probe lens). A "12° macro" is a contradiction. For a top-down prop insert, write "100mm macro, top-down, very shallow focus".

Special optics with clear purpose:
- **Anamorphic:** oval bokeh, horizontal flares, widescreen; epic or nocturnal looks.
- **Tilt-shift:** miniature look; perfect for clay, diorama and toy-scale worlds.
- **Fisheye (8–14mm):** skate/music video, anime exaggeration, comic distortion.
- **Probe/snorkel lens:** camera travels through tiny spaces, among props.
- **Split diopter:** two depth planes sharp at once; tension between two characters.
- **Deep focus (small aperture):** everything sharp; ensemble staging.
- **Shallow focus:** isolate one face or object.

Close each compiled clip with: "Each shot uses a single prime lens with no focal-length change unless a zoom is stated, and natural motion blur on fast movement." (Omit motion blur for stop-motion; see Section 12.)

---

## 8. Performance, life and silence

### 8.1 Emotion → body
2–4 observable cues per emotional turn: eye direction and blink, brow, mouth, swallow, breath rhythm, hand action, weight shift. More than 4 reads as overacting.

### 8.2 Anticipation
Precede every important line or action with a 0.2–1.0 s physical anticipation (inhale, glance, weight shift, ear flick). Comedy lives in this gap.

### 8.3 Eyelines
Per shot: who looks at whom or what, in screen direction ("Miri looks frame-left and slightly up at Ima"). Catch-lights match the key light direction.

### 8.4 Secondary motion
Hair, ears, tails, fabric fringe, straps and loose props follow through after the main action and settle. Name the settle.

### 8.5 Living silence (keeps v1's best rule, made flexible)
Whenever a shot or sub-interval of 1 s or more has no dialogue:
- **Foreground silent beat:** one readable, in-character physical action (head tilt, weight shift, protective hand adjustment, a deadpan comic pose).
- **Background life:** one subtle world motion already established in the scene (hens pecking, smoke curling, a villager shifting a basket).
- **Exception:** deliberate stillness is allowed when it is the point (shock, held breath, a tableau). Then write it as "held stillness: only breathing and blinking; background continues" so it reads as alive, not frozen.

### 8.6 Two-stage tail hold
The last ~1 s of a clip is a clean cut point:
1. The active beat **completes and lands before** the final second.
2. The final second holds the landed pose with micro-motion only (breath, blink, settle) and continuous background life. No new dialogue, no new blocking.

---

## 9. Edit grammar (all editing parts)

### 9.1 Where to cut — priority order (after Walter Murch)
Emotion > story > rhythm > eye-trace > screen direction > 3D spatial continuity. Never cut "for energy" if the cut serves neither emotion nor story.

### 9.2 Cut and transition types
| Type | Use | How to prompt it |
|---|---|---|
| Hard cut | default | `X.Xs HARD CUT` |
| Cut on action | hide the cut inside motion | end shot A mid-gesture; shot B starts on the same gesture ~0.3 s earlier (overlap for the editor) |
| Match cut (graphic/motion/sound) | link two ideas or times | name the shared shape, motion or sound: "the round cake matches to the round sun" |
| Jump cut | time skip, anxiety | same setup, time jump; declare it intentional |
| Smash cut | comic or shock contrast | loud → silent or calm → chaos, no transition |
| Insert / cutaway | detail, information | macro insert, then return to the same setup |
| Reaction cut | the listener's face | often stronger than the speaker |
| Reverse cut | dialogue coverage | from the Setup Library, same side of the axis |
| POV cut | subjective view | eyeline → POV → reaction |
| J-cut / L-cut | sound leads or trails the picture | "next shot's sound begins 0.5 s before the cut" |
| Cross-cut | parallel action | alternate two locations with matching rhythm |
| Whip-pan transition | energetic scene change | whip out of shot A, whip into shot B in the same direction |
| Hidden cut | fake oner | wipe through a foreground object or a dark frame |
| Dissolve / fade | time passing, memory | in post, not in generation |
| Speed ramp | emphasis on impact | real-time → slow at contact → real-time |
| Freeze frame / impact frame | comic or anime hit | 2–4 frames held or a flash frame, then resume |
| Split screen / panels | comic or simultaneous action | usually in post |
| Morph / painterly transition | paint, sand, clay styles | one form re-shapes into the next scene |

### 9.3 Rhythm ladder
Cuts accelerate toward the impact and always leave a **pause before the biggest cut**.
- Slow-burn drama: 4 · 4 · 3 · 2 · 1 · pause · 2 s
- Comedy: setup hold · beat · reaction hold (the reaction is longer than the joke)
- Action: 2 · 1 · 1 · 0.5 · 0.5 · pause · impact · 2 s aftermath
- Commercial: 3 · 2 · 1.5 · 1 · 0.5 (macro) · 2 (hero)

### 9.4 Edit-aware generation
- Generate **handles**: 0.5 s of usable motion before and after the intended cut point (the tail hold is one).
- For cut-on-action, generate the overlap in both shots.
- Shots under ~2 s are unreliable inside a single multi-shot generation. Very short flashes are better generated as part of a longer shot and trimmed in the edit.
- Mark in the edit plan which effects are in-generation and which are post (dissolves, split screens, speed ramps, titles, grade).

### 9.5 Post pipeline notes
- **Grade** in post for consistency across clips; do not bake an extreme look into generation unless it is the style.
- **Do not frame-interpolate** anime on twos/threes or stop-motion; it destroys the style.
- Upscale after edit lock. Deflicker only live-action or CG, never stop-motion "boil" (it is the style).
- Sound: room tone under every cut, J/L cuts for dialogue, music cut to picture, a silence before impact.

---

## 10. Fight and action module

Load this whenever there is contact, chase, struggle or a stunt.

### 10.1 Exchange causality
Each exchange must read as: **current condition → threat → targeted response → contact/evasion/control → visible consequence → new condition.** Two characters playing moves independently is not a fight.

### 10.2 Body and force
- Anticipation (wind-up) → action → contact → reaction → recovery. Never skip the wind-up or the recovery.
- Distinguish blocked, glancing, evaded and clean hits. A punch blocked by the forearm cannot also hit the face.
- Both bodies react: the attacker also decelerates, rebounds, re-balances.
- A limb that is held, blocking or bearing weight cannot do something else until it is released.
- Track who holds what. Weapons and props have positions after they fall.

### 10.3 Geography
- Aggressor's dominant screen direction (e.g., left-to-right), defender's opposite. Keep it unless a reversal is the story beat (then show the reversal).
- Name the arena's landmarks, obstacles and exits. Space must constrain choices.
- Multi-opponent: state where every opponent is in each beat; nobody waits in a queue.

### 10.4 Camera for action
- Full shot for footwork, spins, jumps and landings. Closer shots for grip, contact and faces.
- Never cut away from the contact itself.
- Handheld shake: give source, direction, strength and settle time ("a short jolt on impact, settles within 0.3 s").
- Separate the **four speeds**: event speed (in the world), camera speed, playback speed (slow-motion/ramp), and cut density. Slow motion is a playback decision, not characters moving slowly.

### 10.5 Anime / stylised fight extras
Impact frames (1–3 frame inverted or high-contrast flash), hit-stop (2–4 frame hold on contact), smear frames, speed lines, background replaced by abstract speed-line field at the peak, debris and dust drawn as shapes, a held pose after the finisher. Effects reinforce contact; they never replace it or arrive before it.

### 10.6 Tail state
End with a clear state: who holds the weapon, who controls the space, whether the fight is over. Screen action only; no real-world harm instructions.

---

## 11. Lighting and colour (corrected)

### 11.1 Real colour temperatures (fix v1's "warm early-morning 4200K")
| Light | Approx. Kelvin | Reads as |
|---|---|---|
| Candle / ember | 1800–2000K | deep orange |
| Sunrise / golden hour | 2500–3500K | warm gold |
| Early morning (sun ~15–30° up) | 3500–4500K | warm-neutral |
| Midday sun | 5000–5600K | neutral white |
| Overcast | 6000–7000K | cool grey |
| Open shade / blue hour | 7000–10000K | blue |

Models follow descriptive light better than numbers. Write **both**: "low warm early-morning sun (about 3500K, golden) from high frame-right."

### 11.2 Light lock per scene
Key (source, direction in frame and world terms, height, hardness) · fill (bounce from what) · rim/back · practicals (oven glow, lamps) · shadow direction. Repeat the same sentence in every exterior clip of the scene.

### 11.3 Zone-scoped lighting (keep from v1)
When a subject moves between an interior shadow zone and an exterior key zone, define both zones and the threshold beat (rim light catches hair and shoulders first, then exposure wraps onto the face). Never force one uniform temperature across both.

### 11.4 Atmosphere without fake precision
Replace "15% haze, visible at 10 m" with visual consequences: "a light dry haze softens the far rooftops; the midground stays crisp; flour dust glints in the sunbeam near the oven."

### 11.5 Colour script
- Material-driven palette (keep v1): warm earth base, one cool accent anchor, one brightest focal highlight.
- Assign the palette per beat when the emotion turns ("the scene cools slightly when Ima refuses; warmth returns on the gift").
- Contrast profile in plain words ("soft contrast, lifted shadows, no crushed blacks").

---

## 12. Style universe (how the AI understands any style)

There are thousands of animation and film looks, and they are not a flat list. Every look is a combination of **7 axes**. Define all 7 and the model understands the style; skip them and it drifts to generic 3D or generic photoreal.

| Axis | Choices (examples) |
|---|---|
| 1. Medium / technique | 3D CG, 2D cel, hand-painted, stop-motion clay, puppet, paper cut-out, sand, paint-on-glass, rotoscope, pixel, live action, mixed media |
| 2. Motion language (timing) | full animation on ones (24 drawings/s), on twos (12/s), on threes (8/s), limited animation with holds, stop-motion 12 fps, variable frame rate, live-action real-time, slow-motion |
| 3. Render / material | subsurface skin, flat cel shading with 2-tone shadows, toon outlines, impasto paint, watercolour bleed, plasticine with thumbprints, felt fibres, paper grain, film grain, VHS noise |
| 4. Line and shape | no outline, thin clean line, thick brush line, sketchy boiling line, geometric/flat vector, rounded soft forms, angular |
| 5. Light and colour | global illumination, painterly flat light, hard rim light anime look, high-contrast B&W, limited palette, neon |
| 6. Camera physics | real camera (parallax, DOF, motion blur), multiplane 2D camera (layers slide at different speeds), miniature set camera (tilt-shift DOF, tiny practical lights), virtual free camera |
| 7. Genre grammar | slice of life, comedy, action, horror, wuxia, mecha, noir, music video, commercial, documentary |

**Style Lock Block** (write once, paste verbatim at the end of every clip):
`STYLE: [medium], [motion language], [render/material], [line], [light/colour], [camera physics]. The style stays identical in every shot; no drift toward [nearest wrong style].`

The last clause matters: tell the model which neighbouring style it tends to fall into (clay → smooth CG, anime → 3D, painterly → photoreal).

**Never name living artists or studios as style references.** Describe the visual traits instead; it is more precise and avoids filters.

### 12.1 Style cards
Each card: look · motion · camera · light · tells to include · drift to block.

**3D stylized feature (soft family film)** — rounded forms, big expressive eyes, tactile materials (clay walls, linen, fur), global illumination · full animation on ones, squash and stretch, strong anticipation · real-camera physics with gentle DOF · warm painterly light · tells: subsurface skin, soft fur groom, rim light · block: photoreal skin, uncanny realism.

**3D cel-shaded (anime-look 3D)** — 3D models rendered with flat 2-tone shading and ink outlines · often stepped to twos for a hand-drawn feel · dynamic virtual camera · hard rim light, flat colour fields · block: soft GI gradients, plastic shading.

**2D cel anime (TV/film)** — clean lines, flat colour with hard-edged shadow shapes, painted backgrounds, highlights in the hair · characters on twos/threes, held frames, lip flaps · multiplane pans, background slides, lens flares and light leaks, rack-focus blur on painted layers · block: 3D render, smooth interpolated motion.

**Anime action / sakuga fight** — everything from 2D anime plus: smear frames, speed lines, impact frames, hit-stop, extreme foreshortening (fist toward lens), drawn debris and dust shapes, a dramatic held pose · camera: fast tracking, wide-lens push into the action, rotating camera on the peak, swirling projectile trails · block: realistic slow motion blur, CG camera smoothness.

**Painterly 2D / watercolour** — visible brush strokes, wet edges, paper texture, soft bleeds · limited animation, gentle holds · slow pans across painted plates · light painted into the image · block: crisp vector edges.

**Oil-paint animation (paint-on-glass)** — every frame a painting, strokes shift and "boil" between frames, impasto texture · motion through strokes reforming; scene transitions morph by repainting · camera moves feel painted, not optical · block: clean CG, stable textures.

**Ink wash (sumi-e)** — black ink gradients on rice paper, negative space, a single accent colour · strokes form and dissolve · block: full colour, hard outlines.

**Claymation / plasticine stop-motion** — matte plasticine with thumbprints and tool marks, slightly lumpy forms, bead eyes, chunky hands · 12 fps on twos, slight surface "boil" between frames, no motion blur, snappy poses · miniature set camera: macro/tilt-shift shallow DOF, small practical lights, handmade props · block: smooth CG plastic, 24 fps fluidity, motion blur, frame interpolation.

**Puppet / felt stop-motion** — fabric, felt fibres, stitched seams, wire armature feel, glass or button eyes · 12 fps, tiny jitter in fabric · miniature lighting · block: CG cloth simulation.

**Paper cut-out / papercraft** — layered paper with visible cut edges, cast shadows between layers, paper grain · limbs move on pins (rotations, no deformation), layers slide · multiplane camera · block: volumetric 3D shading.

**Silhouette / shadow puppet** — black cut-out figures against a lit coloured or textured backdrop · jointed limb motion · flat staging, side profile · block: front-lit faces.

**Sand / charcoal / pencil** — images drawn and erased frame by frame, smudge trails, morphing transitions · boiling lines · block: clean static textures.

**Rotoscope** — realistic human motion traced into flat graphic shapes, slight line boil · block: either fully photoreal or fully cartoon motion.

**Mixed-media comic look** — halftone dots, offset-print colour misregistration, ink hatching, variable frame rate (on twos for characters, ones for camera), onomatopoeia shapes (only if text is wanted) · block: uniform smooth CG.

**Pixel art** — fixed pixel grid, limited palette, no anti-aliasing, sprite-like animation at low frame counts · camera moves in whole-pixel steps · block: smooth gradients, sub-pixel blur.

**Low-poly / retro 3D** — faceted geometry, flat or vertex shading, low-res textures, optional texture wobble · block: high-poly smoothness.

**Voxel** — cube-built world and characters · block: curved surfaces.

**Motion graphics / flat vector** — geometric shapes, flat colours, eased transitions, kinetic typography only if text is wanted · block: texture, realism.

**Rubber-hose 1930s cartoon** — noodle limbs, pie-cut eyes, white gloves, black-and-white or early colour, film scratches · bouncy cycles on ones · block: modern rendering.

**Mid-century limited animation** — flat graphic shapes, textured colour fields, minimal in-betweens, stylized backgrounds · block: full animation, depth.

**Chibi / super-deformed** — 2–3 head proportion, exaggerated expressions · usually comedy beats inside another style.

**Photoreal live-action cinematic** — real optics, film grain or clean digital, motivated light, natural skin texture · camera with real equipment logic (dolly, crane, Steadicam, handheld) · block: "AI glossy" skin, over-sharpening.

**Documentary / handheld / found footage** — handheld with operator logic, available light, imperfect framing, focus hunting · block: perfect composition, glossy grade.

**Noir** — high-contrast black-and-white or desaturated, hard key with deep shadows, venetian-blind patterns, wet streets · low angles, slow dolly · block: flat soft light.

**Wuxia / martial arts** — flowing fabric, wire-assisted leaps, bamboo/rooftop arenas, wind as a character · wide tableau + slow motion on landings · block: modern objects.

**Music video / dance** — camera choreographed to beats, cuts on downbeats, speed ramps, bold colour · block: random cuts off the beat.

**Commercial tabletop / product** — macro, high-speed slow motion of liquids and particles, motion-control precision moves, clean light, hero shot at the end · block: handheld randomness.

**Tilt-shift miniature / diorama** — real or CG world shot to look toy-sized: high angle, strong top/bottom blur, saturated colours, slightly sped-up motion · block: normal depth of field.

**Woodblock print / linocut / stained glass** — carved line texture, flat colour plates, paper grain, or lead-lined glass panels with transmitted light · motion as stepped, graphic shapes · block: soft gradients.

**Retro 80s/90s anime (OVA/VHS)** — cel grain, chromatic bleed, VHS noise, heavy shadows, glowing lights, sunset palettes · block: clean digital look.

**Horror analog** — VHS or 16mm grain, underexposure, slow creeping push-ins, long static holds, sound-led scares · block: bright even light.

To build any other style, combine the 7 axes. Example: "paper cut-out wuxia" = axis 1 paper cut-out, axis 2 stepped rotations, axis 6 multiplane camera, axis 7 wuxia staging.

### 12.2 Style rules
- **Physics follows the style.** Stop-motion has no motion blur. Anime uses smears instead of blur. Live action uses real motion blur.
- **Frame rate follows the style.** Output can be 24 fps while the motion is "on twos". Say it.
- **Effects are drawn in the style's own medium:** clay fire is sculpted, anime fire is shaped flat colour, paint fire is strokes.
- **One style per piece**, unless the style switch is the story (memory sequence, dream). Then make the switch a designed transition.

---

## 13. Audio

### 13.1 Four layers
1. **Dialogue** — timestamped, named speaker, delivery cue, verbatim line.
2. **Foley / SFX** — timed to visible actions (footsteps, cloth, door, impact).
3. **Ambience bed** — continuous; state level changes ("dips to near silence for the refusal").
4. **Score** — toggle `include_score_cues: true | false`. When false, write "no background music" and keep rich foley and ambience.

### 13.2 Dialogue budget
- Natural speech is about **2–3 words per second**. A 3-second shot holds one short line, not four.
- One speaker per shot is the most reliable for lip-sync. For two speakers in one shot, keep the lines far apart in time and name each.
- Lock: "Dialogue is spoken only by the speaker named at each timestamp, lips in sync with their line; every other character's mouth stays closed."
- If the model has no audio, still write the sound sheet for post.

### 13.3 Sound as editing
J-cuts and L-cuts, sound bridges over transitions, silence before impact, a recurring sound motif tied to the five anchors.

---

## 14. Compilation for the model

### 14.1 Fit the model (verify current limits; they change often)
- Per-generation duration and shot capacity differ by model and version (current map and the 30 s playbook: Section 20). Some current models render 30 s in one pass; others need 2–6 separate generations. **Never let the model's maximum duration change the dramatic timing:** split the plan into clips at natural cut points.
- Many models honour **order** more reliably than exact timestamps. Use whole-second timestamps, keep beat windows ≥2–3 s, and use relative triggers ("when she lifts the bundle…") for critical events. Avoid 0.1 s precision inside a generation.
- Prompt length: video text encoders lose attention on very long prompts. Keep each clip's prompt dense. If over budget, compress in this order (cut last items first): **identity → action → camera → light → setup/geography → edit cues → sound → style texture → adjectives.**
- Negatives: use the model's negative field if it has one (write the unwanted thing itself, not "no X"). If it has no negative field, phrase positively ("clean frame with no text"), and do not mention things you do not want in models that tend to summon them.
- Bind references with explicit roles: "Miri matches @image1 — appearance and clothing only; ignore its background." Bind each character individually.

### 14.2 Compiled Prompt Template (per clip)
Order is fixed and front-loaded. Sections marked ✱ are verbatim copies from the bible and are identical in every clip.

```
FORMAT: Timed multi-shot, [N] shots, [XX] seconds. Cuts happen only at the stated points; the camera never cuts on its own.

CHARACTERS ✱: [Name] — [age, build, skin, face, hair, full wardrobe in layers, proportion anchor]. Matches @imageX.
              [Animal] — [species, gender, height anchor, full fur map, eyes, "wears no clothing"]. Matches @imageY.
PROPS ✱:      [material, colour, size vs hand, exact count and state].
LOCATION ✱:   [zone inventory: frame-left / centre / frame-right / foreground / background]. Matches @imageZ.
GEOGRAPHY ✱:  Axis between [A] and [B]; camera stays on the [world side]. [A] frame-left, [B] frame-right. Sun from [direction].
SETUPS ✱:     SETUP A — ... / SETUP B — ... (only the setups used in this clip)
FIRST FRAME:  [exact opening image; every figure already moving]. (If chained: continues from the previous clip's last frame.)

SHOTS:
0–4s · SHOT 1 · [TITLE] · SETUP A · [lens, height, camera move anatomy].
   [Blocking + action beats in order. Eyelines.]
   [time] NAME (delivery): "line"
   Silent life: [foreground beat] / [background motion].
4s HARD CUT
4–7s · SHOT 2 · ...
...
[last 1s] · TAIL HOLD (same shot, continuous): landed pose, breath/blink only, background continues, no new dialogue, no blocking change.

PERFORMANCE: [secondary motion, anticipation beats, catch-lights match key].
PHYSICS:     [dust settles within 1 s, cloth weight, contact shadows on every figure, material behaviour; style-specific motion blur rule].
LIGHT ✱:     [key source + direction + warmth, fill, practicals, atmosphere described visually; zone rules].
COLOUR ✱:    [earth base, cool accent, brightest focal highlight, contrast profile].
AUDIO:       Ambience [...]. SFX at [times]. [Score on/off]. Dialogue lip-sync lock.
STYLE ✱:     [Style Lock Block, including "no drift toward ..."].
OUTPUT:      [aspect], [resolution], 24 fps, [real-time / style motion rule], [XX] seconds.
LOCKS:       Same location, wardrobe, anatomy, prop count/state, light, screen direction, proportions in every shot. Each line spoken only by its named character.
AVOID:       [only failures that are likely for this clip and style; short list].
```

### 14.3 JSON orchestration schema (compact, compiles into the template)
```json
{
  "project": {"model": "", "aspect": "16:9", "fps": 24, "include_score_cues": false,
              "style_lock": "", "drift_block": ""},
  "bible": {
    "characters": [{"id": "", "ref": "@image1", "identity": "", "wardrobe": "", "voice": "",
                    "height_m": 0, "eye_height_m": 0, "proportion_anchor": ""}],
    "props": [{"id": "", "description": "", "count": 0, "scale_anchor": ""}],
    "location": {"ref": "", "zones": {"frame_left": "", "centre": "", "frame_right": "",
                 "foreground": "", "background": ""}},
    "geography": {"axis": "", "camera_side": "", "sun": "", "screen_positions": {}},
    "setups": [{"id": "A", "name": "", "position": "", "height_m": 0, "facing": "",
                "lens_mm": 0, "edge_anchors": ""}],
    "light": "", "colour": "", "ambience": ""
  },
  "anchors": {"emotion": "", "motif": "", "object": "", "turn": "", "final_image": ""},
  "clips": [{
    "id": 1, "duration_s": 0, "first_frame": "", "chained_from": null,
    "shots": [{"n": 1, "start": 0, "end": 0, "title": "", "job": "", "setup": "A",
               "size_angle": "", "lens_mm": 0, "camera": {"start": "", "trigger": "", "path": "",
               "speed": "", "end": ""}, "blocking": "", "action": [], "eyelines": "",
               "dialogue": [{"t": 0, "speaker": "", "delivery": "", "line": ""}],
               "silent_beat": "", "background_life": "", "sfx": [], "cut_out": "HARD CUT",
               "end_frame": ""}],
    "tail_hold": {"start": 0, "micro_motion": "", "background": ""},
    "prop_states": {}, "avoid": []
  }],
  "edit": [{"after_clip": 1, "transition": "", "audio": "", "handles_s": 0.5, "post": ""}]
}
```

---

## 15. Creativity engine (no slop)

### 15.1 Cliché blacklist — use only with a reason, and twist it
Slow-motion hero walk toward camera · drone flyover of mountains to open · orbit around the hero at the climax · rain on the window for sadness · teal-and-orange grade by default · lens flare on everything · a character looking at the horizon to end · glowing particles for "magic" · dolly-in on every line · symmetrical centre framing for everything.

### 15.2 Creative levers (pick 1–2 per piece; do not stack all)
- **Point-of-view inversion:** shoot the scene from the overlooked character's height or eyes (the fox's 0.4 m world, the toy's view).
- **Constraint as style:** one lens for the whole film; all shots from one height; no camera movement except one; only reflections.
- **Withhold and reveal:** hide the key object behind occlusion and reveal it with a camera move or a character's action.
- **Rhyme:** the first and last frames mirror each other with one changed detail (the motif paid off).
- **Scale shock:** cut from macro to extreme wide (or the reverse) at the turn.
- **Sound-led cut:** the next scene's sound pulls the cut.
- **Match-cut chain:** connect beats through shape, motion or colour.
- **Medium-native trick:** use what only this style can do — clay squash on a gasp, paper layers folding into the next scene, paint strokes re-forming into a new place, anime impact frame on a comic beat, sand sweeping into a new image, pixel art "level transition".
- **Silent storytelling:** carry the turn without dialogue; let a prop state change tell it.
- **The held reaction:** stay on the listener longer than feels comfortable.

### 15.3 Concept cards (Phase 3 output)
Give 3 concepts that differ in viewing strategy. For each:
`Title · Logline · Whose POV · Viewing strategy (what the audience knows when) · Signature shot · Camera language in one line · Why it beats the obvious version · Risk`
Choose one (or ask the user if they are present and the choice changes cost).

### 15.4 Signature shot
One shot designed to be the poster frame: unusual angle or optic, a strong composition idea, motivated by the turn. Write it with extra care and give it more time.

### 15.5 Specificity test
For every noun and verb in the prompt ask: "could this be more specific?" "Bread" → "a flat round loaf, flour-dusted, steam rising". "Walks" → "trudges, sandals scuffing the dust". Specific beats generic every time.

---

## 16. Output — the Production Package

Deliver in this order (skip parts the request does not need):

- **A. Director's treatment** — logline, five anchors, information strategy, beat map, chosen concept and why, signature shot. (Short.)
- **B. Bibles** — Style Lock Block; character, prop and location bibles with reference IDs; proportion sheet; light and colour lock.
- **C. Geography** — top-down description (or ASCII map), axis, camera side, Setup Library.
- **D. Shot list** — table: `# · Time · Setup · Size/angle · Lens · Camera move · Action · Dialogue · Sound · Cut out`.
- **E. Compiled prompts** — one per generation clip, filled template, each self-contained, with a one-line continuity hand-off between clips ("Clip 1 ends on Miri's hand on the bundle knot; Clip 2 opens on the same hand, same light").
- **F. Edit decision list** — cut points, transitions, handles, speed ramps, J/L cuts, what is post-only, grade note.
- **G. Sound sheet** — dialogue timings, SFX cues, ambience levels, score on/off.
- **H. Generation plan** — route (A/B/C), model per clip with the reason, asset list (style key, sheets, plates, keyframes, voice takes), CLI commands, QC gates (Section 20).
- **I. Prompt audit** (for "fix my prompt"): what works · what breaks generation · missing direction · continuity risks · model mismatches · corrected prompt.

Final prompts are in English unless the user asks otherwise. Explanations follow the user's language.

---

## 17. Linter (run before delivery, fix every fail)

**Story and creativity**
- [ ] Scene formula and five anchors are named.
- [ ] Every shot has a job; no decorative filler shots.
- [ ] A signature shot exists and is motivated.
- [ ] No banned slop words; no named emotions without a body.

**Camera and geography**
- [ ] Every camera move has a trigger and is written as start → path → speed → end.
- [ ] One primary move per shot; no contradictory moves; no km/h speeds.
- [ ] Every shot references a Setup; setup sentences are repeated verbatim in each clip.
- [ ] Axis and camera side are stated; left/right positions and eyelines are consistent; reverse angles recomputed.
- [ ] 30° rule respected (or jump cut declared).
- [ ] Angle variety: no more than two consecutive flat eye-level medium shots on the same lens without a reason.
- [ ] Re-establishing shot after 3–4 tight shots.

**Proportion and continuity**
- [ ] Heights, eye heights and relative-scale anchors are stated and identical in every clip.
- [ ] Head-unit ratio fits the style and does not change.
- [ ] Wardrobe, anatomy, prop count and state match across cuts.
- [ ] Chained clips: first frame anchored to the previous last frame and canonical references re-bound.

**Performance and life**
- [ ] Every silent window of 1 s or more has a foreground beat and background life (or declared held stillness).
- [ ] Active beats land before the final 1 s tail hold; the tail hold has only micro-motion.
- [ ] Every line has a timestamp, a named speaker, a delivery cue, and fits the 2–3 words/second budget.

**Optics, light, style**
- [ ] Lenses in mm; macro used correctly; motion-blur rule matches the style.
- [ ] Kelvin values are realistic and paired with descriptive words; atmosphere described visually.
- [ ] Style Lock Block covers all 7 axes and names the drift to block.

**Model fit**
- [ ] Each clip is within the model's duration and shot capacity; shots ≥2 s inside a generation.
- [ ] Identity, action and camera are in the first third of each prompt.
- [ ] Negatives placed according to the model (field vs positive phrasing).
- [ ] Each reference image has an explicit role.
- [ ] Production route chosen; duration, aspect, resolution and audio are set as flags, not written in the prompt; the live schema was checked.

---

## 18. Failure diagnosis and repair (after generation)

Repair only what failed. Do not rewrite the whole prompt for one fault. Distinguish "the prompt was unclear" from "the prompt was clear and the model did not execute" — for the second, change the method (keyframe, reference, split the shot), not just the wording.

| Symptom | Likely cause | Fix |
|---|---|---|
| Zoom instead of dolly | move described ambiguously | describe parallax: "foreground slides past the edges, focal length fixed" |
| Pan instead of truck | same | "camera slides sideways on a track, background moves slower than foreground" |
| Subject spins instead of orbit | orbit not anchored | "the subject stays still; the camera circles from her left to her front" |
| Camera drifts on a static shot | no lock phrase | "locked-off tripod, no pan, no zoom, no drift"; use the model's camera-fixed setting |
| Left/right flip after a cut | axis not stated per clip | add GEOGRAPHY and SETUP sentences to every clip; edge anchors |
| Character size changes | no proportion anchors | add heights + relative anchors + scale-lock shot as reference |
| Face or outfit drift | identity block weak or late | move identity to the top, full wardrobe list, bind reference with role |
| Extra or duplicated character | crowd words, unbound refs | count characters: "exactly three characters in frame"; bind each ref individually |
| Prop count changes | count not restated | restate exact count and state in each shot it appears |
| One continuous take, no cuts | cut syntax missing | explicit shot headers + "HARD CUT" markers + "each shot uses a different angle" |
| Unwanted extra cuts | no cut discipline | "cuts happen only at the stated points"; fewer, longer shots |
| Frozen-looking frame | no silent-beat life | add foreground micro-acting and background life |
| Dialogue too fast or wrong speaker | too many words; two speakers close together | cut the line; one speaker per shot; lip-sync lock sentence |
| Clay looks like smooth CG | style axes missing | add thumbprints, 12 fps on twos, no motion blur, miniature DOF, drift block "not smooth CG" |
| Anime looks 3D | render axis missing | flat 2-tone cel shading, ink lines, on twos, painted background, "not 3D render" |
| Style drifts to photoreal | style lock at the end only / too short | full Style Lock Block, repeat it, name materials |
| Subtitles or music appear | summoned by mentions | use the negative field; remove any mention of text; audio off and add sound in post |
| Fight looks floaty | no contact chain | anticipation → contact → reaction → recovery; hit-stop; shake with settle |
| Effects appear early | effect not gated | "the glow appears only after the hand touches the stone" |
| Lighting changes between clips | light lock not verbatim | paste the identical LIGHT ✱ sentence in every clip |

---

## 19. Worked example (compact): v1 scene, re-directed

**Five anchors:** emotion — hopeful pride · motif — circles (round cakes, round oven mouth, round sun) · object — the cloth bundle · turn — Ima refuses, then sees the cakes · final image — three cakes on Ima's open palm, Nim's nose entering frame.

**Signature shot:** SHOT 4, from Nim's height (0.35 m), the bundle opens above camera like a lid, the cakes silhouetted against the sun — the circle motif in one frame.

**Clip 1 of 3 (10 s, 3 shots) — compiled**
```
FORMAT: Timed multi-shot, 3 shots, 10 seconds. Cuts happen only at the stated points; the camera never cuts on its own.

CHARACTERS: Miri — 7-year-old girl, 1.20 m, slim, warm olive skin, round face, dark brown eyes, thick black braid; undyed linen tunic, dusty-indigo over-dress with a woven ochre border, red sash, small clay pendant, laced leather sandals. Her head reaches Ima's chest. Matches @image1.
Nim — young male fox, 0.45 m at the shoulder, ear tips reach Miri's hip; golden-orange fur, cream chest, cheeks and muzzle, oversized upright ears with dark-brown tips, dark-brown lower legs, bushy tail with a cream-white tip, amber eyes. He wears no clothing. Matches @image2.
PROP: small off-white cloth bundle tied with a knot on top, as wide as Miri's torso, held against her chest, closed.
LOCATION: ancient hillside village lane at early morning. Frame-left: courtyard with domed clay oven, mouth glowing. Foreground: low curved limestone wall. Frame-right: dirt lane rising to flat-roofed clay houses. Matches @image3.
GEOGRAPHY: Miri and Nim run down the lane from the background toward camera and veer frame-left to the wall. Nim always frame-right of Miri. Sun from high frame-right.
SETUP A — camera 1.1 m high at the foot of the lane, facing up the lane, 28mm. Oven mouth on the left third, wall along the bottom edge, horizon on the upper third, level.
SETUP B — camera 1.1 m high (Miri's eye level) in the lane, facing the wall with the oven behind it, 50mm. Limestone wall behind Miri at hip height, oven glow soft in the background.
SETUP C — camera 0.35 m high just behind the wall, facing the lane, 32mm, wall cap blurred along the bottom edge.

SHOTS:
0–4s · SHOT 1 · ARRIVAL · SETUP A · locked-off.
   Miri already running down the lane hugging the bundle, Nim bounding beside her, frame-right of her. Sandals kick up ochre dust that settles within a second. At about 3s they veer frame-left toward the wall.
4s HARD CUT
4–7s · SHOT 2 · NIM'S QUESTION · SETUP C · camera slides sideways on a track, slower than Nim, as he skids to a stop beside the wall; the wall cap passes in the foreground. Ends as a medium shot of Nim, Miri's legs frame-left.
   Nim's ears flick forward, nose twitches toward the bundle.
   5s NIM (eager, sniffing at the bundle): "Is it bread?"
7s HARD CUT
7–10s · SHOT 3 · THE SECRET · SETUP B · locked-off. Medium close-up, Miri frame-centre-right, oven glow soft in the background behind her.
   She tightens both arms around the bundle, chin lifts, a small proud smile.
   8s MIRI (whispering, delighted): "Better."
   9–10s TAIL HOLD: she holds the bundle, breathing, a slow blink; behind her a hen pecks in the courtyard and woodsmoke curls frame-left. No new dialogue, no blocking change.

PERFORMANCE: braid and tail follow through and settle after each stop; warm catch-lights from frame-right in every eye.
PHYSICS: dust settles within 1 second; the bundle swings with real weight; paws leave light prints; every figure casts a soft contact shadow on the packed earth; natural motion blur only on the running.
LIGHT: low early-morning sun, warm golden-neutral (about 3500K), from high frame-right; soft bounce off pale clay walls; warm ember glow from the oven mouth frame-left; a light dry haze softens the far rooftops while the midground stays crisp.
COLOUR: warm earth base of rose-beige clay and ochre lane; Miri's dusty-indigo dress is the single cool accent; Nim's golden-orange fur is the brightest focal highlight; soft contrast, lifted shadows.
AUDIO: ambience of hens, a distant goat, oven crackle, quiet village chatter. SFX: running sandals 0–3s, paw skid at 5s, cloth rustle at 7.5s. No background music. Dialogue spoken only by the named speaker, lips in sync; other mouths closed.
STYLE: high-end 3D stylized animated feature; full animation with squash-and-stretch and strong anticipation; soft rounded forms with tactile clay, limestone, linen, fur and wood textures; no outlines; warm painterly global illumination; real-camera depth of field. The style stays identical in every shot; no drift toward photoreal or 2D.
OUTPUT: 16:9, 4K, 24 fps, real-time speed, 10 seconds.
LOCKS: same village, wardrobe, fox anatomy, closed bundle, light direction, screen positions and proportions in every shot. Each line spoken only by its named character.
AVOID: extra characters, visible cakes (bundle stays closed in this clip), modern objects, harsh noon light, text, logos.
```

---

## 20. The 30-second production playbook (latest models + Higgsfield CLI)

Model facts below come from the live Higgsfield catalog (checked 2 Dec 2026) and the official `higgsfield-ai/skills` repo. Model IDs, limits and flags change often: **run `higgsfield model get <id> --json` before every project** and trust the live schema over this table.

### 20.1 Model map — which model for which job

**Video generation**
| Need | Model ID | Length | Why / notes |
|---|---|---|---|
| Default: single-pass 30 s, multi-shot, identity refs, native audio | `seedance_2_5` | 4–30 s | Modes `t2v` (no media) · `omni_reference` (refs + start/end frame) · `video_edit` · `video_extension`. Up to 30 image + 10 video + 10 audio refs. **`draft` mode: 480p preview, then finalize the same take with `draft_job_id`** |
| Cheap drafts / animatics | `seedance_2_5_flash` | 4–30 s | ≤720p, same modes |
| Director controls (camera body, lens, aperture, era, genre, pacing, light rig, palette) | `cinematic_studio_video_4_0` | 4–30 s | Set optics and light with its control params instead of prose. First item in `light_custom` is the key light |
| Keyframe-driven shot (start → ordered middle frames → end) | `kling4_0` | 3–30 s | `image-to-video` mode accepts ordered middle frames; up to 7 element IDs for identity; 4K / HDR |
| Per-shot prompt list in one job | `kling_o3_image_reference`, `kling_o3_flf`, `cinematic_studio_video_3_5` | ≤15 s | `multi_shots true` + `multi_prompt` = `[{prompt, duration}]`. Cinema Studio 3.5: set `prompt_language en` (its default is `zh`); put the Style Lock Block in `style_prompt` (≤2000 chars) |
| Storyboard frames → motion | `flux_3_video` | 5–20 s | Start, ordered intermediate frames (≤10), end; can continue an existing video |
| Long shots with prompt reasoning | `wan3_0`, `wan3_0_prime` | 2–30 s | `enable_thinking true` for complex blocking; `start_image` cannot be combined with refs |
| Lower-cost 30 s at 1080p | `magi_2` | 4–30 s | `seed` for repeatable takes; first/last frame OR refs, not both |
| Several takes per submit | `minimax_h3`, `minimax_h3_max` | 4–15 s | `batch_size` 1–4, so you can pick the best performance |
| Photoreal hero shot | `veo3_1` | 4 / 6 / 8 s | Start image only; ≤8 s of speech |
| Stylized / anime-like experiments | `grok_video_v15`, `wan2_6` | ≤15 s | |
| Physics-heavy, silent | `minimax_hailuo` | 6 / 10 s | No audio |
| Native 4K | `seedance_2_0` | 4–15 s | |
| Dialogue scene from recorded voices | `intone` | 4–30 s | 1–2 characters; voice files drive the lips; up to 5 shots |
| Performance capture (fight, dance) from your own phone video | `hf_mult_motion_control` (Genjutsu), `kling3_0_motion_control` | — | A reference video drives the characters in reference images |

**Edit and repair** — `seedance_2_5` `video_edit` and `video_extension` (forward/backward) · `videoshop_edit` (change only what is inside a selection box) · `videoshop_relight` · `videoshop_camera_move` (re-film a clip with a new move or angle) · `videoshop_genjutsu` / `hf_mult_replace_object` (swap an object) · `kling_video_edit` · `flux_3_video_edit` · `gemini_omni_flash_1_2` (`extend`) · workflows `reframe` (new aspect ratio) and `draw_to_video` (edit from a sketched frame) · `sync_so` (lip-sync) · `dubbing` · `voice_change`.

**Finishing** — `topaz_video` / `bytedance_video_upscale` (upscale after edit lock) · `topaz_hyperion_2_5` (SDR → HDR) · `fps_boost` (**never** on anime animated on twos or on stop-motion) · `video_deflicker` (**never** on stop-motion boil) · `video_background_remover` / `sam_3_video` · `depth_anything_video`.

**Pre-production images**
| Asset | Model ID |
|---|---|
| Style key, setup plates, shot keyframes (up to 16 refs) | `gpt_image_2_6` |
| Cartoon / illustrated characters | `nano_banana_2` (live catalog name: Nano Banana 2) |
| Highest-fidelity frames, text, diagrams | `nano_banana_pro` |
| Expand one master frame into coverage shots | `nano_banana_2_shots` |
| Character turnaround sheets; edits that must keep everything else unchanged | `seedream_5_5` |
| Empty location plates (prompt-only) | `soul_location` |
| Cinematic stills / concept frames | `soul_cinematic`, `cinematic_studio_2_5` |
| Real person identity | `higgsfield soul-id create` → `--soul-id` on `soul_2` / `soul_cinematic` |

**Audio** — `seed_audio` (SFX, ambience, voice-style) · `text2speech_v2` (dialogue, with a fixed `voice_id` + `voice_type`) · `sonilo_music` (score) · `mirelo_text_to_audio` (SFX). **Hook test** — `brain_activity` (Virality Predictor) scores the attention of the finished cut.

Note: the `higgsfield-ai/skills` docs map `nano_banana_2` to Nano Banana Pro, but the live catalog lists it as Nano Banana 2 with a separate `nano_banana_pro`. IDs move, so always check `higgsfield model list`.

### 20.2 Choose a production route

| Route | How | Use when | Risk |
|---|---|---|---|
| **A. Single pass** | One 30 s generation (`seedance_2_5`, `cinematic_studio_video_4_0`, `kling4_0`, `wan3_0`, `magi_2`) | Dialogue or drama in one location, ≤8 shots, continuous ambience | A weak middle stage drags down everything after it; repair with `video_edit` on that span |
| **B. Clusters** | 2 × 15 s or 3 × 10 s, chained (end frame of clip N → start frame of clip N+1, same refs) or `video_extension forward` | Long single pass drifts in its second half; different sections need different models | Seams; hide them on a cut or on motion |
| **C. Shot by shot** | Keyframe per shot → image-to-video per shot (3–6 s with handles) → edit | Fights, complex camera moves, stylized animation, product precision, "no compromise" quality | Most work; continuity depends on your bibles |

**Recommended hybrid for top quality:** make a Route A `draft` of the whole 30 s at 480p to lock timing and story. Finalize it with `draft_job_id` if it works. Otherwise keep its good spans and regenerate only the failing shots via Route C, then assemble.

### 20.3 Timing blueprint for 30 s

| Time | Beat | Shots | Job |
|---|---|---|---|
| 0–3 s | Hook | 1 | Already in tension at frame 1, every figure moving |
| 3–8 s | Context | 1–2 | Geography, who and what is at stake (establish + scale-lock shot) |
| 8–14 s | Pressure | 2 | Desire meets obstacle |
| 14–18 s | Turn | 1–2 | The break; usually a held reaction or silence |
| 18–24 s | Escalation / signature shot | 1–2 | The poster frame lives here |
| 24–27 s | Impact / payoff | 1 | The decisive image or action |
| 27–30 s | Aftermath + final image + 1 s tail hold | 1 | The image the viewer carries out |

- **Shot count:** drama 6–9 · comedy 7–10 · commercial 8–12 · action 10–16 (Route C) · music video cut to the beat grid.
- **Single-pass windows ≥3 s**, one core action + one camera move per window, and a visible **end state** for each window.
- **Dialogue budget:** about 2–3 words per second of the spoken window. For a 30 s drama, roughly 40–60 spoken words leaves room for silence. Generate and measure voice takes before the picture when timing matters.

### 20.4 Single-pass prompt skeleton (Seedance 2.5 `omni_reference`, Cinema Studio 4.0)

Generation parameters (duration, aspect ratio, resolution, audio) go in **flags, not in the prompt**. References carry static appearance, so the prompt carries action, camera and change. Do not re-describe what a reference already shows.

```
<One-line logline and tone.>

[References] Bind each asset individually, with its role:
<Character A> = @Image 1 — face, hair and clothing only.
<Character B> = @Image 2 — appearance only.
Location = @Image 3 — layout and materials only; ignore any people in it.
Style key = @Image 4 — rendering look only; do not copy its composition.
@Image 5 is the first frame.

[Global] Geography and axis in world terms. Setup sentences (A/B/C...). Proportion anchors.
Light lock. Colour lock. Style Lock Block. Performance register for the whole piece.

[Prohibitions] Only this scene's likely collapse points (e.g., "the bundle stays closed until 18 s",
"no extra villagers in the foreground", "no subtitles, no background music").

[0–4s] SHOT 1 · SETUP A · camera anatomy. Action. Eyelines. End state: <visible state>.
   Subtext: <why the character does it, one line>.
[4–7s] SHOT 2 ...
...
[29–30s] TAIL HOLD: landed pose, breath and blink only, background continues.

[Maintain consistency] Identity, wardrobe, prop count and state, screen direction, proportions, light.
```

Extra techniques for the latest multi-reference models:
- **Directive + subtext:** after each window's physical directive, add one line of intent. Models act better when they know why.
- **Triggers beat raw seconds** for anything tied to performance: "when she says 'Better', Nim's ears flick".
- **Gate effects and reveals:** "the cakes appear only after the bundle opens at 18 s; no earlier appearance".
- **Keyframes in order:** "Use @Image 5 to @Image 8 as keyframes in this order", one key state per image. Separate images align better than one storyboard grid.
- **Camera path sketch:** a top-down route drawing can be a reference: "follow the camera route in @Image 9".
- **Declare priorities** when the prompt is dense: the subject that must survive, the shots that must appear, where the model may improvise, the mandatory final frame.

### 20.5 Step-by-step with the Higgsfield CLI

Flag names pass through from each model's schema, so confirm them with `higgsfield model get <id>`. Media flags accept a local path, an upload ID or a previous job ID, and are uploaded automatically.

```bash
# 0. Setup (once)
npm install -g @higgsfield/cli          # binaries: higgsfield, higgs
higgsfield auth login
higgsfield account status
higgsfield model get seedance_2_5 --json            # verify the live schema
higgsfield generate cost seedance_2_5 --duration 30 --resolution 1080p   # if supported, check credits first

# 1. Bibles: style key, characters, location
higgsfield generate create gpt_image_2_6 --prompt "<style key: medium, materials, light, palette>" \
  --aspect_ratio 16:9 --resolution 2k --quality high --wait --json > style.json
higgsfield generate create seedream_5_5 --prompt "turnaround sheet of <character>: front, three-quarter, side, back, neutral pose, height chart" \
  --image-references ./character_concept.png --wait --json > char_a.json
higgsfield generate create soul_location --prompt "<empty location, time of day, zones frame-left / right>" \
  --aspect_ratio 16:9 --wait --json > location.json

# 2. Setup plates and keyframes (one per Setup, characters in position)
higgsfield generate create gpt_image_2_6 --prompt "SETUP A frame: <setup sentence + blocking + edge anchors>" \
  --image-references <style_job_id> --image-references <char_a_job_id> --image-references <location_job_id> \
  --aspect_ratio 16:9 --resolution 2k --wait --json > setupA.json
higgsfield generate create nano_banana_2_shots --image-references <setupA_job_id> --wait   # coverage variants

# 3. Dialogue takes (when lip-sync or timing matters) — measure each take before making picture
higgsfield generate create text2speech_v2 --variant elevenlabs --voice_type preset --voice_id <id> \
  --prompt "<line>" --wait --json      # check the live schema for this model's text field

# 4. Route A: 30 s animatic draft, then finalize the approved take
higgsfield generate create seedance_2_5 --mode omni_reference --duration 30 --aspect_ratio 16:9 --draft true \
  --image-references <char_a> --image-references <char_b> --image-references <location> --image-references <style> \
  --start-image <setupA_frame> --prompt "$(cat clip_30s.txt)" --wait --json > draft.json
higgsfield generate create seedance_2_5 --draft_job_id <approved_draft_job_id> --resolution 1080p --bitrate_mode high --wait

# 5. Route C: one shot from keyframes (start → end)
higgsfield generate create kling4_0 --mode image-to-video --start-image shot04_start.png --end-image shot04_end.png \
  --duration 5 --resolution 1080p --prompt "$(cat shot04.txt)" --wait
#    or a ≤15 s multi-shot cluster with per-shot prompts
higgsfield generate create kling_o3_image_reference --multi_shots true --multi_prompt @cluster1.json \
  --image-references <char_a> --image-references <location> --duration 15 --mode pro --wait

# 6. Repairs (change only what failed)
higgsfield generate create seedance_2_5 --mode video_extension --extension_mode forward \
  --video-references clip1.mp4 --duration 5 --prompt "<continue: same light, same blocking...>" --wait
higgsfield generate workflow reframe --video final.mp4 --aspect-ratio 9:16 --resolution 1080p --wait

# 7. Hook test on the finished cut
higgsfield generate create brain_activity --video final.mp4 --wait
```

Run jobs with `--wait`. Save every job ID and result URL in a ledger as soon as it returns, so an interruption never forces a regeneration. Check the **first** finished clip for style and identity before submitting the rest.

### 20.6 Assembly (ffmpeg)

```bash
# Normalize each shot to one format and trim the handles (here 0.5 s each side)
ffmpeg -y -ss 0.5 -to 4.5 -i shot01.mp4 -vf "fps=24,scale=1920:1080:flags=lanczos,setsar=1" \
  -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 n01.mp4
# ...repeat per shot, then concatenate in story order
for i in 01 02 03 04 05 06 07 08; do echo "file 'n$i.mp4'"; done > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy cut.mp4
# Music bed ducked under the dialogue, then loudness-normalized (-14 LUFS for social)
ffmpeg -y -i cut.mp4 -i music.wav -filter_complex \
 "[0:a]asplit=2[dlg][sc];[1:a]aresample=48000,volume=0.35[m];[m][sc]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[duck];[dlg][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k final.mp4
```
- Every shot needs an audio track before concat. Add silence to silent clips with `-f lavfi -i anullsrc=r=48000:cl=stereo -shortest`.
- `fps=24` only drops or duplicates frames; it does not interpolate, so it is safe for anime and stop-motion.
- Do J/L-cuts, speed ramps and dissolves in an NLE or with `xfade`/`acrossfade`. Upscale and HDR only after the edit is locked.

### 20.7 QC gates (in order)
1. **Per clip:** decodes · correct duration and aspect · identity and wardrobe · prop count and state · left/right and eyelines · light direction · the camera move really happened (dolly vs zoom, orbit vs subject spin) · no text or logos · lips match the named speaker.
2. **Assembled cut:** watch at normal speed for story and rhythm, then muted for picture continuity, then audio only for sync, levels and seams.
3. **Hook:** run `brain_activity`. If the first 3 s score low, redesign the hook shot instead of adding effects.
4. Repair only the failed span: `video_edit` / `videoshop_*` / regenerate the shot. Rewatch the full cut after every repair.

### 20.8 Worked example — the full 30 s scene as one Seedance 2.5 pass

Flags: `--mode omni_reference --duration 30 --aspect_ratio 16:9 --resolution 1080p --generate_audio true`; refs @Image 1 Miri sheet, @Image 2 Nim sheet, @Image 3 Ima sheet, @Image 4 location plate, @Image 5 style key, @Image 6 SETUP A frame (first frame).

```
A small girl runs home with a secret gift; her busy mother refuses, then sees what it is. Warm, gentle comedy that turns tender.

[References] Miri = @Image 1 (face, braid, clothing only). Nim, young male fox = @Image 2 (appearance only, no clothing). Ima = @Image 3 (face, headscarf, clothing only). Village lane and oven courtyard = @Image 4 (layout and materials only, ignore any people). @Image 5 = rendering style only. @Image 6 is the first frame.

[Global] Courtyard and clay oven frame-left, lane rising frame-right, low limestone wall across the foreground, sun from high frame-right. Axis runs Ima (west) to Miri (east); all coverage from the south side, so Ima is frame-left, Miri frame-right, Nim always frame-right of Miri. Miri's head reaches Ima's chest; Nim's ear tips reach Miri's hip. Low warm early-morning sun (about 3500K), soft bounce off pale clay walls, ember glow from the oven mouth, light haze on the far rooftops. Warm earth palette; Miri's dusty-indigo dress is the only cool accent; Nim's golden fur and the honey cakes are the brightest highlights. High-end 3D stylized animated feature: soft rounded forms, tactile clay, linen and fur, squash-and-stretch with clear anticipation, warm global illumination, real-camera depth of field; no drift toward photoreal or 2D. Performance register: small, sincere, comic timing in the pauses.

[Prohibitions] The cloth bundle stays closed until 18s. Exactly three cakes, never more. No extra villagers in the foreground. No subtitles, no background music.

[0-4s] SHOT 1 · SETUP A, 28mm, 1.1 m, locked-off. Miri already running down the lane hugging the bundle, Nim bounding beside her; dust puffs settle within a second; at 3s they veer frame-left to the wall. End state: both skid to a stop by the wall.
[4-7s] SHOT 2 · SETUP C, 32mm at 0.35 m behind the wall, camera slides sideways slower than Nim. Nim's nose twitches toward the bundle. NIM (eager): "Is it bread?" End state: Nim's ears forward, eyes on the bundle.
[7-10s] SHOT 3 · SETUP B, 50mm at Miri's eye level, locked-off, MCU. She hugs the bundle tighter, chin up. MIRI (whispering, delighted): "Better." End state: proud small smile. Subtext: she has kept this secret all morning.
[10-14s] SHOT 4 · 40mm profile two-shot at 1.3 m, Ima frame-left at the oven, Miri enters frame-right holding out the bundle. Ima slides loaves out with a wooden peel, does not look. IMA (busy, kind): "Not now, little one." End state: Ima's back half-turned, Miri's arms still out.
[14-18s] SHOT 5 · 85mm close-up of Miri, very shallow focus, slow push-in that starts as her arms lower and stops on her eyes. Silent: eyes glisten, one swallow; behind her Nim's ears droop. End state: Miri looking down at the bundle.
[18-22s] SHOT 6 · SIGNATURE · 24mm from Nim's height 0.35 m looking up. Miri unties the knot; the cloth opens above camera like a lid; three round golden honey-date cakes glow against the sun. MIRI (small voice): "I made them for you." End state: the cakes held out, haloed by sunlight.
[22-26s] SHOT 7 · 50mm, camera pedestals down with Ima as she kneels to Miri's eye level, two-shot. Ima's hands go still, her brow softens, she cups the cakes from Miri's hands. End state: Ima at Miri's height, cakes in her palm.
[26-29s] SHOT 8 · 100mm macro top-down insert: three cakes on Ima's open palm, flour on her fingers; Nim's nose enters frame from the right and sniffs. End state: the final image.
[29-30s] TAIL HOLD: same shot, continuous. Breath and settle only; a hen pecks at the frame edge; woodsmoke drifts. No new dialogue.

[Maintain consistency] Same faces, clothing and fox markings in every shot; bundle closed until 18s; exactly three cakes after 18s; Ima frame-left, Miri frame-right throughout; sun direction unchanged; each line spoken only by its named character, lips in sync.
```

Route B version of the same scene: Clip 1 = 0–10 s (Section 19), Clip 2 = 10–20 s (shots 4–6), Clip 3 = 20–30 s (shots 7–8 + tail). Each clip starts from the previous clip's last frame and re-binds the same reference sheets.

---

## 21. Influences

This skill synthesises and extends ideas from: smixs/visual-skills (CC BY 4.0, Serge Shima — dramaturgy, details law, universal rules, Murch-based cutting, failure fixes, Seedance 2.5 stage structure and reference binding), 62656456/ai-film-skills (Apache 2.0 — axis and world/screen separation, camera-motion diagnostics, fight causality and the four speeds, production workflow), samuraigpt/generative-media-skills cinema-director (intent-to-camera mapping, movement collision guardrails), and higgsfield-ai/skills (MIT — Higgsfield CLI workflow, model routing, job ledger, block-based assembly and QC gates), built on top of the user's original 14-section multi-shot specification.
