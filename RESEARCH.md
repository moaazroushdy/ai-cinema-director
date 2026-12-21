# RESEARCH — ai-cinema-director
> تاريخ البحث: 2026-12-21. المالك: معاذ.
> **أمانة التغطية (اقرأ أولًا):** لم أقرأ كود أي ريبو كاملًا، ولم أشاهد أي فيديو كاملًا. الريبو: اعتمدت على GitHub API (الاسم/النجوم/الوصف) + نتائج بحث ويب/README outline حيث ظهر. الفيديوهات: اعتمدت على العنوان + الوصف/الفصول الظاهرة في نتائج البحث فقط. الزتونة صياغة عملية بكلامنا، لا نسخ. النجوم كما رجعت من GitHub API وقت البحث وتتغير. أسماء القنوات: حيث لم تظهر في نتيجة البحث كتبت «غير ظاهر في نتيجة البحث» ولم أخترعها. الروابط كلها منقولة حرفيًا من نتائج البحث/API.
> ملحوظة نماذج مغلقة: Kling/Runway/Pika/Luma/Hailuo/Seedance/Veo لا ريبو رسمي مفتوح للموديل نفسه غالبًا؛ تغطيتها هنا عبر ريبو البرومبت/المهارات والفيديوهات، بينما Wan/Hunyuan/LTX/CogVideo/AnimateDiff لها ريبو موديل/ComfyUI حقيقية.

## 1) أفضل 30 ريبو صناعة فيديو AI
الصيغة: الاسم — النجوم — الرابط — الزتونة العملية — التغطية.

