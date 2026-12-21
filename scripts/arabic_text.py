#!/usr/bin/env python3
"""Arabic text QA for ai-cinema-director. Inspect/normalize (owner zip
2026-12-21) + strict-Egyptian dialogue audit merged 2026-12-21 (owner
pasted rules, verified). Never invents tashkeel.
Usage:
  python3 scripts/arabic_text.py "<text>" [--json]
  python3 scripts/arabic_text.py --strict-egyptian prompts.md
Exit 0 clean, 2 findings, 1 usage/IO."""
import argparse, json, unicodedata, re

ARABIC_MARKS = set(chr(i) for i in list(range(0x0610,0x061B)) + list(range(0x064B,0x0660)) + [0x0670] + list(range(0x06D6,0x06EE)))
SHADDA = "\u0651"
SUKUN = "\u0652"
TASHKEEL = set("\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670")

def normalize_arabic(text):
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u0640", "")  # tatweel
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s+([،؛؟.!])", r"\1", text)
    text = re.sub(r"([،؛؟.!])(?=\S)", r"\1 ", text)
    return text.strip()

def inspect(text):
    norm = normalize_arabic(text)
    tokens = norm.split()
    marked = sum(any(c in TASHKEEL for c in t) for t in tokens)
    return {
        "original": text,
        "normalized": norm,
        "token_count": len(tokens),
        "tokens_with_diacritics": marked,
        "tokens_without_diacritics": [t for t in tokens if not any(c in TASHKEEL for c in t)],
        "shadda_count": norm.count(SHADDA),
        "sukun_count": norm.count(SUKUN),
        "warning": "No automatic sukun/shadda insertion: Arabic vocalization is context- and dialect-dependent."
    }


def audit_arabic_dialogue(text):
    """Strict-Egyptian audit of quoted dialogue; delegates pattern law to
    tashkeel_lint (single source) + word-count/sukun presence checks.
    Shadda is NOT required in every line (only where a letter doubles)."""
    import os, sys as _sys
    _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tashkeel_lint import lint_text
    issues = lint_text(text)
    for idx, q in enumerate(re.findall(r'"([^"]+)"', text), 1):
        if not re.search(r"[\u0600-\u06FF]", q):
            continue
        if len(q.split()) > 18:
            issues.append(f"[line {idx}] {len(q.split())} words > 18: {q}")
        if SUKUN not in q:
            issues.append(f"[line {idx}] no sukun (ْ) in spoken line: {q}")
    return issues


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("text", nargs="?", default="")
    p.add_argument("--json", action="store_true")
    p.add_argument("--strict-egyptian", metavar="FILE",
                   help="audit quoted Egyptian dialogue in FILE")
    a = p.parse_args()
    if a.strict_egyptian:
        import pathlib, sys
        try:
            content = pathlib.Path(a.strict_egyptian).read_text(encoding="utf-8")
        except OSError as exc:
            print(f"ERROR reading {a.strict_egyptian}: {exc}"); sys.exit(1)
        errors = audit_arabic_dialogue(content)
        if errors:
            print("ARABIC VETO / WARNINGS:")
            for e in errors: print(" -", e)
            sys.exit(2)
        print("ARABIC PRONUNCIATION AUDIT PASSED (known patterns clean; read-aloud still required)")
        sys.exit(0)
    result = inspect(a.text)
    print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else result["normalized"])
