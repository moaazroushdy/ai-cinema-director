<!-- دمج zip 2026-12-21: قالب برومبت شوت واحد؛ القوالب الأعمق في PROMPT_TEMPLATES.md بنفس المجلد. -->

# Shot {{SHOT_ID}} — {{SHOT_PURPOSE}}

**Duration / format:** {{DURATION}} / {{ASPECT_RATIO}}  
**References:** {{ASSET_MAP}}  
**Start state:** {{START_STATE}}  
**End state:** {{END_STATE}}

**Identity lock:** {{CHARACTER_LOCK}}  
**Blocking:** {{POSITIONS_AND_ACTION}}  
**Camera:** {{SHOT_SIZE}}, {{ANGLE}}, {{LENS_FEEL}}. One primary move: {{MOVE}}. Start {{START_CAMERA}}; end {{END_CAMERA}}.  
**Focus:** {{FOCUS_TARGET_AND_BEHAVIOR}}  
**Light / look:** {{LIGHTING}}, {{COLOR}}, {{STYLE}}  
**Sound:** {{DIALOGUE}}, {{AMBIENCE}}, {{FOLEY}}, {{MUSIC}}  
**Continuity:** Preserve {{LOCKED_ELEMENTS}}. The action continues from {{PREVIOUS_END_STATE}}. No teleport, no axis jump, no wardrobe/face/environment drift.

## Positive prompt
{{PROMPT}}

## Avoid
{{NEGATIVE_CONSTRAINTS}}

## Handoff to next shot
{{NEXT_SHOT_HANDOFF}}

**Arabic dialogue review (owner law 2026-12-21):** spoken version checked
against `skills/arabic-tashkeel-prompts/references/egyptian-tashkeel-rules.md`
(prefixes ب/هـ/م, qaf/hamza decision, ة→هْ at pause, dangerous words fully
vocalized, no ellipsis) + `python3 scripts/tashkeel_lint.py` exit 0 before
generation. Screen/caption text is a separate clean version; verse number
isolated `(النجم: ٣٩)`; recitation in edit = frozen picture + silence.
