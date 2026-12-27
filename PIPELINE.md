# PIPELINE — بايبلاين ai-cinema-director من القصة للنشر

> **هامش دائم — مجلس أفضل تغيير:** [`skills/best-change-council`](skills/best-change-council/SKILL.md) يشتغل **تلقائيًا عند كل بوابة مرحلة**، و**على الهامش عند الطلب في أي مرحلة/أي وقت** لأي قرار واحد («شغّل best-change-council على <القرار>») — بلا إعادة ضبط أو تعليق للبايبلاين؛ القرار في `DECISIONS.md` والتنفيذ يكمل من نفس النقطة. **قانون: يكمل للآخر ما يقفش** — لا توقف لموافقة؛ يوقف فقط بلوكر خارجي حقيقي. التعديل الأدنى معيار تقييم داخل المجلس (أصغر إصلاح يصلح البوابة، إعادة ترتيب الموجود قبل الاختراع)، وجدول فروقه يُلخَّص في `DECISIONS.md` قبل التوليد. **بوابة حزمة السياق:** لا قرار مجلس صالح قبل تجهيز Context Packet (المعلومات ذات الصلة + هدف المالك + أسلوبه المطلوب + القيود/الفيتوات + سؤال القرار + افتراضات موسومة) وتسليمها للمقترح والمراجع معًا بنفس النسخة، ليطلع القرار Optimized وصح وجميل ومرضيًا للمالك (فحص رباعية عند التوليف)؛ الحزمة خاصة وتُحفظ `projects/<film>/CONTEXT_PACKET.md` وتُحدَّث عند تغير السياق.


> الطريقة الحاكمة: [`METHOD_OWNER.md`](METHOD_OWNER.md). لا مرحلة تبدأ قبل بوابة سابقتها.
> مهارات هذا الريبو: 3 عميقة (`skills/arabic-tashkeel-prompts` · `skills/continuity-transition` · `skills/hollywood-camera-4cam`) + 7 مرقّمة بوابات سريعة (`skills/01-…` إلى `skills/07-…`، دُمجت 2026-12-21) + `scripts/extract_last_2s.sh` و`scripts/qc_prompt.py`.
> مهارات المالك القائمة: `~/workspace/custom-skills/` + `~/workspace/viral-video-system/` + `~/workspace/virality-analyzer-pipeline/`.

## المرحلة 0 — استلام القصة والبريف

- المدخل: قصة/فكرة المالك + أمره للفيلم (قناة مستهدفة إن حددها، نسبة، مدة، موسيقى من عدمها).
- المخرج: بريف صفحة واحدة — فكرة في جملة، شخصيات، نهاية، مدة مستهدفة، قناة/نسبة (افتراضي عمودي 9:16 للشورتس)، موسيقى؟ (افتراضي: لا، إلا بأمره).
- **بوابة QC-0:** البريف يطابق ما طلبه المالك فعلًا؛ أي غموض مادي يقرره best-change-council بافتراض موسوم ويكمل — لا سؤال ولا توقف. جدول فروق التعديل الأدنى يُبنى هنا ويُلخَّص في `DECISIONS.md`. **حزمة سياق القرار تُبنى هنا أول مرة** (`projects/<film>/CONTEXT_PACKET.md`: هدف المالك وتعريف نجاحه/رضاه + أسلوبه المطلوب + الحقائق ذات الصلة موسومة المصدر + فيتوات + سؤال القرار + افتراضات) وتُسلَّم لوكيلي المجلس معًا قبل أي قرار، وتُحدَّث عند كل تغير مادي في السياق.

## المرحلة 1 — Viral Stage 0 + كيورد/أوت لاير

- المهارات: viral Stage 0 من `viral-video-system/PIPELINE.md` + `keyword-outlier-recommendations`.
- seed viewer وشخصية جمهور، طلب/كيورد مسجل (مصادر مجانية أولًا)، أوت لاير/قصة مُثبَتة إن وجدت، وعد واحد، محفزات مشاركة/حفظ/تعليق مسماة.
- توليد/اختيار الفكرة: `skills/story-idea-generation/` (100 طريقة؛ 20–30 مرشحًا ← beam 3 ← فائز معلن بقرار المجلس وحزمة سياق؛ قصة المالك الجاهزة لا تُستبدل — التورنمنت على الخيارات المفتوحة فقط) + إعلان عناصر `skills/story-excitement/` الثمانية (رهان/ساعة/خطر/فجوة فضول...) قبل إغلاق Stage 0.
- **بوابة QC-1:** لا سكريبت قبل مرور Stage 0 أو تجاوز موثق بأمر المالك.

## المرحلة 2 — الهوك المعلن والباكدجينج

