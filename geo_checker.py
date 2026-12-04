"""
Lightweight structural readiness checker for Generative Engine Optimization (GEO).
Full interactive browser version: https://www.aiandia.com/en/applications/auditeur-citabilite-geo/
"""

import re
from typing import Dict, List


def audit_geo_readiness(text: str) -> Dict[str, object]:
    """Evaluate baseline GEO structural signals in Markdown or plain text."""
    if not text or not text.strip():
        return {"score": 0, "signals": {}, "notes": ["Empty input text."]}

    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]

    headings = [l for l in lines if re.match(r"^#{1,3}\s+\S+", l)]
    list_items = [l for l in lines if re.match(r"^([-*+]|\d+\.)\s+\S+", l)]
    numbers_or_stats = re.findall(r"\b\d+(?:[.,]\d+)?\s*(?:%|ms|s|gb|mb|x|€|\$)?\b", text, re.IGNORECASE)
    long_paragraphs = [p for p in paragraphs if len(p.split()) > 130]

    # Check if opening body paragraph gives a direct definition/answer
    body_paragraphs = [p for p in paragraphs if not p.startswith("#")]
    concise_lead = bool(body_paragraphs and 15 <= len(body_paragraphs[0].split()) <= 75)

    score = 0
    notes: List[str] = []

    if headings:
        score += 25
    else:
        notes.append("Add hierarchical Markdown headings (# / ##) to segment topics.")

    if concise_lead:
        score += 25
    else:
        notes.append("Open with a direct, self-contained lead paragraph (15-75 words).")

    if list_items:
        score += 20
    else:
        notes.append("Use bullet or numbered lists for scannable facts and steps.")

    if len(numbers_or_stats) >= 2:
        score += 15
    else:
        notes.append("Include concrete figures, metrics, or dates to increase factual citability.")

    if not long_paragraphs:
        score += 15
    else:
        notes.append(f"Split {len(long_paragraphs)} long paragraph(s) (>130 words) for cleaner passage extraction.")

    return {
        "score": score,
        "signals": {
            "headings_count": len(headings),
            "list_items_count": len(list_items),
            "quantitative_tokens": len(numbers_or_stats),
            "concise_lead": concise_lead,
            "overlong_paragraphs": len(long_paragraphs),
        },
        "notes": notes,
    }


if __name__ == "__main__":
    demo = "# GEO Overview\n\nGEO structures technical content so AI search engines extract verified facts in under 2 seconds.\n\n- Clear headings\n- Concise lead"
    print(audit_geo_readiness(demo))
