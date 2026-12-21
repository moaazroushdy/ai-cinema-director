# Prompt Templates — قوالب جاهزة للنسخ

> قواعد استعمال: املأ كل `{{...}}` ولا تترك قوسًا فارغًا في برومبت يُرسل.
> وصف الشخصية/المكان المقفل يُنسخ حرفيًا في كل مرة — إعادة الصياغة تصنع
> وجهًا جديدًا. البرومبتات المرسلة لـFlow/ChatGPT بالإنجليزية (أدق توليديًا)،
> والحوار العربي داخلها كما سيُنطق بالمصرية مع تشكيل انتقائي.
> لا نص عربي مولّد داخل الصورة أبدًا — الكتابة تُضاف في المونتاج.

---

## 1. Character Sheet — ورقة شخصية مقفلة

تُبنى مرة واحدة لكل شخصية وتُعتمد قبل أي فيلم. تُرفق صورها كـIngredients
في كل كليب تظهر فيه، ويُنسخ «الوصف المقفل» حرفيًا في كل برومبت.

```markdown
# Character Sheet — {{اسم الشخصية}}

## الهوية
- الاسم: {{الاسم}} | الدور: {{بطل/مساعد/خصم}} | العمر الظاهر: {{العمر}}
- الجنسية/الملامح: {{مثال: Egyptian woman, warm olive skin}}
- الصوت: {{اسم الصوت}} | اللهجة: Egyptian Cairene | طبقة/سرعة: {{...}}

## الوصف المقفل (يُنسخ حرفيًا في كل برومبت — لا يُعاد صياغته)
{{فقرة إنجليزية واحدة كاملة: الوجه، العيون، الشعر/الحجاب، البنية،
الملابس الافتراضية بألوانها الدقيقة، أي علامة مميزة}}

مثال بنية:
"A 28-year-old Egyptian woman with warm olive skin, large expressive
dark-brown eyes, soft round face, wearing an elegant beige hijab and a
chic cream blazer over a burgundy top, gold hoop earrings, joyful
confident smile, Pixar-style 3D animation character, glossy smooth
render, vivid saturated colors."

## بدائل ملابس معتمدة (اختر واحدة واذكرها كاملة في البرومبت)
1. {{الافتراضي}}
2. {{بديل 1}}
3. {{بديل 2}}
(لا ملابس خارج القائمة بلا اعتماد — تغيير الملابس يكسر الاستمرارية)

## صور مرجعية (Ingredients)
- character-sheet.png — {{وجه + جسم، إضاءة محايدة}}
- turnaround.png — {{أمام/جانب/خلف}}
- expression-sheet.png — {{فرح/حزن/دهشة/غضب/إدراك}}
- {{صورة ستايل معتمدة من المالك إن وجدت}}

## برومبت توليد ورقة الشخصية (ChatGPT/Flow صورة)
"Character design sheet of {{الوصف المقفل}}, three views (front,
three-quarter, side) on a clean warm off-white background, plus four
facial expressions (joyful, surprised, sad, determined) in a row
below, consistent identical character in every view, Pixar-style 3D
animation, glossy render, vivid colors, soft studio lighting,
no text, no labels, no watermark."

## ممنوعات الشخصية
- {{مثال: لا تظهر بلا حجاب أبدًا / لا ملابس زرقاء افتراضيًا / لا نظارة}}
- لا تغيير عمر/بنية/لون عيون بين الكليبات.
```

---

## 2. كليب Flow كامل — برومبت واحد لكل كاميرا

كليب واحد = كاميرا واحدة (A/B/C/D) + حركة واحدة مختومة M##.
راجع مهارة `skills/hollywood-camera-4cam` لاختيار الكاميرا والحركة والعدسة.