- المهارات: `hook-taxonomy-mandatory` (36 نوع هوك) + `viral-thumbnails` + `bounded-hill-climbing` (بطولة 5–8 مرشحين ← beam 3).
- إعلان الهوك كاملًا: الأنواع، مشهد المصدر (الأكثر إثارة، cold-open)، Frame 0، نص الشاشة، أول سطر/صوت، السؤال المفتوح، الرهان، أوقات الباي-أوف + لمن/الفائدة/لماذا يثق.
- باكدجينج مقفل: عنوان (3 بدائل) + ثمبنيل/Frame 0 + سطر هوك = وعد واحد، صفر تكرار عنوان/ثمبنيل.
- virality analyzer **BEFORE** على السكريبت/الباكدجينج: `python3 -m virality analyze --script ...` — **تقرير فقط**.
- مرشحو الهوك يُسجَّلون أيضًا على تشويق `skills/story-excitement/` (رهان/ساعة/خطر/فجوة) لا على الباكدجينج وحده؛ الافتتاح من أكثر مشهد إثارة مع حجب النتيجة.
- **بوابة QC-2:** هوك معلن مكتوب + باكدجينج ناجح في اختبار صامت <1s و168px/رمادي. بلا هوك = توقف.

## المرحلة 3 — السكريبت وCHARACTERS

- سكريبت بيتات But/Therefore، حوار مصري كما يُنطق، كل سطر له بيت بصري وكل بيت له سطر، إعادة هوك (rehook) كل 7–10s للشورتس.
- ملف **CHARACTERS** + **Character Sheet** لكل شخصية: صور مرجع، prompt block ثابت حرفيًا، لبس/ألوان مقفلة، صوت مميز لكل شخصية — مرجع التوحيد عبر أكونتات Flow (`METHOD_OWNER.md` §2).
- تشكيل الحوار قانون مالك 2026-12-21: كل سطر عربي منطوق يُراجَع كاملًا على `skills/arabic-tashkeel-prompts/references/egyptian-tashkeel-rules.md` (نسخة منطوقة كما تُسمع + نسخة شاشة نظيفة؛ بادئات ب/هـ/م: `بَتْعَبْ`/`بِتِكْتِبْ`/`هَتْإِبِلْ`؛ قاف→همزة بشروطها؛ ة→هاء/ألف `جُوَّا الْوَرْشَهْ`؛ كلمات خطرة مشكولة كاملة) + `arabic-ai-voice-pronunciation`. فحص آلي إلزامي قبل التوليد: `python3 scripts/arabic_text.py --strict-egyptian <ملف البرومبتات>` + `python3 scripts/tashkeel_lint.py <ملف البرومبتات>` (قاف عامية همزة إلزاميًا، واو عطف وَ، لا بدء بسكون — مرجع §12؛ بوابة صوتيات: 8s=10–14 كلمة، 10s=12–17، استماع مغمض قبل upscale) — خروج غير صفري = إصلاح قبل أي كريدت. آيات الشاشة: نص موثق حرفيًا ورقم معزول خارج ﴿ ﴾ `(النجم: ٣٩)` لا ملتصق بآخر حرف. بيت التلاوة يُخطَّط هنا بزمنه المستقل (لا حوار فوقه).
- تدقيق تشويق مؤرّخ (excitement audit) من `skills/story-excitement/` على خريطة البيتات: مناطق ميتة/ريهوك متأخر = إعادة كتابة برافعة واحدة عبر المجلس ثم الاستمرار. فيتوات الاحترام: لا تصوير أنبياء افتراضيًا، آيات موثقة حرفيًا + عزو فقط، لا راوٍ/موسيقى إلا بأمر المالك — كل شخصية بصوتها المميز.
- أقفال بصرية تُعلن هنا: جمال الشخصية `skills/character-beauty-law/` (صفات/شعر/لبس/دقن معلنة) + عائلة باليت وهيكسات `skills/natural-colour-palettes/` (60/30/10) داخل CHARACTERS/البصري بايبل.
- **بوابة QC-3:** قراءة بصوت عالٍ بلا تعثر + تدقيق تشويق ناجح؛ فيتو: فصحى/خليجي بدل مصري، أو شخصية بلا شيت/صوت، أو قصة مملة (boring = FAIL).

## المرحلة 4 — الشوت ليست والكاميرا وProof/Start Frame

