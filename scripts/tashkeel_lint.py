#!/usr/bin/env python3
"""Tashkeel lint for ai-cinema-director (owner law 2026-12-21).

Catches known Egyptian-dialect vocalization errors observed by the owner
(film «سر التوكل والسعي») plus hard vetoes, in Arabic dialogue lines of a
prompt/script file. It does NOT auto-vocalize: Arabic tashkeel is context-
and dialect-dependent. Rules: skills/arabic-tashkeel-prompts/references/
egyptian-tashkeel-rules.md

Usage:
  python3 scripts/tashkeel_lint.py prompt.txt [more.txt ...]
  python3 scripts/tashkeel_lint.py --self-test
Exit 0 = clean, 2 = findings, 1 = usage/IO error.
"""
import re
import sys
from pathlib import Path

FATHA, DAMMA, KASRA, SHADDA, SUKUN = "َ", "ُ", "ِ", "ّ", "ْ"
ARABIC = re.compile(r"[؀-ۿ]")
LETTER = r"[ء-يٮ-ۓ]"  # Arabic letters only (excludes ٠-٩ digits)
# (pattern, message) — patterns run on each Arabic-bearing line.
RULES = [
    (re.compile(r"\.\.\.|…|\.\."),
     "VETO ellipsis in dialogue (kills voice/lip-sync) — use comma or (brief pause)"),
    # Owner errors, exact shapes
    (re.compile(r"ه" + FATHA + r"ت" + KASRA + r"ق"),
     "هَتِقْ… ta of future prefix must be sukun: هَتْقِبِلْ or colloquial هِتْإِبِل (§2.2/§3)"),
    (re.compile(r"(?<![ء-يٮ-ۓ])ب" + DAMMA + r"ت"),
     "بُتْ… damma on imperfect ba is forbidden in Egyptian: بِتِكْتِبْ (§2.1)"),
    (re.compile(r"(?<![ء-يٮ-ۓ])ب" + KASRA + r"ت" + SUKUN),
     "بِتْ… first-person ba is fatha: بَتْعَبْ not بِتْعَبْ (§2.1)"),
    (re.compile(r"(?<![ء-يٮ-ۓ])و" + KASRA + r"ر" + FATHA + r"ا"),
     "وِرَاكْ waw must be fatha: وَرَاكْ (§6)"),
    (re.compile(r"(?<![ء-يٮ-ۓ])خ" + DAMMA + r"ط[" + KASRA + FATHA + r"]?" + SHADDA),
     "خُطِّ… kha of خطتي is kasra: خِطِّتِي (خُطْوَة is the damma word) (§7)"),
    # ة carrying a vowel in Egyptian dialogue reads as ta (owner: جوة);
    # exception: fixed fusha/religious phrases pronounced with ta (قُوَّةَ إِلَّا)
    (re.compile(r"(?<!قُوَّ)ة[" + FATHA + DAMMA + KASRA + "]"),
     "ة with vowel reads as ta in Egyptian dialogue — spoken form هْ/ا: جُوَّا الْوَرْشَهْ (§4/§12)"),
    (re.compile(r"(?:ة[" + FATHA + DAMMA + KASRA + SHADDA + r"]|جُوَّة|بَرَّة)\s+ال"),
     "ة before ال reads as ta — spoken form هْ/ا: جُوَّا الْوَرْشَهْ (§12)"),
    # Colloquial qaf must be written hamza in spoken version (§12, owner merge)
    (re.compile(r"ه" + FATHA + r"ت" + SUKUN + r"ق|ب" + FATHA + r"ق" + FATHA + r"ال|ا" + r"[ِْ]?ت" + SUKUN + r"ق" + FATHA + r"ف|أ" + FATHA + r"ق" + "ُ" + r"ول|أ" + FATHA + r"ق" + SUKUN + r"د" + FATHA + r"ر|ب" + FATHA + r"ت" + SUKUN + r"ق" + FATHA + r"د" + KASRA + SHADDA),
     "colloquial qaf in spoken version — write hamza: هَتْإِبِلْ/بَئَالِي/اِتْأَفَلْ/أَئُولْ/أَئْدَرْ/بَتْئَدَّمْ (§12); qaf only religious/fusha/ambiguous"),
    # Waw conjunction never sukun
    (re.compile(r"(?<![ء-يٮ-ۓَُِّْ])و" + SUKUN),
     "وْ sukun on conjunction waw chokes delivery — write وَ: وَمَرَّهْ، وَقَلْبَكْ (§12)"),
    # Word-initial sukun (standalone), except hamzat wasl written اِ
    (re.compile(r"(?<![ء-يٮ-ۓَُِّْ])[بت]" + SUKUN + r"[ء-ي]"),
     "word starts with sukun — kasra first: تِكُونْ، بِكِتِيرْ (§12)"),
    # First-person ba without أنا anchor (known trap word)
    (re.compile(r"(?<!أَنَا )ب" + FATHA + r"ت" + SUKUN + r"ع" + FATHA + r"ب"),
     "بَتْعَبْ without أَنَا anchor may read بِتْعَبْ — write أَنَا بَتْعَبْ (§12)"),
    # Verse number glued to Arabic letter / inside ﴿ ﴾
    (re.compile(r"[ء-يٮ-ۓ][0-9٠-٩]|[0-9٠-٩][ء-يٮ-ۓ]"),
     "digit glued to Arabic letter — verse number must be isolated: ﴿…﴾ (النجم: ٣٩) (§8.2)"),
    (re.compile(r"﴿[^﴾]*[0-9٠-٩][^﴾]*﴾"),
     "digit inside ﴿ ﴾ — attribution goes outside, separated (§8.2)"),
    # Latin/digits inside a quoted Arabic dialogue chunk
    (re.compile(r'"[^"]*[؀-ۿ][^"]*[A-Za-z0-9][^"]*"'),
     "Latin/digit inside Arabic dialogue — write as pronounced (§11.5)"),
    # مش / بس bare (no sukun) in a vocalized line
    (re.compile(r"(?<![ء-يٮ-ۓ])مش(?![ء-يٮ-ۓْ])"),
     "مش bare — vocalize مِشْ (§2.3)"),
    (re.compile(r"(?<![ء-يٮ-ۓ])بس(?![ء-يٮ-ۓَّْ])"),
     "بس bare — vocalize بَسْ (§5/§12: no shadda)"),
]

