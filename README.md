# AI Cinema Director 🎬

ريبو المالك لصناعة فيلم كامل على **Gemini Flow** من قصة واحدة: توحيد شخصيات عبر أكونتات، استمرارية كأنه فلو واحد مش متقطع، عربي مضبوط النطق بالتشكيل الانتقائي، كاميرات هوليوود 4 كاميرات، مونتاج وثمبنيل ونشر.

نظام إخراج وإنتاج سينمائي متكامل لصناعة أفلام الـ AI القصيرة والطويلة (Google Flow / Veo 3.1، Seedance 2.0/2.5/2.6، Wan 2.1/2.2 VACE) بدون جليتش، وبنطق عربي مضبوط بالسكون والشدة، وتصوير استوديو هوليوودي بـ 4 كاميرات.

يجمع هذا المستودع خلاصة منظومة `moaazroushdy` (`ads-legendary`، `shorts-studio`، `studio-stick-man-wow`) مع أفضل ممارسات أدلة الإخراج والربط البصري في الـ AI Video.

**Invoke:** «اعمل القصة دي على ai-cinema-director» — أي قصة يعطيها المالك تُنفذ بهذا الريبو.

## التشغيل السريع مع أي AI Agent
ضع هذا المجلد داخل `.claude/skills/` أو أعطه لـ Gemini / Claude كمرجع، ثم اكتب:
- **لإنتاج قصة جديدة:** `"استخدم ai-cinema-director وحوّل هذه القصة لفيلم [المدة] ثانية على [Google Flow / Seedance]."`
- **لأي قرار في أي مرحلة:** «شغّل best-change-council على <القرار>» — يقرر وينفذ والبايبلاين يكمل من نفس النقطة.
- **لتصحيح نطق وتكوين برومبتات جاهزة:** `"مرّر هذه البرومبتات على skill 02 و03 و04 و06 وصلّحها."`

## البنية
- [PIPELINE.md](PIPELINE.md) — 12 مرحلة من استلام القصة لقياس 24/48 ساعة، بوابة QC لكل مرحلة
- [METHOD_OWNER.md](METHOD_OWNER.md) — طريقة المالك الموثقة والعيوب المشاهدة ووقايتها
- [RESEARCH.md](RESEARCH.md) — زتونة 30 ريبو فيديو AI + 50 فيديو يوتيوب (أمانة تغطية صريحة بالداخل) + أهم 20 قاعدة لـFlow
- [QC_GATES.md](QC_GATES.md) — بوابات G0–G5
- [templates/PROMPT_TEMPLATES.md](templates/PROMPT_TEMPLATES.md) — قوالب برومبت جاهزة

### المهارات العميقة (canonical depth)
- `skills/arabic-tashkeel-prompts/` — تشكيل انتقائي: سكون وشدة وحركات تحسم النطق، بلا نقط حذف، transcribe-back
- `skills/continuity-transition/` — آخر فريم + فريمات حركة آخر ثانيتين + جسور مشاهد، علاج جليتش الانتقال
- `skills/hollywood-camera-4cam/` — تغطية A/B/C/D مترجمة لكليبات Flow، حركات مرقمة، فوكس/عدسات