- تقسيم المشاهد كليبات (فعل واحد/كليب، ≤~10s)، لكل شوت: فريمينج، حركة كاميرا مبررة، إضاءة، نقطة ربط (آخر فريم ← Start Frame التالي).
- المهارات: مهارة الريبو `skills/hollywood-camera-4cam` + `hollywood-camera-movement` + `palette-and-costume-casting` + `fine-arts-character-drawing`/`first-time-right-art` (ستايل ديزني/بيكسار ناضج راقٍ، لا كرتون أطفال).
- توليد/تجهيز Start Frame للمشهد الأول (والبروف فريم للستايل) والتحقق منه داخليًا ضد المرجع/بوابات الستايل عبر المجلس.
- تنويع زوايا إلزامي: `skills/hollywood-camera-4cam/` §11 (تغطية A/B/C/D لكل مشهد؛ كل لقطة تغيّر عنصرين على الأقل من الحجم/الارتفاع/الجانب؛ لا تأطير مكرر متتاليًا) معلن في الشوت ليست لكل شوت.
- بروف الجمال واللون: lineup + كلوز وجه + Start Frame كامل يُسجَّل على محاور `skills/character-beauty-law/` (متوسط ≥8 ولا محور <7) وبقياس باليت `skills/natural-colour-palettes/` (L50/chroma p90/highlight) قبل حرق كريدت.
- **بوابة QC-4 (مجلس):** Start Frame/الستايل يعتمدهما best-change-council ضد بوابات المرجع/الستايل والجمال واللون وتنويع الزوايا؛ فشل = إعادة بروف بأصغر تغيير ثم الاستمرار، بلا انتظار موافقة.
- خطة كريدت مكتوبة: مجموع الثواني × 1 (360p) + هامش إعادات، مقسمة دفعات على سقف أكونت ~50، ونقاط تبديل الأكونت عند قطعات طبيعية.

## المرحلة 5 — توليد Flow (360p) كليبًا كليبًا

- الإعدادات تُتحقق على الشاشة قبل كل توليد: موديل Omni، 9:16، **360p = 1 كريدت/ث** (720p = 3/ث بأمر صريح فقط)، Ingredients = صور الشيت نفسها، صوت الشخصية.
- برومبت كل كليب: prompt block الثابت + فعل واحد + سطر الحوار المشكّل + منع نص: `no text, no watermark, no logos`.
- **حفظ آخر فريم** من كل كليب مقبول وربطه Start Frame للتالي. مهارة الريبو: `skills/continuity-transition`.
- **تبديل الأكونت:** المالك يبدّل بنفسه (**لا باسوردات أبدًا**). قبل التبديل: آخر فريم محفوظ + البرومبت التالي جاهز + حساب كريدت. على الأكونت الجديد: نفس Ingredients من الشيت + آخر فريم Start Frame + **Bridge Frame** يطابق نهاية السابق/بداية التالي.
- لغة حركة ضد الروبوتية في كل برومبت: `skills/anti-robotic-natural-motion/` (ease/anticipation/overshoot/arcs/overlap/breathing idle + نفي صريح للحركة الروبوتية) — تسري على شخصيات Flow كما تسري على الريج.
- **بوابة QC-5 لكل كليب فور توليده (لا بعد الكل):** حركة طبيعية غير روبوتية على الفريمات (لا سرعة ثابتة/تجميد >0.5s/أطراف متزامنة)، مطابق لسطر السكريبت (لا انحراف/تبديل أدوار)، وجه/لبس ثابت، لا نص هيكس/مشوّه، نطق سليم بالسماع/الترانسكربت (أصعب كلمة أولًا)، بداية كلام ~0s، آخر فريم محفوظ. فشل = إعادة هذا الكليب فقط ببرومبت أضيق، وتسجيل الدرس.
- كليب واحد مُثبَت ومعتمد قبل توليد بقية الدفعة.

## المرحلة 6 — مراجعة الاستمرارية الكاملة

- مشاهدة الكليبات مرتبة كاملة؛ فحص فريمات حول كل نقطة ربط وكل نقطة تبديل أكونت (جليتش انتقال: وضعية/إضاءة/خلفية).
- الاستمرارية تحرس أيضًا أقفال الجمال/الهيكس/إيقاع الحركة/الزاوية المعلنة (`skills/continuity-transition/` §14).
- **بوابة QC-6:** لا قفزة مرئية عند أي ربط ولا انحراف هوية/لون/حركة؛ الإصلاح بإعادة كليب الجسر فقط. أي عربي مشوّه في أي فريم = فيتو وإعادة.

## المرحلة 7 — المونتاج والصوت