SELF_TEST_BAD = [
    "مِشْ هَتِقْبِلْ يَا سَلْمَى",
    "بُتِكْتِبْ بُكْرَة لِيهْ؟",
    "بَقَالِي شُهُورْ بِتْعَبْ",
    "بُصّْ وِرَاكْ يَا طَارِقْ",
    "مَا كَانْشْ فِي خُطِّتِي",
    "كُلّْ تَعَبَكْ جُوَّةَ الْوَرْشَةِ",
    "﴿وَأَن لَّيْسَ لِلْإِنسَانِ إِلَّا مَا سَعَىٰ٣٩﴾",
    "اِسْتَنَّى...",
    "مِشْ هَتْقِبِلْ يَا سَلْمَى",
    "بَئَالِي شُهُورْ بَتْعَبْ",
    "وْقَلْبَكْ بِيِكْبَرْ",
    "أَخَافْ تْكُونْ رَابِطْ تَوَكُّلَكْ",
    "كُلّْ تَعَبَكْ جُوَّة الْوَرْشَهْ",
]
SELF_TEST_GOOD = [
    "بِتِكْتِبْ بُكْرَهْ لِيهْ؟",
    "بُصّْ وَرَاكْ يَا طَارِقْ",
    "مَا كَانْشْ فِي خِطِّتِي",
    "كُلّْ تَعَبَكْ جُوَّا الْوَرْشَهْ",
    "﴿وَأَن لَّيْسَ لِلْإِنسَانِ إِلَّا مَا سَعَىٰ﴾ (النجم: ٣٩)",
    "بَسْ اِبْدَأ النَّهَارْدَهْ بِخَطْوَهْ صُغَيَّرَهْ",
    "مِشْ هَتْإِبِلْ يَا سَلْمَى، أَنَا مِتْأَكِّدْ!",
    "بَئَالِي شُهُورْ أَنَا بَتْعَبْ، وَمَفِيشْ وَلَا نَتِيجَهْ بَانِتْ!",
    "أَنَا بَتْئَدَّمْ بِاللِّي أَئْدَرْ عَلِيهْ، وَلَا قُوَّةَ إِلَّا بِاللَّه!",
    "كُلّْ تَعَبَكْ جُوَّا الْوَرْشَهْ كَانْ بِيِجَهِّزَكْ لِلْيَوْمْ دَهْ.",
    "خَطْوِتَكْ فِي إِيدَكْ، وَالنَّتِيجَهْ عَلَى رَبِّنَا.",
]


def lint_text(text: str) -> list[str]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if not ARABIC.search(line):
            continue
        # Quoted dialogue is the spoken version; unquoted caption/prose on
        # the same line is screen spelling and must not be linted as speech.
        quoted = [q for q in re.findall(r'"([^"]+)"', line) if ARABIC.search(q)]
        targets = quoted if quoted else [line]
        for pattern, message in RULES:
            if any(pattern.search(t) for t in targets):
                findings.append(f"line {lineno}: {message} :: {line.strip()}")
    return findings


def self_test() -> int:
    bad_missed = [s for s in SELF_TEST_BAD if not lint_text(s)]
    good_flagged = [s for s in SELF_TEST_GOOD if lint_text(s)]
    for s in bad_missed:
        print(f"SELF-TEST FAIL (bad not caught): {s}")
    for s in good_flagged:
        print(f"SELF-TEST FAIL (good flagged): {s} -> {lint_text(s)}")
    if bad_missed or good_flagged:
        return 2
    print(f"SELF-TEST PASS: {len(SELF_TEST_BAD)} owner-error shapes caught, "
          f"{len(SELF_TEST_GOOD)} corrected lines clean")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(self_test())
    if not args:
        print(__doc__)
        sys.exit(1)
    all_findings = []
    for name in args:
        try:
            content = Path(name).read_text(encoding="utf-8")
        except OSError as exc:
            print(f"ERROR reading {name}: {exc}")
            sys.exit(1)
        all_findings += [f"{name}: {f}" for f in lint_text(content)]
    if all_findings:
        print("TASHKEEL LINT FINDINGS (fix before credits):")
        for f in all_findings:
            print(" -", f)
        sys.exit(2)
    print("TASHKEEL LINT PASS (known patterns clean; human read-aloud still required)")
