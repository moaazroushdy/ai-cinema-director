---
name: trending-caption-motion
description: Trending Caption Motion — كتابة الشورتس الرائجة كموشن جرافكس نظيفة. Word-by-word kinetic captions measured from 2025-2026 trending Shorts/Reels practice (Beast pop, Hormozi pill, karaoke highlight, clean motion-graphics pill), named styles with numeric specs (size %W/%H, pop ms, easing, stroke/shadow, words on screen, one accent), style choice by film type, Arabic RTL words-only, safe zones, and QC gates (360p/muted/grayscale). Use at the captions stage of every Short/Reel/TikTok, after captions-artistry declares emotion/style. Sisters: captions-artistry (art/emotion), arabic-video-typography (glyphs), platform-text-safe-zones (placement), viral-video-system Stage 7/8 (typography/caption rhythm gates 076/088/097).
---

# Trending Caption Motion — الكتابة الرائجة كموشن جرافكس نظيفة

Owner order 2026-12-20: «شوف طريقة الكتابة على الفيديوهات الرائجة واعملها
اسكيل واستخدمها» + «حط موشن جرافكس نضيفة» — after rejecting the previous
caption look on the Nour glass-barrier film. This skill is the measured,
numeric layer under captions-artistry: captions-artistry decides *feeling*,
this skill decides *exact motion numbers*.

## Evidence base — honest source labels (read 2026-12-20)

All sources below are practitioner/vendor articles and tool-preset guides
(evidence level **b/c**), NOT controlled experiments and NOT watching the
trending videos frame-by-frame. Retention percentages in them are vendor
claims — never quote as measured fact; validate on channel data
(VVSA/APV/shares). What IS reliable across independent sources is the
convergent *mechanics* (chunk size, size, stroke, pop, placement):

- ClipForge 2026 caption-style data article (vendor, claims 50k-clip
  aggregation): 5 categories — word-by-word karaoke highlight, bold pop
  2–4 words scale-in, highlight wave, minimal; animated > static;
  TikTok = bold pop/karaoke, Shorts = karaoke, Reels = highlight wave.
  https://clip-forge.io/blog/ai-caption-styles-engagement-data-2026
- Libi/NagelLabs 2026 retention piece (cites Submagic ~2M-video pull,
  Verizon/Publicis 80% completion stat, Blitzcut/OpusClip audits):
  Montserrat dominant Latin face; sentence case rising over ALL CAPS
  except 1–3-word punchlines; position 55–60% down frame; ONE accent word
  per phrase beats highlighting every word; natural chunks 3–6 words on
  breath; recipe 7–8% frame height, white + 4–6px stroke, accent #FFD60A.
  https://libi.nagellabs.com/blog/captions-and-retention-what-works-2026
- VidNo 2025 word-by-word guide (vendor A/B claim, 40 Shorts): 3–4 words
  visible, yellow highlight, centre-bottom, bold sans 48–64px at
  1080×1920 for sentence mode (bigger for chunk mode), soft shadow.
  https://www.vidno.ai/blog/word-by-word-caption-generator-shorts
- KreateFlo 2026 style guides (vendor, claims 13.5M-clip analysis):
  kinetic 1–3 words dominates hook seconds; phrase 2–3 words = best
  completion; full-line only for long-form; selective keyword highlight.
  https://kreateflo.com/blog/which-caption-styles-increase-watch-time-on-social-platforms