- المهارات: `montage-editing`/`professional-montage-editing` + `captions-artistry` + `trending-caption-motion` + `sound-library-sfx` + `skills/cartoon-sound-layers/` (5 stems: L1 حوار/L2 فولي/L3 SFX كرتوني/L4 أجواء/L5 تلاوة العفاسي على ستيم مستقل) + `emotional-voice-storytelling`.
- Upscale الكليبات المعتمدة من 360p للنهائي؛ ترتيب على إيقاع الحوار، قطع على الحركة/الكلمة، مزامنة ±80ms.
- **هوك أول 3 ثوانٍ** محقق: Frame 0 = وعد الثمبنيل، موضوع+رهان+سؤال صامتًا.
- **كابشنز Clean pill** من مزامنة **Whisper** كلمة-بكلمة: مجموعات 1–3 كلمات، تأكيد واحد، RTL كلمات فقط، anti-tofu (فحص جليف + بروف فريم مكبر)، داخل مناطق الأمان (نهاية الكابشن ≤ y1240 في 1080×1920).
- **مؤشر تقدم** + عدّادات حيث تخدم القصة؛ طبقات صوت منفصلة (حوار/فولي/SFX/أجواء) + Ledger تراخيص؛ **موسيقى بأمر المالك فقط**.
- **قانون التلاوة (مالك 2026-12-21): أول ما القرآن يتقرأ الصورة والصوت يقفوا** — تجميد/هدوء بصري وصمت حول التلاوة، لا حوار ولا فولي ولا موسيقى ولا مؤشر متحرك تحتها، بطاقة آية موثقة برقم معزول `(السورة: الرقم)` وبروف فريم مكبر قبل الرندر. أي مزاحمة أثناء التلاوة = FAIL QC-7 وإعادة مونتاج الموضع. التركيب بـ`skills/cartoon-sound-layers/` §L5: التلاوة ستيم WAV مستقل يُركَّب في المونتاج (`adelay` فقط، بلا stretch/EQ/ريفيرب)، الحوار/الفولي/SFX صامتون أثناء الآية +0.4s حارس، الأجواء مخفّضة ‎-14dB مقاسة، نص الآية صفحات متزامنة مع بدايات الكلمات (2.5–6s/صفحة، آخر صفحة +0.8s)، فيدز على باقي الستيمز فقط، تسليم stems WAV 48k/24-bit كاملة الطول + STEM_QC + null test، ماستر ‎-14 LUFS/TP ‎-1.5dBTP بقياس على الملف المُصدَّر، وسجل تراخيص يشمل حالة حقوق التلاوة. الوصفة: `skills/cartoon-sound-layers/references/montage-mounting-ffmpeg.md`.
- **بوابة QC-7:** قياس على الملف المُصدَّر: **‎-14 LUFS ±1، ذروة ≤ ‎-1.5 dBTP**؛ مشاهدة كاملة صامتًا وبسماع؛ موبايل 390px + ديسكتوب؛ كونتاكت شيت لكل المشاهد.

## المرحلة 8 — الثمبنيل والباكدجينج النهائي

- ثمبنيل **ChatGPT**: صورة مرجع من الفيلم + قصة مختصرة (فكرة/رهان/سؤال) بنفس الشخصيات والستايل.
- المهارات: `viral-thumbnails` + `keyword-outlier-recommendations` (عنوان/وصف/تاجز مرتبة بالكيورد).
- 0–4 كلمات هوك، صفر تكرار مع العنوان، ≤3 عناصر، لا نص عربي مولّد مشوّه (النص يُركَّب بخط سليم).
- **بوابة QC-8:** اختبارات 168px + 120px + رمادي ناجحة؛ عنوان/وصف/تاجز/تعليق مثبت مكتوبة قبل الرفع.

## المرحلة 9 — قياس وقائمة ما قبل النشر

- virality analyzer **AFTER** على الملف النهائي: `python3 -m virality analyze <film.mp4> ...` — السكور + الفترة في التقرير، **تقرير فقط لا يوقف النشر** حتى المعايرة (قرار المالك 2026-12-20)؛ الوقف فقط لعربي مشوّه/tofu أو خطأ حقيقي (ملف تالف، قناة غلط، تكرار، باكدج غير قابل للإصلاح).
- تنفيذ `viral-video-system/PRE_PUBLISH_CHECKLIST.md` بندًا بندًا بمهاراتها المسماة.
- **بوابة QC-9:** كل بند مؤشر أو بلوكر مُعلن؛ لا رفع مع بند مفتوح.

## المرحلة 10 — النشر (المجلس يكمل للآخر)

- القناة كما سماها المالك إن سماها، وإلا يختار المجلس أنسب قناة بدليل محتوى/جمهور وينشر عليها ويبلّغ بالروابط (لا افتراض «كل القنوات»)؛ التحقق على الشاشة من الحساب/القناة الصحيحة قبل الرفع، فحص تكرار، إفصاح محتوى AI، رؤية/جدولة كما في الخطة أو بقرار مجلس موثق، ملف يُشغَّل كاملًا (مدة/دقة/fps) وبحجم مناسب للرفع.
- تعليق مثبت (حكمة/سؤال بمحفز رد) حيث يسمح التحقق؛ إن مُنع التثبيت يُبلَّغ ولا يُخفى.
- **بوابة QC-10:** تقرير نشر برابط لكل قناة على حدة + سكور virality (تقرير) + ما لم يُنشر وسببه صراحة.

