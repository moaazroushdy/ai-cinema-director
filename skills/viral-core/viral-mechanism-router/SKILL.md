---
name: viral-mechanism-router
description: Route viral mechanisms by category x goal x duration/platform x seed audience with evidence, contraindications, and Stage 0 bounded hill-climb tournaments. Use before scripting any video so mechanisms fit the category primary outcome, never random stuffing.
---

# Viral Mechanism Router — راوتر الميكانيزمات

Owner order 2026-12-19: any video in a specific category must be buildable
with viral mechanisms that FIT that category. Daily 100-video study feeds
this taxonomy; bounded hill climbing improves it.

## Router inputs (declare in Stage 0 brief)
`category` stickman-story | explainer/subject | closa-sales | product-ad |
documentary | presentation | roblox | animation | true-story;
`goal` stop-scroll | retention | completion | share | save | comment | sale;
`duration/platform`; `seed_viewer`; primary outcome of the category
(comprehension for explainer, sale/lead for ads/Closa, completion+share for
Shorts, trust for documentary). A mechanism that distorts the primary
outcome is rejected regardless of viral score.

## Mechanism taxonomy (seed; daily study ranks by evidence)
| Mechanism | Fits best | Goal | Contraindication |
|---|---|---|---|
| Incomplete-List Open Loop (empty table fills) | stickman, explainer, Closa, ads, documentary, presentation | retention/completion/save | fake/padded rows; list with no real payoff |
| Process-first opening | stickman, creator/product, explainer | stop/retention | proven result-first reference structure |
| Presentation دخلة (topic+stakes+question 2s) | all video | stop | title/logo/agenda first |
| Before/after withheld | stickman, ads, animation | completion/share | result shown Frame 0 without loop |
| Counter/race diverging | stickman, explainer numbers | retention | invented numbers |
| Comparison/ranking table | explainer, ads, documentary | save/share | unfair/unsourced ranking |
| Challenge timer/countdown | Roblox, stickman, animation | completion | fake urgency |
| Misconception -> prediction -> mechanism | explainer/subject | retention/save | definition first |
| Objection list fills | Closa, ads | sale/comment | strawman objections |
| Evidence board | documentary, true-story | completion/trust | unverified claims as facts |
| Quest/rule checklist | Roblox, animation | completion | rules changed mid-video |
| Retention-by-action (unresolved physical task) | stickman, animation | retention | destruction bait |

## Stage 0 tournament (bounded hill climbing)
1. Generate 5-8 mechanism combinations (opening + retention + payoff)
   fitting category/goal/duration/seed; cheap-screen on paper/storyboard.
2. Score frozen rubric: seed clarity muted 25, retention architecture 25,
   primary-outcome fit 25, share/save/comment trigger 15, craft cost 10.
   Hard gates: Arabic quality, truth/claims, safe zones, category outcome.
3. Keep diverse beam 3; blind pairwise finalists (both orders where
   feasible); refine one lever at a time, max 2 rounds/stage, final whole
   max 3; stop on plateau/noise/budget.
4. Declare chosen mechanisms + row/beat timings + measurement plan
   (VVSA, APV/completion, rewatch, share/save/comment, sale) in brief.
5. After publish, log predicted vs realised per category; daily study and
   channel analytics re-rank mechanisms with measured outcomes only.

## Daily 100-video study protocol
Cron `daily-100-video-viral-study` (~07:59 EET): inspect 100 NEW videos
(never repeat seen-list), full-watch evidence levels declared honestly:
A frame/transcript-level, B detailed summary, C metadata/title only.
Reject misleading claims (creator-reported multipliers labelled, no
controlled-proof language). Extract mechanisms anyone can use that actually
spread: Frame 0, open loop, payoff timing, essence, category application.
Append corpus + seen-list under the goal hidden_files; update this taxonomy
ranking and viral skills; push GitHub when API allows.

