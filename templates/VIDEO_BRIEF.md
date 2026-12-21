# Video Brief — fill before scripting (skill # in brackets)
- Seed viewer [001]: / last 5 completed: / language [008]: / length neighbourhood [006]:
- Persona pain phrase [005]: / objections: / named share recipient [061]:
- Trend brief 2 sources [011]: / outlier/proven reference [012,013]: / genuine difference:
- Idea score /10 [014]: demand_ emotion_ visual_ novelty_ producible_
- Curiosity question [015]: / stakes [016]: / contrast pair [017]: / process-first opening [018]:
- Packaging [021-030]: title variants: / thumbnail words: / Frame0 description: / stranger test:
- Hook 1.5s visual+verbal [031,032]: / open loop [033]: / payoff timestamps [039]:
- Story [041-050]: want/need: / antagonist: / escalation 3: / twist clue: / verdict line: / loop:
- Retention [051-060]: unfinished task: / progress counter: / re-hook at: / reveals:
- Triggers [061-070]: share: / save: / comment binary: / identity:
- Visual [071-080]: fingerprint: / beauty score: / color script: / safe zones checked:
- Audio [081-090]: voice+emotion sheet: / Arabic transcribe-back: / SFX ledger: / LUFS:
- Edit QC [091-100]: muted watch: / frame strip: / measure_video:
- Score /100 + interval [101]: / slot [101 publish]: / prediction recorded:
- Post: VVSA: APV: shares/engaged: saves: decision SEQUEL/REWORK/KILL:

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → seed/persona → demand → packaging → opening/hook → retention/story → visual/audio/edit → score → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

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
## Analyzer gates (mandatory, owner 2026-12-19)
- BEFORE score (script mode): ___ /100 · levers changed: ___ · rounds: ___
- AFTER score (final mp4): ___ /100 · verdict: PASS / FIX / REJECT / owner override
- Report paths: before/report.md · after/report.md (saved beside package)
- Calibration row added after publish (48h/7d): yes / no