```text
[STYLE — مقفل لكل الفيلم]
Pixar-style 3D animation, mature elegant character design, vivid
saturated colors, violet-indigo saturated shadows, warm cinematic
lighting, glossy smooth render. {{9:16 vertical / 16:9 widescreen}}.

[CHARACTERS — الوصف المقفل حرفيًا + إرفاق Ingredients]
{{وصف الشخصية 1 المقفل كاملًا}}
{{وصف الشخصية 2 المقفل كاملًا إن وجدت}}

[LOCATION — مقفل لكل المشهد]
{{وصف المكان: عناصر ثابتة، ألوان، مصدر نور، وقت اليوم — يُنسخ حرفيًا
في كل كليبات المشهد حتى لا تتنفس الجغرافيا}}
All signs, screens and papers are blank with no text or letters.

[ACTION — ما يحدث في هذا الكليب فقط]
{{فعل واحد واضح بترتيب زمني: يبدأ بـ... ثم... وينتهي بـ...}}
{{تعبير وجه/لغة جسد محددة، لا "يبدو سعيدًا" العامة}}

[DIALOGUE — إن وجد؛ سطر أو سطران كحد أقصى للكليب]
{{الشخصية}} says in Egyptian Arabic (Cairene dialect), {{نبرة/شعور}}:
"{{السطر بالمصرية كما يُنطق، تشكيل انتقائي على الملتبس فقط}}"
Lip-sync accurate, natural voice, no music.

[CAMERA — كتلة واحدة من قوالب مهارة الكاميرا §8]
Camera {{A/B/C/D}}, {{حجم اللقطة}}, shot on {{العدسة}}mm lens,
{{الزاوية}}, {{الفوكس/عمق الميدان}}.
{{الحركة M## بأرقامها: من كذا إلى كذا في كذا ثانية، منحنى السرعة}}،
then hold locked {{0.5–1}} second.
{{اتجاه النظر: looking right/left toward ...}}.
One continuous shot, no cuts, no morphing, face and outfit stay
identical throughout, camera move smooth and physically plausible,
focus locked on {{البطل/الشيء}}, no focus hunting.

[END FRAME — ما يجب أن ينتهي عليه الكليب]
Ends on {{وصف آخر فريم المطلوب: وضعية/تعبير/تأطير}} — clean final
frame suitable as start frame for the next clip.
```

### مثال ممتلئ (كاميرا C — رد فعل)

```text
Pixar-style 3D animation, mature elegant character design, vivid
saturated colors, violet-indigo saturated shadows, warm cinematic
lighting, glossy smooth render. 9:16 vertical.

A 28-year-old Egyptian woman with warm olive skin, large expressive
dark-brown eyes, soft round face, wearing an elegant beige hijab and
a chic cream blazer over a burgundy top, gold hoop earrings.

A cozy sunlit Cairo café interior, wooden tables, large window with
warm afternoon light from the left, green plants, blurred customers
in the background. All signs and menus are blank with no text.

She listens to someone off-camera, eyebrows slowly rising, lips
parting slightly as she realizes the opportunity is real, then a
small determined smile.

She says in Egyptian Arabic (Cairene dialect), quietly amazed:
"يعني... أنا أقدر أبدأ من النهاردة؟"
Lip-sync accurate, natural voice, no music.

Camera C, close-up on her face, shot on 85mm lens, eye-level, shallow
depth of field, eyes tack sharp, background melts into soft bokeh.
Slow push-in (M01) from 1.00 to 1.18 over 4 seconds starting as the
realization lands, ease-in-out, then hold locked 1 second. Face in
the upper middle third, looking left toward the speaker off-camera.
One continuous shot, no cuts, no morphing, face and outfit stay
identical throughout, focus locked on her eyes, no focus hunting.

Ends on her determined smile, eyes bright, clean final frame suitable
as start frame for the next clip.
```

### إعدادات مرافقة لكل كليب (تُسجَّل في الشوت ليست)

```yaml
clip: {{رقم}}        # ترتيبه في المونتاج
camera: {cam: {{A/B/C/D}}, size: {{WS/MS/CU/...}}, angle: {{eye/low/high}},
         lens_mm: {{35/50/85}}, move: {{M##}}, duration_s: {{ }},
         easing: {{ease-in-out}}, hold_s: {{ }}, focus: {{على من}}}
duration_generate_s: {{مدة اللقطة + 1 هامش قصّ}}
aspect: {{9:16 / 16:9}}
resolution: {{720p عادي / 360p بروف لتمديد الكريدت}}
ingredients: [{{صور الشخصيات/المنتج المرفقة فعليًا}}]
start_frame: {{آخر فريم كليب سابق / Bridge Frame / لا شيء}}
account: {{اسم الأكونت}}   credits_est: {{المدة × سعر الثانية}}
```

---

## 3. Bridge Frame — فريم جسر بين كليبين

