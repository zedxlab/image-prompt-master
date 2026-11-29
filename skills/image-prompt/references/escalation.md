# Escalation — turning "a coffee ad" into something a jury would argue about

Most prompts are not wrong. They are **ordinary**: correct subject, correct category, zero decisions.
The difference between an ordinary image and an extraordinary one is not adjectives, and it is not
resolution. It is the number of **deliberate, specific, irreversible choices** in the prompt.

This file is the engine. Run it every time a human gives you a plain prompt — especially a short one.

---

## 1 · The ordinariness detector

A prompt is ordinary if it has **three or more** of these:

| # | Tell | Example |
|---|---|---|
| 1 | Category named without a medium | "a 3D render of a bottle" |
| 2 | Light described by mood, not by source | "cinematic lighting", "beautiful light" |
| 3 | No composition skeleton | subject floats in "a nice background" |
| 4 | Colour named, not assigned | "colourful", "blue tones" |
| 5 | No scale reference | can't tell if the object is 2 cm or 2 m |
| 6 | No material behaviour | glass, metal, cloth all behave identically |
| 7 | Every element at equal weight | nothing is the hero |
| 8 | No imperfection | nothing is real, so nothing is believable |
| 9 | Style words borrowed, never observed | "premium", "award-winning", "viral" |
| 10 | Nothing at stake | no tension, no problem, no before/after |

Score it 0–10. **Score ≤4 → escalate.** 5–7 → escalate on the two weakest dimensions only. 8+ → build.

---

## 2 · The fifteen escalation moves

Each move is one line added to the prompt. Most prompts need **four to six** of them, chosen — not all
fifteen, which produces noise that the model averages back into mush.

**Specificity**
1. **Name the medium over the category.** "3D render" → "matte clay render, ambient occlusion only,
   visible thumb dents, no specular". Category is a shelf; medium is a technique.
2. **Give the count.** "some bottles" → "exactly five bottles in a row, the fourth turned label-out".
   Counts force layout decisions and kill the model's average arrangement.
3. **Give the measurement.** "big" → "4.4 m tall, filling 82% of the frame height". Scale anchors
   perspective, depth of field and shadow length at once.

**Truth**
4. **Swap the adjective for a physical fact.** "premium" → "0.4 mm nickel edge, hand-polished, one
   fingerprint near the collar". Premium is a conclusion; the fingerprint is evidence.
5. **State one imperfection.** A scratch, a drip, a dust line in a seam, a chipped corner. Perfection
   reads as CG; one flaw reads as real.
6. **Make the material behave.** "glass" → "refracting the ground plane, caustics under the base,
   contact shadow 2 px". Materials that don't behave are the #1 tell of AI imagery.

**Structure**
7. **Pick a skeleton from the taxonomy's 15** and name it. Centred axis, scale contrast, isolation,
   diagonal split. A named skeleton produces a designed image; an unnamed one produces a diagram.
8. **Assign zones with percentages.** "headline top 8–20%, product 24–62%, CTA 84–92%". This is the
   single highest-yield move in the whole file.
9. **Break the grid once, deliberately.** "the third column bleeds off the right edge". A single
   violation of a stated system is what makes design look authored instead of automated.

**Tension**
10. **Introduce one contrast pair.** Massive/tiny, saturated/dull, geometric/organic, cold/warm,
    ancient/modern, hand-made/machine-made. One pair, never three.
11. **Dramatise the problem.** Before/after, the mess, the drawer full of cables, the 9 attachments.
    Ad images get better when they show the pain, not the product alone.
12. **Put something in the way.** A hand, a blade of grass, a window frame, a shadow crossing the hero.
    Occlusion manufactures depth and narrative simultaneously.

**Type & colour**
13. **Write the copy, don't describe it.** A headline that carries one true fact beats "elegant
    typography" every time. Then lock it: quoted once, exact spelling, "no other words".
14. **Give every hex a job.** Ground / field / accent / type / signal. "A palette of five" is not a
    palette; five roles are.
