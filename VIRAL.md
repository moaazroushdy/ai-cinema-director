# VIRAL.md — طبقة الفايرل لليوتيوب داخل ai-cinema-director 🎬🔥

> أُضيفت 2026-12-21 بأمر المالك («أنا باستهدف يوتيوب فمحتاج الفيديو يفايرل ويبتدى بهوك وريهوك»). هذه الطبقة **مربوطة في [PIPELINE.md](PIPELINE.md)** مرحلةً مرحلة، مش ملفات مركونة. مصدر المهارات: `viral-video-system/skills/` (138 مهارة منسوخة في `skills/viral/`) + 14 ملف مشاعر (`skills/viral/emotions/`) + مهارات أساسية في `skills/viral-core/` (11 منسوخة + 2 مكررة حرفيًا مع نسخة viral فبقيت نسخة واحدة قانونية: `keyword-outlier-recommendations` و`trending-caption-motion` في `skills/viral/`).

## القانون الحاكم (مالك)
- **سكور محلل الفيرال تقرير فقط حتى المعايرة** (2026-12-20: «السكور يبقى تقرير بس لحد المعايرة») — لا يوقف نشرًا مجدولًا وحده؛ الوقف فقط لعربي مشوّه أو خطأ حقيقي.
- عربي مشوّه = فيتو. موسيقى بأمر المالك فقط. ديزني/بيكسار ناضج، 9:16 للشورتس، 360p→upscale.

## 1) Stage 0 Front Gate — قبل أي سكريبت (مرحلة 1)
بوابة إلزامية قبل كتابة سطر واحد: **seed viewer** معلن (`001-seed-viewer-definition`، `103-persona-before-script`)، **طلب/كيورد وأوت لاير** بمصادر مجانية أولًا (`skills/viral/keyword-outlier-recommendations`، `013-outlier-mining`)، **باكدجينج** (عنوان+ثمبنيل+Frame 0 وعد واحد)، **هوك معلن**، محفزات مشاركة/حفظ/تعليق مسماة، وسكور BEFORE. لا سكريبت قبل مرورها أو تجاوز موثق بأمر المالك. آلية الفايرل تُختار بـ`skills/viral-core/viral-mechanism-router` واحتمالها بـ`viral-probability-gate` (فترة معايرة، لا وعد يقيني).

## 2) الهوك المعلن — إجباري (مرحلة 2)
`skills/viral-core/hook-taxonomy-mandatory` (36 نوع هوك) + `skills/01-viral-story-and-hook` (بطولة 8 هوكات): افتح على **أكثر مشهد إثارة cold-open/in-medias-res** (`038-in-medias-res`)، Frame 0 يفهمه الغريب الصامت (موضوع+رهان+سؤال في أول 1.5s)، احجب النتيجة، ارجع للباي-أوف. الإعلان مكتوب: الأنواع، مشهد المصدر، Frame 0، نص الشاشة، أول سطر/صوت، السؤال المفتوح، الرهان، أوقات الباي-أوف + **لمن/الفائدة/لماذا يثق**. مهارات الهوك: `031`–`040` (أول 15s، بصري/لفظي، حلقة مفتوحة، pattern interrupt، سلبي، رقم، هوية، عقد هوك-باي-أوف). **بلا هوك معلن = المجلس يصلحه بالتعديل الأدنى أولًا** (إعادة ترتيب أقوى مشهد موجود قبل اختراع مادة — [`skills/best-change-council`](skills/best-change-council/SKILL.md)) ويكمل، لا توقف لموافقة. قرارات الفايرل كلها تمر بالمجلس: تلقائيًا عند البوابات وعلى الهامش عند الطلب في أي مرحلة، وكل قرار فايرل يبدأ بحزمة سياق (هدف المالك الفايرل + أسلوبه + دليل Stage 0/أوت لاير + نتائج مقاسة) تُسلَّم للمقترح والمراجع معًا، ليطلع القرار Optimized وصح وجميل ومرضيًا — لا قرار فايرل من سياق جزئي أو نظرية بلا دليل موسوم.

