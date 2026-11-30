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
IP_TAIL = ("no real logo, no trademark, no brand marks of any kind — including swoosh-like, three-stripe-like "
           "or monogram-like marks on the product itself")   # a rendered swoosh is a Floor violation, not a detail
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


PALETTES = {   # starting points, never defaults to keep — override with --palette
    "print":  ["#EDE4CE", "#12324C", "#E2452F", "#7A4436"],
    "luxury": ["#EFE3CC", "#1A1613", "#B08A3E", "#8C3A34", "#120F0C"],
    "food":   ["#A9603F", "#F0E6D2", "#23201C", "#7A4A22", "#3F5D3A"],
    "product":["#A87A3C", "#241F1C", "#E8C98C", "#6E6A63", "#C8B48C", "#14130F"],
    "ui":     ["#14161A", "#F5F1EA", "#E2531F", "#8A8F98", "#1D2025"],
    "editorial": ["#1B3A32", "#E9E2D2", "#A98A4A", "#5B6E63"],
}
RATIOS = {"poster": "3:4", "ad": "4:5", "cover": "2:3", "menu": "4:5", "packaging": "4:5",
          "app": "4:5", "ui": "4:5", "landing": "4:5", "screenshot": "4:5", "album": "3:4", "book": "2:3"}
# subject-level vocabulary: the generic topic row is not enough when the subject is known
SUBJECTS = {
    "sneaker": (["the shoe at 46% of frame height, toe angled 20 degrees off camera",
                 "midsole tooling marks and a glue line", "lace eyelets with real thread",
                 "a scuff on the toe box", "tread seen in raking light", "shoebox lid, open, tissue inside",
                 "a second shoe behind, softer", "shadow cast at 2× the shoe's height"],
                ["#E8E2D6", "#1B1B1D", "#D2461F", "#8A8F98", "#B9A98C", "#0E0E10"],
                ["ground", "ink", "accent (one use only)", "shell shadow", "midsole", "deepest shadow"]),
    "kettle": (["hammered body", "soot base", "cane binding", "dent under the spout", "lime-scale ring",
                "stone slab", "jute cloth", "loose tea leaves"],
               ["#A87A3C", "#241F1C", "#E8C98C", "#6E6A63", "#C8B48C", "#14130F"],
               ["brass", "soot", "specular edge", "stone", "cloth", "shadow"]),
    "attar": (["cut-glass bottle with a faceted shoulder", "brass collar", "torn muslin cap",
               "one dried petal", "brass funnel", "muslin strip", "ring where the bottle stood"],
              ["#EFE3CC", "#1A1613", "#B08A3E", "#8C3A34", "#120F0C"],
              ["board", "ink", "metal", "accent", "deepest shadow"]),
    "soap": (["soap bar with a pressed relief", "thumb dent in the bar", "crumbs", "drying rack",
              "kraft wrapper, torn", "one leaf", "water ring on the stone"],
             ["#E7DCC8", "#1E3B2F", "#C9622F", "#8A8F98", "#3F5D3A"],
             ["paper", "ink", "accent", "stone", "leaf"]),
    "coffee": (["cup at 40% of frame height", "crema surface", "saucer chip", "spoon", "spent grounds",
                "beans in a bowl", "steam-free", "table grain"],
               ["#E9DFCC", "#221B16", "#8A5A2B", "#5B6E63", "#C8B48C"],
               ["paper", "ink", "roast", "cool counterweight", "cloth"]),
    "book": (["cloth weave", "deboss panel", "foil title", "spine headband", "three threads",
              "corner scuff", "photo window"],
             ["#1B3A32", "#E9E2D2", "#A98A4A", "#5B6E63"],
             ["cloth", "type", "foil", "window"]),
    "burger": (["bun crown with sesame", "cheese melt over the patty", "griddle marks", "onion slice",
                "paper wrap creased", "grease on the paper", "basket weave"],
               ["#C98A3E", "#4A2418", "#E8C98C", "#3F5D3A", "#EFE7D6"],
               ["bun", "patty", "cheese", "green", "wrap"]),
    "phone": (["device at 30% of frame, corner-on", "screen off, one reflection band", "port with lint",
               "button travel line", "cable coil", "desk dust", "thumb smudge"],
              ["#16181C", "#F2EDE2", "#2E6B72", "#8A8F98", "#0C0D0F"],
              ["body", "type", "accent", "secondary", "shadow"]),
    "candle": (["wax shoulder with a pour line", "wick with a burnt tip", "glass crazing", "wax pool rim",
                "matchstick", "label edge lifting", "dust in the light"],
               ["#EFE6D2", "#241F1C", "#C9622F", "#B08A3E", "#14130F"],
               ["wax", "ink", "flame accent", "brass", "shadow"]),
    "camera": (["body at 42% of frame", "leather grain", "lens barrel with a focus ring", "engraved marks",
                "strap lug wear", "dust on the prism", "shadow of the lens hood"],
               ["#1B1B1D", "#C8B48C", "#8A8F98", "#E8C98C", "#0E0E10"],
               ["body", "leather", "metal", "highlight", "shadow"]),
}
ROLES = {   # what each hex is FOR — a palette without jobs is a swatch strip
    "print":   ["stock", "ink", "accent (one use only)", "overprint where inks meet"],
    "luxury":  ["board", "ink", "metal", "accent", "deepest shadow"],
    "food":    ["hero material", "set surface", "ink", "caramel", "cool counterweight"],
    "product": ["hero material", "soot", "specular edge", "stone", "cloth", "shadow"],
    "ui":      ["background", "type", "single action", "secondary type", "card"],
    "editorial": ["substrate", "type", "foil or accent", "secondary fill"],
}
PALETTE_KEY = {"gig": "print", "festival": "print", "luxury": "luxury", "perfume": "luxury",
               "food": "food", "restaurant": "food", "product": "product", "app": "ui", "ui": "ui",
               "editorial": "editorial", "book": "editorial", "brutalist": "print", "swiss": "print"}