1. **huggingface/diffusers** — 35151★ — https://github.com/huggingface/diffusers — مكتبة pipelines موحدة؛ الدرس: وحّد واجهة التوليد (prompt/seed/steps/size) خلف adapter واحد لكل موديل بدل كود متناثر. التغطية: API/وصف.
2. **ATH-MaaS/Pixelle-Video** — 31027★ — https://github.com/ATH-MaaS/Pixelle-Video — محرك فيديو قصير آلي كامل؛ الدرس: خط إنتاج (نص→مشاهد→صوت→تركيب) أهم من برومبت عبقري واحد. التغطية: API/وصف.
3. **hpcaitech/Open-Sora** — 30004★ — https://github.com/hpcaitech/Open-Sora — توليد طويل/متغير المقاس؛ الدرس: ثبّت aspect/duration من أول خطوة، تغييرهما لاحقًا يكسر التكوين. التغطية: API/وصف.
4. **zai-org/CogVideo** — 13416★ — https://github.com/zai-org/CogVideo — T2V/I2V؛ الدرس: I2V من صورة قوية أثبت للشخصية من T2V حر. التغطية: API/وصف.
5. **Tencent-Hunyuan/HunyuanVideo** — 12953★ — https://github.com/Tencent-Hunyuan/HunyuanVideo — واقعية/اتساق زمني؛ الدرس: وصف إضاءة وعدسة محدد يرفع الواقعية أكثر من كلمات «4K masterpiece». التغطية: API/بحث.
6. **guoyww/AnimateDiff** — 12335★ — https://github.com/guoyww/AnimateDiff — motion module فوق موديل صورة؛ الدرس: افصل الهوية (صورة/LoRA) عن الحركة (motion) لتحكم أنظف. التغطية: API/وصف.
7. **PKU-YuanGroup/Open-Sora-Plan** — 12219★ — https://github.com/PKU-YuanGroup/Open-Sora-Plan — إعادة إنتاج بحثية؛ الدرس: قارن بنفس seed/prompt قبل الحكم على أي تعديل. التغطية: API/وصف.
8. **Lightricks/LTX-Video** — 11784★ — https://github.com/Lightricks/LTX-Video — سرعة عالية؛ الدرس: موديل سريع للمسودة/الـblocking ثم موديل ثقيل للنهائي توفيرًا للكريديت. التغطية: API/وصف.
9. **Lightricks/LTX-2** — 10754★ — https://github.com/Lightricks/LTX-2 — صوت+فيديو وLoRA trainer؛ الدرس: درّب/ثبّت ستايل واحد بدل إعادة وصفه كل مرة. التغطية: API/وصف.
10. **kijai/ComfyUI-WanVideoWrapper** — 6876★ — https://github.com/kijai/ComfyUI-WanVideoWrapper — عقد Wan في ComfyUI؛ الدرس: workflow محفوظ كقالب (seed/frames/negative) = قابلية إعادة إنتاج. التغطية: API/بحث.
11. **showlab/Awesome-Video-Diffusion** — 5865★ — https://github.com/showlab/Awesome-Video-Diffusion — قائمة منظمة؛ الدرس: صنّف الأدوات حسب المهمة (توليد/تحرير/تمديد) لا حسب الشهرة. التغطية: API/وصف.
12. **dexhunter/seedance2-skill** — 4683★ — https://github.com/dexhunter/seedance2-skill — مهارة برومبت Seedance؛ الدرس: مرجع @image + فعل واحد + كاميرا واحدة لكل لقطة. التغطية: API/وصف.
13. **Tencent-Hunyuan/HunyuanVideo-1.5** — 4640★ — https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5 — خفيف؛ الدرس: نسخة خفيفة للتجربة السريعة قبل الالتزام بجودة غالية. التغطية: API/وصف.
14. **Lightricks/ComfyUI-LTXVideo** — 4343★ — https://github.com/Lightricks/ComfyUI-LTXVideo — دعم LTX في ComfyUI؛ الدرس: عقد منفصلة للصورة الأولى/الأخيرة تعطي تحكم انتقال. التغطية: API/وصف.
15. **ai-boost/awesome-image-video-prompts** — 3734★ — https://github.com/ai-boost/awesome-image-video-prompts — برومبتات بمخرجات حقيقية؛ الدرس: احكم على البرومبت من ناتجه لا من جمال صياغته، وابنِ مكتبة أمثلة مثبتة. التغطية: API/وصف.
16. **UnderleveledBuilder/awesome-short-drama-skills** — 3636★ — https://github.com/UnderleveledBuilder/awesome-short-drama-skills — مهارات دراما قصيرة Seedance/Kling/MiniMax؛ الدرس: سيناريو→ستوري بورد→برومبت لكل مشهد، لا برومبت واحد للفيلم. التغطية: API/وصف.
17. **Kosinkadink/ComfyUI-AnimateDiff-Evolved** — 3592★ — https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved — sampling متقدم؛ الدرس: تحكم بالحركة عبر إعدادات/جدولة بدل تكديس كلمات «dynamic». التغطية: API/وصف.
18. **songguoxs/seedance-prompt-skill** — 3091★ — https://github.com/songguoxs/seedance-prompt-skill — مهارة Seedance 2.0؛ الدرس: هيكل ثابت (موضوع/فعل/كاميرا/جو/صوت) يقلل العشوائية. التغطية: API/وصف.
19. **numz/ComfyUI-SeedVR2_VideoUpscaler** — 3042★ — https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler — ترقية فيديو؛ الدرس: ولّد رخيص/أصغر ثم رقِّ، لكن الترقية لا تصلح حركة/وجه بايظ. التغطية: API/وصف.
20. **ZeroLu/awesome-seedance** — 2934★ — https://github.com/ZeroLu/awesome-seedance — تجميعة Seedance؛ الدرس: قوالب حسب النوع (سينمائي/أنمي/UGC/إعلان) أسرع من برومبت عام. التغطية: API/وصف.
21. **LearnPrompt/awesome-seedance** — 2889★ — https://github.com/LearnPrompt/awesome-seedance — مكتبة بأدلة/إعادة اختبار عبر موديلات حسب الوصف؛ الدرس: اختبر نفس البرومبت على موديلين وسجّل الفرق. التغطية: API/وصف.
22. **kijai/ComfyUI-HunyuanVideoWrapper** — 2597★ — https://github.com/kijai/ComfyUI-HunyuanVideoWrapper — عقد Hunyuan؛ الدرس: wrapper واحد لكل موديل داخل نفس خط الإنتاج يسهّل المقارنة. التغطية: API/بحث.
23. **Lightricks/LTX-Desktop** — 2554★ — https://github.com/Lightricks/LTX-Desktop — تطبيق سطح مكتب؛ الدرس: واجهة بسيطة للمخرج فوق تعقيد العقد. التغطية: API/وصف.
24. **YouMind-OpenLab/awesome-seedance-2-prompts** — 2303★ — https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts — برومبتات + ثبات شخصية حسب الوصف؛ الدرس: character sheet قبل أي مشهد. التغطية: API/وصف.
25. **Tencent-Hunyuan/HunyuanVideo-I2V** — 1863★ — https://github.com/Tencent-Hunyuan/HunyuanVideo-I2V — I2V قابل للتخصيص؛ الدرس: الصورة تحسم الهوية/التكوين، البرومبت للحركة فقط. التغطية: API/وصف.
26. **kijai/ComfyUI-CogVideoXWrapper** — 1546★ — https://github.com/kijai/ComfyUI-CogVideoXWrapper — عقد CogVideoX؛ الدرس: بدّل الموديل داخل نفس الـworkflow للمقارنة العادلة. التغطية: API/وصف.
27. **smixs/visual-skills** — 973★ — https://github.com/smixs/visual-skills — مهارات مخرج: دراما/مونتاج + صيغ Seedance/Kling/Veo حسب الوصف؛ الدرس: قرار إخراجي (blocking/montage) قبل صيغة البرومبت. التغطية: API/وصف.
28. **jnMetaCode/ai-shortfilm-prompts** — 630★ — https://github.com/jnMetaCode/ai-shortfilm-prompts — قوالب أنواع وهيكل 5 مراحل لـSora/Kling/Veo/Seedance حسب الوصف؛ الدرس: قالب نوع (رعب/كوميديا/إعلان) يضبط الإيقاع. التغطية: API/وصف.
29. **songguoxs/awesome-video-prompts** — 609★ — https://github.com/songguoxs/awesome-video-prompts — برومبتات Veo/Kling/Hailuo؛ الدرس: نفس المشهد بصيغ مختلفة لكل موديل، لا نسخ حرفي بين الموديلات. التغطية: API/وصف.
30. **wuwangzhang1216/DirectorSKILL** — 546★ — https://github.com/wuwangzhang1216/DirectorSKILL — shot list + keyframe/video prompts؛ الدرس: keyframes أولًا ثم فيديو بينها، وستايل مخرج كطبقة أخيرة لا بديل عن لقطة واضحة. التغطية: API/وصف.

