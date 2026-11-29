#!/usr/bin/env python3
"""build-ref-index.py — tag local images so intake.py can hand back related references.

    python3 scripts/build-ref-index.py ../../images ../../repo ../../evals

Tags come from the filename (split on - _ . and /), plus any sidecar .txt of the same name.
No model, no embeddings — a token index is enough for a library under a few thousand images,
and it is inspectable, which matters more.

Writes skills/image-prompt/references/ref-index.json
"""
import json, re, sys
from pathlib import Path

EXT = {".png", ".jpg", ".jpeg", ".webp"}
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "skills/image-prompt/references/ref-index.json"

STOP = {"png", "jpg", "jpeg", "webp", "img", "image", "final", "v1", "v2", "copy", "rich", "retry"}


def tags_for(p: Path, root: Path):
    stem = re.split(r"[^a-z0-9]+", p.stem.lower())
    dirs = [d for d in re.split(r"[^a-z0-9]+", str(p.parent.relative_to(root)).lower())]
    t = {w for w in stem + dirs if len(w) > 2 and w not in STOP and not w.isdigit()}
    side = p.with_suffix(".txt")
    if side.exists():
        t |= {w for w in re.split(r"[^a-z0-9]+", side.read_text().lower()) if len(w) > 2}
    return sorted(t)


def main(dirs):
    entries = []
    for d in dirs:
        root = Path(d).resolve()
        if not root.exists():
            print(f"skip {root}"); continue
        for p in sorted(root.rglob("*")):
            if p.suffix.lower() in EXT and p.is_file():
                entries.append({"path": str(p), "tags": tags_for(p, root)})
    entries = [e for e in entries if e["tags"]]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(entries, indent=0))
    voc = sorted({t for e in entries for t in e["tags"]})
    print(f"{len(entries)} images indexed · {len(voc)} distinct tags · {OUT.stat().st_size // 1024} K")
    print("sample:", ", ".join(voc[:24]))


if __name__ == "__main__":
    main(sys.argv[1:] or ["images"])
