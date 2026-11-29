#!/usr/bin/env python3
"""find.py — retrieve the right reference section instead of loading 24 files.

    python3 scripts/find.py riso
    python3 scripts/find.py "product photo ad" --limit 5
    python3 scripts/find.py --list          # one line per reference: what it is for

Why: the library is bigger than any context window worth spending. One keyword in,
the three sections that actually answer it out. Headings score 3x body text,
so a section *about* risograph beats a section that mentions it once.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "image-prompt"
REFS = SKILL_DIR / "references"

PURPOSE = {
    "protocol.md": "6 gates, tiers, consistency, negatives",
    "topic-analysis.md": "analyse the topic before any prompt",
    "preflight-brief.md": "Gate 0 — real brand fetch, logo policy, brief",
    "verticals.md": "19 verticals, one block each",
    "taxonomy.md": "mediums, eras, grids, print process, archetypes",
    "ad-master.md": "ads: psychology, archetypes, evidence ledger, test matrix",
    "poster-master.md": "posters: 18 genres, grids, carrier, ink budget",
    "escalation.md": "make an ordinary prompt extraordinary (affect lock)",
    "category-playbooks.md": "ad / poster / web / fashion / realistic playbooks",
    "templates.md": "13 archetype templates, prose + JSON",
    "recipes.md": "29 scene recipes",
    "style-components.md": "camera, lens, film, light, materials, text directives",
    "fonts-palettes.md": "font library + ready hex palettes",
    "styles.md": "15-look style menu",
    "gold-examples.md": "depth calibration, full gold prompts",
    "archetypes.md": "art direction per archetype + zone templates",
    "anatomy.md": "block-by-block anatomy of a prompt",
    "edit-remix.md": "edit / remix workflows",
    "edit-recipes.md": "20 edit recipes",
    "reverse-prompt.md": "image → prompt, leak check, root-cause repair",
    "reverse-prompt-framework.md": "full reverse dimension lists",
    "reverse-prompt-categories.md": "reverse rules per subject type",
    "troubleshooting.md": "something came out wrong",
    "gold-examples.md": "calibration",
    "generation.md": "generation backend notes",
}


def sections(path):
    """Yield (heading, start_line, text) per markdown section."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    head, buf, start = "(top)", [], 1
    for i, line in enumerate(lines, 1):
        if re.match(r"^#{2,3} ", line):
            if buf:
                yield head, start, " ".join(buf)
            head, buf, start = line.lstrip("# ").strip(), [], i
        else:
            buf.append(line)
    if buf:
        yield head, start, " ".join(buf)


def score(terms, heading, body):
    h, b = heading.lower(), body.lower()
    return sum(3 * h.count(t) + b.count(t) for t in terms)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*", help="one or more keywords")
    ap.add_argument("--limit", type=int, default=3)
    ap.add_argument("--list", action="store_true", help="index of references")
    a = ap.parse_args()

    if a.list or not a.query:
        print(f"{len(list(REFS.glob('*.md')))} references in {REFS}\n")
        for p in sorted(REFS.glob("*.md")):
            print(f"  {p.name:<32} {PURPOSE.get(p.name, '')}")
        dirs = [d.name + "/" for d in sorted(REFS.iterdir()) if d.is_dir()]
        if dirs:
            print("\n  folders: " + "  ".join(dirs))
        return

    terms = [t.lower() for t in " ".join(a.query).split()]
    hits = []
    for p in sorted(REFS.rglob("*.md")):
        for heading, line, body in sections(p):
            s = score(terms, heading, body)
            if s:
                hits.append((s, p.relative_to(REFS), line, heading))
    hits.sort(key=lambda x: -x[0])

    if not hits:
        print(f"no match for {terms!r} — try --list, or the router table in SKILL.md")
        return
    print(f"top {min(a.limit, len(hits))} of {len(hits)} matching sections for {' '.join(terms)!r}\n")
    for s, rel, line, heading in hits[: a.limit]:
        print(f"  [{s:>3}] {rel}:{line}  § {heading}")
    print("\nread the file, not the library: sed -n 'N,Mp' references/<file>")


if __name__ == "__main__":
    sys.exit(main())