يُستخدم عند تبديل الكاميرا (B→C) أو قفزة مكان/زمان، حين لا يصلح آخر فريم
للكليب السابق بدايةً للتالي. صورة واحدة مولّدة (ChatGPT/Flow صورة) تحمل
الشخصيات والمكان والإضاءة الصحيحة بزاوية الكاميرا الجديدة، وتُرفع كفريم
بداية للكليب التالي.

```text
[برومبت توليد صورة الجسر]
{{STYLE المقفل}}.
{{أوصاف الشخصيات المقفلة حرفيًا}}.
{{وصف المكان المقفل حرفيًا}}.
{{اللحظة المطلوبة: وضعيات الشخصيات وتعبيراتها في بداية اللقطة الجديدة}}.
Framed as Camera {{A/B/C/D}}: {{حجم اللقطة}} shot on {{العدسة}}mm
lens, {{الزاوية}}, {{اتجاه النظر}}, {{الفوكس/عمق الميدان}}.
{{9:16 vertical / 16:9}} composition, faces in the upper middle
third, nothing critical in the bottom third. All signs and screens
blank, no text, no letters, no watermark. Single clean frame,
photorealistic within the animation style, identical characters to
the reference images.
```

```markdown
## بطاقة الجسر (تُحفظ مع حزمة الفيلم)
- بين كليب {{س}} (كاميرا {{ }}) وكليب {{ص}} (كاميرا {{ }})
- سبب الجسر: {{تبديل كاميرا / قفزة مكان / قفزة زمان / إصلاح استمرارية}}
- مراجع مرفقة عند التوليد: {{Character Sheets + آخر فريم مقبول للمشهد}}
- فحص قبل الاعتماد: [ ] هوية مطابقة  [ ] ملابس مطابقة  [ ] إضاءة/مكان
  مطابقان  [ ] زاوية = الكاميرا الجديدة فعلًا  [ ] لا نص مولّد
- الملف: {{bridge_{{س}}-{{ص}}.png}}
```

قاعدة: جسر واحد لكل تبديلة؛ إذا احتاج المشهد أكثر من جسرين فالمشكلة في
خطة التغطية لا في الجسور — أعد التخطيط قبل حرق كريدت إضافي.

---

## 4. ثمبنيل ChatGPT — صورة غلاف/Frame 0

فريم واحد يخدم غلاف البطاقة وFrame 0 معًا. نص الهوك 0–4 كلمات يُضاف
في المونتاج/التصميم لا يُولَّد داخل الصورة (خصوصًا العربي).

```text
[برومبت توليد صورة الثمبنيل]
{{STYLE المقفل للقناة}}.
{{الشخصية/الشخصيات بالوصف المقفل}} with an exaggerated
{{الشعور: shocked / determined / joyful}} expression, huge expressive
eyes looking directly at camera, {{الفعل/الوضعية الصادمة في كلمات}}.
{{العنصر الثاني كحد أقصى: الشيء/الخصم/العائق}}.
{{خلفية بسيطة مشبعة اللون تتباين مع الشخصية: لون واحد غالب}}.
Dramatic rim lighting, glossy 3D render, vivid saturated colors.
Composition: subject large, occupying {{60–70}}% of frame height,
face in the upper middle third, clear empty space at {{top/left}}
for title text to be added later, nothing important in the bottom
third or right edge. {{9:16 vertical / 16:9 widescreen}}.
No text, no letters, no words, no watermark, no logo.
```

```markdown
## بطاقة ثمبنيل (فحص قبل الاعتماد)
- الهوك النصي (يُضاف لاحقًا): "{{0–4 كلمات}}" — لا يكرر العنوان
- العناصر: {{≤3}} | الشعور من أول نظرة: {{ }}
- اختبارات: [ ] مقروء عند 168px  [ ] يعمل بتدرج رمادي
  [ ] يعمل عند 120px  [ ] فضول بلا كذب (الفيديو يسلّم الوعد)
  [ ] منطقة آمنة: لا حاسم أسفل/يمين  [ ] ستايل القناة المعتمد
- مرشحون: ولّد 3–5، اختر ببطولة زوجية سريعة، احفظ الخاسرين كبدائل
  اختبار لا كقمامة.
```

---

## 5. حزمة نشر — Publish Package

تُملأ كاملة قبل الرفع (بوابة G4 في `../QC_GATES.md`). حزمة لكل فيديو،
وقسم لكل قناة — النشر يُبلَّغ بروابط فعلية لكل قناة على حدة.