### مهارات منقولة من studio-stick-man-wow (2026-12-21، أمر المالك)
- `skills/story-idea-generation/` — 100 طريقة توليد أفكار + تورنمنت Stage 0 (مراحل 0–1؛ قصة المالك الجاهزة لا تُستبدل).
- `skills/story-excitement/` (+ `references/quranic-devices.md` + `references/true-story-inspiration.md`) — قانون القصة الشيقة وتدقيق مؤرّخ، ممل = FAIL، فيتوات احترام (لا تصوير أنبياء افتراضيًا، آيات موثقة + عزو فقط) (مراحل 1–3).
- `skills/character-beauty-law/` — جمال الشخصية أولًا، روبريك بروف فريم متوسط ≥8 ولا محور <7 قبل الكريدت (مراحل 3–5).
- `skills/natural-colour-palettes/` (+ `references/palette-families.md`) — مكتبة باليتات طبيعية 60/30/10 بهيكسات مقفلة وقياس vivid-but-natural (مراحل 3–4).
- `skills/anti-robotic-natural-motion/` — حركة طبيعية ضد الروبوتية، تسري على شخصيات Flow بلغة برومبت صريحة وبوابة فريمات (مراحل 4–6).
- `skills/professional-rig-anatomy/` — تشريح/ريج احترافي: نسب H، مفاصل، كف/إبهام، تثبيت قدمين، حركة ديزني-12 (مراحل 3–6؛ رفض v3 2026-12-21).
- `skills/camera-framing-distribution/` — توزيع أحجام: واسع>=25%، متوسط>=35%، قريب<=15%، خط عين/مناطق نص (مرحلة 4+7).
- `skills/drawing-beauty-proof-gate/` — بروف رسمة قبل الكريدت: avg>=8، لا محور<7، تشريح+كف>=8 (مراحل 3–4).
- مدموجة بلا تكرار: تنويع زوايا الكاميرا داخل `skills/hollywood-camera-4cam/` §11، توصيل التشكيل/المصري/الآيات داخل `skills/arabic-tashkeel-prompts/` §13، أقفال الجمال/اللون/الحركة/الزاوية داخل `skills/continuity-transition/` §14 (+ إحالة في `continuity-director`).

### المهارات المرقّمة 01–07 (بوابات سريعة، دُمجت 2026-12-21)
1. `skills/01-viral-story-and-hook/` — هندسة الفكرة، بطولة الـ8 هوكات، فحص Frame 0، وبناء الـBeats بدون ملل.
2. `skills/02-arabic-tashkeel-diacritizer/` — ضبط النطق العربي (وضع السكون `ْ` والشدة `ّ`، التمييز بين العامية المصرية والفصحى، وتصحيح أي برومبت جاهز). العمق القانوني: `arabic-tashkeel-prompts`.
3. `skills/03-hollywood-4cam-and-focus/` — نظام التصوير بالـ4 كاميرات (A/B/C/D)، قواعد الـ30° و180°، وضبط الفوكس والـRack Focus. العمق القانوني: `hollywood-camera-4cam`.
4. `skills/04-seamless-flow-and-multiframe/` — القضاء على جليتش الالتفاف والترانزشن باستخدام فريمات آخر ثانيتين، `First+Last Frame`، والـFrame 3 Trim. العمق القانوني: `continuity-transition`.
5. `skills/05-character-world-lock-and-accounts/` — توحيد الشخصيات والعوالم، إدارة الألوان، وبروتوكول العمل على أكثر من حساب (`Multi-Account Bridge`).
6. `skills/06-prompt-and-asset-qc/` — بوابات فحص الجودة الصارمة (QC) للبرومبتات والصور والفريمات قبل الرندر وبعده.
7. `skills/07-platform-adapter/` — تكييف البرومبت النهائي بصيغ JSON/Text حسب المنصة (Google Flow / Seedance 2.5 / Wan VACE).

### السكربتات
- `scripts/extract_last_2s.sh` — يستخرج فيديو آخر ثانيتين (`last_2s_motion.mp4`) + 4 فريمات تحليلية لمتجه الحركة.
- `scripts/qc_prompt.py` — فحص برومبت قبل التوليد: لاتيني/أرقام داخل حوار عربي، سكون/شدة، عدد كلمات ≤18، أقسام مطلوبة.

## قوانين صلبة
- ديزني/بيكسار ناضج راقي — مش كرتون أطفال أهبل. عمودي 9:16 للشورتس.
- Character Sheet/CHARACTERS في كل أكونت وكل كليب، آخر فريم = Start Frame، Bridge Frame عند تبديل أكونت.
- 360p ثم upscale للنهائي (إلا لو أمر المالك بغيره). موسيقى بأمره فقط.
- عربي مشوّه = فيتو. سكور المحلل تقرير فقط حتى المعايرة.
- **يكمل للآخر ما يقفش:** المالك يعطي خطة؛ [`skills/best-change-council`](skills/best-change-council/SKILL.md) (مجلس أفضل تغيير للسياق) يقرر كل قرار مادي (فرضيات←نقد عدائي←قصّ فيتوات←أفضل ناجٍ) وينفذ حتى النشر والقياس، بلا توقف لموافقة. قبل أي قرار: حزمة سياق إلزامية (معلومات ذات صلة + هدف المالك + أسلوبه المطلوب) تُسلَّم لوكيلي المجلس معًا، والفائز Optimized وصح وجميل ومرضي للمالك. النقاش والحزمة خاصان، الخلاصة فقط في `DECISIONS.md`. يوقف فقط بلوكر خارجي حقيقي.
- **قانون التعديل الأدنى:** خطة/نهاية/شخصيات/ستايل المالك مصدر الحقيقة؛ أصغر إصلاح يصلح البوابة (إعادة ترتيب الموجود > الاختراع، تقسيم > إعادة كتابة، تشكيل > تغيير معنى)، وهو معيار تقييم داخل المجلس لا سبب توقف.

