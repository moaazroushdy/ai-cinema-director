---
name: character-beauty-law
description: قانون جمال الشخصية — كل شخصية جميلة أولًا (وجه/تناسب/سيلويت/شعر/لبس/لون، متوسط ≥8 ولا محور <7 على بروف فريم قبل التوليد)، مستخرج من character-design + واجبات الريج في studio-stick-man-wow ومهيأ لشخصيات Flow (Character Sheet/Ingredients/Start Frame، ديزني/بيكسار ناضج راقٍ). بوابة مراحل 3-5 في PIPELINE.
---

# Character Beauty Law — قانون جمال الشخصية (Flow lane)

> Mirror note (owner order 2026-12-21): extracted from
> `studio-stick-man-wow/skills/character-design/SKILL.md`
> (§ Character Beauty Law, origin/main `5ad5fc6`) plus the rigging-duties
> section of `skills/character-rigging/SKILL.md` in that repo. In this
> repo the "drawing" is the Flow Character Sheet / Ingredients / Start
> Frame: beauty is locked in the sheet and proof frame before credits
> burn, then preserved clip to clip by
> `skills/continuity-transition/` (identity lock) and
> `skills/anti-robotic-natural-motion/` (motion must not deform it).
> Colour axis is scored with `skills/natural-colour-palettes/`.
> Style lane stays mature elegant Disney/Pixar — never silly kids'
> cartoon, never crude/kindergarten figures. Decisions (candidate
> choice, one-lever redesign) go through
> `skills/best-change-council/` with a context packet; production
> continues to the end without stopping for approval.

## Character Beauty Law (owner order 2026-12-21, BY DEFAULT)

Every character is designed to be **beautiful first, funny/cute second**.
Crude, lopsided or "kindergarten figure" drawing is a gate failure, not a
style. This law sits above lane grammar (stickman / suit-cast / painted
cartoon): the lane decides simplification, never appeal.

### Appeal construction
- **Proportions:** declared head-unit ratio per cast (hero 5.5-6.5 heads
  painted lane, chibi/kid 3-4, suit-cast round-head per reference lock);
  head, torso, limbs in harmonious ratio, no accidental long neck, tiny
  hands, or legs of unequal length. Symmetry where anatomy is symmetric.
- **Face:** big expressive eyes (iris + highlight + upper-lid line, gaze
  readable at 168px), brows that carry emotion, nose/mouth placed on a
  declared face grid (eyes ~mid-head, mouth below nose with breathing
  room), soft cheek volume. No scary, hollow, or mismatched eyes.
- **Silhouette:** clean, readable in pure black at 168px; hair mass,
  shoulders, costume shape identify the character without colour/face.
  No tangent limbs merged into torso, no detached head/hands.
- **Hair:** groomed shape with a designed silhouette (mass + 2-3 strand
  breaks + highlight band), never a scribble cap or bald-by-accident.
  Hijab, when cast, is elegant draped cloth with fold logic, same bar.
- **Costume:** elegant, fitted, trait-coded (palette-and-costume-casting);
  clean edges, declared accessory max 2, shoes/feet finished, never
  placeholder rectangles.
- **Facial hair is a declared trait**, never an accident of shading:
  young hero = clean-shaven by default; beard/moustache only when the
  cast sheet declares age/role/status reason, drawn as a groomed shape
  with clean cheek/neck lines.

### Beauty rubric gate (proof frames, before render)
Score the character lineup + face close-up + full-body proof frame,
0-10 per axis: **face / proportions / silhouette / hair / costume /
colour**. Pass = **average >= 8 AND no axis < 7**. Any axis < 7 = redesign
that axis (one lever, bounded rounds), re-proof, re-score; never render
a full film hoping motion hides weak design. Scores + proof frames are
filed in the film package; the proof/start frame is approved by `skills/best-change-council/` against this rubric and the reference (context packet first) and production continues without stopping for approval.
Tournament when designing new cast: 5-8 candidates -> beam 3 -> blind
pairwise on the rubric; predicted-vs-owner verdict logged.

## Character Beauty Law — rigging duties (owner order 2026-12-21, BY DEFAULT)

The rig must **preserve** the approved beauty (character-design beauty
law: appealing proportions, harmonious features, big expressive eyes,
clean silhouette, groomed hair, elegant costume, facial hair only as a
declared trait — young hero clean-shaven by default), never deform it:
- Joints at anatomical pivots; bending never collapses silhouette,
  stretches the face, or detaches head/hands/feet at any pose extreme.
- Squash-and-stretch is volume-preserved and returns to the approved
  proportions; eye size/highlight and hair mass survive every pose.
- Costume follows the body with cloth logic (hem, sleeve, hijab drape),
  no clipping through limbs, no rigid-board clothing.
- Proof gate before render: lineup + face close-up + full-body proof
  frames scored on face / proportions / silhouette / hair / costume /
  colour — **average >= 8, no axis < 7** — plus a pose-extreme strip
  (reach, crouch, turn, run) re-checked for silhouette/face damage.
  Fail = fix rig/design one lever at a time, re-proof; no full render.

## Flow proof gate (this repo)
- Proof set per character before Stage 5: lineup, face close-up,
  full-body Start Frame — scored on the six axes above (avg >= 8, no
  axis < 7), scores filed in the film package.
- The winning sheet becomes the fixed Ingredients + verbatim CHARACTERS
  prompt block in every clip and every account; beauty drift between
  clips (face/hair/costume morph) is a QC-5/QC-6 failure, fixed by
  regenerating that clip only.
- Facial hair, hijab drape, accessories (max 2) are declared traits on
  the cast sheet, never generation accidents.