## Idea Mode — «خلي الفيديو ده يفيرل / اديني أفكار» (owner 2026-12-19)
When Moaaz asks for viral ideas for a video/idea, do not give one random idea. Run:
1. Classify the video into the 15 categories (primary + secondary), goal, duration/platform, seed viewer.
2. Mine ALL fitting proven mechanisms from the corpus/router for that category; generate every practical idea combination that fits, each with: mechanism, Frame 0, open loop, payoff timing, evidence/numbers, contraindication, production cost.
3. Bounded Hill Climbing: 5-8 diverse idea combinations screened to beam 3, blind pairwise, one-lever refinement, final whole check. Reject ideas that distort category outcome or rely on misleading claims.
4. Present: classification first, then ranked ideas (best first) with why/evidence, then the one recommended build. Ideas only when he asks for ideas; build only on his order.
# Daily viral study findings — 2026-12-20 (100 NEW videos)

Coverage honesty: frame inspection 100/100 (39 full video-file contact
sheets + 61 YouTube preview-frame sets), full transcript 63/100
(rest silent/music/no captions). NOT 100 full-file watches: YouTube
throttled downloads (HTTP 429) after 39 files; grade per video in corpus.
Selection: top-by-views per category search — outlier mining, not a
random sample; view counts are platform-shown, paid views flagged.

## What actually made the difference (ranked, bounded hill-climb)
1. **Stickman: action/task/process >> motivational quote.** Top-5
   stickman (App Staff 28.1M, stick-figure course process 22.8M,
   Mercenary Tryouts 19.4M, DISCIPLINE film 7.5M, Chess Battle 5.2M)
   averaged 16.6M views; the motivational-quote/lesson stickmen in the
   same pool had median 3,724 views. Mechanism: a visible job, contest,
   game board or process resolving on screen (retention-by-action +
   incomplete board), wisdom as payoff — not as the whole film.
   Application: every EverydayMind film needs a task/board/contest that
   visibly resolves; quote-only staging is rejected at Stage 0.
2. **Real stakes demo / invisible made visible (explainer).** Physics
   pendulum-to-the-face demo 61.4M; Cholera personal-story + germs made
   visible 71.3M; Flu zoom-in 9.9M; Egg story-first 36.7M; myths as
   question 9.3–9.6M; Brian Cox 60-second timer constraint 9.8M.
   Application: explainer opens with stake/question/demo, definition
   last; zoom from human scale to invisible mechanism.
3. **Question-first weird specificity (Jenny Hoyos/Kallaway).** Hook =
   clarity + curiosity: a specific weird question a stranger instantly
   gets, answer withheld to the end. Kept as framework; guru promises
   rejected (below).
4. **Average view duration, not just % (creator-reported study).**
   5,400-Shorts study reported 50–60s AVD Shorts averaging ~4.1M views
   (correlation, creator-reported). Nuance vs own data: 2:35 Plate APV
   25% dragged, 0:16 Lake led — target AVD seconds with completion,
   not length alone.
5. **Sales: initiate the objection yourself** (Cardone), FOMO pitch
   frame (TED Way We Work 938K), analogy-first (sales = dating, Sinek).
   Application Closa: name price/trust objection in first seconds,
   answer with proof rows (incomplete-list), never wait for comments.
6. **Presentation cold open = crime scene / failure-first.** Law&Order
   body-in-the-park open (3.9M), "I'm here because I haven't succeeded"
   (1.9M), anti-formula (Chris Anderson 3.7M). Confirms دخلة جامدة:
   topic+stakes+question in 10s, no title/agenda.
7. **No-dialogue visual loop works** (birds 48.4M, KALI 22.8M, Roblox
   music stories 25.7M): cinematic close-up, colour identity, unresolved
   action, music beat — language-free = wider seed.
8. **Product ad transferable bits only:** identity enumeration
   ("for everyone" list), impossible-claim question (Ariel), product as
   verb. View counts themselves are paid/Super Bowl — rejected as
   organic evidence (Base44 1.03B, Pepsi 244M).

