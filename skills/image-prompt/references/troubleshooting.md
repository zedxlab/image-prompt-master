<!-- Merged troubleshooting. Symptom table from JacksonTai2007 (MIT); delivery checks from
     VulcanEon/awesome-gpt-image-2.5-prompts (MIT); render-check discipline from veryCoolTimo (MIT)
     and this workspace's own failures. -->

# Troubleshooting & verification

The fix is almost always a missing or under-specified gate — not a "bad seed". Find the symptom,
add the constraint or the concrete component, regenerate.

## Symptom → cause → fix

**Text gibberish / misspelled / wrong language**
→ Text was described, not hardcoded. Put the literal string in quotes + exact-spelling lock +
language lock. Keep on-image text short; name the script for non-Latin.

**Extra text appeared that nobody asked for**
→ No upper bound. Add "do not add any other large readable text, captions, labels or watermarks".
Hardcode only the strings that must exist.

**Layout is a messy collage**
→ Style came before structure. Pin ratio + named layout pattern + module count *first*; cap the
element count; declare "single hero / triptych / grid" before subject and copy.

**Infographic overflows or is unreadable**
→ Unbounded modules, paragraph captions. Force an exact module count + diagram type + short phrase
captions. Move long explanation out of the image.

**People look plastic / airbrushed**
→ No imperfections, vague optics. Add pores, freckles, asymmetry, stray hairs, film grain; speak in
numbers (`50mm`, `f/1.4`); name a lighting setup.

**"Beautiful" subject isn't what I pictured**
→ Vague adjectives. Decompose into observable features + clothing material.

**Product shot looks cheap/flat**
→ Materials and lighting missing. Stack material keywords + a lighting setup; add a studio gradient
and a grounding contact shadow.

**Promo text buried the product**
→ 1–2 short lines max: one badge + one slogan.

**Character drifts across a series/grid**
→ Contract stated too late. Put "identical face, outfit, proportions, hairstyle" *above* the panel
list; lock grid count, numbering, per-panel structure. For a hard lock, use an input image.

**Logo looks like an illustration / won't scale**
→ Too many ideas, no isolation bg. Brand keywords → one idea → flat vector → pure white or
transparent bg; preview it shrunk onto a card/app icon.

**Architecture render warped**
→ Uncontrolled camera. "Eye-level perspective" + sensible focal length; cool-exterior vs
warm-interior light for depth.

**Scene reads like a static postcard**
→ No event, flat camera. Add a verb/event and a low or Dutch angle.

**Historical mash-up / anachronisms**
→ Era unspecified. Name the exact period/dynasty, demand period-accurate clothing structure, add
"no modern elements".

**Generic "default AI" style, no soul**
→ No medium lock, or a bare artist name that cloned one canvas. Name the technique, or describe the
master's *mechanics*.

**Got a moodboard instead of one finished piece**
→ Add "single finished poster/screen only — no moodboard, grid, mockup gallery or process sheet".

**Wrong aspect ratio / odd crop**
→ Ratio not stated. Always pin it explicitly.

**Full page of body copy is full of errors**
→ Use "simulated text blocks" for body; hardcode only the headline; pin columns + margins.

**Screenshot looks like concept art**
→ Described a vibe, not the UI. Spell the full UI logic top-to-bottom (status bar 9:41 → nav →
modules → tab bar), hardcode every label, end with "authentic screenshot, not concept art".

**Identity drift across separate images**
→ Text alone can't lock a face. Generate a hero frame, then pass it as an input image.

**Asked for a set, got one collage**
→ No "N separate standalone images, not a grid/collage" instruction.

**Stray words / JSON keys rendered into the image**
→ Text-eager model painting prompt tokens. Keep a no-text constraint; convert that run to prose.

**"Candid/amateur" still looks polished**
→ Invoke a humble capture device ("RAW unprocessed iPhone", "old CCD, harsh flash"), demand
everyday clothes and faces like real pedestrians, add mundane props.

**Everything is still failing**
→ Escalate in gate order: Intent present and first? → Structure pinned? → Text hardcoded and
locked? → Negatives added? → *then* subject detail and style. Two failed attempts = simplify: fewer
elements, less text, lower module count.

---

## Verify the render (never ship unchecked)

Run this after every generation — eyes on the file, not the prompt.

| Check | What actually goes wrong |
|---|---|
| **Text** | misspelling, doubled strings, garbled glyphs, a string rendered twice. Compare against the quoted list one by one. |
| **Zone drift** | hero ate the headline, footer vanished, sticker landed mid-hero. |
| **Palette bleed** | an accent took over the field; extra colours appeared outside the stated hex list. |
| **Structure** | hands/faces/props melted; geometry warped; wrong aspect; grid cell count off. |
| **Texture** | reads as a digital filter instead of print/photo/film. |
| **Concept** | it's pretty but it's the wrong image — check it still says what the brief said. |

**Delivery checks (do these, they're cheap):**

- **Exact pixels / labels / long copy** → composite the approved original asset into the generated
  scene rather than hoping the model re-renders it. Generation is for the scene, compositing is for
  the accuracy.
- **Transparency** → inspect the real alpha channel, never trust a checkerboard preview.
- **Sprite sheets / grids** → measure actual cell dimensions before slicing.
- **Diagrams** → compare node-and-edge against the source. Visual polish does not establish
  correctness.
- **Numbers in slides/infographics** → re-read every number; models substitute plausible ones.

If a region must stay pixel-identical across edits, composite the approved edit back into the
original instead of re-rolling the whole frame.

## A colour swatch strip appears along the bottom

**Symptom:** five or six flat rectangles of your hexes sit under the artwork, like a brand board.
**Cause:** the palette was written as a per-element list of hexes with no instruction that the hexes
are instructions, not objects. The model resolved "these are the colours" as "show these colours".
**Fix:** write the palette as jobs, never as samples — *"board cream for the mount, brass on the collar
only"* — and add `no colour swatch strip, no palette chips, no colour bar` to the negatives.

## Nav labels, buttons or tags come back invented

**Symptom:** an app screen grows "Brew / Guides / Profile" that you never quoted.
**Cause:** the brief described a *region* ("three nav items") without quoting its strings. Anything
described but not quoted gets written by the model.
**Fix:** every visible label gets quoted, even the boring ones. If a region should carry no text, say
*"three blank nav marks, no letters"*. Add `no repeated strings` too — models reuse a quoted CTA for
the link that sits beside it.
