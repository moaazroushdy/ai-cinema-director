> **دمج zip 2026-12-21:** مهارة مكملة؛ العمق القانوني `skills/arabic-tashkeel-prompts` والبوابة السريعة `skills/02-arabic-tashkeel-diacritizer`. محتواها الفريد (Unicode/workflow/output format) محفوظ أدناه. قانون المالك: مصري/قاهري كما يُنطق، عربي مشوّه = فيتو.

# Arabic Pronunciation & Diacritics Skill

## Goal
Prepare Arabic dialogue for reliable TTS, lip-sync, captions, and on-screen text.

## Unicode
- Normalize text to NFC.
- Preserve Arabic combining marks.
- Shadda: U+0651 (ّ). Sukun: U+0652 (ْ).
- Fatha U+064E, damma U+ُ064F, kasra U+0650, tanwin U+064B–U+064D, dagger alif U+0670.
- Do not treat every consonant as requiring a sukun. Arabic orthography and pronunciation depend on morphology, syntax, dialect, and context.

## Workflow
1. Keep an untouched source-text copy.
2. Normalize Unicode and spacing without deleting diacritics.
3. Identify language variety: MSA, Egyptian colloquial, Levantine, Gulf, etc.
4. Resolve ambiguous words from the sentence meaning.
5. Add tashkeel only where it improves pronunciation or disambiguation.
6. Explicitly check shadda gemination, sukun clusters, hamza, taa marbuta, alif maqsura, sun/moon letters, and pause endings.
7. Generate a spoken version and a caption version separately. Captions should not be cluttered with full tashkeel unless requested.
8. Human-read the line aloud before TTS/lip-sync.

## Special handling
- Shadda marks consonant doubling; it is not a decorative mark.
- Sukun marks absence of a short vowel; do not add it indiscriminately.
- Dialect words should be written as actually spoken, not forcibly converted to MSA.
- Keep punctuation and pause marks to guide expressive delivery.
- If pronunciation is uncertain, output alternatives and flag for user approval.

## Output format
Return:
- `original`
- `normalized`
- `fully_vowelled_candidate`
- `spoken_dialect`
- `pronunciation_notes`
- `uncertain_tokens`
- `caption_text`

## TTS prompt suffix
"Speak the Arabic exactly as written, preserving the specified shadda and sukun. Do not translate, paraphrase, or replace dialect vocabulary. Respect punctuation and pauses. Pronounce each phrase naturally in [DIALECT], with clear consonant gemination wherever shadda appears."

## Owner law 2026-12-21 (Egyptian rules + verses + recitation)
Canonical detail: `../arabic-tashkeel-prompts/references/egyptian-tashkeel-rules.md`.
Spoken prompt version vs clean screen/caption version are separate.
Imperfect ba: fatha for أنا (`بَتْعَبْ`), kasra for إنت/هي
(`بِتِكْتِبْ`), damma forbidden; future ta sukun (`هَتْقِبِلْ` /
`هِتْإِبِل`); ة spoken as هْ in Egyptian (`جُوَّهْ`); verse number
isolated outside ﴿ ﴾ `(النجم: ٣٩)`; recitation = frozen/quiet
picture and silence around it, no dialogue under it. Run
`scripts/tashkeel_lint.py` before generation.
