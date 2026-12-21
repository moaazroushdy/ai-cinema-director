---
name: voice-character-match
description: Voice-Character Match — viral video system skill 90/110, domain 09-audio. Use in pre-video pipeline stage 09-audio.
---

# 090 — Voice-Character Match

**Domain:** 09-audio · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Gender/age mismatch breaks belief.

## Rule
Voice matches speaker, distinct per character, no pitch-shift.

## Gate / Metric
Gate: cast sheet

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## V2 Upgrade (2026-12-18, second 100/100/100)
Sound is half retention (Berklee): score emotion under scene (Zimmer v1 reinforced), dialogue economy (McKee Dialogue): subtext over statement.

**Gate add: emotion-under-scene named per beat; no line states what image shows.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).
