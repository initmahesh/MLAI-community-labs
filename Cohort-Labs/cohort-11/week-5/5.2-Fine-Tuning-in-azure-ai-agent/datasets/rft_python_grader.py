def grade(sample, item) -> float:
    out = (sample.get("output_text") or "").strip()
    low = out.lower()
    if not out:
        return 0.0
    for p in item.get("forbidden_phrases") or []:
        if p.lower() in low:
            return 0.0
    label = (item.get("expected_label") or "").strip().lower()
    if label and not low.startswith(label):
        return 0.0
    facts = item.get("key_facts") or []
    hit = sum(1 for f in facts if f.lower() in low) / len(facts) if facts else 1.0
    if facts and hit == 0:
        return 0.0
    sec = (item.get("expected_section") or "").strip()
    cited = 1.0 if (not sec or sec in out) else 0.0
    concise = 1.0 if len(out.split()) <= 60 else 0.5
    return round(0.7 * hit + 0.2 * cited + 0.1 * concise, 3)