- Hormozi-style guides (Shino, AutoSubtitles, Ascynd, Exemplary — preset
  reconstructions, no published spec from Hormozi's team): heavy
  Montserrat Black/Anton, 1–3 words, meaning word flips yellow/green,
  stroke 8–12px + soft shadow, size ~100px at 1080×1920 (~5%H, line
  block 10–15%H), Y ≈1250 (65% down), pop scale ~105–115% settling in
  2–3 frames, centre/lower-middle, off right rail and bottom UI.
  https://shino.app/blog/hormozi-style-captions ·
  https://ascynd.io/en/blog/hormozi-captions
- MrBeast-style guide (CapsAI preset reconstruction; font unconfirmed by
  his team): heavy condensed rounded sans, white/yellow + one accent,
  thick black stroke 8–12% of font height, 1–3 words ALL CAPS, scale
  110–120% → 100% in 2–3 frames, no fades, chunk changes on stressed
  syllable, centre 60–65% height.
  https://capsai.co/blogs/create-mrbeast-style-captions
- Kinetic-typography technical catalog (GitHub, Remotion/AE practice):
  word pop = opacity 0→1 in 2 frames + 3–6% scale spring overshoot,
  inactive words ~0.55 opacity; mask line reveal translateY 100%→0
  ease-out cubic-bezier(0.33,0,0.67,1), stagger 4 frames/line.
  https://github.com/IWanttoRest/video-factory/blob/HEAD/docs/AE_TRENDS_CATALOG.md
- Safe-zone measurements (third-party UI measurements, apps move buttons;
  no platform publishes organic safe zones): universal cross-post box at
  1080×1920 ≈ x 60–900, y 250–1440; caption band y ≈1100–1420
  (55–74%H, sweet spot 55–70%); keep ≥140–180px off right rail,
  ≥380–480px off bottom, ≥190–250px off top.
  https://karaokecaptions.com/caption-safe-zones/ ·
  https://azelify.com/tools/safe-zone-checker ·
  https://framekitstudio.com/guides/vertical-safe-zones-9x16-youtube-chapters

## The five named styles — numeric specs (1080×1920 master)

Common floor for all: word-level sync from ASR timestamps (script wins
spelling, ASR wins timing), group appears on its first spoken word
(±2 frames), ≤17 chars/sec, group lives ≥0.5s or merges, silence beats
show NO caption, one accent colour + one emphasis mechanism per beat,
constant size per video (split groups, never auto-shrink), same anchor
every caption (eye never hunts).

| # | Style | Words | Size | Motion | Edge | Accent | Use for |
|---|---|---|---|---|---|---|---|
| 1 | **Beast pop** | 1–3, peak word alone | 100–130px (9–12%W, 5–7%H) | scale 1.15–1.20→1.0 in 80–125ms (2–3f @24fps), ease-out-back overshoot ≤1.03, NO fade | stroke 8–12% of font size black + soft shadow | active word saturated yellow/green/red, +10% size | challenges, comedy, numbers, peaks only |
| 2 | **Hormozi pill** | 1–4 (median 3), whole group swaps ~0.8–1.0s | 88–110px (8–10%W) | pop 1.05→1.0 ≤120ms or pill capsule slides under active word 150ms ease-out | heavy soft shadow, no box; pill variant = rounded capsule hugging active word only | meaning word: weight OR colour (yellow #FFD93D / green #22C55E), never both + pill | business, sales, podcast, teaching — calm authority |
| 3 | **Karaoke highlight** | phrase 3–6 on breath | 72–96px (6.5–9%W) | words pre-visible dim (0.55 opacity), spoken word lights + scale 1.04 in 80ms; sweep direction = reading direction | stroke 6–10px or shadow | ONE meaning word per phrase coloured; lighting every word = noise | narration, documentary, explanation, lyrics |
| 4 | **Clean motion-graphics pill** (house default, owner 2026-12-20) | 2–3, words reveal one-by-one inside the group as spoken | 84–100px Arabic (7.5–9%W; Arabic +10–15% vs Latin) | group pill fades/scales 0.96→1.0 in 160ms ease-out; each word rises 14–20px + fade + scale 1.10→1.0 in 140ms ease-out-back; exit cut or 80ms fade | translucent dark glass pill (rgba(10,12,20,0.45), radius = 0.5×line height, padding 0.35em×0.22em, 1px white 12% border) + soft shadow; NO heavy stroke inside pill (≤4px) | meaning word in film emotion-arc colour; unspoken words 45% white, spoken white | Closa/brand/story/sales films — نظيفة: motion graphics, not subtitle |
| 5 | **Mask line reveal** | 1 line, ≤6 words | 72–96px | line rises translateY 100%→0 behind mask, 280–360ms cubic-bezier(0.33,0,0.67,1), stagger 4f/line, optional blur 6→0px | none/shadow | one word coloured after landing | explainer titles, verdict lines, list rows (incomplete-list) |

Style choice by film type (declare in brief with one sentence of why):
entertainment/challenge → 1; business teaching/podcast → 2 (or 4 for
Arabic brand films); narration/documentary → 3; emotional/brand/sales
story → 4; explainer/verdict/list → 5 (+4 for spoken lines). Mixing two
styles needs a declared beat reason (e.g. Beast pop only on the peak).

## Placement & safe zones (1080×1920)

- Caption anchor centre **y ≈1080–1240** (56–65%H), block ends ≤y1320
  hard, ≤y1240 house MASTER; centre column shifted left-of-centre
  (x centre ≈450–500) so right rail (x>900) never eats text.
- Text width ≤800px (x 80–880); counters/indicators top zone y 260–380,
  small, one accent, never competing with caption beat.
- Never over eyes/mouth/product hero; if face sits low, move anchor up
  to y≈980 and declare it — consistency beats the default number.

## Arabic RTL hard rules (vetoes)

1. Shaping engine only (HarfBuzz/raqm via PIL `direction="rtl",
   language="ar"` or libass verified); letter-spacing = 0; animate and
   split **by words, never letters**; ligatures intact.
2. Karaoke/reveal order runs **right→left** (first spoken word rightmost).
3. Fonts: Noto Sans/Kufi Arabic Black, Cairo ExtraBold/Black, Tajawal/
   Almarai ExtraBold — geometric, glyph coverage verified per string
   (missing glyph/tofu = FAIL). No condensed faces crushing dots, no
   decorative Kufi/Naskh at caption size, no thin weights.
4. Numerals isolated (Arabic-Indic ١٢٣ or Western, one system per film);
   caption spelling = clean readable dialect, phonetic voice hacks never
   on screen; no emoji in burned captions (tofu risk).
5. Garbled/broken Arabic at any frame = veto regardless of score.

## Counters & indicators as motion graphics

- Counter = small glass pill (same family as style 4) + thin progress
  bar under it (height 8–10px, track white 18%, fill = stage accent).
- On stage change: pill pops 1.08→1.0 in 160ms, bar fills previous% →
  new% over 900–1200ms ease-out, number counts up in step. Then still.
- One element moves at a time: caption OR counter OR camera beat.

## Pipeline (executable)

1. **Declare** style (#1–5) + accent arc + anchor y in the brief, after
   captions-artistry emotion call; cross-check viral-video-system
   Stage 7 typography (076) + Stage 8 caption rhythm (088) + burn
   decision (097). This skill is mandatory at the captions stage
   (Stage 7/8) of viral-video-system PIPELINE.
2. **Transcribe word-level** (Whisper word_timestamps), align to script,
   save words.json beside the film.
3. **Chunk** 2–3 words (style 4) on breath/meaning; mark the one
   meaning word + accent per group; unspoken-word dim state defined.
4. **Proof tournament (bounded micro):** 3 candidates (declared style +
   2 neighbours) on 3 proof frames (hook, turn, ending) over real film
   frames; frozen rubric silent comprehension 30, beauty/cleanliness 25,
   face respect 15, 360p legibility 15, emotion fit 15; hard gates safe
   zone/Arabic shaping/contrast. Owner sees proof before full render
   when he asked for a style change.
5. **Render** deterministic overlay (PIL sprites composited per frame or
   ASS/libass with verified shaping) at 1080×1920 over the CLEAN master;
   renderer accepts input path so the identical pass re-runs unchanged
   on the AI-upscaled master. Reference renderer:
   `scripts/caption_motion_render.py` (style 4 + animated counter).
6. **QC gates (all must pass):** muted full watch comprehensible;
   360p downscale legible; grayscale accent still separable by
   weight/position; safe-zone overlay check (x80–880, ends ≤y1240);
   Arabic shaping frame-check (no tofu, ligatures, RTL order);
   word-sync spot-check ±2 frames on 5 groups; no face/product cover;
   contact strip delivered with the film.

## Anti-patterns (measured failures)

- Static full-sentence block at bottom (read-ahead → swipe).
- Small dark subtitle box (owner-rejected 2026-12-19).
- Highlighting/colouring every word; colour + pill + bold + emoji +
  bounce together (noise, not confidence).
- Per-letter animation on Arabic (breaks shaping — veto).
- Auto-shrinking one long caption instead of splitting the group.
- Caption anchor wandering between groups; text under right rail/bottom UI.
- Vendor retention % quoted as fact in reports.

## Open-source caption repos surveyed (2026-12-20, read-only, none executed)

6 repos inspected via README/licence (search-level, not code-audited);
all MIT. Essence adopted, code not vendored (our renderer stays PIL):

| Repo | Licence | Essence worth taking |
|---|---|---|
| JOrdaN-Labs005/word-by-word-captions | MIT | Whisper word ts → styled ASS → ffmpeg libass burn; styles pop/clean/karaoke(ASS \kf)/subtitle; one Python file, stdlib only |
| muneebkhan08/Capite | MIT | faster-whisper + pysubs2 + libass CRF18; 27 motion styles; word-level editor; SRT/VTT/ASS export |
| sebetancurch/auto-caption | MIT | CapCut-style karaoke, per-word flash+scale or sweep; style/position/font/highlight CLI; Anton OFL bundled |
| chjm-ai/tiktok-karaoke-captions | MIT (+OFL/Apache fonts) | forced alignment from script file (script spelling wins, Whisper timing) = zero typos; headline banner + karaoke one-pass |
| kajisho5/subtitle-skill | MIT | agent skill: deterministic cue validation, animate pop/fade/slide, karaoke sweep/word, invalid cue = named field error |
| Nolan2026/DaVinci-Captions-PlugIn | MIT | word-highlight injection into free DaVinci; SRT+ASS fallback always exported |

Adopted rules: (1) script-spelling-wins forced alignment; (2) ASS \kf
sweep is the karaoke mechanism if libass shaping is verified for Arabic,
else PIL sprites; (3) always export .srt/.ass beside the burned master;
(4) cue validation before render (no overlap, min duration, words present).

## Arabic anti-tofu strict section — منع المربعات (owner order 2026-12-20)

Tofu = missing glyph rendered as box □ / blank / wrong char. Any tofu in
any frame = veto, same class as garbled Arabic.

1. **Font stack (fallback chain, declare per film):** Cairo ExtraBold/Black
   → Tajawal/Almarai ExtraBold → IBM Plex Sans Arabic Bold → Noto Kufi
   Arabic Black → Noto Sans Arabic Black. Latin/digits fallback:
   Montserrat ExtraBold. Emoji: NEVER in burned captions (tofu + style).
   Symbols are glyphs too: verified 2026-12-20 Noto Kufi Arabic Black
   LACKS ✓ (U+2713) and all Latin — a counter «١٠٠٪ ✓» in that font
   alone renders tofu; symbols/Latin must come from the fallback face
   or be drawn as vector shapes.
2. **Glyph-coverage gate BEFORE render (mandatory, automated):**
   `scripts/check_glyphs.py <font.ttf> --file captions.txt` must PASS
   for every caption/counter/thumbnail string in its exact font.
   FAIL = change font or string, never render and hope.
3. **Shaping:** HarfBuzz/raqm only (PIL direction="rtl", language="ar",
   or libass after a verified Arabic proof frame); input text in logical
   order, never pre-shaped presentation forms (U+FB50–U+FEFF flagged by
   the checker); letter-spacing 0; split/animate by WORDS only.
4. **Numerals:** one system per film (Arabic-Indic ١٢٣ or Western 123),
   isolated from RTL runs (wrap in the counter pill, never mid-sentence
   without bidi check on proof frame); % sign placement checked visually
   (٪ Arabic vs % Western — pick one, proof it).
5. **Tashkeel:** selective only (meaning-critical words), from a font
   whose diacritic glyphs pass the checker; full tashkeel in captions
   slows reading — voice script carries it, screen stays clean.
6. **Proof-frame tofu test:** render 3 proof frames (hook/turn/end) +
   one stress frame containing every unique character of the film;
   inspect zoomed for □, detached dots (ب/ت/ث/ي), broken ligatures
   (لا/الله), reversed order. Automated pre-check + human-eye frame
   check both required; contact strip shipped with the film.
7. **Safe zones** as above (x80–880, ends ≤y1240 MASTER) apply to every
   text element incl. counters and end question.

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).
