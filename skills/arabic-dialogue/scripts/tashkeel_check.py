#!/usr/bin/env python3
"""Check that diacritizing changed no letters and produced no conflicting marks."""
import re, sys, pathlib
MARKS = "\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670"
SHADDA, SUKUN = "\u0651", "\u0652"

def strip(t):
    return " ".join(re.sub(f"[{MARKS}]", "", t).split())

def problems(original, marked):
    out = []
    if strip(original) != strip(marked):
        out.append("LETTERS CHANGED: text differs beyond diacritics")
    for word in marked.split():
        for m in re.finditer(f"[{MARKS}]+", word):
            s = m.group()
            vowels = [c for c in s if c not in (SHADDA, "\u0670")]
            if len(vowels) > 1 or (SHADDA in s and SUKUN in s) or m.start() == 0:
                out.append(f"BAD MARKS: {word}")
                break
    return out

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: tashkeel_check.py original.txt diacritized.txt")
    a, b = (pathlib.Path(p).read_text(encoding="utf-8") for p in sys.argv[1:])
    res = problems(a, b)
    print("\n".join(res) or "OK")
    sys.exit(1 if res else 0)
