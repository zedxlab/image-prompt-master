#!/usr/bin/env python3
"""intake.py — take a default prompt, keep its keywords, and hand back a skill-shaped brief.

    python3 scripts/intake.py "premium soap ad, green, natural, minimalist" --refs 3

What it does, in order:
  1. extracts keywords, typed into buckets (format / medium / light / palette / mood / subject)
  2. modifies each keyword into a concrete rendering instruction (the ENRICH table)
  3. picks the register from the detail budget, and pulls the element vocabulary for the nearest topic
  4. picks a type system and exactly one highlight technique
  5. writes the strings ledger and the negative tail
  6. returns related reference images from a local library, scored by keyword overlap

Nothing here talks to a model. It prints a brief you can paste, and paths you can pass as references.
"""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUDGET = ROOT / "skills/image-prompt/references/detail-budget.md"
INDEX = ROOT / "skills/image-prompt/references/ref-index.json"

STOP = set("""a an the of for with and or to in on at by from as is are be this that very really
some any into over under about like just too so more most much many few own same than then
please make create generate image picture photo showing show best good nice cool new""".split())

BUCKETS = {
    "format": """poster ad advert advertisement billboard cover album book menu card flyer banner
        landing page screenshot ui app spread editorial packaging pack label sticker icon set sheet
        storyboard comic infographic map catalog brochure""",
    "medium": """photo photograph photographic cinematic render 3d illustration illustrated drawing
        watercolor gouache oil ink halftone riso risograph screenprint letterpress collage anime cel
        ukiyo-e deco swiss brutalist minimal minimalist century type typographic""",
    "light": """light lighting sunlight sunset golden backlit backlight studio softbox neon moody dark
        shadow rim glow window daylight lamp candle""",
    "palette": """navy blue red vermilion cream beige ivory gold ochre green teal black white monochrome
        pastel warm cool muted saturated earthy neon pastel kraft paper""",
    "mood": """premium luxury cheap bold calm serene loud urgent playful nostalgic eerie warm cosy
        brutal elegant clinical handmade rustic futuristic retro vintage modern classic""",
    "subject": """soap kettle tea coffee bottle perfume sneaker shoe bag cake bread pizza burger menu
        coffee shop restaurant hotel gym bus stop station building city mountain sea forest pet dog
        cat face portrait hand band jazz concert festival sale discount new arrival""",
}

# the "modification" layer: a keyword becomes a rendering instruction, not a vibe
ENRICH = {
    "minimalist": "sparse register: 4 elements, 60%+ negative space, one hero, no furniture added to fill",
    "minimal": "sparse register: 4 elements, 60%+ negative space, one hero",
    "premium": "gloss allowed only as craft: one specular line, machining marks, contact shadow — no badge, no glow, no invented claim",
    "luxury": "high-contrast display type, wide-tracked caps, substrate chosen for weight (board, foil, cloth), restraint bought deliberately",
    "bold": "display type at 11%+ of frame height, tight tracking (−3%), weight contrast as the hierarchy",
    "natural": "available light, visible material grain, one honest imperfection, no plastic sheen",
    "handmade": "tool marks and asymmetry: thumb dents, uneven ink, an edge that was cut by hand",
    "vintage": "aged substrate only — foxing, uneven ink lay, roller streak; no nostalgia filter, no sepia wash",
    "retro": "period type and period colour, modern print execution",
    "moody": "one light source, deep falloff, 70%+ of the frame below mid-grey",
    "warm": "colour temperature 2900–3200K, no magenta shift in the shadows",
    "green": "a specific green with a job — #1E5B45 for the object, not a wash across the frame",
    "3d": "subsurface, contact shadows, one failed fold or bubble; no floating objects, no studio infinity backdrop",
    "render": "octane-class: real contact shadows, one honest imperfection, no gradient background",
    "cinematic": "one motivated source, 2.39:1 thinking inside the frame, grade in-camera not in-post",
    "photo": "one lens behaviour stated (focal length, aperture), real texture at 100%, no plastic smoothing",
    "photo ": "one lens behaviour stated",
    "neon": "refused unless the brief is genuinely nocturnal retail — no cyberpunk",
    "pastel": "two tints and one deep value to anchor them",
    "typographic": "type is the whole image: two families maximum, three sizes, one scale jump",
    "golden hour": "3200K side light, shadows 2× the object's height, no lens flare",
    "backlit": "rim on one edge only, shadow side still readable, no double rim",
    "monochrome": "one ink on one substrate, tone built from dot size not from transparency",
}