15. **State the process.** Riso, letterpress, offset, foil, screenprint, uncoated stock. The process
    supplies grain, edge behaviour and ink density for free — and instantly de-generics the image.

---

## 3 · The six passes (the order matters)

Run them in this sequence; each pass only touches its own layer.

1. **Classify** — six questions from `taxonomy.md` §"The classification pass". Medium, movement,
   skeleton, type, colour, process. 45 seconds, out loud if needed.
2. **Specificity pass** — moves 1–3, 7–8. Turns vague nouns into counted, measured, placed objects.
3. **Truth pass** — moves 4–6. Materials, imperfection, physical fact.
4. **Tension pass** — moves 10–12. One contrast pair, one obstruction, the problem if it's an ad.
5. **Type & colour pass** — moves 13–14. Real copy, quoted; hexes with jobs.
6. **Discipline pass** — write the negatives, cut every adjective that isn't load-bearing, and check
   the prompt for its weakest sentence. If the weakest sentence is decoration, delete it.

A finished escalated prompt reads like a **brief to a studio**, not a wish. If you can hand it to two
different designers and get related work, it is specific enough.

---

## 4 · Three directions (offer them when the stake is high)

Never produce one escalated version of a real campaign; produce three with distinct risk profiles.
One paragraph each, then build the one the human points at, or build the boldest by default.

- **SAFE** — the brand's own language, executed at its best. Zero concept risk. Wins internal approval.
- **BOLD** — one strong device that reframes the product (scale weirdness, a material swap, type as
  image). This is the one that gets shared.
- **WEIRD** — one rule deliberately broken, on purpose, with reason (the poster is a receipt; the ad is
  a spec sheet; the product is 1% of the frame). High risk, high recall.

Give each a one-line "what could go wrong" so the human is choosing, not guessing.

---

## 5 · Worked escalations

**Input:** *"a coffee ad"* → ordinary (score 3/10)
> **Escalated (BOLD):** 4:5 ad. Medium: hyperreal 3D still-life + real photographic steam, ratio 70/30.
> Skeleton: isolation — object at lower-left third, 80% empty warm-grey field. Subject: a plain ceramic
> cup of black coffee, thick wall 6 mm, one hairline crack glazed over, the surface tension of the
> coffee catching a single highlight; steam frozen at 1/500 s as three visible ribbons. Light: one hard
> key at 30° from frame-left, 4300K, contact shadow 3 px, no fill on the right. Type: `Grown at 1,900 m.`
> upper-left in 9% condensed grotesk, ink; `Batch 14 · Chikmagalur` bottom-left in small mono. Palette:
> warm grey #E7E1D8, espresso #2A1B12, cream #F6F1E7, ink #14100D. Process cue: uncoated stock tooth,
> fine grain in the shadow only. Negatives: no beans scattered, no latte art, no spoon, no second cup.

**Input:** *"poster for a techno night"* → ordinary (score 2/10)
> **Escalated (WEIRD):** 2:3 poster, 2-colour screenprint, fluorescent pink #FF2E88 on newsprint
> #E8E2D4, plus black. Skeleton: type-as-image — `BASS` set at 78% of height, cropped by both side
> edges, the counter of the B filled with a 65 lpi halftone of a speaker cone. One graphic device only:
> a 3 mm hairline grid at 12 columns crossing the whole sheet. Detail block bottom-left in 7 pt mono,
> four lines: `SAT 06 DEC` / `22:00 — 06:00` / `Warehouse 4, Howrah` / `₹600`. Credit line bottom-right,
> 5 pt, tracked +14%. Finish: squeegee streaks, 0.8 mm misregistration, ink pile at the letter edges.
> Negatives: no rubik's-cube cliché, no glow, no 3D, no mockup, no frame.