## ملاحظة الدمج — 2026-12-21 (Merge note)
دُمجت حزمة الـ7 مهارات المرقّمة + السكربتين في هذا الريبو **دمجًا لا استبدالًا**: المهارات العميقة الثلاث والبايبلاين القائم لم تُحذف ولم تُختصر.

**حل التعارضات — قانون المالك يعلو على الادعاءات العامة في الحزمة:**
1. **البايبلاين القانوني هو الـ12 مرحلة القائمة** في [PIPELINE.md](PIPELINE.md)؛ مراحل الحزمة الـ10 مُخطَّطة داخله (جدول التخطيط في نهاية PIPELINE.md) ولا تحل محله.
2. **إعدادات Flow المُشاهَدة من المالك تفوز:** Omni، عمودي 9:16 افتراضيًا، 360p = 1 كريدت/ث ثم upscale، كليبات ≤10s — تتقدّم على ادعاءات Veo العامة (4/6/8s، 720/1080p) في مهارة 07.
3. **ادعاءات Seedance/Wan** (الإصدارات/المدد/عدد المراجع) في مهارة 07 موسومة: *verify on the platform screen before spending credits — not owner-verified*.
4. **الموسيقى بأمر المالك فقط.**
5. **سكور محلل الفيرال تقرير فقط حتى المعايرة** — لا يوقف نشرًا وحده.
6. **ديزني/بيكسار ناضج راقٍ — مش كرتون أطفال أهبل.**
7. **عربي مشوّه = فيتو** مهما كان السكور.
8. المهارات المرقّمة 02/03/04 بوابات سريعة؛ العمق القانوني في المهارات العميقة الثلاث المقابلة.

## مصدر الحزمة المدمجة (Provenance)
الحزمة المرقّمة 01–07 والسكربتان وصلا كنص ملصوق من جلسة خارجية صرّحت بأمانة أنها: لم يكن لديها أداة Terminal أو صلاحية GitHub API في تلك الجلسة لرفع الريبو بنفسها (لذلك جهّزت الملفات وأوامر `git`/`gh`)، وأن بحثها استند فعليًا عبر البحث في الويب إلى ريبوز المالك العامة الظاهرة (`ads-legendary`، `shorts-studio`، `studio-stick-man-wow`، `awesome-claude-code-skills-daily`) وأبرز الريبوز وأدلة الإخراج الموثقة والمفهرسة لـ Google Flow / Veo 3.1 وSeedance وWan وقواعد التشكيل العربي، وأن ما لم يكن مفهرسًا بالكامل للبحث (فيديوهات لا تُعرض نصوصها، أكواد داخلية غير مفهرسة) لم تدّعِ قراءته. لا تُضخَّم هذه التغطية هنا عن ذلك.

## دمج zip المالك — 2026-12-21 (13 ملفًا)
- `AGENTS.md` (جذر الريبو): عقد تشغيل الوكيل مدموجًا بقانون المالك أعلاه.
- مهارات مكملة من zip: `skills/cinematic-qc/` (← 06 + QC_GATES)، `skills/camera-director/` (← hollywood-camera-4cam + 03)، `skills/continuity-director/` (← continuity-transition + 04)، `skills/arabic-pronunciation/` (← arabic-tashkeel-prompts + 02).
- قوالب: `templates/qc-report.md`، `templates/shot-prompt-template.md`، `templates/project-brief.yaml` (بجانب `PROMPT_TEMPLATES.md`).
- سكربتات إضافية: `scripts/extract_tail_frames.sh` (كونتاكت شيت فريمات الذيل، رفيق `extract_last_2s.sh`)، `scripts/arabic_text.py` (تطبيع/فحص تشكيل لا يخترع تشكيلًا، رفيق `qc_prompt.py`).
- بحث: [`research/RESEARCH_STATUS.md`](research/RESEARCH_STATUS.md) — حالة تغطية محفوظة بأمانتها (قائمة 30 ريبو + watchlist الـ50 غير مكتملة، مصدران موثقان فقط)؛ البحث الأعمق في [RESEARCH.md](RESEARCH.md).
- `.gitignore` مدمج. محتوى README الـzip (mission/principles/quick use) مدموج في الأقسام أعلاه؛ سطر حالته «GitHub publishing pending» تجاوزه الواقع (الريبو منشور) فلم يُنقل كحالة.
- **المجاميع بعد الدمج:** 14 مهارة (3 عميقة + 7 مرقّمة + 4 مكملة) · 4 سكربتات · 4 قوالب.

