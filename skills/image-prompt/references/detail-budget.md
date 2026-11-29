# Detail budget — how many elements, and which ones

The failure this file exists to prevent: a technically correct image with nothing in it.
A short prompt fills the frame from the model's prior (glossy stock photography). A prompt with
eighteen prohibitions and six named things fills it with six things. Both are wrong when the brief
wanted *rich*.

**Detail is not prompt length. It is the number of things left in the frame.**

---

## 1 · The density dial — declare one, before writing

Say the register out loud in the delivery note. Never default to `sparse` because it feels safer;
never default to `maximal` because it feels impressive.

| register | elements | looks like | costs | earns its place when |
|---|---|---|---|---|
| **sparse** | 3–5 | one carrier, one light, two strings | nothing to look at on second view | specimen plate, album cover, luxury restraint, museum label, typographic ad |
| **editorial** | 6–9 | carrier + 2–3 props + furniture | needs one more pass for a poster wall | magazine spread, book cover, festival identity, B2B ad |
| **rich** | 10–16 | props, texture, secondary subjects, ornament | risks clutter, needs hierarchy discipline | product ads, posters with shelf presence, food, fashion, packaging, character sheets |
| **maximal** | 17–30 | layered world, many objects, dense furniture | hard to read, easy to lose the hero | gig posters, travel WHA, maximalist packaging, game HUD, sticker sheets, maps |

**The spacing rule.** Whatever the count, only **one** element may be the hero — 35–55% of frame.
The second element at 15–25%. Everything else ≤10%. Richness is not a democracy; it is one king and
a busy court.