## 3) سلم الريهوك REHOOK (مرحلة 3 سكريبت + فحص مرحلة 7)
`040-hook-rehook` + `skills/viral-core/full-cartoon-film-rehook-system` (+ references): **شورتس كل 7–10s، طويل كل 30–45s** ريهوك جديد — لون/كلمة/حدث — يجدّد السؤال قبل ما الانتباه يموت. البنية But/Therefore (`041`) لا «وبعدين»، حلقات مفتوحة تُدقَّق عند **25%/50%/75%**، باي-أوف جزئي عند الربع وكامل 80–88%، قائمة ناقصة (`incomplete-list-open-loop`) حيث تخدم.

## 4) الاحتفاظ Retention (مراحل 3/7)
تغيير بصري كل **~2s** (`051-visual-reset-2s`)، تغيير حالة كل **5–7s**، احتفاظ بالفعل لا بالشرح (`052` + `viral-core/retention-by-action`)، عدّاد تقدم (`053`)، قتل الهواء الميت (`056`)، إشارات رضا (`059` + `retention-satisfaction-signals`)، ذروة عاطفية ونهاية (`068`، `048`، `049-loop-ending`). المشاعر تُدار بملفات `skills/viral/emotions/` (14: anger/awe/calm/determination/disgust/fear/hope/joy/love/pride/sadness/shame/surprise/tension).

## 5) الباكدجينج قبل الرندر (مرحلتا 2 و8)
`021-packaging-before-render` + `022-one-promise-three-surfaces`: عنوان/ثمبنيل/Frame 0 = **وعد واحد، صفر تكرار**. `skills/viral-core/viral-thumbnails` + `023-thumbnail-stamp-test`: 0–4 كلمات، ≤3 عناصر، اختبارات **168px + رمادي + 120px**، منطقة أمان الشورتس. العنوان: كيورد أول 4 كلمات، 35–60 حرفًا (`024`). خط الصدق: `026-clickbait-satisfaction-line` — الفضول يُشبَع داخل الفيديو.

## 6) الكابشنز إيقاع بصري (مرحلة 7)
`skills/viral-core/captions-artistry` + `skills/viral/trending-caption-motion` + `088-caption-rhythm` + `076-typography-safe-zones`: مجموعات 1–3 كلمات، تأكيد واحد، مزامنة كلمة-بكلمة، RTL كلمات فقط، anti-tofu وبروف فريم، داخل مناطق الأمان.

## 7) محفزات المشاركة/الحفظ/التعليق — مسماة قبل الإنتاج
`061-share-trigger-named`، `062-save-trigger-utility`، `063-comment-tension`، `064-identity-signal`: كل فيلم يعلن محفزاته بالاسم في Stage 0، وتُزرع طبيعيًا في المشهد/الكابشن (لا CTA صناعي).

## 8) محلل الفيرال BEFORE + AFTER — تقرير فقط (مرحلتا 2 و9)
`skills/viral-core/virality-analyzer-pipeline`: **BEFORE** على الباكدجينج/السكريبت قبل حرق كريدت، **AFTER** على الملف النهائي قبل النشر. السكور والفترة في التقرير؛ **لا يوقفان النشر** حتى المعايرة (وقف فقط: عربي مشوّه/tofu أو خطأ حقيقي). إصلاح رافعة واحدة في الجولة (bounded hill-climbing).

## 9) ما قبل النشر والنشر (مرحلتا 9–10)
[`PRE_PUBLISH_CHECKLIST.md`](PRE_PUBLISH_CHECKLIST.md) إلزامية بندًا بندًا قبل أي رفع: عنوان/وصف/تاجز بالكيورد (`030`)، ثمبنيل، كابشنز، إفصاح AI، قناة صحيحة، صفر تكرار، تعليق مثبت (`107`). توقيت النشر `101-publish-timing-slots` (أقوى فيلم في أقوى توقيت مقاس)، حماية إعادة الاستخدام `109-reused-content-guard` (قصة مقلدة تحتاج فرق صياغة/منظور حقيقي).