**إضافات بحث ويب (ليست ضمن الـ30):** jianzhnie/awesome-text-to-video ‏761★ https://github.com/jianzhnie/awesome-text-to-video (خريطة منتجات/موديلات)؛ Alisa0808/vibe-creating-skill ‏171★ https://github.com/Alisa0808/vibe-creating-skill (تحويل فكرة لبرومبت نظيف)؛ Thefrizzy1/The_frizzy1-Workflows ‏121★ https://github.com/Thefrizzy1/The_frizzy1-Workflows (Wan FLF2V/Hunyuan منخفض VRAM). التغطية: بحث/README outline.

## 2) 50 فيديو يوتيوب/فيسبوك في تظبيط فيديو AI
**أمانة:** العدد الفعلي 50 فيديو يوتيوب بروابط حقيقية من نتائج البحث؛ **صفر فيسبوك** (لم تظهر نتائج فيسبوك موثوقة في بحثي، فلم أخترع). **لم يُشاهد أيٌّ منها كاملًا** — الزتونة من العنوان/الوصف/الفصول فقط. القناة «غير ظاهر» حيث لم تذكرها نتيجة البحث.

### Google Flow / Veo (1-8)
1. AI Se Viral 3D Cartoon Kaise Banaye? Same Character Har Shot — قناة غير ظاهر — https://www.youtube.com/watch?v=7bwdSyO_Bm8 — صور أولًا ثم تحريك، character sheet لكل شخصية، قصّ أفضل ~5ث من كل كليب.
2. How to Create 2026 To 2027 Fire Transition AI Video — Xclusiv AI (مذكور بالوصف) — https://www.youtube.com/watch?v=LTyxsqP5I9s — صورة مرجع حادة وجه كامل + Ingredients + avatar عند الحاجة لثبات الوجه.
3. Google Flow Tutorial: Make AI Video From One Prompt (2026) — غير ظاهر — https://www.youtube.com/watch?v=v6W7TdMDilo — شخصية قابلة لإعادة الاستدعاء بـ@ ثم SceneBuilder للتجميع.
4. Google Veo 3.1 Tutorial: Same Faces Every Shot (2 Characters) — غير ظاهر — https://www.youtube.com/watch?v=Egmh0jC8cEU — contact sheet + scene grid 2x2 + استخراج فريمات بجودة كاملة قبل التحريك.
5. How to Make Long Videos with Consistent Characters Using VEO 3 + Nano Banana — غير ظاهر — https://www.youtube.com/watch?v=3qhRukNYf1c — آخر فريم من مشهد = بداية التالي، وتظبيط aspect قبل التوليد.
6. Google Flow Storyboard: Full Video From Script — غير ظاهر — https://www.youtube.com/watch?v=kWlYpFKtbk0 — ستوري بورد بزوايا متنوعة وأصول شخصية/مكان قبل صرف الكريديت.
7. How To Make An AI Movie With Consistent Character In Google Flow (7 Step) — غير ظاهر — https://www.youtube.com/watch?v=uSPnFtMx4c0 — قواعد ثبات مكتوبة + بروفايل شخصية + مراجع مكان/شخصية لكل مشهد.
8. أوتوميشن كامل لصناعة المحتوى مجانًا بـVEO 3 وNano Banana Pro — غير ظاهر — https://www.youtube.com/watch?v=mC1Pp8K1FyE — برومبتات مشاهد ثابتة الشخصيات، ومقارنة T2V مقابل Frame-to-Video للثبات.

