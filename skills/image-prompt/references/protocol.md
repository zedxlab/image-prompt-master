<!-- Merged protocol: the 6-gate spine (JacksonTai2007, MIT) + the 9-block expansion
     (veryCoolTimo, MIT). This is the structural core the master SKILL.md references. -->

# The protocol — 6 gates in strict order, expanded by 9 blocks

Two proven systems, fused:

- **6 gates** (order discipline): *Intent → Subject → Composition → Text → Style → Constraints.*
  The rule that matters: **structure before style**. Poster mush is almost always a prompt that
  reached for adjectives before it pinned a skeleton.
- **9 blocks** (design-artifact density): concept · canvas · zones · subject · typography ·
  palette · font role map · mood · finish. This is how you make a *designed* artifact, not just
  a described picture.

Use the 6 gates as the pipeline; expand gates 3 and 5 into the design blocks for posters, UI,
infographics, logos and editorial work.

| Gate | What must be decided here | Expands into |
|---|---|---|
| **1 Intent** | What artifact is this, and what is it for? ("an A2 riso poster for a print fair", "an iOS feed screen for a running app"). Sets global mode and polish level. First sentence. | concept line |
| **2 Subject** | The hero, **decomposed into observable attributes** — never "beautiful", always "almond eyes, high bridge, natural full brows, silk blouse". Materials named. | subject detail |
| **3 Composition** | Aspect ratio, layout pattern, named zones with position + size %, module/panel counts, camera angle + lens, focal hierarchy. | canvas · zones · camera |
| **4 Text** | Every string **verbatim in quotes**, with a role (headline / subhead / label / body), a font reference, colour hex, placement, and a spelling lock. | typography · font role map |
| **5 Style** | Medium/technique, palette as hex mapped to elements, lighting, texture, finish, mood cluster, authority tag. | palette · mood · finish |
| **6 Constraints** | The negatives that kill this artifact's specific failure modes + IP safety + "no extra text". Load-bearing, not polish. | constraints |

---

## Tiers — what never ships, what you may overrule, what never blocks

Eleven flat rules all feel equally important, so none of them get enforced. Three tiers fix that.
When you overrule a Reflex gate, say so in one line of the delivery note. Silent overrides are how
a prompt becomes the internet's average.

**Floor — never ship past it. A violation is a re-do, not a note.**
- a quoted string missing, misspelled, or doubled in the render
- subject cropped at a frame edge the brief never asked to crop
- hex role collision — two elements handed the same "accent" job
- an invented fact: a claim, price, date, logo or statistic the brief never gave
- a real trademark or real person's likeness the user didn't supply
- type below 2.5% of the frame's height (unreadable at thumbnail)
- the affect inverted — a "cute" brief delivered cold (see `escalation.md` §6b)

**Reflex — the model's default. Overrule it only with a stated reason, in writing.**
- centred hero, symmetric margins
- three or more fonts
- a vignette or glow added to "create depth"
- full-frame subject, zero negative space
- a gradient ground the brief never asked for
- every headline word big, bold, shouting

Override is legal: *"centred — this brief is a memorial; asymmetry would read as a joke."*
Unstated default is not.

**Finish — craft detail. Chase it, it never blocks a ship.**
- dot gain, halftone screen angle, paper fibre direction
- hairline weights, trapping, 1 mm registration offset
- one honest imperfection — a scuff, a fold, a dust speck
- letter-spacing on a single word, optical margin alignment
- grain structure that matches the ISO the prompt claims

**Gate order is diagnostic too.** When something comes out wrong, fix in gate order 1→6 (see
`troubleshooting.md`), because earlier gates gate later ones.

---

## Photoreal / game variant (replaces gates 3–5)

- **SCENE** — place, era, weather, ground detail, atmosphere.
- **SUBJECT(S)** — anatomy, wardrobe, micro-detail, pose, interaction with props.
- **ACTION** — the frozen beat; use a verb ("the seal is cracking", "arrow just left the string").
- **LIGHTING** — source, colour temperature (6500K), GI, tone mapping (ACES filmic), what to avoid
  (no bloom / no god rays / no lens flare).
- **CAMERA** — angle, framing (anamorphic 2.39:1), focal length, aperture, bokeh.
- **HUD** (games only) — corner-by-corner: portrait + health/stamina, boss bar, minimap, item
  slots, button prompts, quest text.
- **TECHNICAL** — engine tags (UE 5.3, Lumen GI, Nanite, path-traced), resolution, grain,
  chromatic aberration, fidelity references.

---