## المرحلة 11 — قياس 24/48 ساعة وتعلّم

- قياس: stayed/VVSA، APV/منحنى احتفاظ، مشاركات/حفظ، مقارنة بتوقع Stage 0 وبأقوى فيلم مرجعي.
- قرار: SEQUEL (متغير واحد) / REWORK / KILL / INCONCLUSIVE-SAMPLE — تجربة واحدة المتغير، لا حكم من نظرية.
- كل درس/تصحيح من المالك يُسجَّل في مهارة/مكان الريبو المناسب حتى يخرج الفيلم التالي صح من أول مرة.
- **بوابة QC-11:** تقرير قياس قصير بالأرقام + الدرس المسجل ومكانه.

## خريطة مهارات سريعة

| المرحلة | مهارات الريبو | مهارات المالك القائمة |
|---|---|---|
| 1–2 | `story-idea-generation`، `story-excitement` | viral Stage 0، `keyword-outlier-recommendations`، `hook-taxonomy-mandatory`، `viral-thumbnails`، `bounded-hill-climbing` |
| 3 | `arabic-tashkeel-prompts`، `story-excitement` (audit)، `character-beauty-law`، `natural-colour-palettes` | `arabic-ai-voice-pronunciation`، `egyptian-golden-announcer-voice`، `emotional-voice-storytelling` |
| 4 | `hollywood-camera-4cam` (§11 زوايا)، `character-beauty-law`، `natural-colour-palettes` | `hollywood-camera-movement`، `palette-and-costume-casting`، `fine-arts-character-drawing`، `first-time-right-art` |
| 5–6 | `continuity-transition` (§14)، `anti-robotic-natural-motion` | `flow-film-production`، `flow-automation-guardrails` |
| 7 | `cartoon-sound-layers` | `captions-artistry`، `trending-caption-motion`، `montage-editing`، `sound-library-sfx` |
| 8–10 | — | `viral-thumbnails`، virality analyzer (تقرير فقط)، `PRE_PUBLISH_CHECKLIST.md` |

## دمج 2026-12-21 — تخطيط الحزمة المرقّمة (10 مراحل) داخل الـ12 مرحلة القانونية

البايبلاين أعلاه (12 مرحلة، 0–11) هو القانوني؛ مراحل الحزمة المدمجة العشر لا تحل محله بل تُخطَّط داخله كالتالي:

| مرحلة الحزمة | المرحلة القانونية هنا | المهارة/الأداة التي تشتغل |
|---|---|---|
| 1. التحقق من القصة والهدف | 1 (Stage 0) + 2 (هوك/باكدجينج) | `01-viral-story-and-hook` |
| 2. النص العربي وضبطه (10–18 كلمة/كليب ≤10s) | 3 (سكريبت) | `02-arabic-tashkeel-diacritizer` (بوابة سريعة) + `arabic-tashkeel-prompts` (عمق) |
| 3. المرجعيات والألوان (Character/Location Sheets) | 3 (CHARACTERS) + 4 (Proof/Start Frame) | `05-character-world-lock-and-accounts` |
| 4. الكاميرات والانتقالات | 4 (شوت ليست/كاميرا) | `03-hollywood-4cam-and-focus` + `04-seamless-flow-and-multiframe` (عمق: `hollywood-camera-4cam` + `continuity-transition`) |
| 5. التكييف مع المنصة | 4–5 (قبل/أثناء التوليد) | `07-platform-adapter` — بقانون المالك: Omni، 9:16، 360p=1cr/s ثم upscale، ≤10s؛ ادعاءات Seedance/Wan تُتحقق على شاشة المنصة قبل الكريدت |
| 6. بوابة فحص ما قبل التوليد | 5 قبل حرق كريدت (G0 في QC_GATES) | `06-prompt-and-asset-qc` + `scripts/qc_prompt.py` (pre-gen gate) |
| 7. التوليد وإدارة الأكونتات | 5 (توليد Flow) | `05-character-world-lock-and-accounts` (Multi-Account Bridge) + `scripts/extract_last_2s.sh` |
| 8. فحص الجودة بعد التوليد + Frame 3 Trim | 5 (QC-5 لكل كليب) + 6 (استمرارية) | `06-prompt-and-asset-qc` Post-QC؛ قص أول 2–3 فريمات تداخل عند كل وصلة |
| 9. المونتاج والصوت (-14 LUFS) | 7 (مونتاج وصوت) | مهارات المالك القائمة؛ موسيقى بأمر المالك فقط |
| 10. التغليف والـQC النهائي (168px/رمادي) | 8 (ثمبنيل) + 9 (ما قبل النشر) | `01-viral-story-and-hook` (عناوين/Frame 0) + virality AFTER تقرير فقط |

