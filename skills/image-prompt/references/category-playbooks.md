# Category playbooks — six genres, six failure modes

Merged from ten repos (Nov 2026). Each section is what those repos actually do differently from a
generic prompt, compressed into a skeleton you can fill. Sources are listed once at the end; the
technique matters more than the attribution.

Pick the playbook from the **artifact**, not from the vibe: an ad that looks like a poster is still
an ad (it needs a CTA), and a poster that looks like an ad is still a poster (it needs a headline
and a credit block, not a price).

---

## 1 · AD — commercial / product advertising

**Hard part:** the image has to sell one thing, legibly, at thumbnail size, and still leave room for
a call to action. Ads fail by being beautiful and CTA-less.

**Skeleton**
1. **One product, one benefit hook.** Name the product; name the single claim. Two claims = a poster, not an ad.
2. **Product zone** with % of canvas (usually 40–60%) — hero object, correct material micro-detail: condensation, glass refraction, fabric weave, brushed grain.
3. **Ground plane / surface** stated explicitly (wet slate, raw concrete, linen, gradient void) — vague backgrounds are why product shots float.
4. **Light**: direction + quality + one practical ("hard key 45° left, 5600K, one rim strip behind the bottle").
5. **Copy stack**: hook (largest), support line, **CTA block** — price, offer, URL, code. CTA is never optional.
6. **Brand furniture**: logo zone, legal/fine print at 6–8 pt scale, small.
7. **Do-not-say list**: no claim the product can't back, no invented certifications.

**Traps** — invented secondary text on packaging; a second competing product; "premium" used as a substitute for material description; CTA rendered tiny because the hero got all the space.

**From the repos** — the strong Chinese-market ad prompts lock *exact strings including the fine print* ("图片仅供参考…") and set a **promotional hierarchy** explicitly: hook → benefit modules → price → gift list → fine print. Steal the hierarchy, not the language.

---

## 2 · POSTER — event, film, cultural, typographic

**Hard part:** a poster is a poster because of its **credit block** and its **print logic**. Design a
digital card instead and it reads as a social graphic.

**Skeleton**
1. **Format + print process**: risograph 2-colour on 120 gsm, letterpress, offset CMYK, screenprint 3-colour — this decides the look more than any adjective.
2. **Type is the structure.** Declare the headline *is* the layout; nothing competes with it. State the typeface class and the alignment grid.
3. **Secondary text block**: presenter, venue, date, time, price, ticket line — set small, tight, real.
4. **Credit block** for film posters: directed by / starring / produced by, in that order, at 4–6% of height.
5. **One graphic device only** — a shape, an arc, a halftone field. Two devices fight.
6. **Paper**: stock tone, deckle or trim edge, visible ink texture, registration offset if claimed.

**Traps** — asking for a "poster" and getting a framed photo of a poster (or a mockup on a wall). Add: *"the finished flat 2D artwork fills the canvas; no frame, no wall, no perspective, no shadow, no mockup."* — this constraint is the single most reusable line in the whole merge.

---

## 3 · WEBSITE AD — landing page, app store, UI-in-context

**Hard part:** text density. A landing page has 40+ strings; models degrade past 12. You must
**choose** which strings are real and which are "simulated text blocks".

**Skeleton**
1. **Viewport stated**: desktop 1440×900 crop, or phone 390×844 in hand, or bare device frame on a flat tint.
2. **Name the chrome**: nav with 4–5 items, hero headline, subhead, one primary button, one secondary link, a proof row (logos/stats), a 3-card feature row, footer strip. Number them.
3. **Real strings**: only the headline, subhead, button label, and any figure. Everything else → *"simulated text blocks, unreadable at this size, no invented copy."*
4. **Product truth inside the screenshot**: the dashboard shows the real feature, not generic charts. Say what the numbers are.
5. **Type system**: one UI sans (Inter/Söhne/Geist), 2 weights, 8-pt spacing grid, radius declared (6/8/12 px), shadow declared or forbidden.
6. **Device lighting** if in-hand: screen brightness vs ambient, glass reflection direction, one thumb.

**Traps** — lorem ipsum invented in a language you didn't ask for; 3 different button styles; a phone screenshot with a bezel that has a brand logo. Ask for "generic unbranded device", and "all UI text in English exactly as quoted".

**Formats** — 16:9 hero (site banner), 9:16 (app store / reels), 1:1 or 4:5 (paid social of a screenshot), 3:2 (case-study). Keep 8% safe margins; UI text dies at the crop edge first.

---

## 4 · FASHION — editorial, campaign, lookbook, flat-lay

**Hard part:** fabric and pose. Fashion prompts fail on plastic skin, melted hands, and clothing
that behaves like rubber.

**Skeleton (on-body)**
1. **Garment named by construction** — "single-breasted wool coat, notch lapel, dropped shoulder" — not "elegant outfit".
2. **Fabric behavior**: drape, weight, crease type, sheen (matte wool / liquid satin / dry linen).
3. **Pose + gaze**: the angle of the shoulders, where the weight sits, eye line.
4. **Lens + light**: 85mm f/1.4 or 50mm f/2, direct on-camera flash vs soft north window — pick one; flash gives the editorial "shot at night" edge, window gives the quiet Japanese lookbook look.
5. **Location**: 2 objects maximum (concrete wall + greenery, alpine ridge + falling snow).
6. **Skin honesty**: matte texture, visible pores, no airbrush, clipped highlights allowed where light is hard.

