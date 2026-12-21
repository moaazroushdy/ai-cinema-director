---
name: hollywood-4cam-and-focus
description: نظام تحريك الكاميرا المتطور، التغطية الهوليوودية بـ 4 كاميرات (A/B/C/D)، وضبط الفوكس والعدسات لمنع المسطحية وإخراج أفلام AI كأنها مصورة في استوديو حقيقي.
---

> **دمج 2026-12-21:** هذه المهارة المرقّمة هي البوابة السريعة (quick gate) للكاميرات والفوكس؛ العمق القانوني (canonical depth) في [`../hollywood-camera-4cam/SKILL.md`](../hollywood-camera-4cam/SKILL.md) — عند أي تعارض تُقدَّم المهارة العميقة وقوانين المالك.

# 1. مصفوفة الـ 4 كاميرات الهوليوودية (4-Camera Studio Coverage)
بدل تصوير الفيلم بكاميرا واحدة تتحرك عشوائياً، خطّط كل مشهد كأنه مغطى بـ 4 كاميرات استوديو حقيقية:
- **Camera A — Master / Geography (`24mm–35mm` Wide / Medium-Wide):** تُؤسّس المكان، المسافات، خط الـ`180°`، والـ3 طبقات (Foreground / Midground / Background). تُستخدم عند دخول أي موقع جديد أو لحظة الكشف الواسع.
- **Camera B — Drama & Dialogue (`50mm` Medium / OTS / MCU):** كاميرا المواجهة والحوار؛ تلتزم بخط النظر و`180-Degree Axis`، مثالية لتبادل المشاعر ونقل اللقطة عبر الكتف (`Over-The-Shoulder`).
- **Camera C — Soul & Intimacy (`85mm` Close-Up / Extreme Close-Up):** عدسة مضغوطة تعزل الخلفية (`Shallow DoF f/1.8`) لالتقاط رمشة الإدراك، دمعة، قبضة يد، أو حركة الشفاه الدقيقة في الحوار العربي.
- **Camera D — Kinetic / Power Reveal (`24mm–28mm` Low-Angle / High-Angle / Orbit / Crane):** كاميرا الطاقة؛ منخفضة للهيبة، عالية للضعف/الحصار، `Orbit` للحظة التحول الداخلي، و`Crane` للنصر أو السقوط.

# 2. القوانين الصارمة لحركة الكاميرا (من واقع Veo 3.1 وSeedance 2.5)
1. **حركة رئيسية واحدة فقط لكل كليب (`One Dominant Camera Move`):** لا تخلط `Orbit + Crash Zoom + Handheld + Tilt` في برومبت واحد (خلطها يؤدي لتشويش حركة الـAI).
2. **حدد السرعة بالظرف (`Speed Adverb Required`):** اكتب دائماً `very slow`, `gentle steady`, `brisk`, `snappy` مع كتابة **الدافع الدرامي للحركة**.
3. **قاعدة الـ 30 درجة (`30° Cut Rule`):** عند الانتقال من Camera A إلى B أو C داخل المشهد نفسه، يجب أن تتغير الزاوية `≥ 30°` ويتغير حجم اللقطة؛ يمنع تماماً تكرار نفس حجم اللقطة 3 مرات متتالية.
4. **ثبات النهاية (`Settled Anchor 0.5s`):** إذا لم يكن الكليب متصلاً بقطع حركي، هدّئ حركة الكاميرا في آخر `0.5s` واكتب موضع استقرارها بدقة.

# 3. هندسة الفوكس وضبط العمق (`Focus & Depth Control`)
- **Shallow Depth of Field (`f/1.8 – f/2.0 feel`):** يُستخدم مع Camera B/C حين تكون المشاعر أو المتكلم هي الموضوع الوحيد؛ يُبقي الخلفية ضبابية ناعمة (`creamy soft bokeh`) حتى لا تتشتت عين المشاهد في دقة `360p/720p`.
- **Deep Focus (`f/8 – f/11 feel`):** يُستخدم مع Camera A/D فقط عندما يحتوي العمق الخلفي على خطر أو معلومة درامية يجب أن يراها المشاهد بوضوح مع البطل.
- **Motivated Rack Focus (سحب الفوكس الموجّه):** أداة هوليوودية عظمى في Veo 3.1/Seedance (تُكتب نصاً بالصيغة الصريحة):
  `Focus starts crisp on [Foreground Object], then executes a smooth motivated rack focus mid-shot shifting sharpness cleanly to [Character's Eyes/Expression] as [Action/Truth] hits.`
- **قواعد ثبات الفوكس للـ`Lip-Sync` العربي:** عند نطق الحوار الحساس، اجعل الفوكس مقفولاً على عيني المتكلم وشفتيه (`face and lips in sharp crisp focus`) بدون حركات اهتزاز عنيفة.