### Kling (9-15)
9. The Ultimate Kling 3.0 AI Video Ad Workflow — غير ظاهر — https://www.youtube.com/watch?v=a8wBxDSEiO0 — أصول شخصية أمام/جانب/كامل ثم multi-shot مربوط بالمراجع.
10. Le di 4 imágenes a la IA y dirigí esta escena | Kling 4.0 — غير ظاهر — https://www.youtube.com/watch?v=sSA48teMobs — keyframes متسلسلة وبرومبت «لقطة واحدة متصلة بلا قطع» يمر بها بالترتيب.
11. KlingAI Motion Control 3.0 Tutorial — غير ظاهر — https://www.youtube.com/watch?v=LxKHULk-a_s — فصل مرجع المشهد عن مرجع الشخصية وقفل الإضاءة/التكوين.
12. How to Create AI Influencers with Kling Motion Control — غير ظاهر — https://www.youtube.com/watch?v=CFPBDQfVo1I — حركة مرجعية تنقل الأداء لشخصية ثابتة بدل وصف حركة معقدة.
13. EVERY Camera Movement Prompt in Kling 2.5 — غير ظاهر — https://www.youtube.com/watch?v=cHpgSf7LKEE — حركة كاميرا واحدة مسماة + سياق مشهد، والدمج بحذر.
14. Kling 3.0 is HERE (Full Deep Dive) — غير ظاهر — https://www.youtube.com/watch?v=vPa56YMccHs — Custom Multi-Shot بمدة لكل لقطة + Elements للثبات + Grid Method.
15. How to use Kling 3.0 for AI Filmmaking — غير ظاهر — https://www.youtube.com/watch?v=U9ijO3ZE_4U — start/end frame، وتحكم عاطفة بحركة كاميرا، وقطع متعدد داخل برومبت واحد عند الحاجة.

### Seedance (16-22)
16. Create Cinematic AI Ads Step by Step | Seedance 2.0 — غير ظاهر — https://www.youtube.com/watch?v=oTMYRO9sWrY — مشاهد موقوتة 5ث، إضاءة/لوحة ألوان ثابتة، بلا وجوه عند بيع منتج.
17. How Good is SEEDANCE 2.0 Really? — غير ظاهر — https://www.youtube.com/watch?v=HYE-x1ZKhIQ — character sheet 3 وجوه+3 كامل، ومشاهد 1-4ث داخل 15ث.
18. How I Turn Storyboards into Videos for FREE (Seedance 2.0) — غير ظاهر — https://www.youtube.com/watch?v=6STiytXPQxw — ستوري بورد جاهز قبل التحريك يقلل إعادة التوليد.
19. Create Cinematic Multi-Shot Sequences with Seedance 2.0 — غير ظاهر — https://www.youtube.com/watch?v=jeYMKuce00k — 5-7 مشاهد/15ث نقطة حلوة حسب الوصف، وبرومبت موقوت للتحكم الكامل.
20. How to Access Seedance 2.0 for Free in Tamil — غير ظاهر — https://www.youtube.com/watch?v=IE4TyiRPlWI — قيمة تعليمية أقل (وصول)؛ زتونة: جرّب T2V/I2V بحدود يومية قبل الدفع.
21. Seedance 2.0 AI Video Generator – Step-by-Step — غير ظاهر — https://www.youtube.com/watch?v=N42QhRFwvG8 — معادلة: موضوع+بيئة+فعل+كاميرا+إضاءة+ستايل.
22. How to use Seedance 2.0 to Make Full AI Commercial — غير ظاهر — https://www.youtube.com/watch?v=80Fsrbo2t9w — وسم المراجع @image، ومشاهد مرقمة، و9:16 من البداية للريلز.