```markdown
# Publish Package — {{اسم الفيديو}} — {{التاريخ}}

## الفيلم
- الملف النهائي: {{اسم الملف}} | المدة: {{ }} | الأبعاد: {{9:16/16:9}}
- سكور محلل الفيرال AFTER: {{ }} (تقرير فقط — لا يوقف النشر وحده)
- مهارات مستخدمة: {{أسماء المهارات}}

## التغليف
- العنوان الأساسي: {{35–50 حرفًا للـShorts، كلمة Stage 0 المفتاحية}}
- عناوين بديلة: 1) {{ }}  2) {{ }}
- الثمبنيل: {{اسم الملف}} | نص الهوك عليه: "{{0–4 كلمات}}"
- الوصف:
  {{سطر هوك}}
  {{2–3 أسطر قيمة/قصة بلا حشو}}
  {{هاشتاج مرتبة: أساسي، نيش، عام}}
- كلمات مفتاحية/تاجز مرتبة: {{من Stage 0، الأقوى أولًا}}
- تعليق مثبت مخطط: "{{سؤال يفتح نقاشًا حقيقيًا}}"

## لكل قناة (كرر القسم)
### {{اسم القناة/الأكونت بالضبط}}
- [ ] تأكدت من الأكونت على الشاشة قبل الرفع
- [ ] بحثت عن تكرار: لا نسخة سابقة / نسخة سابقة {{رابط}} والفرق الحقيقي {{ }}
- [ ] إفصاح AI مفعّل حيث تطلبه المنصة
- [ ] الجدولة: {{التاريخ والوقت EET}} / نشر فوري
- النتيجة: {{الرابط الفعلي}} | ثمبنيل قُبل؟ {{نعم/لا + البديل}}
  | تثبيت تعليق نجح؟ {{نعم/محجوب + ما فُعل}}

## قياس لاحق
- +24h: مشاهدات {{ }} | stayed {{ }}% | APV {{ }}%
- +48h: مشاهدات {{ }} | stayed {{ }}% | APV {{ }}%
- الدرس الواحد: {{ما الذي سيتغير في الفيديو التالي بسببه}}
- قرار الآلية المختبرة (إن وجدت): Keep / Kill — بالأرقام لا بالانطباع
```

---

## تذكير أخير قبل إرسال أي برومبت

1. هل كل `{{...}}` مُلئ؟ هل الوصف المقفل منسوخ حرفيًا لا مُعاد صياغته؟
2. هل الـIngredients مرفقة فعليًا (شخصية/منتج) لا مذكورة فقط؟
3. كاميرا واحدة وحركة واحدة مختومة؟ اتجاه نظر معلن؟ آخر فريم موصوف؟
4. صفر طلب نص عربي داخل الصورة؟ الحوار مصري كما يُنطق؟
5. الكريدت محسوب والأكونت مؤكد الرصيد الآن؟ (بوابة G0)

## مراجعة عربي إلزامية قبل لصق أي برومبت (قانون مالك 2026-12-21)
كل سطر حوار عربي يُراجَع على
`skills/arabic-tashkeel-prompts/references/egyptian-tashkeel-rules.md`:
نسخة منطوقة كما تُسمع (`بَتْعَبْ`، `بِتِكْتِبْ`، `هَتْقِبِلْ`/`هِتْإِبِل`،
`وَرَاكْ`، `خِطِّتِي`، `جُوَّهْ الْوَرْشَهْ`) ونسخة شاشة نظيفة منفصلة؛
لا `...`، لا أرقام/لاتيني في المنطوق، لهجة مسماة في كل سطر.
شغّل `python3 scripts/tashkeel_lint.py <ملف البرومبتات>` — خروج غير
صفري = إصلاح قبل الكريدت. آية على الشاشة: نص موثق ورقم معزول
`(النجم: ٣٩)`؛ تلاوة في المونتاج: تجميد صورة وصمت حولها.

> عربي منطوق: كتابة صوتية مصرية (قاف عامية همزة `هَتْإِبِلْ`، ة `جُوَّا/هْ`، `أَنَا بَـ`/`بِتِـ`/`بِيِـ`، واو عطف `وَ`، لا `...`) — مرجع `skills/arabic-tashkeel-prompts/references/egyptian-tashkeel-rules.md` §12، وافحص بـ`scripts/arabic_text.py --strict-egyptian` قبل التوليد. الكابشن إملاء طبيعي منفصل.