### ليه بيحصل جليتش الالتفاف والانتقال المتقطع؟ (من الحزمة المدمجة)
1. **تعارض متجه الحركة (`Momentum & Facing Conflict`):** صورة `Last Frame` وحدها لا تحفظ سرعة المشي ولا اتجاه الكاميرا؛ طلب لفّة 180° ودخول باب في الكليب الجديد على نفس الكادر يفرض Morph/Glitch.
2. **فريمات التداخل عند التمديد (`Overlap Buffer Artifacts`):** الوصل عبر `Extend`/`Last Frame` يولّد غالبًا 2–3 فريمات مكررة/مهزوزة (`Smear Frames`) عند نقطة الالتحام مع انزياح لوني ~1%.
3. **القطع بنفس الحجم والزاوية (`Same-Scale Cut Seam`):** بقاء المسافة/الزاوية مع تغيير المكان أو وضعية الجسد هو أكثر ما يجعل الانتقال يبدو مقطوعًا.

**العلاج — 4 مسارات عبور (اختر واحدًا لكل وصلة، تفاصيلها في `04-seamless-flow-and-multiframe`):**
1. **Continuity Vector Match:** نفس الاتجاه عبر الحدود (ممنوع لفّة 180° على الحد) + متجه حركة آخر ثانيتين (`scripts/extract_last_2s.sh`: 4 فريمات t-2.0/1.3/0.6/0.0 + `last_2s_motion.mp4`).
2. **First + Last Frame Interpolation:** آخر فريم = First Frame + صورة وضعية نهائية = Last Frame، وبرومبت حركة وسطية صافية.
3. **Multi-Frame Motion Reference:** فيديو/فريمات آخر ثانيتين كمرجع حركة (Seedance/Wan VACE — تحقق على الشاشة قبل الكريدت).
4. **Hollywood Motivated Cut:** قطع لكاميرا B/C بزاوية ≥30° وحجم لقطة مختلف لحظة فتح الباب/الالتفاف.
وفي المونتاج دائمًا: **Frame-3 trim** — قص أول 2–3 فريمات تداخل من الكليب التالي أو القطع على حركة مشتركة.

### توصيل ملفات zip المالك (2026-12-21)
`templates/project-brief.yaml` ← مرحلة 0 · `templates/shot-prompt-template.md` ← مرحلة 4 · `scripts/arabic_text.py` + `arabic-pronunciation` ← مرحلة 3/G0 · `camera-director` ← مرحلة 4 · `continuity-director` + `scripts/extract_tail_frames.sh` ← مرحلتا 5–6 · `cinematic-qc` + `templates/qc-report.md` ← بوابات G0–G2. عقد الوكيل: [`AGENTS.md`](AGENTS.md).

### توصيل طبقة الفايرل (2026-12-21) — انظر [`VIRAL.md`](VIRAL.md)
- **مرحلة 1:** Stage 0 front gate كاملة (VIRAL §1): seed viewer + `skills/viral/keyword-outlier-recommendations` + `viral-core/viral-mechanism-router` + محفزات مشاركة/حفظ/تعليق مسماة — قبل أي سكريبت.
- **مرحلة 2:** هوك معلن بـ`viral-core/hook-taxonomy-mandatory` (36 نوعًا) + بطولة 8 هوكات + باكدجينج قبل الرندر + analyzer **BEFORE** (تقرير فقط).
- **مرحلة 3:** سلم **ريهوك** (شورتس 7–10s / طويل 30–45s؛ `skills/viral/040-hook-rehook` + `viral-core/full-cartoon-film-rehook-system`) مكتوب في السكريبت، But/Therefore، حلقات 25/50/75%.
- **مرحلة 7:** فحص ريهوك واحتفاظ على المونتاج (تغيير بصري ~2s، حالة 5–7s) + كابشنز `viral-core/captions-artistry`/`skills/viral/trending-caption-motion`.
- **مرحلة 8:** ثمبنيل `viral-core/viral-thumbnails` (168px/رمادي/120px، وعد واحد صفر تكرار).
- **مرحلة 9:** analyzer **AFTER** تقرير فقط + [`PRE_PUBLISH_CHECKLIST.md`](PRE_PUBLISH_CHECKLIST.md) إلزامية بندًا بندًا.
- **مرحلة 11:** قياس 24/48 (stayed/VVSA، APV، symptom-cause-fix، متغير واحد keep/kill).
الفهرس الكامل للـ138 مهارة فايرل مجمعة بالمرحلة في VIRAL.md.