## 10) قياس 24/48 ساعة وتعلّم (مرحلة 11)
stayed/VVSA + APV/منحنى احتفاظ + مشاركات/حفظ مقابل توقع Stage 0؛ تشخيص `104-analytics-funnel-diagnosis` و`105-symptom-cause-fix` و`057-retention-curve-reading`؛ قرار SEQUEL/REWORK/KILL (`060`) بتجربة **متغير واحد** وkeep/kill بالأرقام لا بالنظرية؛ معايرة التنبؤ `106`/`102` فوق أرضية 500 مشاهدة فقط. كل درس يُسجَّل في مهارته.

## المهارات الأساسية (viral-core)
| المهارة | مكانها | تشتغل في |
|---|---|---|
| hook-taxonomy-mandatory | `skills/viral-core/` | مرحلة 2 |
| viral-thumbnails | `skills/viral-core/` | مرحلتا 2، 8 |
| keyword-outlier-recommendations | `skills/viral/` (قانونية، مكررة حرفيًا) | مرحلة 1 |
| legendary-viral-shorts | `skills/viral-core/` (+ EXAMPLE.md) | مراحل 1–3 |
| full-cartoon-film-rehook-system | `skills/viral-core/` (+ references/) | مرحلتا 3، 7 |
| captions-artistry | `skills/viral-core/` | مرحلة 7 |
| trending-caption-motion | `skills/viral/` (قانونية، مكررة حرفيًا) | مرحلة 7 |
| retention-by-action | `skills/viral-core/` | مرحلتا 3، 7 |
| retention-satisfaction-signals | `skills/viral-core/` | مرحلتا 7، 11 |
| viral-mechanism-router | `skills/viral-core/` | مرحلة 1 |
| viral-probability-gate | `skills/viral-core/` | مرحلتا 1–2، 9 |
| incomplete-list-open-loop | `skills/viral-core/` | مرحلة 3 |
| virality-analyzer-pipeline | `skills/viral-core/` | مرحلتا 2، 9 |

## فهرس الـ138 مهارة فايرل (skills/viral/) مجمعة بمرحلة البايبلاين
المصدر: `viral-video-system/skills/` — منسوخة بأسمائها ومحتواها 2026-12-21. العدد الكلي: **138**.

### مرحلة 1 — فكرة/Seed/طلب (001–020) — 20 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/001-seed-viewer-definition`](skills/viral/001-seed-viewer-definition/SKILL.md) |
| 2 | [`skills/viral/002-audience-is-algorithm`](skills/viral/002-audience-is-algorithm/SKILL.md) |
| 3 | [`skills/viral/003-wave-expansion-design`](skills/viral/003-wave-expansion-design/SKILL.md) |
| 4 | [`skills/viral/004-seed-poisoning-prevention`](skills/viral/004-seed-poisoning-prevention/SKILL.md) |
| 5 | [`skills/viral/005-persona-pain-language`](skills/viral/005-persona-pain-language/SKILL.md) |
| 6 | [`skills/viral/006-completion-neighbourhood`](skills/viral/006-completion-neighbourhood/SKILL.md) |
| 7 | [`skills/viral/007-search-vs-feed-intent`](skills/viral/007-search-vs-feed-intent/SKILL.md) |
| 8 | [`skills/viral/008-language-dialect-lock`](skills/viral/008-language-dialect-lock/SKILL.md) |
| 9 | [`skills/viral/009-returning-viewer-bridge`](skills/viral/009-returning-viewer-bridge/SKILL.md) |
| 10 | [`skills/viral/010-cold-audience-test`](skills/viral/010-cold-audience-test/SKILL.md) |
| 11 | [`skills/viral/011-trend-brief-before-script`](skills/viral/011-trend-brief-before-script/SKILL.md) |
| 12 | [`skills/viral/012-proven-story-imitation`](skills/viral/012-proven-story-imitation/SKILL.md) |
| 13 | [`skills/viral/013-outlier-mining`](skills/viral/013-outlier-mining/SKILL.md) |
| 14 | [`skills/viral/014-idea-scoring-matrix`](skills/viral/014-idea-scoring-matrix/SKILL.md) |
| 15 | [`skills/viral/015-curiosity-gap-engine`](skills/viral/015-curiosity-gap-engine/SKILL.md) |
| 16 | [`skills/viral/016-stakes-escalation-idea`](skills/viral/016-stakes-escalation-idea/SKILL.md) |
| 17 | [`skills/viral/017-contrast-pair-idea`](skills/viral/017-contrast-pair-idea/SKILL.md) |
| 18 | [`skills/viral/018-process-first-idea`](skills/viral/018-process-first-idea/SKILL.md) |
| 19 | [`skills/viral/019-timeliness-window`](skills/viral/019-timeliness-window/SKILL.md) |
| 20 | [`skills/viral/020-series-engine`](skills/viral/020-series-engine/SKILL.md) |

