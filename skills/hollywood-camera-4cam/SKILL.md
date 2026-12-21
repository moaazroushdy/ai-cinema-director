# Hollywood Camera — نظام تغطية 4 كاميرات (A/B/C/D) مترجم لبرومبتات Flow

> **القانون في سطر:** صمّم المشهد كأن استوديو هوليوود بيصوّره بـ4 كاميرات في نفس الوقت،
> وبعدين نفّذه في Flow كليبًا كليبًا: **كاميرا واحدة فقط لكل كليب**، لكن ترتيب الكليبات
> هو نفس ترتيب القطع بين الكاميرات الأربع في المونتاج. الكاميرا شخصية غير مرئية لها جسم
> وعدسة ومشاعر؛ كل لقطة تعلن: الحجم، الزاوية، العدسة، حركة واحدة مختومة برقم (سرعة/مدة)،
> وثبات (hold) — أو اللقطة غير مخططة.

## 0. المصدر: ما أُخذ من مهارة المالك القائمة وما طُوِّر

المصدر: `~/workspace/custom-skills/hollywood-camera-movement/SKILL.md`
(أمر المالك 2026-12-21، مجمّعة من 100 مصدر تصوير سينمائي) + ملف
`references/movement-catalogue.md` التابع لها.

**أُخذ كما هو (لا يُخفَّض أبدًا):**

- قانون التأطير: أحجام اللقطات EWS→WS→FS→MS→MCU/CU→ECU، قاعدة الأثلاث،
  headroom ‏6–10%، look room ‏60/40، lead room ‏65/35، طبقات عمق FG/MG/BG دائمًا.
- إحساس العدسات: 18–24مم ملحمي، 35مم طبيعي، 50مم صادق، 85مم رومانسي مضغوط،
  135مم+ عزل/مراقبة.
- سيكولوجية الزاوية: منخفضة = قوة، مستوى العين = صدق، عالية = ضعف،
  dutch ‏5–15° = قلق (نادر ومعلن)، over-shoulder = علاقة.
- كتالوج الحركات المرقّم (push/pull/track/crane/orbit/whip/handheld/gimbal/
  rack focus/dolly-zoom/FPV) بسرعاته ومدده ومنحنيات السرعة — نُقل في §4 بترقيم M01….
- وصفات النوع/المزاج (ملحمي، رومانسي، رعب، كوميدي، أكشن، حميمي، دهشة، حزن،
  انتصار، شرير، مرح، روحاني، منتج) — مختصرة في §7.
- قواعد الاستمرارية: قاعدة 180°، اتجاه الشاشة مقفل لكل رحلة، القطع على الحركة،
  تطابق خط النظر (eyeline)، لا لقطتين متجاورتين بنفس الحجم+التأطير.
- بوابة QC للكاميرا وبطولة bounded hill-climbing لخطة الكاميرا (§9).
- إعلان المسار (lane): مقفل ≥80% مقابل هوليوود ≥60% لقطات متحركة — في هذا الريبو
  المسار الافتراضي **هوليوود** لأن الإنتاج توليدي (Flow)، والقفل استثناء معلن.

**طُوِّر/أُضيف في هذه المهارة (الجديد):**

1. **نظام التغطية 4 كاميرات A/B/C/D** (§2): توزيع أدوار ثابت لكل مشهد بدل اختيار
   لقطات مفردة، وخريطة أماكن الكاميرات حول محور 180°.
2. **ترجمة التغطية إلى كليبات Flow** (§3): كل كليب = كاميرا واحدة من الأربع،
   تسلسل الكليبات = خطة المونتاج، وربط آخر فريم (last-frame chaining) بين الكليبات
   المتتالية من نفس الكاميرا أو عبر Bridge Frame عند تبديل الكاميرا.
3. **ترقيم الحركات M01–M20** بصيغة جاهزة للاستدعاء في البرومبت والشوت ليست (§4).
4. **قسم فوكس/عمق ميدان/rack focus** بصياغة برومبت Flow صريحة (§5) — كان سطرًا
   واحدًا في الأصل.
5. **جدول عدسة ↔ حجم لقطة ↔ كاميرا A/B/C/D** (§6).
6. **قوالب برومبت كاميرا جاهزة للنسخ** (§8) بدل إحالة لملف مرجعي.
7. **قائمة أخطاء خاصة بالتوليد** (§10): فوضى كاميرا، قطع اتجاه، مورفينج عند
   الحركة السريعة، انجراف الهوية مع الأوربت الواسع.

ملحوظة أمانة: مهارة المالك الأصلية موجّهة أولًا للإنتاج المحلي (stickman-wow،
parallax بالكود) وFlow فيها ملحق ثانوي. هذه النسخة تعكس الأولوية لأن ريبو
ai-cinema-director إنتاجُه توليدي؛ قواعد التأطير/الحركة نفسها لم تُخفَّض.

---

