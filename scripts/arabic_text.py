#!/usr/bin/env python3
"""Merged from owner zip 2026-12-21. Companion to qc_prompt.py (inspect/normalize, never invents tashkeel).
Conservative Arabic text normalizer and diacritics QA. Does not invent tashkeel."""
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

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("text", nargs="?", default="")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    result = inspect(a.text)
    print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else result["normalized"])
