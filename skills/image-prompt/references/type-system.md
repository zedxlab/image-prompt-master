# Type system and highlight ladder

Two rules that decide whether a correct image looks designed or looks like a placeholder with words on it.
Neither costs a token of extra prompting if you decide them before writing.

---

## 1 · Font system — two families, three sizes, one voice

**Never more than two type families.** Each gets a job, not a mood.

| job | what it must do | safe defaults by genre |
|---|---|---|
| **display** | carry the one big idea; seen at 3 m | condensed grotesque · Didone · ultra-condensed sans · hand-cut serif |
| **text** | be read at 40 cm | transitional serif · humanist sans · slab |
| **label** (optional) | be small without being cute | monospace · small caps of the text face |

| genre | display | text | why |
|---|---|---|---|
| gig / festival poster | ultra-condensed grotesque | monospace label | the name is the artwork; the details are data |
| luxury / cosmetic | Didone (high contrast) | neutral grotesque, wide tracking | contrast reads as expense |
| food / heritage | heavy slab or transitional serif | grotesque | weight reads as appetite, not elegance |
| editorial / book | the text face itself, larger | same family | one family is the mark of an editor |
| product / spec | neutral grotesque, medium | same, regular | the object is the hero, not the type |
| UI / app | one grotesque, weights only | same | a second family in a UI is a bug |
| brutalist / swiss | one grotesque, 2 weights, huge | same | structure is the texture |

**The size ladder.** Three visible sizes, ratio 1.5× (display → subhead → body), never 1.05×
(nobody can see a hierarchy that small) and never 6× (that is a second image).

**Tracking by size** — bigger type, tighter:

| size | tracking |
|---|---|
| display, > 8% of frame height | −2% to −3.5% |
| subhead | −0.5% to 0 |
| body | 0 |
| all caps, any size | +6% to +12% |
| small caps label | +12% to +18% |

**Hard rules.** Measure 45–75 characters for any body copy. Numerals tabular in tables, old-style never in
a price. One alignment axis per artefact — ragged-right or centred, not both. No artificial bold, no
outline-plus-fill on the same word, no drop shadow on type, no gradient inside a letterform.

---

## 2 · The highlight ladder — one primary, at most two secondary

Every image has exactly **one** thing the eye should hit first. In order of strength, use the
highest one available and stop:

1. **Scale jump** — the hero at ≥2.5× the next element. Strongest, free, works at thumbnail size.
2. **Colour role** — the accent colour appears *only* on the hero. The moment it appears twice it stops being a highlight.
3. **Isolation** — negative space drawn as a ring around the hero; 2× the hero's margins.
4. **Weight contrast** — one element at maximum weight or density, everything else falling away.
5. **A rule or a box** — a hairline, a plinth line, a frame. Weakest; use to *confirm* a highlight, never to create one.
6. **Spot finish** — foil, varnish, gloss on matte. Only in print-true mockups, only if the brief says print.

**Banned combinations** (each one is a tell that a machine made it):

- glow **and** badge **and** arrow **and** underline on the same element
- two accent colours competing for hero
- a highlight on more than one element per image
- a highlight that is also a claim ("best", "no.1") — highlighting an unproven claim is worse than hiding it
- a hero that sits at the crossing of two centred axes with symmetry on all four sides

**The 1-second test.** Blur the image mentally. If you cannot say which single shape is the hero, the
ladder was not applied.

---

## 3 · Order of decisions

1. **register** (detail budget) → 2. **hero** (what the ladder acts on) → 3. **highlight technique**
→ 4. **type families** (display + text, from the genre table) → 5. **size ladder and tracking**
→ 6. elements from the topic vocabulary → 7. strings → 8. negatives.

Type and highlight are decided **before** the prompt is written, and stated inside it. If the prompt does
not name a family, a tracking, and one highlight technique, the model chooses — and it will choose a
tracked-caps eyebrow over a heading, a coloured word inside a sentence, and a glow.
