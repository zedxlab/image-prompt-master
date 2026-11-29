#!/usr/bin/env python3
"""Count the skill's named capabilities by parsing references/. Run: python3 scripts/count-capabilities.py"""
import re, pathlib, glob, sys

R = pathlib.Path(__file__).resolve().parent.parent / "skills" / "image-prompt" / "references"
def txt(f): return (R / f).read_text()
def rows_of(text):
    r = [l for l in text.splitlines() if l.strip().startswith("|")]
    r = [x for x in r if not re.match(r"^\|[\s:|-]+\|$", x.strip())]
    return len([x for x in r[1:]]) if r else 0

tax, ad, post, vert = txt("taxonomy.md"), txt("ad-master.md"), txt("poster-master.md"), txt("verticals.md")
esc, topic, play = txt("escalation.md"), txt("topic-analysis.md"), txt("category-playbooks.md")

def sect(text, start, end):
    i = text.find(start); j = text.find(end, i + 1)
    return text[i:j] if i >= 0 else ""

d2d = sect(tax, "### 2D — flat", "### 3D — rendered")
d3d = sect(tax, "### 3D — rendered", "### Photographic")
dph = sect(tax, "### Photographic", "### Hybrid")
eras = len([l for l in sect(tax, "## Dimension 2", "## Dimension 3").splitlines() if l.strip().startswith("- **")])
skel = len(re.findall(r"^\d+\. \*\*", sect(tax, "## Dimension 3", "## Dimension 4"), re.M))

out = {
 "verticals": len(re.findall(r"^## \d+ · ", vert, re.M)),
 "2D media": rows_of(d2d), "3D media": rows_of(d3d), "photo media": rows_of(dph),
 "eras": eras, "skeletons": skel,
 "ad archetypes": rows_of(sect(ad, "## 3 · The twenty archetypes", "## 4 ·")),
 "ad lighting": rows_of(sect(ad, "## 5 · Lighting and material", "## 6 ·")),
 "poster genres": rows_of(sect(post, "## 2 · Eighteen genres", "## 3 ·")),
 "print processes": rows_of(sect(post, "## 5 · Print process", "## 6 ·")),
 "poster grids": len(re.findall(r"^\d+\. \*\*", sect(post, "## 3 · Seven grids", "## 4 ·"), re.M)),
 "poster devices": len(re.findall(r"^\d+\. \*\*", sect(post, "## 6 · Ten devices", "## 7 ·"), re.M)),
 "genre playbooks": len(re.findall(r"^## \d+ · ", play, re.M)),
 "angle generators": len(re.findall(r"^\d+\. \*\*", sect(topic, "## 3 · Twelve", "## 4 ·"), re.M)),
 "escalation moves": len(re.findall(r"^\d+\. \*\*", sect(esc, "## 2 · The fifteen", "## 3 ·"), re.M)),
 "model adapters": len(glob.glob(str(R / "models" / "*.md"))),
}
w = max(map(len, out))
for k, v in out.items(): print(f"{k.ljust(w)}  {v:>5}")
print("-" * (w + 7), f"\n{'total'.ljust(w)}  {sum(out.values()):>5}")
media = out["2D media"] + out["3D media"] + out["photo media"] + 7
print(f"\nmedia×vertical = {media} × {out['verticals']} = {media*out['verticals']} addressable cells")