**Skeleton (flat-lay)**
- top-down 50mm equivalent, perfectly parallel; garments **uninhabited** — "no body, no body parts, no volume inside the garment, covers collapsed and flat"; folds only as gravity creases under soft overhead daylight; accessories `none | integrated | decorative`; leave negative space.

**Traps** — "fashion editorial" without naming the fabric produces latex; brand marks appear on garments unprompted (add "no logos, no branding, no readable garment tags"); two models merge into one.

---

## 5 · CASUAL — lifestyle, candid, UGC, "shot on a phone"

**Hard part:** casual has to look **unposed but not sloppy**, and it must not look like stock. The
tell of stock is perfect light plus zero mess.

**Skeleton**
1. **Camera honesty**: "shot on a phone, 26mm, slightly off-level", or "35mm film, ISO 400, one stop over".
2. **Imperfection inventory** — name three: cup ring on the table, cable tangle, a chipped tile, hair out of place, a thumb in frame, mild motion blur.
3. **One light source** that is physically plausible (window left, tube light overhead, phone flash at night).
4. **No art direction on the props** — things at plausible, slightly annoying positions.
5. **Text**: usually none. If it's a UGC ad, the text is a caption bar, styled like a platform overlay, not a designed lockup.
6. **Grain and colour**: auto white balance slightly off, one colour cast, no HDR.

**Traps** — "candid" with a model staring perfectly into the lens; teeth too white, skin too smooth; a caption bar in a font no platform uses. For UGC ads, keep the product label real and readable; everything else messy.

---

## 6 · REALISTIC — photorealism, product macro, documentary

**Hard part:** not detail, but **camera physics**. Photorealism is numbers.

**Skeleton**
1. **Body + lens + aperture**: full-frame, 100mm macro f/8, or 35mm f/2, or 85mm f/1.4 — declares depth of field before any adjective.
2. **ISO / shutter / white balance**: ISO 400, 1/250 s, 5200K. Grain follows ISO; motion follows shutter.
3. **Light with one source and one bounce**, plus where the shadow falls.
4. **Material truth**: water beads sit with contact angle, dust settles in seams, metal has anisotropic streaks, glass refracts the ground plane.
5. **Optical honesty**: slight chromatic aberration at frame edges, vignetting, grain in the shadows, focus falloff behind the subject.
6. **One flaw** — a fingerprint, a scratch, a smear. Perfection reads as CGI.

**Traps** — "8K, hyperdetailed, ultra HD" (adds nothing, invites CGI); skin with no pores; liquid that doesn't wet the surface it touches; a subject lit from two contradictory directions.

---

## The compact formula (for plain-string APIs)

When the endpoint takes a single string and truncates around 250 words, compress to eleven lines —
the merged shape from the formula-first repos:

```
format+aspect → purpose → subject (material facts) → composition/negative space →
environment → lighting (direction, quality, Kelvin) → style/medium →
text (exact strings, quoted, placement) → details (texture, factual cues) →
restrictions (what to avoid) → output intent (ad / poster / landing / editorial)
```

Second pass, if it still drifts: **role-label the inputs** — "Image 1 controls identity, Image 2
controls wardrobe, Image 3 controls location" — and state **edit invariants**: "keep pose, face,
background and lighting unchanged; change only the garment."

---

## Review checks before you render (borrowed from the review-led cards)

- Does the artifact's **native furniture** exist? (ad → CTA; poster → credits; landing → nav+button; lookbook → garment construction; casual → imperfections; realistic → camera numbers)
- Is the **single most persuasive true fact** the largest thing on the page?
- Can a stranger read the **paid action** in under two seconds?
- Is there **one** light direction, **one** graphic device, **one** hero?
- Is anything claimed that the product doesn't do?

A creative that passes all five is ready. One that fails the first or the third is a re-do.

---

## Sources

`ZeroLu/awesome-gpt-image` (★2.3k) · `YouMind-OpenLab/awesome-gpt-image-2` (★10.3k) ·
`no-chili/awesome-gpt-image-2-prompts` · `krisyangdev/gpt-image-2-prompts` ·
`Anil-matcha/Awesome-GPT-Image-2-API-Prompts` (★27) · `aimikoda/nano-banana-pro-prompts` (★41) ·
`cuigh/awesome-nano-banana-prompts` (★40) · `cliprise/awesome-nano-banana-pro-prompts` ·
`flaqai/awesome-nano-banana-prompts` · `LeaddeOpenLab/awesome-prompts-nano-banana` ·
bonus: `Wence412/Prompt-Packs-library` (review-led prompt cards, S.E.E.D. framework).
Two earlier candidates (`aitools12/awesome-gpt-image-2`, `EvoLinkAI/awesome-gpt-image-2-prompts`)
returned 404 on the API and were dropped rather than listed on trust.