## 1. مبادئ لا تتغير

1. **حركة واحدة مختومة لكل لقطة**: بداية → نهاية، مدة، منحنى سرعة، ما الذي يبقى
   ثابتًا. حركتان فقط إذا ربطهما مُحفِّز (trigger) معلن (مثال: push-in ثم rack focus
   لحظة الإدراك).
2. **الكاميرا تتحرك لسبب عاطفي** لا للزينة: كل حركة تجيب «ما الذي تغيّر في شعور
   المشاهد؟». حركة بلا دافع = تُحذف وتتحول لثبات معلن.
3. **عمق دائمًا**: FG يمر قرب العدسة (blur خفيف)، MG البطل حاد، BG ألين.
   لقطة بمستوى واحد تبدو مسطحة مهما تحركت.
4. **القطع على الحركة**: اتجاه/سرعة الحركة يتطابقان عبر القطع؛ لا قطع من حركة
   سريعة لثبات ميت إلا كصدمة معلنة.
5. **لا zoom + dolly معًا** إلا dolly-zoom معلن (M17).
6. **لا حركة أثناء الـhold**، والثبات ≤3 ثوانٍ إلا إذا كسبه beat عاطفي.
7. **9:16 عمودي**: العرض نادر والارتفاع حر — رتّب الطبقات عموديًا، tilt/reveal
   بدل pan جانبي، البطل ≥⅓ ارتفاع الفريم عند الـbeats، الوجوه في الثلث العلوي
   الأوسط، لا شيء حاسم في الثلث السفلي/السكّة اليمنى (واجهة Shorts).
   **16:9**: tracking/orbit جانبي يتألق، أثلاث وخطوط قيادية.

---

## 2. نظام التغطية 4 كاميرات

تخيّل المشهد على مسرح استوديو: 4 كاميرات تصوّر الحدث نفسه في اللحظة نفسها،
والمونتير يقطع بينها. في Flow لا توجد لحظة واحدة — توجد كليبات متتالية — لكن
**التخطيط** يبقى تغطية، و**التنفيذ** يبقى كليبًا لكل كاميرا (§3).

| الكاميرا | الدور | الحجم النموذجي | العدسة | مكانها | وظيفتها في المونتاج |
|---|---|---|---|---|---|
| **A — Master واسعة** | جغرافيا المشهد كاملة | EWS / WS / FS | 18–24مم (ملحمي) أو 35مم (طبيعي) | أمام المشهد، على المحور أو قربه، ارتفاع عين أو أعلى قليلًا | فتح المشهد، إعادة التوجيه بعد أي قفزة مكان/زمان، إظهار العلاقة بين كل الشخصيات والمكان، لقطة الختام/الانسحاب |
| **B — متوسطة البطل** | صاحب القرار/المتكلم الرئيسي | MS / MCU | 35–50مم | 30–45° عن المحور، جهة البطل، مستوى عينه أو أخفض قليلًا (قوة) | حمل الحوار والفعل الأساسي؛ أغلب زمن المشهد هنا |
| **C — كلوز رد الفعل** | المستمع/من يتغيّر شعوره | CU / MCU ضيقة | 50–85مم | الجهة المقابلة على نفس نصف المحور (لا تعبر 180°) | القطع على الإدراك/الصدمة/الابتسامة؛ هنا يعيش الـrehook العاطفي |
| **D — تفصيلة / Over-Shoulder** | Insert أو OTS | ECU / Insert، أو OTS بـMS | 85–135مم للتفصيلة، 35–50مم للـOTS | خلف كتف أحد الطرفين نحو الآخر، أو قريبة من الشيء الحاسم (يد، مفتاح، رسالة) | معلومة تغيّر المعنى، إخفاء قطع (cutaway)، ربط سببي بين لقطتين |

### قواعد التغطية

- **المحور واحد**: خط وهمي بين الشخصيتين (أو اتجاه حركة البطل). الكاميرات الأربع
  كلها على **نفس جهة** المحور. عبور الجهة = قطع اتجاه (§10) ويُمنع إلا بلقطة
  A واسعة تعيد التوجيه أو حركة كاميرا تعبر المحور أمام المشاهد.
- **لا كاميرتان بنفس الحجم+الزاوية**: B وC مختلفتان حجمًا وجهةً دائمًا؛
  إذا تشابهتا فالمونتاج سيقفز (jump cut).
- **توزيع الزمن الإرشادي لمشهد حوار 30–60 ثانية**: A ‏10–15% (فتح+ختام)،
  B ‏45–55%، C ‏25–35%، D ‏5–10% (ضربات قصيرة 1–2 ثانية).
- **مشهد فعل/مطاردة**: A للجغرافيا، B تتبع البطل (tracking)، C لوجهه أثناء
  الجهد، D لأقدام/يد/عائق. نفس الأدوار، أحجام أسرع قطعًا.