### مرحلة 1 — فكرة/Seed/طلب (مسماة) — 1 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/keyword-outlier-recommendations`](skills/viral/keyword-outlier-recommendations/SKILL.md) |

### مرحلتا 2+8 — باكدجينج قبل الرندر (021–030) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/021-packaging-before-render`](skills/viral/021-packaging-before-render/SKILL.md) |
| 2 | [`skills/viral/022-one-promise-three-surfaces`](skills/viral/022-one-promise-three-surfaces/SKILL.md) |
| 3 | [`skills/viral/023-thumbnail-stamp-test`](skills/viral/023-thumbnail-stamp-test/SKILL.md) |
| 4 | [`skills/viral/024-title-curiosity-formula`](skills/viral/024-title-curiosity-formula/SKILL.md) |
| 5 | [`skills/viral/025-frame0-thumbnail-unity`](skills/viral/025-frame0-thumbnail-unity/SKILL.md) |
| 6 | [`skills/viral/026-clickbait-satisfaction-line`](skills/viral/026-clickbait-satisfaction-line/SKILL.md) |
| 7 | [`skills/viral/027-visual-hierarchy-packaging`](skills/viral/027-visual-hierarchy-packaging/SKILL.md) |
| 8 | [`skills/viral/028-color-contrast-packaging`](skills/viral/028-color-contrast-packaging/SKILL.md) |
| 9 | [`skills/viral/029-packaging-ab-variants`](skills/viral/029-packaging-ab-variants/SKILL.md) |
| 10 | [`skills/viral/030-description-seo-seed`](skills/viral/030-description-seo-seed/SKILL.md) |

### مرحلتا 2–3 — هوك وريهوك (031–040) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/031-first-15s-hook`](skills/viral/031-first-15s-hook/SKILL.md) |
| 2 | [`skills/viral/032-hook-visual-verbal`](skills/viral/032-hook-visual-verbal/SKILL.md) |
| 3 | [`skills/viral/033-open-loop-hook`](skills/viral/033-open-loop-hook/SKILL.md) |
| 4 | [`skills/viral/034-pattern-interrupt-hook`](skills/viral/034-pattern-interrupt-hook/SKILL.md) |
| 5 | [`skills/viral/035-negative-hook`](skills/viral/035-negative-hook/SKILL.md) |
| 6 | [`skills/viral/036-number-hook`](skills/viral/036-number-hook/SKILL.md) |
| 7 | [`skills/viral/037-identity-hook`](skills/viral/037-identity-hook/SKILL.md) |
| 8 | [`skills/viral/038-in-medias-res`](skills/viral/038-in-medias-res/SKILL.md) |
| 9 | [`skills/viral/039-hook-payoff-contract`](skills/viral/039-hook-payoff-contract/SKILL.md) |
| 10 | [`skills/viral/040-hook-rehook`](skills/viral/040-hook-rehook/SKILL.md) |

### مرحلة 3 — سكريبت وقوس (041–050) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/041-but-therefore-arc`](skills/viral/041-but-therefore-arc/SKILL.md) |
| 2 | [`skills/viral/042-three-act-short`](skills/viral/042-three-act-short/SKILL.md) |
| 3 | [`skills/viral/043-character-want-need`](skills/viral/043-character-want-need/SKILL.md) |
| 4 | [`skills/viral/044-antagonist-force`](skills/viral/044-antagonist-force/SKILL.md) |
| 5 | [`skills/viral/045-escalation-ladder`](skills/viral/045-escalation-ladder/SKILL.md) |
| 6 | [`skills/viral/046-twist-earned`](skills/viral/046-twist-earned/SKILL.md) |
| 7 | [`skills/viral/047-emotional-arc-design`](skills/viral/047-emotional-arc-design/SKILL.md) |
| 8 | [`skills/viral/048-wisdom-verdict-ending`](skills/viral/048-wisdom-verdict-ending/SKILL.md) |
| 9 | [`skills/viral/049-loop-ending`](skills/viral/049-loop-ending/SKILL.md) |
| 10 | [`skills/viral/050-dialogue-economy`](skills/viral/050-dialogue-economy/SKILL.md) |