# genre -> (combo number, display, deck, label, contrast axis)   see references/type-system.md §2
COMBOS = {
    "gig":       (2, "ultra-condensed grotesque, −3% tracking", "monospace label, caps +14%", "monospace credit line, caps +14%", "width vs width"),
    "festival":  (2, "ultra-condensed grotesque, −3% tracking", "monospace label, caps +14%", "monospace credit line, caps +14%", "width vs width"),
    "luxury":    (1, "Didone display, −2.5% tracking", "neutral grotesque deck, 0", "grotesque caps label, +16%", "serif vs sans"),
    "perfume":   (1, "Didone display, −2.5% tracking", "neutral grotesque deck, 0", "grotesque caps label, +16%", "serif vs sans"),
    "food":      (3, "heavy slab display, −2% tracking", "grotesque body, 0", "mono tabular numerals, +4%", "slab vs sans"),
    "restaurant":(3, "heavy slab display, −2% tracking", "grotesque body, 0", "mono tabular numerals, +4%", "slab vs sans"),
    "editorial": (4, "transitional serif display, +2%", "same serif, sentence case, 0", "small-caps serif, +12%", "case vs case"),
    "book":      (4, "transitional serif display, +2%", "same serif, sentence case, 0", "small-caps serif, +12%", "case vs case"),
    "product":   (7, "geometric sans display, −1.5%", "grotesque body, 0", "slab label, caps +12%", "shape vs shape"),
    "app":       (12, "grotesque display, 700, −2%", "grotesque body, 400, 0", "mono data label, +10%", "sans vs mono"),
    "ui":        (12, "grotesque display, 700, −2%", "grotesque body, 400, 0", "mono data label, +10%", "sans vs mono"),
    "brutalist": (6, "black grotesque display, −3%", "extended grotesque deck, +4%", "extended caps label, +10%", "density vs width"),
    "swiss":     (6, "black grotesque display, −3%", "extended grotesque deck, +4%", "extended caps label, +10%", "density vs width"),
}

HIGHLIGHT = {
    "gig": "scale jump — the name at ≥2.5× the next element",
    "festival": "scale jump — the name at ≥2.5× the next element",
    "luxury": "isolation + accent colour on the hero only",
    "perfume": "isolation + accent colour on the hero only",
    "product": "specular line + contact shadow, accent on the hero only",
    "food": "warm specular on the hero + one cool counterweight",
    "app": "one accent colour on the single primary action",
    "ui": "one accent colour on the single primary action",
    "editorial": "weight contrast — the deck at maximum density",
    "book": "scale jump on the title, ornament as confirmation only",
    "restaurant": "warm specular on the hero + one cool counterweight",
    "brutalist": "scale jump — one word at maximum size, everything else small",
    "swiss": "scale jump + one accent value on the single key figure",
}

NEG_TAIL = ("no text of any kind beyond the listed strings, including signage, labels, numbers, "
            "stamps and watermark")
NEG_BY_BUCKET = {
    "medium": ["no third ink", "no gradient mesh", "no glossy mockup frame"],
    "light": ["no lens flare", "no double rim light", "no volumetric fog"],
    "product": ["no steam", "no hands", "no gloss floor", "no second product"],
    "format": ["no invented tagline", "no badge or seal unless listed", "no drop shadow on type"],
    "mood": ["no glow", "no arrow stickers", "no emoji"],
}


def tokens(text):
    return [t for t in re.split(r"[^a-z0-9\u20b9\-]+", text.lower()) if t and t not in STOP]


def extract(prompt):
    tk = tokens(prompt)
    out = {b: [] for b in BUCKETS}
    unclaimed = []
    for t in tk:
        hit = False
        for b, words in BUCKETS.items():
            if t in words.split() and t not in out[b]:
                out[b].append(t); hit = True
        if not hit:
            unclaimed.append(t)
    out["subject"] += [u for u in unclaimed if len(u) > 2]
    return out


def enrich(kw):
    if kw in ENRICH:
        return ENRICH[kw]
    for k, v in ENRICH.items():
        if k.strip() and k in kw:
            return v
    return None