### Runway (23-32)
23. The AI That Finally Solved Character Consistency - Runway Gen-4 Review — غير ظاهر — https://www.youtube.com/watch?v=NimVtqtnY2U — مرجع واحد يحمل الوجه عبر إضاءات/مشاهد مختلفة.
24. The Shadow of a Whisper | Runway Gen-4.5 Physics — غير ظاهر — https://www.youtube.com/watch?v=FaUmAgURM7U — Subject Anchor نصي ثابت في أول كل برومبت لربط 30 كليب.
25. Introducing Runway Gen-4 — Runway (رسمي بالعنوان) — https://www.youtube.com/watch?v=uRkfzKYFOxc — ثبات شخصية/مكان/عنصر وإعادة توليد من زوايا أخرى.
26. Runway Gen-4 Just Fixed Character Consistency — غير ظاهر — https://www.youtube.com/watch?app=desktop&v=rpR_3UydnoQ — تتبع ملامح/ملابس عبر المشاهد بدل إعادة الوصف فقط.
27. Runway Gen 4.5 Image To Video is HERE — غير ظاهر — https://www.youtube.com/watch?v=D9iTe6tbNXU — اختبار ضغط: حركة كاميرا/ضبابية حركة/استخراج فريمات وStory Panels.
28. [Lesson 3] How to Add Motion in Runway — غير ظاهر — https://www.youtube.com/watch?v=iEeouu1mwiI — فصل حركة الشخص عن حركة المشهد/الخلفية.
29. Runway for beginners: characters and videos — غير ظاهر — https://www.youtube.com/watch?v=FKvAPQjdp2g — aspect/duration/seed إعدادات قبل التوليد لا بعده.
30. Character and scene consistency with ChatGPT - 4K — Kari Piirainen (بالوصف) — https://www.youtube.com/watch?v=5IGRolsRa5Y — زوايا متعددة لنفس الشخصية/المكان بالصورة أولًا ثم تحريك قصير للاختبار.
31. Best Consistent Character Tool? 6 AI Tools Head to Head — غير ظاهر — https://www.youtube.com/watch?v=oVQZYi7EhIY — قارن أدوات الثبات بنفس الصورة/المهمة قبل الالتزام.
32. Runway AI - Tutorial for Beginners [UPDATED] — غير ظاهر — https://www.youtube.com/watch?v=eF0rwHZvUWU — reference tagging + keyframe mode + ترقية بعد اعتماد الحركة.