### مراحل 3/7/11 — احتفاظ وإكمال (051–060) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/051-visual-reset-2s`](skills/viral/051-visual-reset-2s/SKILL.md) |
| 2 | [`skills/viral/052-retention-by-action`](skills/viral/052-retention-by-action/SKILL.md) |
| 3 | [`skills/viral/053-progress-counter`](skills/viral/053-progress-counter/SKILL.md) |
| 4 | [`skills/viral/054-information-drip`](skills/viral/054-information-drip/SKILL.md) |
| 5 | [`skills/viral/055-rhythm-variation`](skills/viral/055-rhythm-variation/SKILL.md) |
| 6 | [`skills/viral/056-dead-air-killer`](skills/viral/056-dead-air-killer/SKILL.md) |
| 7 | [`skills/viral/057-retention-curve-reading`](skills/viral/057-retention-curve-reading/SKILL.md) |
| 8 | [`skills/viral/058-completion-engineering`](skills/viral/058-completion-engineering/SKILL.md) |
| 9 | [`skills/viral/059-satisfaction-signals`](skills/viral/059-satisfaction-signals/SKILL.md) |
| 10 | [`skills/viral/060-sequel-rework-kill`](skills/viral/060-sequel-rework-kill/SKILL.md) |

### مرحلتا 1–2 — مشاركة/حفظ/تعليق (061–070) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/061-share-trigger-named`](skills/viral/061-share-trigger-named/SKILL.md) |
| 2 | [`skills/viral/062-save-trigger-utility`](skills/viral/062-save-trigger-utility/SKILL.md) |
| 3 | [`skills/viral/063-comment-tension`](skills/viral/063-comment-tension/SKILL.md) |
| 4 | [`skills/viral/064-identity-signal`](skills/viral/064-identity-signal/SKILL.md) |
| 5 | [`skills/viral/065-social-proof-honest`](skills/viral/065-social-proof-honest/SKILL.md) |
| 6 | [`skills/viral/066-loss-aversion-frame`](skills/viral/066-loss-aversion-frame/SKILL.md) |
| 7 | [`skills/viral/067-curiosity-vs-confusion`](skills/viral/067-curiosity-vs-confusion/SKILL.md) |
| 8 | [`skills/viral/068-emotional-peak-end`](skills/viral/068-emotional-peak-end/SKILL.md) |
| 9 | [`skills/viral/069-relatability-mirror`](skills/viral/069-relatability-mirror/SKILL.md) |
| 10 | [`skills/viral/070-moral-clarity`](skills/viral/070-moral-clarity/SKILL.md) |

### مرحلة 4 — هوية بصرية وتكوين (071–080) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/071-fingerprint-visual-identity`](skills/viral/071-fingerprint-visual-identity/SKILL.md) |
| 2 | [`skills/viral/072-character-appeal-beauty`](skills/viral/072-character-appeal-beauty/SKILL.md) |
| 3 | [`skills/viral/073-composition-depth`](skills/viral/073-composition-depth/SKILL.md) |
| 4 | [`skills/viral/074-color-script`](skills/viral/074-color-script/SKILL.md) |
| 5 | [`skills/viral/075-lighting-mood`](skills/viral/075-lighting-mood/SKILL.md) |
| 6 | [`skills/viral/076-typography-safe-zones`](skills/viral/076-typography-safe-zones/SKILL.md) |
| 7 | [`skills/viral/077-icon-shape-language`](skills/viral/077-icon-shape-language/SKILL.md) |
| 8 | [`skills/viral/078-camera-motion-purpose`](skills/viral/078-camera-motion-purpose/SKILL.md) |
| 9 | [`skills/viral/079-thumbnail-frame-craft`](skills/viral/079-thumbnail-frame-craft/SKILL.md) |
| 10 | [`skills/viral/080-visual-metaphor`](skills/viral/080-visual-metaphor/SKILL.md) |

