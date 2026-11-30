#!/usr/bin/env python3
"""lint-prompt.py — check a FINISHED prompt before you spend a render on it.

    python3 scripts/lint-prompt.py prompt.txt
    python3 scripts/lint-prompt.py notes.md          # lints every ``` fenced block
    echo "a soap ad, green" | python3 scripts/lint-prompt.py -

The validator checks the skill. This checks the skill's output — the one thing that was never verified
before a render. Exit code 1 if anything blocking fails.
"""
import argparse, re, sys
from pathlib import Path

HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
QUOTED = re.compile(r'"([^"\n]{1,80})"')
HYPE = ["masterpiece", "best quality", "8k", "4k resolution", "trending on artstation",
        "ultra detailed", "hyperrealistic", "photorealistic 8k"]
CLAIMS = ["100% natural", "100% pure", "100% safe", "no.1", "no. 1", "guaranteed", "clinically proven",
          "award-winning", "best-selling", "doctor recommended", "scientifically proven"]
CLAIM_PAT = re.compile(r"#1\s+(brand|choice|seller|rated)|\bworld'?s best\b")
FAMILIES = ["serif", "grotesque", "mono", "slab", "didone", "condensed", "sans", "typewriter",
            "geometric", "humanist", "extended", "blackletter", "script"]
LADDER = ["scale jump", "accent colour", "accent color", "isolation", "weight contrast",
          "rule", "spot finish", "specular"]
RATIO = re.compile(r"\b(\d{1,2}:\d{1,2})\b|\bA[2-5]\b|\b(portrait|landscape|square)\b", re.I)
NUMBERED = re.compile(r"(\((\d{1,2})\)\s|---\s*\n\s*\d{1,2}\.\s|\n\s*\d{1,2}\.\s+[a-z])")
PHOTO = re.compile(r"\b(photo|photograph|macro|lens)\b", re.I)
NUMBERS = re.compile(r"\bf/\d|\b\d{2,3}\s?mm\b|\b\d{4}\s?K\b|ISO\s?\d+", re.I)

def check(name, ok, blocking=True, detail=""):
    return {"name": name, "ok": bool(ok), "blocking": blocking, "detail": detail}

def is_plate(low):
    """A plate is a deliberate text-free render; type is set in post. Judged on different rules."""
    return ("typeset in post" in low) or ("text-free" in low) or ("no glyph of any kind" in low)


def lint(text):
    t = text.strip()
    low = t.lower()
    plate = is_plate(low)
    words = len(t.split())
    out = []

    q = QUOTED.findall(t)
    counts = {}
    for s in q:
        counts[s] = counts.get(s, 0) + 1
    dupes = {k: v for k, v in counts.items() if v > 2}
    declares_no_text = bool(re.search(r"\bno text\b", low))
    out.append(check("strings ledger — every rendered string is quoted" + (" (plate)" if plate else ""),
                     bool(q) or declares_no_text or plate,
                     detail=f"{len(counts)} unique strings" if q else "none quoted and no 'no text' clause"))
    out.append(check("no string repeated more than twice", not dupes, blocking=False,
                     detail="; ".join(f'"{k}" ×{v}' for k, v in dupes.items()) or ""))

    hexes = sorted(set(h.upper() for h in HEX.findall(t)))
    out.append(check("palette — 3 to 7 hexes, each mapped to an element",
                     3 <= len(hexes) <= 7, blocking=False,
                     detail=f"{len(hexes)} hexes"))
    pcts = len(re.findall(r"\d{1,3}\s?%", t))
    out.append(check("zones — at least two percentages or a stated ratio",
                     pcts >= 2 or bool(RATIO.search(t)),
                     detail=f"{pcts} percentages" + (" · ratio named" if RATIO.search(t) else "")))

    negs = len(re.findall(r"\bno\b [a-z]", low))
    out.append(check("negatives present — written for this artefact's failure modes", negs >= 5,
                     detail=f"{negs} 'no …' clauses"))
    tail = "no text of any kind" in low
    out.append(check("standard negative tail — 'no text of any kind'", tail, blocking=False,
                     detail="" if tail else "add it; models invent environmental text without it"))
    budget_ok = "detail budget" in low or plate
    out.append(check("detail budget line closes the frame", budget_ok,
                     detail="" if budget_ok else "missing 'Detail budget: the N elements listed above'"))

    fams = {f for f in FAMILIES if f in low}
    out.append(check("type combo — at least two families named", len(fams) >= 2 or plate,
                     detail="plate mode — no type on the sheet" if plate else
                            (", ".join(sorted(fams)) or "one family or none")))
    hl = [l for l in LADDER if l in low]
    hl_ok = bool(hl) and "highlight" in low
    out.append(check("highlight — one technique from the ladder named", hl_ok, blocking=False,
                     detail=", ".join(sorted(set(hl))) if hl_ok else "name one technique, not a mood"))

    out.append(check("element list is not numbered",
                     not re.search(r"\(\d{1,2}\)\s", t),
                     detail="numbered lists get printed as numerals"))

    hits = [w for w in HYPE if w in low]
    out.append(check("no hype words", not hits, detail=", ".join(hits) or ""))

    bad = [c for c in CLAIMS if re.search(r"(?<!no )" + re.escape(c), low)]
    if CLAIM_PAT.search(low):
        bad.append(CLAIM_PAT.search(low).group(0))
    out.append(check("no unproven claim printed as fact", not bad, detail=", ".join(bad) or ""))

    if PHOTO.search(t):
        num = NUMBERS.search(t)
        out.append(check("photographic numbers — lens, aperture or colour temperature",
                         bool(num), blocking=False,
                         detail=num.group(0) if num else "no f/, mm or K found"))

    out.append(check("length fits a plain-string endpoint", words <= 340, blocking=False,
                     detail=f"{words} words"))

    flat = re.search(r"\b(poster|cover|menu|card|label|packaging|stamp)\b", low)
    if flat:
        flat_ok = ("no mockup" in low) or ("flat" in low)
        out.append(check("no mockup for a flat artefact", flat_ok, blocking=False,
                         detail="" if flat_ok else "says neither 'flat' nor 'no mockup'"))
    return out

def score(results):
    s = 100
    for r in results:
        if r["ok"]:
            continue
        s -= 25 if r["blocking"] else 6
    return max(0, s)

def report(text, label):
    res = lint(text)
    s = score(res)
    blocking = [r for r in res if not r["ok"] and r["blocking"]]
    warn = [r for r in res if not r["ok"] and not r["blocking"]]
    verdict = "PASS" if not blocking else "FAIL"
    print(f"\n{'='*96}\n{label}  →  {verdict} · score {s}/100 · {len(blocking)} blocking, {len(warn)} warnings")
    print("-"*96)
    for r in res:
        mark = "PASS" if r["ok"] else ("FAIL" if r["blocking"] else "warn")
        print(f"  {mark:<5} {r['name']:<62} {r['detail']}")
    return verdict == "PASS"

def blocks(path):
    t = Path(path).read_text()
    found = re.findall(r"```(?:\w+)?\n(.*?)```", t, re.S)
    if found:
        return [b for b in found if len(b.split()) > 25]
    return [t]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", help="file, markdown with fenced blocks, or - for stdin")
    a = ap.parse_args()
    if a.source == "-":
        ok = report(sys.stdin.read(), "stdin")
    else:
        ok = True
        for i, b in enumerate(blocks(a.source), 1):
            ok &= report(b, f"{Path(a.source).name} · block {i}")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