def budget_rows():
    rows, inside = [], False
    for line in BUDGET.read_text().splitlines():
        if line.startswith("## 3 · Element vocabulary"):
            inside = True; continue
        if inside and line.startswith("## "):
            break
        if inside and line.startswith("| **"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            label = cells[0].strip("* ")
            rows.append({"label": label, "words": set(tokens(label)),
                         "hero": cells[1].split(","), "elements": cells[2].split(","),
                         "furniture": cells[3].split(","), "flaw": cells[4].split(",")})
    return rows


def match_topic(keys, prompt):
    tk = set(tokens(prompt)) | set(sum(keys.values(), []))
    rows = budget_rows()
    extra = {"product photo": "soap bottle kettle tea coffee jar candle cream cosmetic oil",
             "food": "cake bread pizza burger puri chaat sweets",
             "print poster (riso / offset / deco / ukiyo-e / brutalist)": "poster print gig flyer",
             "ads (hero / price / UGC / comparison / OOH / perfume / sneaker / app)": "ad app ui landing offer",
             "album / book cover": "album cover book",
             "portrait / documentary": "portrait face person people worker"}
    best, score = None, -1
    for r in rows:
        s = sum(2 if w in keys["subject"] else 1 for w in (r["words"] & tk))
        s += sum(1 for w in r["words"] if w + "s" in tk)
        s += 2 * len(set(extra.get(r["label"], "").split()) & (tk | set(tokens(prompt))))
        if s > score:
            best, score = r, s
    if score <= 0:                                  # no lexical signal — go by genre
        g = pick_genre(keys, prompt)
        want = {"product": "product photo", "food": "food", "gig": "print poster (riso / offset / deco / ukiyo-e / brutalist)",
                "festival": "print poster (riso / offset / deco / ukiyo-e / brutalist)",
                "app": "ads (hero / price / UGC / comparison / OOH / perfume / sneaker / app)",
                "editorial": "album / book cover"}.get(g, "product photo")
        for r in rows:
            if r["label"].startswith(want.split(" (")[0]):
                return r, 0
    return best, score


def pick_register(keys, prompt, forced=None):
    if forced:
        return forced
    p = prompt.lower()
    if any(w in p for w in ("minimal", "simple", "clean", "blank")):
        return "sparse"
    if any(w in p for w in ("rich", "maximal", "detailed", "detailed world", "busy", "layered")):
        return "rich"
    fmt = " ".join(keys["format"])
    return {"poster": "rich", "ad": "rich", "menu": "rich", "packaging": "rich",
            "album": "editorial", "book": "editorial", "editorial": "editorial",
            "screenshot": "sparse", "icon": "sparse"}.get(fmt.split()[0] if fmt else "", "editorial")


COUNT = {"sparse": (3, 5), "editorial": (6, 9), "rich": (10, 16), "maximal": (17, 30)}


FORMAT_GENRE = {"ad": "product", "advert": "product", "advertisement": "product", "billboard": "product",
    "packaging": "product", "pack": "product", "label": "product", "poster": "editorial",
    "album": "editorial", "book": "editorial", "cover": "editorial", "editorial": "editorial",
    "spread": "editorial", "storyboard": "editorial", "comic": "editorial", "infographic": "editorial",
    "menu": "food", "screenshot": "app", "ui": "app", "app": "app", "landing": "app", "icon": "app"}
MUSIC = {"jazz", "gig", "concert", "festival", "band", "tour", "gigposter"}


def pick_genre(keys, prompt):
    words = set(tokens(prompt))
    if words & MUSIC:
        return "gig" if "festival" not in words else "festival"
    for g in ("perfume", "luxury", "restaurant", "food", "brutalist", "swiss", "product"):
        if g in words:
            return g
    for f in keys["format"]:
        if f in FORMAT_GENRE:
            return FORMAT_GENRE[f]
    return "editorial"


def strings_ledger(prompt):
    quoted = re.findall(r'"([^"]+)"', prompt)
    return quoted


def build(prompt, register=None):
    keys = extract(prompt)
    topic, score = match_topic(keys, prompt)
    reg = pick_register(keys, prompt, register)
    lo, hi = COUNT[reg]
    n = hi if reg in ("rich", "maximal") else lo + 1
    elems = [e.strip() for e in topic["elements"] if e.strip()][:n]
    short = max(0, n - len(elems))
    gens = pick_genre(keys, prompt)
    cno, disp, deck, label, axis = COMBOS.get(gens, COMBOS["product"])
    hl = HIGHLIGHT.get(gens, HIGHLIGHT["editorial"])
    seen_kw, mods = set(), []
    for k in sum(keys.values(), []):
        m = enrich(k)
        if m and m not in seen_kw:
            seen_kw.add(m); mods.append((k, m))
    negs = []
    for b in ("medium", "light", "product", "format", "mood"):
        if keys.get(b):
            negs += NEG_BY_BUCKET.get(b, [])
    seen = set()
    negs = [x for x in negs if not (x in seen or seen.add(x))]
    return {"prompt": prompt, "keywords": keys, "topic": topic["label"], "topic_score": score,
            "register": reg, "elements": elems, "furniture": [f.strip() for f in topic["furniture"]][:3],
            "flaw": topic["flaw"][0].strip(), "modifications": mods, "genre": gens,
            "combo": cno, "display": disp, "deck": deck, "label": label, "axis": axis, "highlight": hl, "strings": strings_ledger(prompt),
            "negatives": negs, "count": n, "short": short}


def load_index():
    if not INDEX.exists():
        return []
    return json.loads(INDEX.read_text())


def find_refs(b, library=None, n=3):
    idx = load_index()
    if library:
        idx = [r for r in idx if str(r["path"]).startswith(str(Path(library).resolve()))]
    terms = set(sum(b["keywords"].values(), [])) | set(tokens(b["topic"]))
    scored = []
    for r in idx:
        tags = set(r.get("tags", []))
        s = len(tags & terms)
        if s:
            scored.append((s, r["path"], sorted(tags & terms)))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return scored[:n]


def render(b, refs):
    k = b["keywords"]
    L = []
    L.append(f"# brief — {b['topic']}  ({b['register']}, {b['count']} elements)")
    L.append("")
    L.append("## keywords, kept")
    for bucket, words in k.items():
        if words:
            L.append(f"- **{bucket}**: {', '.join(words)}")
    L.append("")
    L.append("## keywords, modified")
    for kw, m in b["modifications"] or [("—", "nothing to modify; every term was already concrete")]:
        L.append(f"- `{kw}` → {m}")
    L.append("")
    L.append(f"## register: **{b['register']}** — buy {b['count']} elements, one hero at 35–55%")
    # deliberately unnumbered: numerals inside a prompt get printed as content
    for e in b["elements"]:
        L.append(f"— {e}")
    L.append(f"furniture: {', '.join(b['furniture'])}")
    L.append(f"one honest imperfection: {b['flaw']}")
    if b.get("short"):
        L.append(f"vocabulary gave {len(b['elements'])}; fill the remaining {b['short']} with **material, texture, "
                 f"shadow or furniture** — never with copy.")
    L.append("")
    L.append(f"## type combo #{b['combo']} — {b['axis']}  (never one family unless you can defend it)")
    L.append(f"- display: {b['display']}")
    L.append(f"- deck: {b['deck']}")
    L.append(f"- label: {b['label']}")
    L.append("- roles must differ in family AND weight AND case — if two roles look like one face at two sizes, the combo has collapsed")
    L.append(f"## highlight: **{b['highlight']}** — one primary, at most two secondary, nothing else")
    L.append("")
    L.append(f"## strings ({len(b['strings'])})")
    L.append(", ".join(f'"{s}"' for s in b["strings"]) or "none — quote any string before it may be rendered")
    L.append("")
    L.append("## negatives")
    for x in b["negatives"]:
        L.append(f"- {x}")
    L.append("- no numerals, no callout badges, no reference marks or numbering of any kind")
    L.append(f"- {NEG_TAIL}")
    L.append("")
    L.append(f"## closing line\nDetail budget: the {b['count']} elements listed above, nothing else added.")
    if refs:
        L.append("")
        L.append(f"## reference images ({len(refs)}) — pass these as conditioning")
        for s, p, shared in refs:
            L.append(f"- {p}  ·  matched: {', '.join(shared)}")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", nargs="+")
    ap.add_argument("--register", choices=["sparse", "editorial", "rich", "maximal"])
    ap.add_argument("--refs", type=int, default=3)
    ap.add_argument("--library", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    prompt = " ".join(a.prompt)
    b = build(prompt, a.register)
    refs = find_refs(b, a.library, a.refs)
    if a.json:
        b["refs"] = [{"score": s, "path": p, "matched": m} for s, p, m in refs]
        print(json.dumps(b, indent=2)); return
    print(render(b, refs))


if __name__ == "__main__":
    main()
