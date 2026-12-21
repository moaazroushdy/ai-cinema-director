---
name: seed-viewer-definition
description: Seed Viewer Definition — viral video system skill 1/110, domain 01-seed-audience. Use in pre-video pipeline stage 01-seed-audience.
---

# 001 — Seed Viewer Definition

**Domain:** 01-seed-audience · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
YouTube tests on a seed audience first; a vague audience gets a vague test.

## Rule
Before scripting write seed_viewer: exact person, last 5 videos they completed, tension, language, usual length.

## Gate / Metric
Gate: seed sheet filled; no script without it

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `youtube-seed-audience` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.

## V2 Upgrade (2026-12-18, second 100/100/100)
Atomic network before broad wave (Chen Cold Start; Rogers diffusion): seed = one dense pocket that shares internally, then opinion-leader bridge. Broad-specific title wins views, narrow-specific wins sales (Ed Lawrence) — choose by goal, declare in brief.

**Gate add: name atomic pocket + bridge person/format; title width declared views-vs-sales.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).