### مرحلة 4 — هوية بصرية وتكوين (مسماة) — 5 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/background-art`](skills/viral/background-art/SKILL.md) |
| 2 | [`skills/viral/background-motion`](skills/viral/background-motion/SKILL.md) |
| 3 | [`skills/viral/element-distribution`](skills/viral/element-distribution/SKILL.md) |
| 4 | [`skills/viral/faces-expressions`](skills/viral/faces-expressions/SKILL.md) |
| 5 | [`skills/viral/scene-composition`](skills/viral/scene-composition/SKILL.md) |

### مراحل 4–6 — إخراج سينمائي (111–129) — 19 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/111-cinema-directing`](skills/viral/111-cinema-directing/SKILL.md) |
| 2 | [`skills/viral/112-clip-splitting`](skills/viral/112-clip-splitting/SKILL.md) |
| 3 | [`skills/viral/113-ready-prompt-templates`](skills/viral/113-ready-prompt-templates/SKILL.md) |
| 4 | [`skills/viral/114-character-continuity`](skills/viral/114-character-continuity/SKILL.md) |
| 5 | [`skills/viral/115-location-continuity`](skills/viral/115-location-continuity/SKILL.md) |
| 6 | [`skills/viral/116-camera-language`](skills/viral/116-camera-language/SKILL.md) |
| 7 | [`skills/viral/117-lighting-color-cinema`](skills/viral/117-lighting-color-cinema/SKILL.md) |
| 8 | [`skills/viral/118-sound-design-cinema`](skills/viral/118-sound-design-cinema/SKILL.md) |
| 9 | [`skills/viral/119-edit-while-generating`](skills/viral/119-edit-while-generating/SKILL.md) |
| 10 | [`skills/viral/120-film-qc-gate`](skills/viral/120-film-qc-gate/SKILL.md) |
| 11 | [`skills/viral/121-cinematography-masters`](skills/viral/121-cinematography-masters/SKILL.md) |
| 12 | [`skills/viral/122-camera-angles-grammar`](skills/viral/122-camera-angles-grammar/SKILL.md) |
| 13 | [`skills/viral/123-camera-movement-grammar`](skills/viral/123-camera-movement-grammar/SKILL.md) |
| 14 | [`skills/viral/124-hollywood-lighting`](skills/viral/124-hollywood-lighting/SKILL.md) |
| 15 | [`skills/viral/125-composition-depth-hollywood`](skills/viral/125-composition-depth-hollywood/SKILL.md) |
| 16 | [`skills/viral/126-lens-intimacy`](skills/viral/126-lens-intimacy/SKILL.md) |
| 17 | [`skills/viral/127-color-psychology-film`](skills/viral/127-color-psychology-film/SKILL.md) |
| 18 | [`skills/viral/128-production-impact-ranking`](skills/viral/128-production-impact-ranking/SKILL.md) |
| 19 | [`skills/viral/129-presentation-opening-video`](skills/viral/129-presentation-opening-video/SKILL.md) |

### مرحلتا 5/7 — صوت وكابشن (081–090) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/081-voice-emotion-direction`](skills/viral/081-voice-emotion-direction/SKILL.md) |
| 2 | [`skills/viral/082-arabic-pronunciation-gate`](skills/viral/082-arabic-pronunciation-gate/SKILL.md) |
| 3 | [`skills/viral/083-golden-announcer-voice`](skills/viral/083-golden-announcer-voice/SKILL.md) |
| 4 | [`skills/viral/084-music-emotion-bed`](skills/viral/084-music-emotion-bed/SKILL.md) |
| 5 | [`skills/viral/085-sfx-transition-design`](skills/viral/085-sfx-transition-design/SKILL.md) |
| 6 | [`skills/viral/086-silence-as-tool`](skills/viral/086-silence-as-tool/SKILL.md) |
| 7 | [`skills/viral/087-audio-mix-loudness`](skills/viral/087-audio-mix-loudness/SKILL.md) |
| 8 | [`skills/viral/088-caption-rhythm`](skills/viral/088-caption-rhythm/SKILL.md) |
| 9 | [`skills/viral/089-hook-audio-first`](skills/viral/089-hook-audio-first/SKILL.md) |
| 10 | [`skills/viral/090-voice-character-match`](skills/viral/090-voice-character-match/SKILL.md) |