**The legality rule.** `sparse` requires a written reason (*"sparse because it must print one-ink on
newsprint"*). No reason, no sparse.

---

## 2 · The budget line

End every prompt with one line that closes the frame:

> *Detail budget: the 14 elements listed above, nothing else added.*

That sentence does two jobs: it tells the model the list is complete, and it tells you, later, whether
the render added something you did not ask for.

**Never number the list.** Measured failure: a 16-element budget written as `(1) … (16)` came back as a
poster with **sixteen brown numbered badges printed on it** — the numerals were read as content, not as
structure. Write the elements as an unnumbered run of clauses, and add `no numerals, no callout badges,
no reference marks` to the negatives whenever the budget is long.

---

## 3 · Element vocabulary — what to actually put in the frame, per topic

Take **4–6** from each column, scale by the dial. These are ingredients, not a script — pick the ones
that belong to this brief's story.

| topic | subject / hero detail | secondary elements (the ones the model won't invent for you) | typographic furniture | honest imperfection |
|---|---|---|---|---|
| **anime / cel** | uniform cut and wear, wet hair strands, eye highlight shape, sock fold | shelter timetable, dropped umbrella, satchel with a strap, puddle reflections, vending machine glow, bicycle | stop name plate, route number, small timetable type | chipped paint on a frame, a crease in the poster behind |
| **portrait / documentary** | pores, stubble direction, collar wear, hand veins, ear detail | the tool of the trade in hand, name badge, thermos, folded newspaper, wall calendar, chipped tile | signage in the environment only | a loose thread, a plaster on a knuckle, hair out of place |
| **fantasy / epic** | scale skin plates, membrane wear, claw beds, breath plume | offerings, faded flags, rusted bell, broken columns, goat, bones, votive bowls, moss seams | an inscription plaque, a carved date | lichen on stone, a repaired arch, one dead tree |
| **cinematic still** | rim light on one edge, fabric weight, hand pose | projector, film reels, ash tray, chairs, curtain, cables, floor specular, EXIT glow | screen type, one end title | dust in the beam, gate weave blur, a scuff on the floor |
| **3D render** | subsurface, fibre, wet line, contact shadow | crumbs, leaf, hair, water ring, dust motes, second small object, surface cracks | none | one failed fold, one bubble, one scratch |
| **fashion editorial** | garment construction: seam, topstitch, cuff roll, drape, wet cling | wall texture, shutter, drain, wet hem, jewellery-free wrist, shadow of a cable | look number, brand tiny at the hem | a crease, a rain spot, a loose button thread |
| **landscape** | foreground texture, mid-ground rule, atmospheric layers | prop root, reed cluster, silt cracks, distant birds, tide line, abandoned net, one stone | none | a leaning tree, a plastic fragment, uneven horizon |
| **architecture** | joint lines, material grain, shadow geometry, scale figure | furniture, lamps, planting, signage without words, tools, pigeon, cable runs | exhibition label, room number | a repaired crack, an off-module tile, a scuff on stone |
| **logo / brand sheet** | construction grid, stroke weight, negative-space move | second tiny application, paper texture, ink impression, punch hole, stamp | wordmark, descriptor, size caption | heavier ink on one corner, slight register |
| **pets** | coat pattern, eye moisture, nose texture, paw pads | collar, leash, bowl, dust, kerb paint, one burr, shadow of a pole | none | a scar, cloudy eye, bald patch, drool thread |
| **historical** | period-correct tool, clothing seams, lamp soot | glass jars, ledgers, ink well, telegraph tape, bottles, period chair, wall cracks | one plated document | foxing, plate grain, corner vignette |
| **product photo** | material behaviour, machining marks, edge highlight, contact shadow | stone slab, dust, crumbs, tools, swatch of raw material, second angle in a mirror | tiny label if supplied | fingerprint, dent, scale ring, chipped corner |
| **tattoo / flash** | line weight, flat colour offset, dot shading | six designs in one sheet, guidelines, inked rules, coffee ring, tape shadow | hand-lettered design names | pencil guideline, ink bleed, smudge |
| **game HUD** | viewport composition, fog layers, scale cues | portrait, bars, minimap, item slots, prompts, quest text, damage vignette | HUD strings only | scratched icon, half-loaded marker |
| **meme / screenshot** | UI chrome, status bar, bubble tails, timestamps | emotion via emptiness, one smudge, one half-tick, battery icon | three messages max | smudged screen corner, misaligned tick |
| **food** | crumb structure, oil sheen, steam behaviour, bite mark | plate rim, napkin fold, spoon, spill, chili, coriander, glass of water, stall tarp | price card, menu strip | a cracked puri, a stain, a bent spoon |
| **dark fantasy** | light source logic, salt crust, glass crazing | lamp housing, rails, chains, old tools, wet stone, shapes almost-people | one brass plate | hairline crack, salt bloom, rust |
| **minimal illustration** | one contour, one accent shape, field ratio | nothing — this register is the exception | none | one thicker stroke |
| **3D type** | letterform construction, carve depth, wall shadows | plinth, scattered grains, chisel, dust, second fragment | the word only | chipped corner, grain stuck in a stroke |
| **print poster (riso / offset / deco / ukiyo-e / brutalist)** | ink behaviour, halftone angle, register, paper fibre | torn block, stamp, tape, perforation, overprint patch, second-hand mark, border rule, ornament | 3 strings + credit line | misregistration, smudge, roller streak, foxing |
| **infographic** | data mark system, axis, leader lines | legend rows, ticks, key, source line, grid, one callout, marginal notes | headline, 3 figures, unit labels | one leader short, one dot off |
| **album / book cover** | material of the object: cloth, board, foil, laminate | deboss panel, spine edge, thread, catalogue number, dust speck, corner scuff | title, author/artist only | crease, foil scuff, delamination |
| **ads (hero / price / UGC / comparison / OOH / perfume / sneaker / app)** | product behaviour, one light, one shadow | props that prove use (per price tier of the product!), price card, packaging, receipt, phone, hand, cloth | claim-lite copy, CTA, legal line if earned | fingerprint, dent, real clutter, a stain |
| **character sheet** | six panels: front, ¾, profile, back, hands, props | construction lines, annotations, height marks, prop variants, colour chips (only if asked) | two captions max | pencil line, patch on the coat, uneven stitch |
| **storyboard / comic / spread** | panel rhythm, gutters, balloon shape, folio | arrows, coffee ring, margin notes, registration marks, drop cap, pull quote rule | captions, one balloon, folio | mis-inked tail, misregistered spot colour |
| **packaging / sticker / icon / map** | die lines, kiss-cuts, grid, projection | fold creases, worn edges, barcode (no numbers), guide squares, compass rose, legend | 4–7 strings max | off-centre die-cut, lifting vinyl, coffee stain on a fold |

---

## 4 · Filling the budget without breaking the Floor

Richness never buys: invented strings, invented numbers, unproven claims, real trademarks, or a
second hero. If the budget needs three more elements and the brief has no facts for them, add
**material, texture, shadow and furniture** — not copy.

Order of operations, every time:

1. **register** (dial) → 2. **hero** (one) → 3. **list the elements** (from the table) →
4. **strings** (count them, spell them) → 5. **negatives** (only after the list is full) →
6. **budget line** (close the frame).

Spend on texture before you spend on objects; spend on objects before you spend on words.