## Consistency & series

- **Text-only consistency yields *similar*, not *identical*.** For a hard identity lock, generate
  one hero frame, then feed that file back as an **input image** on every later pass —
  "using this exact face/person, generate …". That is the ceiling.
- State the **consistency contract before the sequence**: "same character — identical face,
  outfit, proportions, hairstyle" written above the panel list, never after.
- Grids/sheets: pin **N×M count, equal panels, numbering, per-panel structure** (title / figure /
  caption). Lock the count or you get a collage.
- For a set of separate images, say explicitly "N separate standalone images, one per scene, not a
  grid/collage/contact sheet" — otherwise models pack them into one frame.
- Repeat the contract verbatim on every iteration.

---

## Prose vs JSON

Same content; JSON just makes the gates explicit keys and forces completeness.

- **Prose** — default for one-off human-directed work. Readable, easy to hand-tweak.
- **JSON** — for template systems, batches, and pipelines; use `{placeholders}` for swappables.
  Every category's JSON form is in `templates.md`.
- **Caveat:** text-eager models sometimes paint JSON key names into the image. Keep a "no stray
  labels/keys rendered" constraint; if it persists, convert that run to prose.

---

## Negatives — write the ones that matter

Short and targeted, driven by the artifact's real failure modes. Too many negatives dominate the
prompt and flatten it.

| Artifact | Load-bearing negatives |
|---|---|
| Poster | single finished poster only (no moodboard/grid/mockup sheet); no invented extra text; no cluttered collage |
| Typographic poster | no generic word-art, no glossy 3D lettering, no random icons, no misspelling |
| Infographic | cap module count, no overflowing paragraphs, no gibberish labels |
| UI | no gibberish text, no broken alignment, no lorem unless asked, "authentic screenshot, not concept art" |
| Product | max 1–2 promo lines, no cluttered overlays, no cheap flat light |
| Logo | one idea only (not an illustration), scalable vector look, pure white/transparent bg, no gradients unless asked |
| Photoreal | no plastic skin, no over-smoothing, no watermark, no text, no cinematic grade unless asked |
| Historical | no modern elements/anachronisms, one era only |
| Illustration | hold the named technique; no default plastic AI render |
| Print/riso/riso-silkscreen | flat ink logic only — the named inks plus paper, no digital gradients |

Always, on every artifact: **original design, no real logos/trademarks/watermarks; brand-like
glyphs "generic, not resembling any real brand"**; render each quoted string exactly once.

---

## Router — request → template → recipe

Two numbering systems coexist on purpose: **templates (broad artifact type)** and **recipes
(specific, opinionated scenes)**. Prefer a recipe when the request names a *specific* scene; fall
back to the template when it's a generic type. Pull at most 2–3 references per prompt.

| Archetype | Also covers (9-block naming) | Template | Recipes |
|---|---|---|---|
| **A UI & screens** | UI mockup | `templates.md` §1 | 13 named-game · 14 full app · 15 live-stream · 16 social-feed · 17 design system |
| **B Infographic & data** | infographic | §2 | 21 museum-catalog · 22 exploded · 23 process-journey · 24 relationship map |
| **C Poster & layout** | poster | §3 (3a generic, 3b typographic, 3c Apple-keynote hero) | 6 city-silhouette · 7 silhouette-world · 8 vintage screen-print · 9 surface type · 25 text-hierarchy · 26 mascot collab |
| **D Product & e-commerce** | product ad | §4 | 25 text-hierarchy product |
| **E Brand & logo** | logo | §5 | 26 mascot collab |
| **F Architecture & space** | — | §6 | — |
| **G Photoreal people** | photoreal scene | §7 | 1 film-stock portrait · 2 amateur snapshot · 3 mirror selfie · 4 consistency grid · 5 documentary street |
| **H Illustration & art** | illustration | §8 | 10 double-exposure ink · 11 watercolor editorial · 12 surreal scale · 28 watercolor map |
| **I Character & concept** | illustration (character) | §9 | 18 reference sheet · 19 expression grid · 20 VN intro |
| **J Narrative scene** | — | §10 | 12 · 20 |
| **K Historical & oriental** | — | §11 | 27 ancient scroll · 28 map |
| **L Document & publication** | editorial | §12 | 29 labeled grid |
| **M General / custom** | — | §13 | — |

**Hybrids are normal** — route to both and merge: game-UI mockup = A + recipe 13; typographic
product poster = C + D; VN expression grid = I + J.

Nothing matches? Default to **Poster** (richest layout) and say so in the assumptions line.
