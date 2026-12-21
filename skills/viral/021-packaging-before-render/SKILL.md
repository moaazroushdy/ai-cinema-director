---
name: packaging-before-render
description: Packaging Before Render — viral video system skill 21/110, domain 03-packaging. Use in pre-video pipeline stage 03-packaging.
---

# 021 — Packaging Before Render

**Domain:** 03-packaging · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Title/thumbnail/Frame0 decide the click/stay before craft matters.

## Rule
Lock packaging before rendering; render serves packaging.

## Gate / Metric
Gate: packaging sheet approved

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `viral-thumbnails` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.

## V2 Upgrade (2026-12-18, second 100/100/100)
Hide the vegetables (Yes Theory): warm story inside edgy tension frame. First-frame rule (Youshaei): Frame1 is thumbnail. Hook Point 3-second engineering (Kane).

**Gate add: tension frame vs warm core declared; Frame1 readable muted 1s.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **packaging-before-render** — Packaging Before Render — viral video system skill 21/110, domain 03-packaging. Use in pre-video pipeline stage 03-packaging.
- **Candidates:** generate diverse packaging concepts differing by subject, visual tension, text hook, composition, and curiosity gap; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** silent comprehension 25, stop power 25, curiosity gap 20, title complementarity 15, safe-zone/small-size legibility 15.
- **Hard gates:** 0–4 word text unless format proves otherwise; zero title duplication; safe zones; honest payoff; Arabic glyphs intact.
- **Evidence:** Frame 0/card contact sheet, 168px and 120px tests, grayscale, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge packaging with title, first 2 seconds, and actual payoff as one promise; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- virality-analyzer-measure:v1 -->
## Measure gate (owner 2026-12-19)
Packaging is not locked until the BEFORE gate scores it: run
`tools/virality-analyzer` in `--script` mode with the chosen title +
thumb-text; packaging dimension + ranked fixes feed the title/thumbnail
tournament (one lever at a time, bounded). AFTER gate re-measures the real
thumbnail contrast/duplication on the final file. See PIPELINE.md
"Design AND Measure".
