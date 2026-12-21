---
name: golden-announcer-voice
description: Golden Announcer Voice — viral video system skill 83/110, domain 09-audio. Use in pre-video pipeline stage 09-audio.
---

# 083 — Golden Announcer Voice

**Domain:** 09-audio · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Controlled authority, not forced bass.

## Rule
Cairo dialect, pause before verdict/brand, pitch falls close.

## Gate / Metric
Gate: hardest line audition

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `egyptian-golden-announcer-voice` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.

## V2 Upgrade (2026-12-18, second 100/100/100)
Sound is half retention (Berklee): score emotion under scene (Zimmer v1 reinforced), dialogue economy (McKee Dialogue): subtext over statement.

**Gate add: emotion-under-scene named per beat; no line states what image shows.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

## Owner correction 2026-12-18 — Bright appetizing explainer + channel-grade voice (HARD GATE)
Owner rejected an explainer whose frames were all black/dark: «الألوان كلها سودة مش تفتح النفس». This overrides any dark default:
- **Explainer default is bright and appetizing (تفتح النفس):** warm cream `#FFF8EC` or sky-mist `#EAF6FF` background (60%), white/pastel cards, one saturated hero + one support colour (30/10), dark ink `#14213D` text. Saturated colours are fills/icons; text uses the deep variant of the same hue (contrast >=4.5:1, large >=3:1).
- **Black/near-black background is banned as explainer identity.** Dark is allowed only for one declared peak/night beat, never the whole video, and never `#0B0B10`-style stickman identity imported into an explainer. Stickman dark identity does not transfer to explainers.
- **Measured brightness gate before delivery:** extract a contact sheet (one frame per scene); every scene background must read light (mean frame luminance clearly light, no scene dominated by near-black), grayscale still reads, 168px thumbnail hero visible, mobile 390px readable. A dark contact sheet = FAIL, re-render, do not deliver.
- **Voice = channel-grade golden announcer:** deep warm resonant male Egyptian delivery (egyptian-golden-announcer-voice + arabic-ai-voice-pronunciation + emotional-voice-storytelling), audition hardest line, selective tashkeel, numbers as spoken words, pause before verdict, pitch falls at close, -16 LUFS, no music unless ordered. Generic/default TTS (e.g. gTTS) or a flat/female default voice is a FAIL for channel explainers when golden male was the house voice. Transcribe-back + listen first 3s, peak and close.
- Proof frame in final palette + voice audition are approved/checked before full render; colour script and voice choice are declared in the brief.


## EGYPTIAN-ONLY GATE — Gulf/Khaleeji = VETO (owner order 2026-12-19)

Owner verdict (Kafka v3 proof): «مش عايز اللي بيتكلم دا واحد خليجي،
عايزه مصري بلهجة مصرية». Golden negative example: deep/clean Arabic
that is not Egyptian FAILS like garbled/fusha. Never substitute
Gulf/fusha silently; blocked Egyptian route = declared blocker +
audition-ready package.

- Identity: Egyptian male announcer, Cairo dialect as spoken; must
  read Egyptian in first 3s. Reject Gulf markers: hard ق/ga in daily
  words, ج=/dʒ/ or /j/, fusha ذ/ث/ظ, Gulf lexicon (شلون، وايد،
  الحين، أبغى، زين), Gulf sentence melody, pan-Arab neutral.
- Required Egyptian markers: ق→همزة spoken (دقيقة→دِئيئة، قدام→أُدّام)،
  ج hard g (بييجي، جنيه)، ده/كده/تلاتة/كتير، negation ما…ش، lexicon
  عايز/كده/دلوقتي/علشان/لسه/برضه/أوي/إزاي، present بـ / future هـ,
  falling verdict endings.
- Audition hardest line FIRST for every candidate voice (dialect
  traps + numbers + technical terms + verdict); score marker
  checklist; transcribe-back + recorded dialect verdict
  (Egyptian ✓ / Gulf ✗ / fusha ✗) before full narration. Owner ear
  is final judge; ASR cannot pass dialect identity.
- Phonetic spelling «اكتبوها زي ما بتتنطق»: two columns always —
  display text (correct spelling, captions) | TTS phonetic text.
  همزة for spoken ق, شدّة for meaning/rhythm (سجلّ، مرتّبة)، سكون to
  kill wrong vowels, selective tashkeel on ambiguous letters ONLY
  (never every letter), numbers as spoken words separated, technical
  terms as said at work (كافكا، بروديوسر، توبيك، بارتيشنز، كونسيومر،
  أوفست) or Latin only if audition proves clean code-switching.
  Conversions: دقيقة→دِئيئة · قدامك→أُدّامك · الوقت→الوأت · قال→آل ·
  فوق→فوء · ذهب→دهب · ثانية→تانية · ثلاثة→تلاتة · الآن→دلوقتي ·
  يريد→عايز · هكذا→كده · لأن→علشان. Protect learned ق (القاهرة،
  قرار، قانون، تقنية) — audition decides.