**Input:** *"ad for a gym"* → ordinary (score 4/10)
> **Escalated (SAFE):** 4:5. Medium: photo, direct flash, 35 mm at f/4, ISO 400. Skeleton: scale
> contrast + frame-in-frame — shot through the gym's window at night, glass reflections of tube lights
> across the frame; inside, one woman mid-set on a bench press, chalk dust in the flash beam, the plate
> stack at 2× her width. Copy: `Nobody's watching.` 4% grotesk at the top-left; `6 weeks · ₹0 joining
> fee · 200 m from Kalighat metro` in 1.5% at the bottom. Palette: sodium #D9A15B, chalk white,
> rubber black #17181A, skin. Finish: phone-free grain, one flare in the top-right corner.

---

## 6 · Anti-overkill — when *less* is the braver choice

Escalation is not maximalism. Strip it back when:

- the deliverable lives at **thumbnail size** (feed, chat) — then the only thing that survives is one
  hero, one line, one CTA. Compress to the 11-line form and delete every fourth move.
- the product is **already the idea** (beautiful object, clean photograph) — add a skeleton and one
  imperfection; nothing else.
- the brand is **quiet by identity** (Japanese minimal, Scandinavian, clinical tech) — the escalation is
  *restraint made visible*: 80% emptiness, one hairline, one immaculate object, no grain.
- the human asked for **speed**. "Just get me something" → deliver the safe direction at full rigour,
  say what you skipped, and offer the bold one as a follow-up.

The enemy is never simplicity. It is **undecided**.

---

## 6b · The affect lock — the brief's adjective is a constraint, not a starting point

If the human says **cute, cosy, calm, epic, funny, sad, premium, brutal, sexy, wholesome** — that word
is a **requirement**. Escalation may deepen it, never reverse it.

The failure this rule exists for, verbatim: a human asked for *"a cute cat"*. The engine produced a
contemptuous street-cat portrait, a deadpan office cat and an absence shot where the cat was cropped out
of frame. All three were well-made. **None was cute.** The work was correct and the request was
unanswered — the worst kind of miss, because it looks clever.

**How to escalate an affect without betraying it**

| The affect | Escalate *inside* it | Never do this |
|---|---|---|
| cute | real kitten proportions (head 40% of body, rounded ears, oversized paws), one small action (paw over the nose), soft warm light, one honest imperfection that doesn't hurt (milk at the mouth corner, wet fur spikes) | irony, deadpan, contempt, cropping the subject out, "editorial" coldness |
| calm | one horizon, 60%+ negative space, one material, muted palette | emptiness, sterility, no subject |
| epic | one scale reference, one light source, one silhouette | cluttered armies, three suns, glow everywhere |
| funny | one legible gag, deadpan framing, one absurd prop | three jokes, caption explaining the joke |
| premium | one material fact, one shadow, restraint | gold gradients, glossy black, "luxury" typography |

**The test before rendering:** name the affect in one word, then read your own prompt back. If the prompt's
affect is a different word, you have substituted your taste for the brief. Fix it before spending the render.

**Where the concept should live:** in the **craft** — proportions, light, timing, one specific detail —
not in the premise. A cute cat does not need a concept. It needs kitten anatomy done properly, warm light,
and one small true thing (a paw over the nose). That is the whole brief.

---

## 7 · Scoring your own output before you render

Score 0–2 each; 10+ is shippable, 13+ is portfolio, ≤7 redo the weakest pass.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Concept** | no idea, product only | an angle | one reframing device with a reason |
| **Medium** | category named | technique named | technique + process + one behaviour |
| **Hierarchy** | equal weight | a hero emerges | named zones with % and a deliberate grid break |
| **Material truth** | generic | one behaviour | behaviour + one imperfection |
| **Type** | described | quoted | quoted + locked + typed hierarchy with roles |
| **Colour** | named | hexes | hexes with jobs, one dominant |
| **Risk** | nothing staked | mild tension | one contrast pair that makes the image ownable |
| **Brief fidelity** | affect changed | affect kept, craft thin | affect kept *and* deepened by craft |

Then look at the render and score it again. The gap between the two scores is where your prompt still
lies to you.
