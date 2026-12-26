# Pre-Publish Checklist — قائمة ما قبل النشر (إلزامية قبل أي رفع)

Owner order 2026-12-20. Final mandatory stage after Stage 9, before ANY
upload (manual or automatic cron). Every item routes to its skill by name
and path; an unchecked item = do not upload, report the blocker.
Score rule (owner decision 2026-12-20): virality AFTER score is REPORTED,
it does not stop a scheduled upload until the analyzer is calibrated on
published stickman films; stop only for garbled Arabic/tofu or a real
error (corrupt file, wrong channel, duplicate, unfixable package).

## 1. Demand & keyword — الطلب والكيورد
- [ ] Keyword scored ≥55 or niche outlier ≥5× declared (views/channel
  avg + VPH); topic line matches channel topic averages.
  → `skills/keyword-outlier-recommendations/SKILL.md`
  (scorer: `skills/keyword-outlier-recommendations/scripts/keyword_score.py`)

## 2. Declared hook — الهوك المعلن
- [ ] Hook declared before script: types, source scene, Frame 0, on-screen
  text, first line/sound, open question, stakes, payoff times; cold-open
  at most exciting scene, outcome withheld.
  → `~/workspace/custom-skills/hook-taxonomy-mandatory/SKILL.md`
  + Stage 5 hook skills 031–040 in this repo.

## 3. Frame 0 & thumbnail — الثمبنيل الترندي
- [ ] Frame 0 = thumbnail promise; 0–4 word hook, zero title duplication,
  ≤3 elements, stamp tests pass (168px + 120px + grayscale); stickman
  films use glossy 3D-kids lock, Closa films use real hero frame.
  → `~/workspace/custom-skills/viral-thumbnails/SKILL.md`
  + skills 023/025/079 in this repo.

## 4. Captions & trending writing — الكابشنز والكتابة الترندي
- [ ] Style declared (#1 Beast pop / #2 Hormozi pill / #3 Karaoke /
  #4 Clean motion-graphics pill / #5 Mask reveal) with numeric spec;
  word-level sync ±2 frames; 1–3 words/group; one accent mechanism.
  → `skills/trending-caption-motion/SKILL.md`
  + `~/workspace/custom-skills/captions-artistry/SKILL.md` (emotion)
- [ ] Arabic anti-tofu: glyph checker PASS on every string in its exact
  font; shaping RTL words-only; no emoji/symbols outside fallback face;
  proof frames inspected zoomed (no □, dots, ligatures, order).
  → `skills/trending-caption-motion/scripts/check_glyphs.py`
  + `~/workspace/custom-skills/arabic-video-typography/SKILL.md`
- [ ] Safe zones: text x80–880, caption block ends ≤y1240 (1080×1920),
  nothing under right rail/bottom UI; counters in top zone.
  → `~/workspace/custom-skills/platform-text-safe-zones/SKILL.md`

## 5. Title / description / tags — العنوان والوصف والتاجز
- [ ] Title tournament winner (declared heuristic score), curiosity gap,
  keyword in title; description SEO seed + hashtags; tags ranked by
  keyword score; zero thumbnail duplication.
  → `skills/keyword-outlier-recommendations/SKILL.md` (Stage 3)
  + skills 024/030 in this repo.

## 6. Pinned comment & engagement — التعليق المثبت
- [ ] Pinned comment = wisdom/question with a reply trigger (choice or
  number), written before upload, posted + pinned where verification
  allows (report if pinning blocked).
  → Stage 9 skills 101–110 in this repo.

## 7. Audio — الصوت
- [ ] Measured −14 LUFS ±1, peak ≤−1.5 dBTP; voice intelligible muted-
  test inverse (eyes-closed pass); SFX ledger + licences complete;
  deliberate silence declared.
  → `skills/sound-library-sfx/SKILL.md`
  + `~/workspace/custom-skills/egyptian-golden-announcer-voice/SKILL.md`
  (Arabic voice veto: Egyptian, natural, no pitch-shift)

## 8. Measurement — القياس
- [ ] Virality analyzer AFTER run on final file; score + interval in the
  publish report (report-only until calibration, owner 2026-12-20);
  BEFORE score from packaging stage on record.
  → `tools/virality-analyzer/` in this repo.

## 9. Upload integrity — سلامة الرفع
- [ ] Correct channel/account verified on screen; duplicate check done;
  AI-content disclosure set; visibility/schedule as ordered; file plays
  fully (duration/resolution/fps verified); plain-path copy for browser
  attach (no symlink), <50MB where attach limits apply.
  → `~/workspace/custom-skills/social-publishing-channel-lock/SKILL.md`
  (or the channel-lock skill routed in AGENTS.md)

## 10. Report — التقرير
- [ ] Publish report names: link, channel, score, skills used by name,
  thumbnail/pin outcome, any blocker verbatim. No link = not published.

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

## 14. Raw-to-edited layers — طبقات من الخام للممنتج
- [ ] 5-layer gate PASS or declared N/A+reason: Raw story mute-clear,
  Captions sync/safe-zone/anti-tofu, Zoom/interrupts (change ≤2-3s,
  no still >3s), Graphics purpose test (≤3, legible 168px),
  BGM&SFX (music only if ordered, ledger, -14 LUFS).
- [ ] Raw-vs-edited proof strip (same 3-5 timestamps + Frame 0) in
  package; Edited visibly beats Raw muted at 360p or one-lever fix done.
  -> `skills/raw-to-edited-layers/SKILL.md`

<!-- visual-opening-moves:check -->
- [ ] Opening move declared + proof strip Frame 0/0.5s/1s/2s: motion
  starts Frame 0, resolves ≤1.2s, muted topic+stake+question readable,
  eyes y≈640±20, hook pill uncovered, no red-zone content.
  -> `skills/visual-opening-moves/SKILL.md`

<!-- kienobi-content-system:check -->
## 15. Kienobi system check (owner order 2026-12-26)
- [ ] Outlier source + multiple declared (5x/small-creator) or declared none; structure stolen named, content ours.
- [ ] `e_type:` declared; weekly mix not single-E.
- [ ] Hook stacked visual+verbal+audio aligned; specificity+outcome+tension; promise paid off in film.
- [ ] B-roll/asset-bank coverage Wide/Medium/Tight or declared why not; raw-to-edited layers PASS.
- [ ] Thumbnail/still image/cover passes S8: difference/result/pattern-break, <=4-word tension, stamp test.
- [ ] Funnel look/stay/act; SEO keywords; CTA deliverable; variant/measurement declared 24/48h one variable.
  -> `skills/kienobi-content-system/SKILL.md`


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: PRIMARY cinematic §1-4 story/plan/voice/edit. Owner laws win; measure 24/48h.

<!-- nostalgia-cycle-cinema:check -->
## Nostalgia cycle check (owner order 2026-12-26)
- [ ] Motif >=3 eras, mirror/reversal re-reads frame 1, original story.
- [ ] Era colour + duration map declared; narration tashkeel PASS.
- [ ] Music ordered-or-absent declared; AI disclosure set.
  -> `skills/nostalgia-cycle-cinema/SKILL.md`