def compile_prompt(b, strings, ratio=None, palette=None):
    """Assemble a complete, lint-clean prompt from the brief. This is the fast lane."""
    subj = next((k for k in SUBJECTS if k in b["prompt"].lower()), None)
    if subj:
        b["subject_vocab"] = subj
        b["elements"] = SUBJECTS[subj][0]
    fmt = (b["keywords"]["format"] or ["image"])[0]
    ratio = ratio or RATIOS.get(fmt, "4:5")
    if palette:
        pal = palette
    elif subj:
        pal = SUBJECTS[subj][1]
    else:
        pal = PALETTES.get(PALETTE_KEY.get(b["genre"], "editorial"), PALETTES["editorial"])
    flat = any(w in fmt for w in ("poster", "card", "menu", "cover", "packaging", "label", "banner", "ad"))
    def keep(x):
        lx = x.lower()
        # never let unquoted copy furniture into a compiled prompt — that is how invented text appears
        return not any(k in lx for k in ("string", "credit line", "copy", "cta", "legal", "regular",
                                         "medium", "-1%", "caption"))
    clean = [e for e in b["elements"] if keep(e)]
    furn = [f for f in b["furniture"] if keep(f)]
    elements = "; ".join(clean) or "one hero object, one light, one shadow"
    L = []
    L.append(f"{b['topic']} — {fmt}, {ratio}, flat artwork filling the canvas."
             + (" No frame, no perspective, no mockup shadow." if flat else ""))
    roles = SUBJECTS[subj][2] if subj else ROLES.get(PALETTE_KEY.get(b["genre"], "editorial"), [])
    pairs = [f"{h} for the {roles[i]}" if i < len(roles) else h for i, h in enumerate(pal)]
    n = len(b["elements"]) + len(b["furniture"]) + 1
    L.append(f"Register {b['register']}, {n} elements (one hero at 35–55% of the frame). Palette with jobs: "
             + ", ".join(pairs) + " — no colour outside this list.")
    tail_furn = f"{'; '.join(furn)}; " if furn else ""
    L.append(f"The frame carries these elements and no others: {elements}; {tail_furn}"
             f"and one honest imperfection — {b['flaw']}.")
    L.append(f"Type combo #{b['combo']}, {b['axis']}: display {b['display']}; deck {b['deck']}; label {b['label']}. "
             f"Three sizes, one alignment axis, tracking tightening as size grows.")
    L.append(f"Highlight: {b['highlight']} — one primary, nothing else competes.")
    if strings:
        L.append("Exactly these strings, each appearing once, spelled exactly: "
                 + ", ".join(f'"{x}"' for x in strings) + ".")
    else:
        L.append("No text anywhere on the sheet: every string is typeset in post, so carry no glyph of any kind.")
    L.append(f"Detail budget: the {n} elements listed above, nothing else added.")
    L.append("Negatives: " + "; ".join(b["negatives"] + [NEG_TAIL]) + ".")
    return "\n\n".join(L)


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
    ap.add_argument("prompt", nargs="*", default=[])
    ap.add_argument("--register", choices=["sparse", "editorial", "rich", "maximal"])
    ap.add_argument("--refs", type=int, default=3)
    ap.add_argument("--library", default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--prompt", dest="fast", action="store_true", help="emit the finished prompt only (the fast lane)")
    ap.add_argument("--text", nargs="*", default=None, help="the exact strings to print, quoted once each")
    ap.add_argument("--ratio", default=None)
    ap.add_argument("--palette", nargs="*", default=None)
    ap.add_argument("--lint", action="store_true", help="run lint-prompt.py on the result")
    ap.add_argument("--batch", default=None, help="file with one brief per line; writes prompts to --out")
    ap.add_argument("--out", default="prompts.md")
    a = ap.parse_args()
    if a.batch:
        lines = [l.strip() for l in Path(a.batch).read_text().splitlines() if l.strip() and not l.startswith("#")]
        chunks = [f"## {i:02d} · {q}\n\n```\n{compile_prompt(build(q, a.register), a.text, a.ratio, a.palette)}\n```\n"
                  for i, q in enumerate(lines, 1)]
        Path(a.out).write_text(f"# compiled prompts ({len(lines)})\n\n" + "\n".join(chunks))
        print(f"{len(lines)} prompts -> {a.out}")
        return
    prompt = " ".join(a.prompt)
    b = build(prompt, a.register)
    refs = find_refs(b, a.library, a.refs)
    if a.json:
        b["refs"] = [{"score": s, "path": p, "matched": m} for s, p, m in refs]
        print(json.dumps(b, indent=2)); return
    if a.fast:
        prompt = compile_prompt(b, a.text, a.ratio, a.palette)
        print(prompt)
        if a.lint:
            import subprocess
            r = subprocess.run([sys.executable, str(ROOT / "scripts/lint-prompt.py"), "-"],
                               input=prompt, capture_output=True, text=True)
            verdict = next((l for l in r.stdout.splitlines() if "→" in l), "lint: no output")
            print("\n" + "-" * 60 + "\n" + verdict.strip())
        return
    print(render(b, refs))


if __name__ == "__main__":
    main()
