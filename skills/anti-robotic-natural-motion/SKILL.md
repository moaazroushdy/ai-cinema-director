---
name: anti-robotic-natural-motion
description: قانون الحركة الطبيعية ضد الروبوتية — ease/anticipation/overshoot/arcs/overlap/breathing idle وتوقيت متنوع، مستخرج من character-rigging في studio-stick-man-wow ومهيأ لشخصيات Flow بلغة برومبت حركة صريحة (لا حركة خطية/متزامنة/مجمدة) وبوابة QC على فريمات الكليب. مراحل 4-6 في PIPELINE.
---

# Anti-Robotic Natural Motion — الحركة الطبيعية مش روبوتية (Flow lane)

> Mirror note (owner order 2026-12-21): extracted from
> `studio-stick-man-wow/skills/character-rigging/SKILL.md`
> (§ Anti-robotic natural motion, origin/main `5ad5fc6`). The source
> law was written for code-rigged characters; **it applies to Flow
> characters too** — in Flow there is no rig to ease, so the easing,
> anticipation, overlap and idle life must be *written into the prompt
> motion language* of every clip and then verified on the generated
> frames. A clip whose motion reads robotic is a QC-5 failure:
> regenerate that clip only with stronger motion language (one lever,
> decided by `skills/best-change-council/`), never accept and move on.
> Continuity of the motion vector across the join stays owned by
> `skills/continuity-transition/`; beauty preservation by
> `skills/character-beauty-law/`.

## Anti-robotic natural motion (owner law 2026-12-21)

Owner correction on «خطوة واحدة تكفي»: «خليه يتحرك حركات احسن شوية
ماتخليش حركته روبوتية وضيف دا للاسكيلات» — movement must read human,
never robotic. This is a hard law for every rigged character in this
studio, on top of the Gemini round-2 rig defaults above (which it
sharpens, never replaces):

- **Ease in/out EVERYWHERE — no linear motion.** Every joint, prop and
  camera move accelerates and decelerates (sine/power/back/spring
  curves). Constant velocity = robotic = reject. Linear interpolation
  is banned for acting motion; the only exception is a declared
  mechanical object (conveyor, clock hand) whose story IS mechanical.
- **Anticipation / overshoot / settle on every action.** Wind up
  opposite the move first (crouch before jump, pull back before reach),
  pass the target slightly, then settle into the pose. A gesture that
  starts at full speed and stops dead is a robot gesture.
- **Arcs, not straight lines.** Hands, head, hips and props travel on
  curved paths; straight-line joint paths read as machine slides.
  Check the path, not just the endpoints.
- **Overlapping action + follow-through.** Body parts do not start or
  stop together: torso leads, arms lag 2-4 frames, head/hair/clothes
  trail further; after the body stops, loose parts keep moving and
  settle (follow-through). Synchronised start/stop of all joints is
  the #1 robotic tell.
- **Secondary motion always on:** hair, scarf/sleeves/hem, beard (when
  the cast sheet declares one), held props lag, overshoot and settle
  after the primary move — never glued rigidly to the body.
- **Weight shift + breathing idle.** Standing is never frozen: weight
  shifts foot to foot, hips sway slightly, shoulders rise/fall with
  breath (torso scale ±0.8% sine or equivalent), small head drift.
  Idle is a living loop, not a held pose.
- **Varied timing.** No metronome: gesture durations, blink intervals
  (2-4s, staggered per character), step cadence and reaction delays
  vary by beat and character. Identical repeated cycles (same walk
  loop, same blink period) read as a machine — add per-cycle variation.
- **Eye/head leads.** Gaze saccade (80-140ms) fires BEFORE the head
  turns, head before shoulders, shoulders before hips — the body
  follows the intention, never rotates as one rigid block.
- **On-twos option, declared per film:** 2-frame holds for a
  hand-drawn cadence where the lane wants it — deliberate and even,
  never accidental judder mixed with smooth motion.

### Anti-robotic QC gate (all must pass; evidence in package)
- [ ] No constant-velocity joints: sampled-frame check — extract
      frames every 3-4 frames across each action (or read joint angles
      from the rig at equal time steps) and verify spacing is uneven:
      small steps at start/end (ease), large in the middle, overshoot
      visible past the target before settle. Even spacing = linear =
      FAIL, re-ease before owner view.
- [ ] No frozen idle >0.5s: any character on screen keeps breathing /
      weight shift / micro head drift; a pixel-identical hold longer
      than 0.5s (outside a declared freeze gag) = FAIL.
- [ ] Overlap visible in strip: arms/head/hair/clothes start and stop
      on different frames than the torso in the ≥14-frame strip.
- [ ] Arcs checked on the biggest gesture per shot (hand path curved,
      not a straight slide between poses).
- [ ] Timing varied: no two consecutive gestures/blinks/steps share
      identical duration by construction.

## Flow prompt motion language (write it, don't hope for it)
Every clip prompt carries, beside the identity lock and the one action:
- **Easing words:** `eases in, accelerates, then decelerates and settles`
  — never bare `moves/walks/turns` at implied constant speed.
- **Anticipation + overshoot:** `small wind-up opposite the move first,
  slight overshoot past the target, then settle into the pose`.
- **Arcs:** `hand/head travels in a natural arc, not a straight slide`.
- **Overlap/follow-through:** `torso leads, arms lag slightly, hair and
  clothes trail and settle after the body stops; parts never start or
  stop all at the same instant`.
- **Living idle:** `subtle breathing, gentle weight shift foot to foot,
  small natural head drift — never frozen, never a statue hold`.
- **Eye/head lead:** `eyes glance first, head follows, then shoulders`.
- **Negative constraints:** `no robotic movement, no constant-speed
  motion, no rigid synchronized limbs, no frozen idle, no sliding feet`.
- Dialogue clips: gestures land on dialogue beats with varied timing;
  blinks natural and staggered per character, never metronome-identical.
- QC evidence per accepted clip: sampled frames across the action show
  uneven spacing (ease), overlap in the strip, no frozen hold >0.5s —
  the gate above, read on Flow frames instead of rig angles.
