#!/usr/bin/env python3
"""
Prompt QC Checker for ai-cinema-director
Checks: Latin/digits inside Arabic dialogue, missing Shadda/Sukun warnings,
dialogue word count (<= 18 words), and required sections.
"""
import re
import sys
from pathlib import Path

SUKUN = "\u0652"
SHADDA = "\u0651"
ARABIC_CHAR = re.compile(r"[\u0600-\u06FF]")
LATIN_OR_DIGIT = re.compile(r"[A-Za-z0-9]")

def audit_prompt(text: str) -> list[str]:
    issues = []
    # 0. Owner tashkeel law 2026-12-21: known Egyptian vocalization errors
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from tashkeel_lint import lint_text
        issues += [f"[QC-TASHKEEL] {f}" for f in lint_text(text)]
    except ImportError:
        issues.append("[QC-TASHKEEL] tashkeel_lint.py missing next to qc_prompt.py")
    # 1. Check required keys
    for key in ["CAMERA", "START FRAME", "NEGATIVE"]:
        if key not in text and key.lower() not in text.lower():
            issues.append(f"[QC-MISSING] missing block/key: {key}")

    # 2. Extract quoted dialogue
    quotes = re.findall(r'"([^"]+)"', text)
    total_ar_words = 0
    for q in quotes:
        if ARABIC_CHAR.search(q):
            words = q.split()
            total_ar_words += len(words)
            if LATIN_OR_DIGIT.search(q):
                issues.append(f"[QC-AR-MIX] Mixed Latin/Digits inside Arabic dialogue: {q}")
            if SUKUN not in q:
                issues.append(f"[QC-AR-SUKUN] No Sukun (ْ) detected in Arabic dialogue: {q}")
            if SHADDA not in q:
                issues.append(f"[QC-AR-SHADDA] No Shadda (ّ) detected (verify doubled letters): {q}")

    if total_ar_words > 18:
        issues.append(f"[QC-PACE] Arabic dialogue has {total_ar_words} words (> 18 max for <=10s clip)")

    # 3. Check forbidden multi-camera soup in one shot
    moves = ["push-in", "pull-back", "orbit", "crane", "whip pan", "tracking", "dolly zoom"]
    found_moves = [m for m in moves if m in text.lower()]
    if len(found_moves) > 2:
        issues.append(f"[QC-CAM] Too many competing camera moves in one clip: {found_moves}")

    return issues

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python qc_prompt.py <prompt_file.txt>")
        sys.exit(1)
    content = Path(sys.argv[1]).read_text(encoding="utf-8")
    errors = audit_prompt(content)
    if not errors:
        print("✅ QC PASSED (100% compliant)")
    else:
        print("⚠️ QC WARNINGS/FAILURES:")
        for e in errors:
            print(" -", e)
        sys.exit(2)