### ComfyUI / Wan (33-40)
33. Wan2.2 + ComfyUI: Unlimited AI Video Generator — غير ظاهر — https://www.youtube.com/watch?v=h7SiOwmv2OU — برومبت T2V/I2V صح + GGUF/LoRA لتوفير VRAM والوقت.
34. Create Impossible AI Transitions! Wan 2.2 First & Last Frame — غير ظاهر — https://www.youtube.com/watch?v=VAPhy54TQKA — مورف بين صورتين بضبط وزن LoRA عند الإفراط في الحركة.
35. AI Influencer for FREE on a 9-Year-Old GPU? — غير ظاهر — https://www.youtube.com/watch?v=yFj0cmb_ftE — صورة2 مشتقة من صورة1 (نفس الشخص) ثم FLF animation.
36. ComfyUI Ep.63 WAN 2.2 Smooth Mix — غير ظاهر — https://www.youtube.com/watch?v=Gygf99_QTJs — workflow واحد: نص/صورة/start-end مع إعدادات دقة موثقة.
37. WAN 2.2 explicado en minutos — غير ظاهر — https://www.youtube.com/watch?v=zKiBhnmTWmM — First/Last Frame + References + InPaint كأدوات إخراج لا زينة.
38. Wan 2.2 vs LTX-2.5 vs MiniMax H3 Trailer Test — غير ظاهر — https://www.youtube.com/watch?v=oZeskD6tke4 — مقارنة عادلة: نفس فريم/برومبت/seed، وحكم على وجه/يد/كاميرا منفصلًا.
39. Wan on Mac Mini — Complete Guide — غير ظاهر — https://www.youtube.com/watch?v=DX96aaTmNG8 — معادلة برومبت 5 أجزاء + negative prompt وإعدادات جاهزة.
40. Wan 2.2 + Stable Video Infinity — 50 Second Test — غير ظاهر — https://www.youtube.com/watch?v=yed4fQilg2A&t=354s — تمديد بسلسلة آخر فريم مع الحفاظ على اتجاه الحركة/الهوية.

### Hailuo/MiniMax/Pika/Luma وغيرها (41-50)
41. Secrets to Creating Stunning AI Videos! Expert Prompts — غير ظاهر — https://www.youtube.com/watch?v=9UDZWx2iCsQ — تعبيرات وجه موصوفة عضليًا (عيون/حاجب/فم) بدل «سعيد/حزين» فقط.
42. How to Make AI Videos: Models, Enhance Prompt, 2K | Proxima — غير ظاهر — https://www.youtube.com/watch?v=LfTQ0wnKyoA — اختر الموديل حسب المهمة وفعّل Reference mode عند ثبات مطلوب.
43. Image to Video AI Free Tool | 1980 vs 2085 Reels — غير ظاهر — https://www.youtube.com/watch?v=ycTqAsmk2uY — صورتا قبل/بعد بنفس الشخصية تصنعان قصة انتقال واضحة.
44. AI tricks for food videos (Hailuo 2.3) — غير ظاهر — https://www.youtube.com/watch?v=L5HHentzQkg — Frame A→B وpresets حركة للمنتج/الأكل بدل وصف حر.
45. Create 15s AI Videos: MiniMax H3 & Hailuo Guide — غير ظاهر — https://www.youtube.com/watch?v=n5HSDcZlfYk — مراجع متعددة + aspect مضبوط قبل توليد طويل.
46. AI Video Tutorial FREE — Fell Off the Truck Trend — غير ظاهر — https://www.youtube.com/watch?v=7KeqkwMRD3I — صورة واضحة واحدة + 9:16 + وصف دقيق قابل للاستبدال.
47. MiniMax H3: Hailuo 3 Locally — غير ظاهر — https://www.youtube.com/watch?v=meJKqNQmoCg — عقد ComfyUI بإعدادات دقة/برومبت موثقة وتكميم لVRAM أقل.
48. MiniMax H3 FREE AI Video with Audio Workflows — غير ظاهر — https://www.youtube.com/watch?v=Idg1PqBcr5c — صوت أصلي مع الفيديو وLoRA تسريع، مع دليل برومبت رسمي مرتبط.
49. Hailuo Minimax AI Tutorial — غير ظاهر — https://www.youtube.com/watch?v=tjW0YRHK_gQ — أساسيات تنقيح برومبت تدريجيًا بدل قفزة واحدة.
50. MiniMax H3 Tutorial: Cinematic Videos With Consistent Characters — غير ظاهر — https://www.youtube.com/watch?v=-HcMguqI4ts — مراجع شخصية أولًا ثم مشاهد فردية ثم تجميع سينمائي.