- **تعديل أدنى عند الهوك/السكريبت (مرحلتا 2–3):** إصلاح الهوك/Frame 0 بإعادة ترتيب أقوى مشهد موجود قبل اختراع مادة؛ إصلاح العربي بالتشكيل فقط؛ المجلس يختار وينفذ ويكمل (VIRAL §2).

### توصيل مهارات منقولة من studio-stick-man-wow (2026-12-21، أمر المالك «ضيف كل المهارات دى فى مكانها المناسب»)
مصدرها `studio-stick-man-wow` origin/main `5ad5fc6`؛ جديدة هنا: `skills/story-excitement/` (+مرجعان) ← مراحل 1–3 و5–7 · `skills/story-idea-generation/` (100 طريقة) ← 0–1 · `skills/character-beauty-law/` ← 3–5 · `skills/natural-colour-palettes/` (+`references/palette-families.md`) ← 3–4 و6–7 · `skills/anti-robotic-natural-motion/` (تسري على Flow بلغة برومبت) ← 4–6. مدموجة بلا نسخة ثانية: تنويع الزوايا داخل `skills/hollywood-camera-4cam/` §11 ← 4 · توصيل التشكيل/اللهجة/الآيات داخل `skills/arabic-tashkeel-prompts/` §13 ← 3 · أقفال الجمال/اللون/الحركة/الزاوية داخل `skills/continuity-transition/` §14 + إحالة `skills/continuity-director/` ← 5–6. كل قرار اختيار/إصلاح عبر best-change-council بحزمة سياق أولًا، والتنفيذ يكمل للآخر؛ مهارات الفايرل تُحال إليها (`skills/viral/` + `skills/viral-core/`) ولا تُنسخ.

### توصيل files.zip (2026-12-21، موافقة مالك بعد تنبيه أمان)
`skills/ai-cinema-director/` نقطة دخول رئيسية فوق المراحل الـ12 (المجلس/حزمة السياق قانونيان) · `arabic-dialogue` + `tashkeel_check.py` ← مرحلة 3/G0 · `camera-coverage` ← مرحلة 4 · `flow-continuity` + `tail_frames.py` ← مرحلتا 5–6 · `prompt-qc` (بوابات 0/1/2) ← G0–G2 داخل QC_GATES · `profile/my-workflow.md` يُملأ من حزمة سياق مرحلة 0 · سجل كل فيلم في `projects/<film>/` (CONTEXT_PACKET + DECISIONS + log).

### توصيل بوابات الريج/الكاميرا/الرسمة (رفض المالك v3 — 2026-12-21)
حركة غلط + كاميرا ضيقة دايمًا = مثال سلبي ذهبي. إلزامي افتراضيًا:
- `skills/professional-rig-anatomy/` ← مراحل 3–6: نسب H معلنة، محاور مفاصل حقيقية، اتجاه الكف/الإبهام فيتو، تثبيت قدمين + ظل تلامس، فجوة=0، حركة ديزني-12 قابلة للقياس بلغة برومبت Flow وفحص فريمات.
- `skills/camera-framing-distribution/` ← مرحلة 4 + إعادة تدقيق 7: واسع/كامل >=25% زمنًا، متوسط >=35%، MCU <=25%، قريب <=15%، لا أكثر من لقطتين ضيقتين متتاليتين، تأسيسية لكل مكان، خط عين y640 للقريب، هوك y300-420، كابشن y990-1240.
- `skills/drawing-beauty-proof-gate/` ← مراحل 3–4: بروف lineup/turnaround/يد/وضعيات/تعبيرات/start frame، متوسط>=8 ولا محور<7 وتشريح+كف>=8 قبل حرق كريدت (اعتماد المجلس بحزمة سياق).

## Visual story clarity + Arabic hair (owner v4, 2026-12-21)
`skills/visual-story-clarity/` + `skills/arabic-character-hair/`
mandatory: Stage 0–2 freeze who/where/want/problem/change/lesson +
because-spine; Stage 3 CHARACTERS hair lock + lesson line said+shown;
Stage 4 start-frame ambiguity audit (prop real-or-toy, glow source
named, hero/door/house scale measured, silhouette 168px, Arabic
hair); Stages 5–6 per-clip no scale/prop/hair drift; Stage 7
mute-test retell on final (independent reviewer verbatim; confusion
= FAIL, one-lever fix via council, retest). Drawings explain the
story with no ambiguity — viewer comes to enjoy.

Mounayri overlay: `skills/mounayri-content-engine/SKILL.md` for format/hypothesis/retention/funnel decisions.

- **claude-content-team-14** (`skills/claude-content-team-14/SKILL.md`): 14 verified Claude content tools routed by stage — Apify/YouTube MCP success analysis Stage 0, /watch reference teardown, Shotcraft/OpenMotion/Stickman-Director/Remotion production, FFmpeg self-verify QC, Herk/Claude-Shorts editing; owner laws override tool defaults.

