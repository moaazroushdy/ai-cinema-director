---
name: platform-adapter
description: تكييف البرومبت النهائي لصيغة كل منصة: Google Flow (Veo 3.1 Text & JSON) أو Seedance 2.0/2.5/2.6 أو ComfyUI Wan VACE/FLF2V.
---

> **دمج 2026-12-21 — قانون المالك يعلو:** إعدادات Flow المُشاهَدة من المالك هي الحاكمة (Omni، عمودي 9:16 افتراضيًا، 360p = 1 كريدت/ث ثم upscale، كليبات ≤10s) وتتقدّم على أي ادعاءات Veo عامة أدناه (4/6/8s، 720/1080p). كل ادعاءات إصدارات/مدد/عدد مراجع Seedance وWan أدناه: **verify on the platform screen before spending credits — not owner-verified** (تحقق على شاشة المنصة قبل حرق أي كريدت — غير موثقة من المالك).

# 1. صيغة Google Flow / Veo 3.1 (Text & Structured JSON)
- **الطول المدعوم أصلياً:** `4s`, `6s`, `8s` (أو Extend `+7s`)، بدقة `720p` أو `1080p` (`9:16` أو `16:9`).
- **إزالة النفي السلبي الخاطئ:** في Veo 3.1 اكتب ما تريد استبعاده بصيغة وصفية إيجابية عند اللزوم (مثلاً: `clean uncluttered background` مع قائمة `NEGATIVE` قصيرة بدون تكديس).
- **للحصول على أعلى ثبات في Veo 3.1 (صيغة JSON المعتمدة):**
```json
{
  "shot_camera": "Medium close-up on 50mm lens, very slow push-in, shallow depth of field focused sharply on Nora's eyes",
  "subject": "[CHARACTER LOCK verbatim]",
  "setting": "[LOCATION LOCK verbatim]",
  "start_frame_anchor": "Exact pose, facing direction, and stride phase from Last Frame",
  "action_beats": "0-2s: ... | 2-5s: ... | 5-8s: ... lands settled at 7.5s on ...",
  "lighting_color": "3-color palette + key direction + practical source",
  "dialogue": "Speaker (natural Egyptian Arabic Cairo dialect, clear articulation): \"...\"",
  "audio": "Ambient + SFX, no background music under dialogue",
  "negative": "no text, no subtitles, no watermark, no morphing hands or face"
}
```

# 2. صيغة Seedance 2.0 / 2.5 / 2.6
- الطول: حتى `15s` (2.0) أو `30s` (2.5/2.6) وبحد أقصى `30–50` مرجعاً في 2.5!
- استخدم صيغة الربط بالـ `@`: `@img1` للبطل، `@img2` للمكان، و`@vid1` لمقطع **آخر ثانيتين** (`Motion Reference`) عند الحاجة لنقل سرعة المشي والدوران بسلاسة.

# 3. صيغة Wan 2.1/2.2 FLF2V & VACE (ComfyUI)
- استعمل `Wan2.1/2.2 FLF2V` عند الحاجة للربط بين صورتي البداية والنهاية (`98%` تطابق حدود)، و`Wan VACE Video Joiner` لوصل مقطعين بأخذ آخر فريمات من A وأول فريمات من B بدون ومضة لونية!