- **مشهد شخصية واحدة**: B هي البطل، C كلوز وجهه، D تفصيلة يده/الشيء،
  A المكان الذي يضغط عليه. «رد الفعل» هنا رد فعل البطل نفسه على العالم.
- **كل مشهد يُفتح بـA أو يُبرَّر غيابها** (فتح بارد على C للصدمة مسموح إذا
  جاءت A خلال أول 5 ثوانٍ لتعيد التوجيه — إلا في Shorts حيث Frame 0 هو الهوك
  والجغرافيا تُبنى داخل أول لقطتين).

### خريطة أماكن (مثال حوار شخصيتين)

```
                [BG: المكان]
        بطل ● - - - - - - - ● مستمع
           \   محور 180°    /
            \              /
      B (MS بطل)      C (CU مستمع)
            \              /
             A (WS ماستر)
      D = خلف كتف المستمع نحو البطل (OTS)
          أو قريبة من الشيء على الطاولة (Insert)
```

كل الكاميرات أسفل خط المحور في الرسم = جهة واحدة. B تنظر للبطل من يساره،
C تنظر للمستمع من يمينه، فتتقابل نظراتهما عبر القطع (eyeline match):
البطل ينظر يمين الفريم، المستمع ينظر يسار الفريم، دائمًا.

---

## 3. الترجمة إلى Flow: كليب واحد = كاميرا واحدة

Flow يولّد كليبًا واحدًا بمسار كاميرا واحد (حتى ~10 ثوانٍ للكليب). لا تطلب
منه «قطع بين 4 كاميرات» داخل كليب واحد — سيخترع قطعًا مشوّهًا ويكسر الهوية.
الترجمة الصحيحة:

1. **خطّط التغطية أولًا** على الورق: جدول مشهد فيه لكل beat: الكاميرا (A/B/C/D)،
   الحجم، الحركة (M##)، المدة، سطر الحوار/الفعل.
2. **كل صف في الجدول = كليب Flow مستقل** ببرومبت فيه كاميرا واحدة وحركة واحدة
   مختومة (§8). ترتيب توليد الكليبات = ترتيبها في المونتاج.
3. **الاستمرارية بين الكليبات**:
   - كليبان متتاليان من **نفس الكاميرا** (B ثم B): آخر فريم من الأول = فريم
     بداية الثاني (last-frame chaining) — نفس الزاوية والحجم، الحركة تكمل.
   - تبديل كاميرا (B → C): لا تربط بآخر فريم (الزاوية مختلفة أصلًا)؛ اربط
     بـ**Character Sheet + وصف مكان مقفل** (نفس الإضاءة/الملابس/الخلفية حرفيًا)
     أو بـBridge Frame مولّد من صورة مرجعية للمشهد (انظر
     `templates/PROMPT_TEMPLATES.md`).
   - عودة لكاميرا سابقة (B → C → B): استخدم آخر فريم ظهرت فيه B كمرجع بداية
     أو صورة مرجعية، حتى لا «تتنفس» الزاوية وتتغير الجغرافيا.
4. **مدة الكليب = مدة اللقطة في المونتاج + هامش قصّ**: ولّد أطول بثانية من
   الحاجة ثم قصّ في المونتاج على الحركة/الكلمة. كليب 8 ثوانٍ للقطة 6 ثوانٍ
   أرخص من إعادة توليد لقطة ناقصة الذيل.
5. **الكريدت جزء من خطة الكاميرا**: 720p ≈ 3 كريدت/ثانية (ملاحظة موثقة
   2026-12-17)، 360p لتمديد الكريدت في التجارب/البروف. لقطات A الواسعة
   وD التفصيلية قصيرة بطبيعتها — لا تولّدها 10 ثوانٍ.
6. **الهوك Frame 0**: أول كليب في الفيلم غالبًا C أو D (وجه/تفصيلة صادمة)
   لا A — الجغرافيا تأتي بعد شدّ الإصبع. هذا لا يكسر التغطية؛ يبدّل ترتيب
   عرضها فقط.

### مثال: مشهد حوار 24 ثانية → 6 كليبات

| # | كاميرا | حجم/عدسة | حركة | مدة | Beat |
|---|---|---|---|---|---|
| 1 | C | CU ‏85مم | M01 push بطيء | 3s | وجه المستمع، سؤال معلّق (هوك) |
| 2 | A | WS ‏35مم | M13 crane down خفيف | 4s | كشف المكان والشخصيتين |
| 3 | B | MS ‏50مم | M19 handheld breathing | 6s | البطل يشرح القرار |
| 4 | D | Insert ‏100مم | M14 rack focus | 2s | يده تضغط المفتاح/الرسالة تصل |
| 5 | C | CU ‏85مم | M01 push أسرع | 4s | إدراك المستمع |
| 6 | A | WS ‏24مم | M03 pull-back | 5s | انسحاب: consequence أوسع من الشخصيتين |

---

## 4. كتالوج الحركات المرقّم (M01–M20)

كل حركة مختومة: بداية → نهاية، مدة، منحنى، وظيفة. الأرقام من كتالوج المالك
الأصلي. منحنيات السرعة: ease-in-out افتراضي؛ linear = ميكانيكي/درون؛
ease-out = وصول/استقرار؛ overshoot spring = كرتون/كوميديا فقط.

### عائلة الدفع والسحب

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M01 | Slow push-in | scale ‏1.00→1.12 (خفيف) / 1.25 (قوي)، 4–8s، ease-in-out | قرار، حقيقة تنكشف، حميمية | B, C |
| M02 | Fast push / snap zoom | ‏1.00→1.35–1.50، ‏0.4–0.8s، ease-out + استقرار فريمين | صدمة، ضربة كوميدية، كشف شرير | C, D |
| M03 | Pull-back reveal | ‏1.20–1.40→1.00، ‏3–6s، ease-in-out؛ يجب أن يكشف معلومة جديدة عند الحواف | عواقب، عزلة، مقياس | A, B |
| M04 | Static hold معلن | مقفل تمامًا، ≤3s (أطول فقط بـbeat مكتسب) | دعها تهبط، رهبة، نكتة جغرافيا | أي |

### عائلة التتبع الجانبي

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M05 | Tracking مع البطل | البطل مقفل عند 35–45% من عرض الفريم، parallax ‏FG 1.4x / MG 1.0x / BG 0.4x، سرعة مشي 1.2–1.6 م/ث إحساسًا | رحلة، طاقة، مشي وكلام | B (A واسعة أحيانًا) |
| M06 | Truck/pan reveal | انزلاق جانبي 20–60% من عرض الفريم، 2–5s، عائق FG يمسح الفريم (باب/عمود/شجرة) = انتقال مجاني | كشف، انتقال | A, B |
| M07 | Whip pan | ‏0.25–0.4s، خطوط motion blur، هبوط بـovershoot ‏3 فريمات، SFX whoosh متزامن ±80ms | انتقال، صدمة كوميدية، قفزة زمن | بين أي كاميرتين |
| M08 | Parallax slide | طبقات تنزلق 1.4/1.0/0.4، البطل ينزلق عكسيًا 5% | بديل أوربت في 2D/عمق مزيف | A, B |

### عائلة الارتفاع (crane/pedestal/drone)

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M09 | Crane up ملحمي | صعود 15–40% من ارتفاع الفريم + tilt-down تعويضي 5–12°، scale ‏1.05→0.90، ‏5–10s | انتصار، مقياس، كشف ملحمي | A |
| M10 | Crane down | نزول من EWS إلى MS مستوى العين، 4–8s | وصول، تواضع، دخول عالم/قلب | A→B إحساسًا |
| M11 | Pedestal | عمودي صرف 5–15% من الفريم، بلا tilt | كشف طول، وقوف إلى قوة | B |
| M12 | Drone rise/orbit | scale ‏1.00→0.50–0.65 + قوس 20–40°، ‏6–12s، سرعة خطية | جغرافيا ملحمية، حرية ختام | A |

### عائلة الأوربت والقوس

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M13 | Romantic arc | ‏15–25° حول البطل/الثنائي، 6–10s، إحساس 85مم، scale ‏1.00→1.08، أضواء BG تنساب | حب، دهشة، تبجيل بطل | B, C |
| M14 | Hero orbit | ‏30–45°، زاوية منخفضة، 4–6s، FG يمر بالعدسة | قوة، انتصار، منتج | B, D(منتج) |
| M15 | Bullet-time arc | ‏60–90° في 1.5–3s والبطل شبه مجمّد | ذروة أكشن/سحر؛ مرة واحدة بالفيلم، غالية توليديًا | B |

### عائلة اليد والطفو

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M16 | Handheld breathing | ضجيج amp ‏0.3–0.8% من الفريم، 0.2–0.5Hz، roll ‏±0.4° | حيّ، حميمي، صدق وثائقي | B, C |
| M17 | Handheld chaos | amp ‏2–4%، ‏1–3Hz، roll ‏±2°، overshoot ‏0.2s أحيانًا | ذعر، مطاردة، رعب؛ ممنوع أثناء شرح | B |
| M18 | Gimbal float | انجراف ناعم 1–2% فريم/ث، صفر قفزات خطوات | حلم، روحاني، فخامة، دهشة طفولية | A, B |
| M19 | FPV dive | scale متسارع 1.00→1.60 + roll ‏±15° + pitch down، 2–4s ease-in، whoosh+wind | إثارة، مطاردة، كشف غاطس | A→D إحساسًا |

### عائلة الفوكس والتشويه

| كود | الحركة | أرقام مختومة | وظيفة/شعور | كاميرات |
|---|---|---|---|---|
| M20 | Rack focus | تبادل blur ‏FG↔BG في 0.8–1.5s، الكاميرا ثابتة أو push خفيف مرافق | نقل انتباه بين وجهين/وجه وشيء | C, D |
| M21 | Dolly-zoom (vertigo) | scale البطل مقفل ±2%، scale الخلفية 1.00→1.30 (رهبة، المكان يضيق) أو →0.75 (ينفتح)، 2–4s | إدراك، رعب، قدر؛ لا كوميديا بلا قصد | C |

(الترقيم M01–M21؛ الـ21 حركة لأن rack focus وdolly-zoom عائلة مستقلة في الأصل.)

**ميزانية الحركة (مسار هوليوود):** ≥60% من اللقطات بحركة مختومة، لا لقطتان
متجاورتان من نفس عائلة الحركة، whip/FPV ‏≤3 بالفيلم، حركة كاميرا جديدة عند
كل rehook ‏(30–45s طويل / 7–10s Shorts). **مسار مقفل** (قواعد what-if):
≥80% مقفل وحركة واحدة بالمشهد كحد أقصى معلنة كـrehook — لا يُكسر صامتًا أبدًا،
تبديل المسار قرار مالك يُسجَّل في الخطة.

---

## 5. الفوكس وعمق الميدان وRack Focus

الفوكس في التوليد لا يُضبط بفتحة عدسة حقيقية؛ يُطلب بلغة بصرية صريحة.
كل برومبت كليب يعلن ثلاثة أشياء: **من الحاد؟ من الضبابي؟ هل ينتقل الفوكس؟**

### عمق الميدان حسب الكاميرا

| كاميرا | عمق ميدان | صياغة برومبت | لماذا |
|---|---|---|---|
| A واسعة | عميق: كل شيء حاد تقريبًا | `deep focus, everything sharp from foreground to background` | الجغرافيا تُقرأ كاملة |
| B متوسطة | متوسط: البطل حاد، BG ألين قليلًا | `subject tack sharp, background gently soft` | فصل بلا عزل |
| C كلوز | ضحل: عيون حادة، BG ذائب (bokeh) | `shallow depth of field, eyes tack sharp, background melts into soft bokeh` | عزل عاطفي |
| D تفصيلة | ضحل جدًا: الشيء حاد، ما حوله ذائب | `extreme shallow focus on [object], surroundings blurred` | توجيه عين قسري |

### Rack focus (M20) — قواعد التنفيذ في Flow

- **نقطتا فوكس فقط** في الكليب الواحد: يبدأ حادًا على X وينتهي حادًا على Y.
  ثلاث نقلات = فوضى توليد.
- المدة 0.8–1.5s للنقلة نفسها، مع hold حاد قبلها ≥0.5s وبعدها ≥0.5s حتى
  يقرأ المشاهد «الانتباه انتقل».
- الصياغة: `starts in sharp focus on [FG subject], foreground softly blurred
  [BG element] behind; focus racks smoothly to [BG element] over one second,
  [FG subject] melts into blur; camera locked` — اذكر ما يذوب وما يحدّ معًا.
- الاستخدامات: وجه → شيء خلفه يغيّر المعنى (باب يُفتح، شخص يقترب)،
  شيء FG → وجه خلفه يدرك، وجهان على عمقين مختلفين في OTS ‏(D).
- **ممنوع**: rack focus أثناء حركة كاميرا سريعة (whip/FPV/chaos) — النموذج
  سيحوّله لمورفينج. rack + push بطيء M01 مسموح كمُحفِّز واحد معلن.

### أخطاء فوكس توليدية

- فوكس «يتنفس» (pulsing) بلا طلب: أضف `focus locked on [subject] for the
  entire clip, no focus hunting`.
- العيون لينة في C: أضف `eyes tack sharp` دائمًا في الكلوز؛ الوجه الضبابي
  في لقطة رد فعل = إعادة توليد، لا إصلاح مونتاج.
- BG حاد جدًا في C فيسرق العين: ارفع صراحة الضحالة أو غيّر العدسة لـ85مم.

---

## 6. العدسات حسب حجم اللقطة والكاميرا

| حجم اللقطة | عدسة | إحساس بصري | كاميرا | ملحوظة توليد |
|---|---|---|---|---|
| EWS | 18–21مم | فضاء يتمدد، تشويه حواف، ملحمة/دوار | A | راقب تشويه الوجوه عند الحواف — أبقِ الشخصيات قرب المركز |
| WS | 24–35مم | مكان+جسم، جغرافيا واضحة | A | 35مم الخيار الآمن الافتراضي |
| FS | 35مم | جسم كامل طبيعي | A/B | — |
| MS | 35–50مم | قرار، حوار | B | 50مم = بورتريه صادق |
| MCU | 50مم | قرب بلا ضغط | B/C | — |
| CU | 85مم | ضغط رومانسي، BG يذوب | C | الأجمل للوجوه؛ هوية أثبت من الواسع |
| ECU / Insert | 85–135مم | عزل، مراقبة، تفصيلة تسيطر | D | 135مم+ يسطّح العمق — قصدي فقط |
| OTS | 35–50مم | كتف FG ضبابي + وجه حاد | D | الكتف يشغل 25–35% من الفريم |

قاعدة: **العدسة تُكتب في البرومبت برقمها** (`shot on 85mm lens`) لا بوصف
«قريب/بعيد» — النموذج يفهم الرقم كحزمة (ضغط + عمق + تشويه) دفعة واحدة.
تغيير العدسة بين كليبين من نفس الكاميرا ممنوع (يكسر استمرارية الحجم)؛
تغييرها بين B وC مطلوب أصلًا لأنهما حجمان مختلفان.

---

## 7. وصفات النوع/المزاج (مختصرة من الأصل)

- **ملحمي**: A ‏M09 crane-up + قوس 30°، 21مم، زاوية منخفضة، بطيء 6–10s،
  صخور/رايات FG تمر بالعدسة.
- **رومانسي**: B/C ‏M13 قوس 20° حول الثنائي، 85مم، backlight دافئ،
  push ‏1.00→1.10 على 8s، BG ضحل.
- **رعب**: C ‏M01 push ‏1.00→1.08 في 10s أو ثبات أطول من المريح، dutch ‏8°،
  M16 breathing. الفزع في D insert قبل الكشف.
- **كوميدي**: M02 snap zoom، M07 whip، A ثابتة واسعة لجغرافيا النكتة —
  الكوميديا تحتاج أن يرى المشاهد المكان قبل الضربة.
- **أكشن/مطاردة**: B ‏M05 tracking + M17 chaos + M19 FPV، 24مم، قطع سريع
  بين B/C/D وA قصيرة لإعادة التوجيه.
- **حميمي/دراما**: 50–85مم، micro-push، M20 rack بين وجهين.
- **دهشة/اكتشاف**: A ‏M10 crane-down داخل العالم + قوس، مسح كشف بـFG.
- **حزن/فقد**: M03 pull-back إلى EWS، البطل يصغر، ثبات.
- **انتصار**: A ‏M09 crane-up منخفض يمر بالبطل إلى السماء، ختام قوس.
- **شرير/قوة**: B منخفضة push، مركز الفريم؛ ضحاياه بزاوية عالية في C.
- **مرح/طفولي**: M18 gimbal float، ease نطّاط، مرور FG ساطع.
- **روحاني/هادئ**: M18 انجراف، tilt بطيء نحو النور، holds طويلة.
- **منتج/بطل شيء**: D ‏M14 orbit ‏45° + M20 rack + مسح ضوء، 85مم.

حوار عمومًا: OTS/reverse/two-shot؛ الـpunch-in يهبط على كلمة الضربة ±80ms؛
push رد الفعل يبدأ عند إدراك المستمع لا عند بدء الكلام؛ الكاميرا تفضّل
الشخصية التي ينعطف شعورها.

---

## 8. قوالب برومبت كاميرا جاهزة (إنجليزية — تُنسخ كما هي مع ملء الأقواس)

> كل قالب يفترض أن وصف الشخصية/المكان/الإضاءة يسبقه من Character Sheet
> (انظر `templates/PROMPT_TEMPLATES.md`). هذه الكتلة هي **كتلة الكاميرا فقط**.

### A — Master واسعة (فتح مشهد)

```
Camera A, wide master shot, shot on 35mm lens, eye-level, deep focus,
everything sharp from foreground to background. Slow crane down (M10)
from slightly above to eye level over 4 seconds, ease-in-out, then hold
locked for 1 second. Both characters fully visible with the whole
[location] readable around them. No cuts, one continuous camera move.
```

### B — متوسطة البطل (حوار/قرار)

```
Camera B, medium shot of [hero] from the waist up, shot on 50mm lens,
eye-level, hero on the left third looking right, subject tack sharp,
background gently soft. Very slow push-in (M01), scale 1.00 to 1.12 over
6 seconds, ease-in-out, focus locked on the hero's eyes, no focus
hunting. Subtle handheld breathing, almost imperceptible. One
continuous shot, no cuts.
```

### C — كلوز رد الفعل

```
Camera C, close-up on [listener]'s face, shot on 85mm lens, shallow
depth of field, eyes tack sharp, background melts into soft bokeh.
Slow push-in (M01) from 1.00 to 1.18 over 4 seconds starting exactly
as the realization lands, ease-in-out, then hold. Face in the upper
middle third, looking left toward the speaker off-camera. One
continuous shot, no cuts, no camera shake.
```

### D — تفصيلة Insert + Rack Focus

```
Camera D, extreme close-up insert of [object/hand], shot on 100mm lens,
extreme shallow focus. Starts sharp on [foreground element] with
[background element] blurred behind; focus racks smoothly to
[background element] over one second (M20), foreground melts into
blur. Camera locked for the entire clip. No cuts.
```

### D — Over-Shoulder

```
Camera D, over-the-shoulder shot from behind [listener]'s blurred
shoulder occupying the right 30% of frame, [hero] in sharp focus
beyond, shot on 50mm lens, medium shot framing. Locked camera with
gentle handheld breathing (M16). Eyeline matched: hero looks toward
the listener. One continuous shot, no cuts.
```

### حركات إضافية (كتل تُستبدل داخل القوالب أعلاه)

```
Tracking (M05): camera tracks alongside [hero] at walking speed, hero
locked at 40% of frame width, foreground elements pass close to the
lens slightly blurred, background flows behind with parallax.
```
```
Orbit (M13/M14): camera arcs [20] degrees around [subject] over
[8] seconds, subject stays centered and sharp, background lights
streak softly, smooth gimbal motion, no steps or bumps.
```
```
Whip pan (M07): fast whip pan to the [right] in 0.3 seconds with
motion blur streaks, landing on [new subject] with a tiny settle.
```
```
Pull-back reveal (M03): camera pulls back steadily from medium shot
to wide shot over 5 seconds, revealing [new information at frame
edges], ease-in-out, ending locked on the full [location].
```
```
Handheld chaos (M17): urgent handheld camera, noticeable shake and
roll, following [hero] through [space], energy of panic, subject
stays readable in frame center.
```
```
Dolly-zoom (M21): dolly-zoom vertigo effect — [subject] stays exactly
the same size in frame while the background stretches away behind
[him/her] over 3 seconds, dread realization.
```

**حرّاس ضد المورفينج يُضافون لكل برومبت كاميرا:**
`one continuous shot, no cuts, no morphing, face and outfit stay identical
throughout, camera move is smooth and physically plausible.`

---

## 9. التخطيط والبطولة وبوابة الجودة

- **الشوت ليست إلزامية**: كل لقطة تحمل
  `camera: {cam: A|B|C|D, size, angle, lens_mm, move: M##, duration_s,
  scale_from, scale_to, arc_deg, easing, hold_s, focus}`.
  غياب كتلة الكاميرا = فشل خطة، لا يُولَّد الكليب.
- **بطولة خطة الكاميرا** (bounded hill-climbing، قياسية): 5–8 خطط تغطية
  للمشهد المفتاحي على ستوري بورد/فريمات بروف → شعاع 3 → مقارنة عمياء زوجية →
  تحسين رافعة واحدة (عائلة حركة أو سرعة أو عدسة) بحد أقصى جولتين.
  الهدف: ملاءمة عاطفية 30، وضوح قصة 25، عمق/إحساس 3D ‏20، استمرارية 15،
  حرفية/قابلية قراءة 10.
- **QC كاميرا قبل قبول أي كليب**: الحركة المنفذة = المعلنة (عائلة واتجاه
  ومدة تقريبية)؛ لا ثبات عرضي >3s؛ لا حركة أثناء hold؛ البطل مقروء عند
  168px أثناء الحركة؛ اللقطات المتجاورة تختلف حجمًا أو عائلة حركة؛
  اتجاه الشاشة/خط النظر لم ينقلب؛ whoosh/foley متزامن ±80ms على
  whip/crane/FPV. التفاصيل في `../../QC_GATES.md`.

---

## 10. أخطاء قاتلة (وكيف تُمنع)

1. **كاميرا فوضوية (chaotic camera)**: حركات كثيرة/عشوائية بلا دافع، اهتزاز
   دائم، أوربت+push+tilt معًا. السبب غالبًا برومبت فيه 3 حركات. العلاج:
   حركة واحدة مختومة + `smooth, physically plausible` + M17 للذعر فقط.
2. **قطع اتجاه (crossing the line)**: B تنظر للبطل من جهة وC للمستمع من
   الجهة المعاكسة للمحور، فيتبادلان مكانيهما على الشاشة ويضيع المشاهد.
   العلاج: خريطة أماكن §2 قبل التوليد، اتجاه نظر مكتوب في كل برومبت
   (`looking right` / `looking left`) ولا ينقلب أبدًا داخل المشهد.
3. **طلب قطع داخل الكليب**: «cut to close-up» داخل برومبت واحد = قطع مشوّه
   وهوية تنكسر. العلاج: كليب لكل كاميرا (§3) والقطع في المونتاج.
4. **أوربت واسع يكسر الهوية**: قوس >45° في التوليد يدوّر الوجه فيتغير.
   العلاج: M13/M14 ضمن حدودهما، وM15 مرة واحدة مع قبول مخاطرة إعادة توليد.
5. **حركة سريعة + تفاصيل دقيقة**: whip/FPV على وجه/نص/يد = مورفينج.
   العلاج: السرعة على A الواسعة أو انتقال، والوجوه بحركات بطيئة.
6. **zoom رقمي متنكر كـdolly**: النموذج يقرّب بلا parallax فيبدو رخيصًا.
   العلاج: اكتب `camera physically dollies forward, foreground parallax`
   لا `zoom in` — إلا M02 snap zoom المقصود كوميديًا.
7. **نفس الحجم متجاورًا**: B ‏MS ثم C ‏MS بنفس الزاوية = jump cut.
   العلاج: قاعدة §2 — اختلاف حجم أو زاوية 30°+ دائمًا.
8. **فوكس يتنفس/عيون لينة في الكلوز**: انظر §5 — حرّاس صريحة وإعادة توليد.
9. **A واسعة طويلة مملة**: ماستر 10 ثوانٍ بلا حركة = موت إيقاع وكريدت مهدور.
   العلاج: A قصيرة أو بحركة M09/M10/M03 تكشف معلومة.
10. **نسيان الـhold**: حركة تنتهي بقطع فوري فلا تهبط اللقطة. العلاج:
    hold ‏0.5–1s مخطط في المدة، والقصّ في المونتاج لا في التوليد.

---

## Bounded Hill-Climb Contract

- Candidates: 5–8 خطط تغطية 4 كاميرات للمشهد المفتاحي (توزيع A/B/C/D + عائلات حركة).
- Objective: عاطفة 30، وضوح قصة 25، عمق 20، استمرارية 15، حرفية 10.
- Hard gates: كتلة كاميرا لكل لقطة، محور 180°، كليب=كاميرا واحدة،
  هوية ثابتة، نص/عربي سليم، بروف فريم معتمد قبل حرق الكريدت.
- Evidence: شوت ليست بكتل كاميرا، فريمات بروف، جدول تغطية المشهد.
- Budget: قياسية (شعاع 3، تحسين ≤2 جولة/مرحلة، 3 نهائية)؛ عميقة بأمر مالك فقط.
- Ledger: المرشحون/الدرجات/القرارات في حزمة الفيلم.

---

## 11. تنويع زوايا الكاميرا إلزامي — Camera Angle Variety (دمج 2026-12-21)

> دمج لا تكرار: هذا القسم منقول من
> `studio-stick-man-wow/skills/hollywood-camera-movement/SKILL.md`
> (§ Camera Angle Variety, origin/main `5ad5fc6`) إلى هنا، لأن هذه
> المهارة هي العمق القانوني للكاميرا في هذا الريبو؛ البوابة السريعة
> `skills/03-hollywood-4cam-and-focus/` والمكملة
> `skills/camera-director/` تشيران إليه ولا تنسخانه. في Flow: كل
> كليب = كاميرا واحدة (§3)، وتنويع الزاوية يتحقق عبر تتابع الكليبات
> لا داخل الكليب الواحد، مع بقاء محور 180° واستمرارية آخر فريم
> (`skills/continuity-transition/`) — تغيير الزاوية المقصود يُخرَج
> بقطع محفّز (motivated cut) لا بقفزة.

## Camera Angle Variety — MANDATORY (owner order 2026-12-21, BY DEFAULT)

Movement is not variety. Every scene is covered, every shot changes
angle. This applies in BOTH lanes: locked lane = locked *within* the
shot, cut to a NEW angle next shot; hollywood lane = move + new angle.

### 4-camera coverage per scene (adapted, declared in shot list)
- **A master wide:** geography, who is where, entrance/exit logic.
- **B hero medium / medium-close:** the speaking/acting character,
  emotion readable.
- **C reaction:** listener's face on the line that lands (cut on
  realization, not after it).
- **D detail insert:** hands, prop, letter, feet, mechanism — the
  story object in close-up.
A scene missing reaction or insert declares why in the plan; dialogue
scenes without C are presumed broken. Shorts compress (A may be 0.5s)
but never delete coverage silently.

### Angle-change law
- **Every shot changes angle:** at least 2 of {shot size, camera
  height, side/axis position} differ from the previous shot.
- **No repeated framing consecutively** — same size+height+side twice
  in a row = gate failure, even with different dialogue. A return to
  an earlier angle needs an intervening different angle (A-B-A ok).
- Angle vocabulary, used with meaning: low angle = power/heroism,
  high angle = vulnerability/smallness, OTS = confrontation/intimacy,
  profile = journey/decision, close-up = emotion turn, extreme
  close-up = revelation, top-down = fate/map, Dutch = instability
  (rationed, declared).
- Focus is directed: subject sharp, rack focus on the realization or
  reveal beat, background softness never hides story information;
  eyelines match across cuts, 180-degree axis held or crossed on a
  declared master/insert.
- Shot list declares per shot: camera (A/B/C/D), size, height, side,
  move (or locked), focus subject. Gate checks the list before render
  and the strip after: duplicate consecutive framing, missing
  coverage, or all-eye-level scenes fail.