- **youtube-agent-11** (2026-12-23): 11 YouTube skills studied full (plan/viral-outliers/script-hooks21/package/retention/shorts/edit/SEO/chapters/comments/audit), MIT source adapted own words, mapped to pipeline stages; owner laws override. `skills/youtube-agent-11/SKILL.md`

<!-- raw-to-edited-layers:v1 -->
## Raw-to-Edited Layers — طبقات من الخام للممنتج (owner order 2026-12-26)
Mandatory at edit/QC/pre-publish: load `skills/raw-to-edited-layers/SKILL.md`.
5-layer gate Raw story → Captions → Zoom/pattern interrupts (visual change
≤2-3s, no still >3s) → Graphics (purpose test, ≤3 elements) → BGM&SFX
(music ONLY when owner ordered; Arabic veto stands). Raw-vs-edited
before/after proof strip in package; one-variable 24/48h measurement.
Never lowers captions-artistry/trending-caption-motion/hollywood-camera/
sound-library-sfx/professional-montage rules.

<!-- visual-opening-moves:v1 -->
## Visual Opening Moves — افتتاحيات بصرية توقف الإصبع (owner order 2026-12-26)
Mandatory at Stage 0 / hook declaration: load `skills/visual-opening-moves/SKILL.md`.
Every hook declaration adds `opening_move:` — Hand Reveal / Turn Around /
Floor Shot / Prop in Motion (or `none` + declared reason). Frame 0 already
in motion, first change ≤300ms, resolve ≤1.2s, eyes y≈640±20, hook pill
x140–760 y300–420 never covered, red error zone hard veto. Move is a lever
inside the hook tournament; one-variable 24/48h measurement, <500 views =
no conclusion. Source reel weak engagement (130 likes) = hypothesis, not
proof. Never lowers hook-taxonomy-mandatory / دخلة جامدة / safe-zones.

<!-- kienobi-content-system:v1 -->
## Kienobi Content System (owner order 2026-12-26)
Mandatory umbrella at EVERY stage: load `skills/kienobi-content-system/SKILL.md`.
Stage 0/idea: `outlier_source:` + multiple (5x rule, small creators <200K) or declared none, structure stolen named, `e_type:` (Entertaining/Emotional/Educational, weekly 3-2-1). Hook: taxonomy type + `opening_move:` (visual-opening-moves) + visual-hook way (difference/show-first/pattern-break/result-first/craft) + specificity+outcome+tension text; audio feeling declared, silence/SFX default. Script: dance context/conflict loops, rhythm varied, tone one-person, ending-first loop line, lens named, Big Proof->Exact Process->Actionable Numbers where proof exists. Plan/render: B-roll/asset bank with declared jobs, Wide/Medium/Tight coverage, location/light declared, AI-angle prompts name the move, credits declared. Edit: raw-to-edited-layers 5-layer gate, interrupts <=3s, cut list before cut, every correction becomes a written rule. Captions: word sync, hook text = spoken idea, E-reframe caption. Thumbnail/STILL IMAGE/cover/carousel: skill S8 checklist mandatory (difference/result/pattern-break, <=4-word specific tension, E-type, stamp test, bank asset) - owner: his advice executes in images too. Publish: funnel look/stay/act, SEO topic keywords, CTA only if deliverable, variant declared if testing. Measure: 24h read/48h verdict one variable, <500 = no conclusion, loser never deleted, double-down lever from data. Evidence = hypotheses (61 items studied of claimed 1,288; ledger in study package). Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate, hook taxonomy, Stage 0, report-only virality score.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: PRIMARY cinematic §1-4 story/plan/voice/edit. Owner laws win; measure 24/48h.

<!-- nostalgia-cycle-cinema:v1 -->
## Nostalgia Cycle Cinema — سينما الحنين والدورة (owner order 2026-12-26)
Mandatory for nostalgia/memory/cycle films: load `skills/nostalgia-cycle-cinema/SKILL.md` (frame-measured AbdUlrh Man anchor: 157.5s, 29 shots avg 5.43s, ~79wpm, era colour script). Stage 0-3 shared_memory/motif/sensory/cycle/reversal declared; Stage 4-5 era HEX + object grammar + chaining; Stage 7 duration recipe, music only when ordered. Cross-link abdulrhman-cinematic-system; owner laws win.


<!-- ace-music-production -->
## ACE Music (owner 2026-12-27)
Music generation via ACE Music V1 Flash fork + Colab T4 notebook, skill `ace-music-production`: Egyptian lyrics, style formula, 3-seed tournament, Arabic ear veto, -14 LUFS, licence check. Music ONLY when owner orders; never with Quran recitation.

