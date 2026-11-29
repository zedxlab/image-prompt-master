# Type system — combos, not a font

**The law: every image commits to a type combo — two or three families filling named roles, with a contrast axis
you can point at.** One family across the whole artefact is a decision that needs a written reason; it is never
the default. "One grotesque, weights only" is what a wireframe does, not what a poster does.

---

## 1 · Roles, not fonts

Five roles. Fill at least three on any artifact that carries words.

| role | job | typical size | tracking | case |
|---|---|---|---|---|
| **display** | the one idea, read at 3 m | 8–34% of frame height | −2 to −3.5% | caps or sentence |
| **deck** | the sentence under the idea | 2.5–4% | 0 to −0.5% | sentence |
| **body / detail** | facts, prices, hours, specs | 1.2–2% | 0 | sentence or caps |
| **label** | the small print of the machine: units, dates, folios | 0.9–1.5% | +10 to +18% | caps |
| **accent** | one word, one figure, one numeral — never a paragraph | 1.5–8% | varies | italic, script or contrast weight |

**The contrast test.** Any two roles may not share family *and* weight *and* case. If two roles look like the
same type at two sizes, the combo has collapsed — that is the "AI look" in typography.

---

## 2 · Twelve combos, what each one buys

Pick one from this table, name it in the delivery note, then write it into the prompt.

| # | combo | axis | signals | use for |
|---|---|---|---|---|
| 1 | **Didone display × neutral grotesque** | serif↔sans, hairline↔uniform | expense, patience | perfume, jewellery, hotel |
| 2 | **Ultra-condensed grotesque × monospace label** | width↔width, rhythm | urgency, machinery, print | gig & festival posters |
| 3 | **Heavy slab × grotesque body × mono numerals** | slab↔sans | appetite, honesty, labour | food, menus, breweries |
| 4 | **Transitional serif × small-caps serif** (two cuts of one family, two cases) | case↔case, size | editor's hand | literary covers, essays |
| 5 | **Hairline serif display × typewriter mono** | serif↔mono, weight | archive, evidence | reportage, documentary |
| 6 | **Black grotesque × extended grotesque** | density↔width | noise, protest, volume | brutalist posters, music |
| 7 | **Geometric sans × slab label** | shape↔shape | system, modernity | product, tech packaging |
| 8 | **Humanist sans × old-style serif** | human↔human | calm authority | institutions, museums, health |
| 9 | **High-contrast serif × uppercase mono with wide tracking** | serif↔mono, tracking | engineered luxury | watches, audio, tools |
| 10 | **Hand-lettered display × grotesque body** | hand↔machine | craft, a person made this | bakeries, craft, local retail |
| 11 | **Display grotesque × serif italic accent** | roman↔italic | a voice interrupting itself | editorial ads, fashion |
| 12 | **Sans display × mono data × serif pull-quote** (three families) | three axes at once | dense, considered, print | broadsheets, long-form ads, infographics |

**Rules that hold across all twelve**

- Three families is the ceiling. A fourth is not a combo, it is a collage.
- Never pair two faces from the same sub-family (two Didones, two monos, two condensed grotesques) — that is one
  family wearing a hat.
- The accent role is **one string**, never a line of copy. A script line under every headline is a tell.
- Numerals: tabular in any column, lining in prices, never old-style numerals in a price or a date.
- Two of the three roles may be related; the third must be **foreign** — that foreignness is the design.

---

## 3 · Where the combo lives in the frame

Assign a role to every text zone before writing the prompt. Example, a gig poster:

| zone | role | family | size | tracking |
|---|---|---|---|---|
| act name, upper left | display | condensed grotesque | 13% | −3% |
| date + venue | label | mono | 2% | +14% |
| door time, bottom right | label | mono | 1.3% | +14% |
| credit line | body | grotesque | 1.1% | 0 |

Example, a menu card:

| zone | role | family | size | tracking |
|---|---|---|---|---|
| stall name | display | heavy slab | 7.5% | −2% |
| item names | body | grotesque | 2.4% | 0 |
| prices | accent | mono, tabular | 2.8% | +4% |
| address line | label | grotesque caps | 1.2% | +12% |

---

## 4 · Hierarchy and the highlight

The highlight ladder (`## 5`) still picks what the eye hits first. Type amplifies it, never competes with it:
a scale jump of **≥2.5×** between display and deck, one alignment axis per artifact, and the accent role placed
**once**. No outline-plus-fill on one word, no gradient inside a letterform, no shadow on type.

---

## 5 · The highlight ladder — one primary, at most two secondary

1. **Scale jump** — hero at ≥2.5× the next element. Strongest, works at thumbnail size.
2. **Colour role** — the accent appears only on the hero; twice and it stops being a highlight.
3. **Isolation** — negative space drawn as a ring, 2× the hero's margins.
4. **Weight contrast** — one element at maximum density, everything falling away.
5. **A rule or a box** — confirms a highlight, never creates one.
6. **Spot finish** — foil, varnish, gloss on matte. Print-true mockups only.

**Banned combinations:** glow + badge + arrow + underline on one element · two accents competing · a highlight on
more than one element · a highlight on an unproven claim · a hero at the crossing of two centred axes.

**The 1-second test.** Blur the image mentally. If you cannot name the single hero shape, the ladder was not applied.

---

## 6 · When one family is allowed

Only with a written reason, and only with the full ladder inside that family: weight, case, size, tracking, and
colour — all five used deliberately.

| allowed | reason |
|---|---|
| UI / app screens | a second family in a UI is a bug; weight + case must carry the hierarchy |
| specimens and technical sheets | the grid is the design; type stays neutral |
| a one-word poster | there is nothing to contrast with — but then the word must be the artwork |

Everything else: **combo, or say why not.**

---

## 7 · Order of decisions (supersedes the old two-family rule)

1. **register** (detail budget) → 2. **hero** → 3. **highlight technique** → 4. **combo, by number from §2**
→ 5. **role map** (§3): which zone takes which role, size and tracking → 6. **elements** from the topic vocabulary
→ 7. **strings**, quoted once each → 8. **negatives**.

If the prompt does not name a combo number, two families by name, and a tracking per role, the model chooses — and it
will choose one tracked-caps eyebrow, one coloured word, and one font for everything.

---

## 8 · Tracking by size — bigger type, tighter

| size | tracking |
|---|---|
| display, > 8% of frame height | −2% to −3.5% |
| deck | −0.5% to 0 |
| body | 0 |
| accents and prices | +2% to +6% |
| all caps, any size | +6% to +12% |
| small caps or mono label | +10% to +18% |

Measure 45–75 characters for any body copy. Tabular numerals in columns, lining numerals in prices, never old-style
in a price or a date. One alignment axis per artefact — ragged-right or centred, not both.