## Misleading claims rejected
- "Viral every time / guaranteed / skyrocket immediately" (multiple).
- "Trust score / zero-view jail / aged account / warm-up ritual" as
  proven fact — no platform source.
- "100M views per video" headline = tool advertisement.
- Paid/Super Bowl/celebrity campaign views as organic mechanism proof.
- AVD study = correlation, creator-reported, not causation.

## Mechanism frequency in corpus (title+transcript tags, n=100)
negative/mistake hook 49, identity callout 44, question hook 38,
save-utility 29, misconception correction 28, objection/sales 19,
story twist 19, secret/hidden 17, evidence/proof 17, loop ending 10,
process-first 9, incomplete-list/ranking 9, comparison 7, challenge 7,
countdown 6. Frequency ≠ proof; ranking above weights outlier views +
category fit + own-channel data.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output from this skill MUST pass `hook-taxonomy-mandatory`
(36 hook types: anticipation, fake-out, danger, curiosity gap,
incomplete list, process-first, before/after, impossible number,
villain, confession, wrong-answer, countdown, comparison, shock,
question, pattern interrupt, audio/text hooks, and more). No script/
render without declared hook: types, source scene, Frame 0, 0-4 word
text, first line, first sound, open question, stakes, partial/full
payoff times. STORY LAW: open at the MOST EXCITING scene (cold open /
in medias res), withhold its outcome, then rewind/continue and return
to that scene for payoff; never setup/greeting/logo/title/definition
first. Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES ->
beam 3 -> blind pairwise; partial payoff ~25%, re-hook 40-60%, full
payoff + callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.

## Loading-Bar Pacing (owner 2026-12-20, Max Hindle reel 1493835712956954)
Retention mechanism, progress-bar/incomplete-structure family: start
fast, points expand progressively, end fast; visible truthful progress
(bar/checklist/table/counter) + sunk-cost investment holds completion.
Guardrail: progress must map to real beats; never deceive about actual
payoff timing or pad the middle. Declare payoff schedule in Stage 0.

## Numbered text hook + trial retest + experiment protocol (owner 2026-12-20)
Shehab reel 1493510355942634: vague text vs "5 عادات..." numbered
specificity, claimed 7K->80K via Instagram Trial Reel — HYPOTHESIS TO
TEST, not verdict (owner: never prejudge without testing). Router adds:
numbered-specificity Frame-0 text hook; trial/seed-audience one-variable
packaging retest. Mandatory experiment protocol: pre-declare hypothesis,
one variable, metrics VVSA/APV/share/save/views, sample/window, keep/kill
rule, ledger predicted vs realised; platform re-upload rules are
constraints to design around. Verdict only after measured test.

## Facebook Tips Experiment Queue (2026-12-20)
100 tips/sources mined (35 EN Facebook videos + 35 AR + 30 packaging sources; AR/packaging = guides, not watched reels — search returned 0 reel links). 20 distinct mechanisms queued as HYPOTHESIS TO TEST in ~/workspace/research/facebook-tips-experiments/EXPERIMENTS.md. One variable, 24/48h, keep/kill by stayed/APV/share/save. No theory verdicts.

## Daily study 2026-12-21 (100 videos, rotated queries)
Ranked: (1) stickman fight/contest-with-winner >> quote/job staging (~69x median gap); (2) music-beat emotional arc + identity wound (Roblox median 31.8M, song=driver, licence flag); (3) scale-ladder zoom comparison, each rung re-hooks (explainer median 23.5M); (4) sales demo/roleplay > lecture (1.51M vs 593K); (5) numbered-mistakes + promise-number packaging for creator-education, % claims rejected unmeasured; (6) no-dialogue emotional close-up loop = evergreen catalogue, not feed proof; (7) history-vs-myth misconception-first frame. Coverage: frames 100/100 (24 full-file, 76 preview), transcripts 61/100, YouTube 429. Full corpus goal hidden_files 2026-12-21.