## 3) خلاصة مركبة: أهم 20 قاعدة قابلة للتطبيق في Gemini Flow تحديدًا
1. **صورة قبل فيديو:** اعتمد start frame/شخصية كصورة أولًا؛ الفيديو يحرّك ما ثبت بصريًا.
2. **Character sheet:** وجه أمامي+3/4+جانبي+جسم كامل بنفس اللبس، واستدعها في Ingredients/@ كل مرة.
3. **وصف هوية ثابت حرفيًا:** نفس جملة الشكل/اللبس/علامة مميزة في كل برومبت؛ غيّر الفعل والمكان فقط.
4. **هيكل Veo الخماسي:** كاميرا/لقطة → شخصية → فعل → سياق → ستايل/جو، ثم صوت/حوار.
5. **حركة كاميرا واحدة:** push-in أو pan أو tracking أو locked؛ حركتان تتقاتلان وتشوّهان الوجه.
6. **فعل رئيسي واحد لكل 4-8ث:** فعل+رد فعل قصير كحد أقصى؛ الحوار ~كلمتين/ثانية تقريبًا.
7. **I2V: اكتب الحركة لا الصورة:** الصورة قالت الشكل/المكان؛ البرومبت لما يتحرك وما يثبت والكاميرا.
8. **First/Last Frame كجسر:** اصنع الأخيرة بتعديل الأولى (نفس عدسة/نور/غرفة، تغيير واحد مهم) واكتب: ما يتحرك، الكاميرا، ما يثبت.
9. **Extend/آخر فريم للاستمرارية:** آخر فريم جيد = بداية التالي؛ لا تبدأ كل مشهد من صفر إن كان متصلًا.
10. **Aspect من الأول:** 9:16 للشورتس/ريلز و16:9 لليوتيوب قبل توليد الصور، لا قصّ لاحق يقطع الرأس/اليد.
11. **Duration على قد الفعل:** 4ث لرد فعل، 6ث لفعل+ثبات، 8ث لحوار قصير/حركة كاملة؛ حدد متى ينتهي الفعل داخل البرومبت.
12. **ثبات بصري حول الشخصية:** اترك مساحة حركة، وجه واضح غير مدفون بالحافة، وخلفية أبسط عند لقطة وجه مهمة.
13. **إضاءة/عدسة محددة:** مصدر نور واتجاهه + shot size + عمق ميدان؛ أقوى من «cinematic 8K».
14. **صوت مكتوب بدقة:** متكلم+طريقة أداء+النص، ومؤثرات/أجواء منفصلة؛ و«sound effects only, no speech/music» عند منع الكلام.
15. **لا نص على الشاشة افتراضيًا:** اطلب منع subtitles/text/watermark صراحة، خصوصًا عربي، وحط النص في المونتاج.
16. **Negative كقيود قصيرة:** بلا أشخاص إضافيين/بلا حركة كاميرا ثانية/بلا تغيير لبس؛ قائمة طويلة تربك.
17. **Seed/إعدادات موثقة:** سجّل موديل/مدة/aspect/seed إن ظهر/برومبت/مراجع لكل كليب معتمد لإعادة إنتاج قريبة.
18. **مسودة رخيصة ثم نهائي:** Lite/دقة أقل وعدد مخرجات 1 للاختبار، والجودة العالية بعد اعتماد الحركة/الوجه.
19. **قصّ بلا رحمة:** ولّد أطول قليلًا وخذ أفضل ثوانٍ في SceneBuilder/المونتاج؛ لا تنشر ذيلًا مهتزًا.
20. **حكم منفصل لكل طبقة:** وجه/يد/حركة/كاميرا/صوت/نص؛ عيب واحد = إصلاح واحد (مرجع أو فعل أو كاميرا) لا إعادة كتابة كل شيء.

### حدود البحث
- لم أتحقق من توفر/أسعار/كريديت أي موديل داخل حساب المالك؛ تحقق داخل Flow قبل التخطيط.
- أرقام نجوم/وصف ريبو وفيديوهات لقطة وقت البحث، وبعض ادعاءات «مجاني/غير محدود» من عناوين/أوصاف أصحابها غير موثقة هنا.
- فيسبوك: 0 فيديو موثق في هذه الجولة.

## مصادر files.zip (2026-12-21)
قائمة 30 ريبو برخصها وأمانة تغطيتها (أجزاء قُرئت، الباقي فُهرس فقط، فيديوهات عناوين/مقتطفات بلا مشاهدة) في [`research/sources.md`](research/sources.md)، وحالة التغطية في [`research/RESEARCH_STATUS.md`](research/RESEARCH_STATUS.md). لا تُضخَّم تغطيتها عن ذلك.
