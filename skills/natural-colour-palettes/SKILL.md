---
name: natural-colour-palettes
description: مكتبة الباليتات الطبيعية — باليتات مستوحاة من الطبيعة (60/30/10 بهيكسات مقفلة) مع قانون الألوان الحيوية vivid-but-natural وتورنمنت باليت وبوابة قياس CIELAB على البروف فريم والفيلم النهائي، مستخرجة من palette-and-costume-casting في studio-stick-man-wow ومهيأة لـFlow (قفل هيكس في برومبت كل كليب واستمرارية لون عبر الأكونتات). بوابة مراحل 3-4 و6-7.
---

# Natural Colour Palettes — مكتبة الباليتات الطبيعية (Flow lane)

> Mirror note (owner order 2026-12-21): extracted from
> `studio-stick-man-wow/skills/palette-and-costume-casting/SKILL.md`
> (§ VIVID CARTOON COLOUR LAW + § Natural Colour Palettes Library,
> origin/main `5ad5fc6`); harmony ramps in
> `references/palette-families.md` (same source). In Flow the chosen
> family is declared once, its HEX locks are written into the visual
> bible / CHARACTERS block and repeated in every clip prompt, and
> colour continuity across clips/accounts is gated by
> `skills/continuity-transition/`. Costume casting inside the palette
> follows `skills/character-beauty-law/` (colour axis). Palette choice
> is a `skills/best-change-council/` decision (context packet first);
> a failed measurement is fixed in the palette/prompt, never by
> stopping the run.

## VIVID CARTOON COLOUR LAW (owner order 2026-12-21: «عايز VIVID COLORS دا كرتون»)

Two layers, never confused:
1. **Grammar from the reference** (measured): flat solid colour fields,
   60/30/10, huge negative space, black-head contrast, signage pops.
2. **Vividness by owner order** (supersedes any muted-only reading):
   this is a cartoon — saturation/chroma are pushed vivid by default.
   A desaturated/muddy frame is a gate failure, not a style choice.

Numeric targets (house ricksclips colour/light, adapted to flat vector):
- CIELAB **L50 ≥ 52**, **chroma p90 ≥ 52**, highlight **2–5% of pixels
  > L90**, warmth **b\* ≈ +16** on the graded frame.
- Shadows are **saturated violet-indigo, never grey**; lamps/windows are
  real light (bright core + halo + warm pool on the floor).
- Grade: contrast + saturation ×1.3 + warmth; **no ACES/film emulation
  on painted colour** (it greys the cartoon).
- Vivid suit colour per character trait (hero saturated teal-blue,
  authority deep vivid navy, warmth coral/pink, calm vivid green);
  accent pops reserved for rehooks/signage/stamps so colour rehooks read.
- Guardrails that vivid never breaks: black head + white rim contrast,
  168px + grayscale readability, one accent meaning held to the end,
  text contrast. Vivid ≠ garish: hue families stay harmonious (60/30/10).
- QC: measure L50/chroma p90/highlight % on proof frames + final strip;
  report numbers, fix the palette (not a filter) when below target.

<!-- natural-colour-palettes:v1 -->
## Natural Colour Palettes Library (owner order 2026-12-21, BY DEFAULT)

Curated nature-derived palettes. Pick ONE family per film/scene arc,
declare it in the plan, cast costume inside it (60 dominant field /
30 secondary / 10 accent). HEX are starting locks — tune lightness to
the lane, keep hue relationships.

| Palette | 60 dominant | 30 secondary | 10 accent | Skin/costume note | Mood / use |
|---|---|---|---|---|---|
| Dawn rose-gold | `#F6D7C3` | `#D98E73` | `#B23A48` (+ gold `#E9B44C` sparkle) | warm field flatters all skin; hero in deep rose or cream | hope, morning, tenderness |
| Fog violet | `#D9D2E9` | `#8E7CC3` | `#4A3F78` (+ lantern `#FFC46B`) | cool field: warm skin/costume pop; avoid grey faces | dream, memory, night-before |
| Sea teal-sand | `#EAD9B8` | `#1F7A78` | `#E4572E` | sand warms skin, teal costume = hero calm | coast, journey, clarity |
| Workshop amber-indigo | `#343A5E` | `#B07D4F` | `#FFB84D` | indigo field, amber light on faces; costume cream/rust | craft, night work, ingenuity |
| Forest moss | `#DCE8C8` | `#5F7D4F` | `#2E4B2F` (+ berry `#A63D40`) | green cast risk: keep faces warm-lit, costume rust/cream | growth, patience, refuge |
| Desert sand-clay | `#EFDCBE` | `#C08552` | `#8C4A2F` (+ turquoise `#2A9D8F`) | clay harmonises warm skin; turquoise = one hero accent | endurance, heritage, heat |
| Night indigo-lantern | `#232946` | `#3E4A7A` | `#FFC46B` (+ rose `#EE6C8A`) | faces lit warm from lantern side, never blue-grey | night, faith, quiet courage |
| Spring meadow | `#E3F2C9` | `#7FB069` | `#386641` (+ blossom `#EF7AA0`, sky `#7FC8E8`) | fresh field; costume white/denim/blossom | renewal, kids, comedy |

### Vivid-but-natural rule
Vivid is mandatory (VIVID CARTOON COLOUR LAW above: L50 >= 52, chroma
p90 >= 52, highlight 2-5% > L90, warmth b* ~ +16) AND natural: chroma is
**hierarchical** — large 60 fields carry moderate chroma, only the 10
accent hits maximum saturation; hues are analogous neighbours plus ONE
complementary accent, never two garish complements fighting at equal
area/saturation. Skin hues are protected: no green/magenta/blue cast on
faces, shadow colour is saturated violet-indigo, never grey or mud.
If it looks like candy packaging or a grey photograph, it fails both ways.

### Palette tournament + cohesive grade
New film/scene: render the SAME proof frame in 5-8 candidate palettes
(from this library or declared variants) -> beam 3 -> blind pairwise at
168px + grayscale; winner locked as HEX sheet before production.
One cohesive grade across the film: same white balance, shadow hue and
warmth in every scene; scene palette shifts are declared story beats
(dawn->night), graded as a ramp, never random per-shot colour jumps.
QC: measure L50/chroma p90/highlight % on proof + final strip; fix the
palette, not a filter, when below target.