## طبقة الفايرل لليوتيوب — 2026-12-21
[**VIRAL.md**](VIRAL.md) هي طبقة التشغيل: Stage 0 قبل السكريبت، هوك معلن (36 نوعًا)، سلم ريهوك (شورتس 7–10s/طويل 30–45s)، احتفاظ، باكدجينج قبل الرندر، كابشنز، analyzer BEFORE/AFTER **تقرير فقط**، و[`PRE_PUBLISH_CHECKLIST.md`](PRE_PUBLISH_CHECKLIST.md) قبل الرفع — مربوطة في مراحل PIPELINE 1،2،3،7،8،9،11.
- `skills/viral/` — **138 مهارة** من viral-video-system بأسمائها + `emotions/` (14 ملف مشاعر).
- `skills/viral-core/` — 11 مهارة أساسية منسوخة (hook-taxonomy-mandatory، viral-thumbnails، legendary-viral-shorts، full-cartoon-film-rehook-system، captions-artistry، retention-by-action، retention-satisfaction-signals، viral-mechanism-router، viral-probability-gate، incomplete-list-open-loop، virality-analyzer-pipeline)؛ و`keyword-outlier-recommendations` + `trending-caption-motion` نسختهما القانونية الواحدة في `skills/viral/` (مكررتان حرفيًا فلم تُنسخا مرتين).
- قوالب فايرل: `templates/GEMINI_HOLLYWOOD_VIRAL_V3.md` + `templates/VIDEO_BRIEF.md`.
- **المجاميع الكلية الآن:** 174 مهارة (14 سينمائية + 5 منقولة من studio-stick-man-wow + 5 من files.zip + 138 فايرل + 11 أساسية + best-change-council) + 14 مشاعر · 4 سكربتات ريبو + سكربتان داخل مهارات · 6 قوالب · 222 ملفًا (منها global-story-sources).

## دمج files.zip — 2026-12-21 (بموافقة المالك الصريحة بعد تنبيه أمان التنفيذ)
- مهارة رئيسية: `skills/ai-cinema-director/` — نقطة دخول؛ البايبلاين الـ12 مرحلة وقانون المجلس/حزمة السياق قانونيان فوقها.
- مهارات مكملة: `skills/arabic-dialogue/` (+ `pronunciation.md` + `scripts/tashkeel_check.py`)، `skills/flow-continuity/` (+ `scripts/tail_frames.py`)، `skills/camera-coverage/`، `skills/prompt-qc/` — كل واحدة مربوطة بترويسة للعمق/البوابة القانونية.
- `research/sources.md` (مصادر ورخص بأمانة تغطية) · `profile/my-workflow.md` (قالب طريقة عمل، أسماء مستعارة فقط) · `projects/.gitkeep` (مجلد أفلام: `projects/<film>/` للحزمة والقرارات واللوج).
- سكربتات المهارات قانونية في مكانها ولا تُنسخ في `scripts/`؛ رفاقها هناك: `qc_prompt.py`/`arabic_text.py` و`extract_last_2s.sh`/`extract_tail_frames.sh`.
- مكررات مطابقة بالهاش لم تُدمج مرتين (4 زيب مهارات منفردة + نسخة المهارة الرئيسية). مجلد `_.git` الداخلي لم يُرفع نهائيًا. README/.gitignore الـzip دُمجا بلا استبدال (أُضيف `*cookies*` فقط).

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
