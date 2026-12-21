---
name: first-15s-hook
description: First 1.5s Hook — viral video system skill 31/110, domain 04-hook. Use in pre-video pipeline stage 04-hook.
---

# 031 — First 1.5s Hook

**Domain:** 04-hook · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Stay/swipe decided in first 1.5 seconds.

## Rule
Motion + tension + question inside 1.5s, no logos/intros.

## Gate / Metric
Metric: VVSA

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## V2 Upgrade (2026-12-18, second 100/100/100)
Cliffhanger withholding (Stine/Dan Brown): withhold key info, reveal partial. Hook from viewer's literal comment words (Copy School). Promise-progress-payoff (Sanderson).

**Gate add: withheld info named; hook words sourced from audience language.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **first-15s-hook** — First 1.5s Hook — viral video system skill 31/110, domain 04-hook. Use in pre-video pipeline stage 04-hook.
- **Candidates:** generate diverse opening/title/hook candidates differing by tension, stake, question, proof, and process-first entry; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** topic clarity in 2s 25, stakes 25, open question 20, seed fit 15, payoff honesty 15.
- **Hard gates:** muted viewer knows topic + stake + question; no logo/agenda/greeting first; no clickbait mismatch.
- **Evidence:** muted first-2s frames, title/Frame 0 pair, seed-viewer read, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check the opening against retention curve risk and the ending payoff; then run the repo final-whole climb before ship/publish.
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
Hook text is scored at the BEFORE gate (`--script` mode, hook_0_3s from
script text) and the rendered hook is measured at the AFTER gate (visual
change 0-3s, hook score /100; hook <50 with sustain >=70 = RECUT HOOK
verdict). Fix loop: one lever, re-score, bounded rounds. See PIPELINE.md
"Design AND Measure".