### مرحلتا 5/7 — صوت وكابشن (مسماة) — 2 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/sound-library-sfx`](skills/viral/sound-library-sfx/SKILL.md) |
| 2 | [`skills/viral/trending-caption-motion`](skills/viral/trending-caption-motion/SKILL.md) |

### مرحلة 7 — مونتاج وQC (091–100) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/091-edit-on-beat`](skills/viral/091-edit-on-beat/SKILL.md) |
| 2 | [`skills/viral/092-jump-cut-economy`](skills/viral/092-jump-cut-economy/SKILL.md) |
| 3 | [`skills/viral/093-broll-proof`](skills/viral/093-broll-proof/SKILL.md) |
| 4 | [`skills/viral/094-speed-ramp-purpose`](skills/viral/094-speed-ramp-purpose/SKILL.md) |
| 5 | [`skills/viral/095-pattern-interrupt-edit`](skills/viral/095-pattern-interrupt-edit/SKILL.md) |
| 6 | [`skills/viral/096-cold-open-edit`](skills/viral/096-cold-open-edit/SKILL.md) |
| 7 | [`skills/viral/097-subtitle-burn-decision`](skills/viral/097-subtitle-burn-decision/SKILL.md) |
| 8 | [`skills/viral/098-aspect-versioning`](skills/viral/098-aspect-versioning/SKILL.md) |
| 9 | [`skills/viral/099-qc-frame-strip`](skills/viral/099-qc-frame-strip/SKILL.md) |
| 10 | [`skills/viral/100-render-determinism`](skills/viral/100-render-determinism/SKILL.md) |

### مرحلة 7 — مونتاج وQC (مسماة) — 1 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/montage-editing`](skills/viral/montage-editing/SKILL.md) |

### مراحل 9–11 — نشر وقياس (101–110) — 10 مهارة

| # | المهارة |
|---|---|
| 1 | [`skills/viral/101-publish-timing-slots`](skills/viral/101-publish-timing-slots/SKILL.md) |
| 2 | [`skills/viral/102-viral-probability-interval`](skills/viral/102-viral-probability-interval/SKILL.md) |
| 3 | [`skills/viral/103-persona-before-script`](skills/viral/103-persona-before-script/SKILL.md) |
| 4 | [`skills/viral/104-analytics-funnel-diagnosis`](skills/viral/104-analytics-funnel-diagnosis/SKILL.md) |
| 5 | [`skills/viral/105-symptom-cause-fix`](skills/viral/105-symptom-cause-fix/SKILL.md) |
| 6 | [`skills/viral/106-prediction-calibration`](skills/viral/106-prediction-calibration/SKILL.md) |
| 7 | [`skills/viral/107-comment-pinning-cta`](skills/viral/107-comment-pinning-cta/SKILL.md) |
| 8 | [`skills/viral/108-cross-platform-adaptation`](skills/viral/108-cross-platform-adaptation/SKILL.md) |
| 9 | [`skills/viral/109-reused-content-guard`](skills/viral/109-reused-content-guard/SKILL.md) |
| 10 | [`skills/viral/110-weekly-pdca-review`](skills/viral/110-weekly-pdca-review/SKILL.md) |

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

<!-- kienobi-content-system:v1 -->
- **kienobi-content-system** (owner 2026-12-26): umbrella over Stage 0 outlier research, hook stacking, 3E mix, B-roll/asset banking, batch/double-down/trial, still-image/thumbnail S8, editing-robot style-guide pipeline. Load `skills/kienobi-content-system/SKILL.md` at every stage; never lowers Arabic veto/music law/safe zones/beauty gate.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: PRIMARY cinematic §1-4 story/plan/voice/edit. Owner laws win; measure 24/48h.

<!-- nostalgia-cycle-cinema:v1 -->
## Nostalgia Cycle Cinema (owner order 2026-12-26)
Memory-hook packaging: motif + two generations Frame 0, testimonial pinned comment, measure shares/comments-per-1k 24/48h. `skills/nostalgia-cycle-cinema/SKILL.md`; score report-only.
