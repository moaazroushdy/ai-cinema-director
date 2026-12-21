> **دمج zip 2026-12-21:** مهارة مكملة؛ العمق القانوني `skills/continuity-transition` والبوابة السريعة `skills/04-seamless-flow-and-multiframe`. محتواها الفريد (continuity packet + motion handoff record) محفوظ أدناه.

# Continuity Director Skill

## Core continuity packet
For each character maintain:
- Stable ID, face reference, front/side/three-quarter views.
- Age range, facial geometry, hair, skin tone, body proportions.
- Wardrobe layers, accessories, footwear, color palette.
- Voice identity and dialect (if dialogue).
For each scene maintain:
- Location map, entrances/exits, geography, props, lighting direction, weather, time.
- Screen direction and 180-degree axis.
- Character positions and movement vectors.

## Clip chaining protocol
1. Inspect the final frame of the outgoing clip.
2. Inspect the last 1–2 seconds when motion direction, gait, gaze, or camera trajectory matters.
3. Extract 3–6 representative frames: early tail, mid-tail, pre-end, final frame. Prefer fewer high-value frames over redundant references.
4. Record character pose, foot planted/swinging, facing direction, gaze, prop hand, camera height, focal length feel, camera velocity, background parallax, and light direction.
5. Use the final frame as the visual start anchor. Use tail frames/video as motion/camera reference if supported.
6. State which reference has authority: identity > scene geography > motion > style (adjust if user says otherwise).
7. Describe only the next action. Do not re-describe or redesign what is already visible.
8. State the exact continuation: "The same uninterrupted movement continues from the supplied final frame; no reset, no teleport, no new camera axis."
9. Review the join. If mismatch occurs, regenerate a bridge/transition shot or repair in editor; don't hide a bad join with an arbitrary dissolve.

## Motion handoff record
- outgoing_pose
- outgoing_facing
- outgoing_screen_direction
- footfall_phase
- gaze_target
- prop_state
- camera_position / height / movement / velocity
- focus_distance / focus_target
- scene_geometry
- incoming_first_action
- permitted changes

## Transition rules
Use motivated transitions: match-on-action, occlusion wipe, foreground pass, whip pan only when direction/speed match, motivated cut, or controlled dissolve for time passage. A transition must specify trigger, direction, duration, and destination composition.

## Cross-reference (2026-12-21 mirror)
Canonical depth stays `skills/continuity-transition/` (§14 there wires
the mirrored skills). The continuity packet above now also carries:
beauty lock (`skills/character-beauty-law/`), palette HEX lock
(`skills/natural-colour-palettes/`), anti-robotic motion rhythm
(`skills/anti-robotic-natural-motion/`), and declared camera angle
A/B/C/D + size/height/side (`skills/hollywood-camera-4cam/` §11).
