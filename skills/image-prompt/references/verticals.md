# Verticals — the nineteen categories, each with its own physics

Every category below has **must-haves** (the image is not in the category without them), **a skeleton**
that works, **light + palette** defaults, **three creative angles** that lift it above stock, and
**traps** that give it away as generic. Route here from the thesis in `topic-analysis.md`; escalate with
`escalation.md`; the base protocol is in `SKILL.md`.

Repos are named where GitHub actually has something worth taking. Where it doesn't, the technique is
written from design first principles and labelled as such — an honest gap beats a padded link list.

---

## 1 · Anime & Manga

**Must-haves** — a style era (shōnen action / shōjo soft / 90s cel / modern digital / ink-wash), line
weight discipline, and a specific eye-and-hair construction. Anime is a **drawing system**, not a filter.
**Skeleton** — portrait 3/4 with a single speed line or petal field for motion; key visual = figure at
0.7 height, title band bottom 20%.
**Light + palette** — one dominant hue + one complement; cel shading with a single hard shadow edge;
highlights as 2 shapes, never gradients.
**Angles** — (a) *the frame after the fight*: dust, one broken prop, the character walking away;
(b) ordinary domestic scene rendered in cel style, unremarked; (c) manga page as artefact — screentone
dots, panel gutters, marginal notes.
**Traps** — plastic 3D shading, western-anatomy eyes with anime hair, gradients in place of cel steps,
"anime style" with no era named, seven highlights per iris.
**Sources** — aggregator libraries (YouMind 10k, freestylefly 546) carry anime cases with previews;
character-sheet skills (`ukr8b3g-cmyk/Anima-Character-Sheet-Designer`) for multi-view consistency.

---

## 2 · Realistic Portraits

**Must-haves** — skin as a *surface* (pores, vellus hair, one blemish, uneven tone), a real eye catch
with a shaped reflection, and a lens/f-stop that explains the separation.
**Skeleton** — 85 mm at f/1.4–2, eye-line at 38% from top, one ear visible, shoulder line broken.
**Light + palette** — one source + one bounce; Rembrandt triangle or north-window softness; warm skin
against a cool ground.
**Angles** — (a) *the unposed second*: caught mid-expression, not smiling for the camera; (b) portrait in
a place that contradicts the person; (c) hands and one object, face cropped out — identity by proxy.
**Traps** — AI porcelain skin, symmetric everything, teeth too white, eyes with two catchlights from
nowhere, "beautiful woman" with no construction, retouched to death.
**Sources** — `liyue-aigc/female-portrait-director` (1.8k★, modular Codex skill that directs portrait
prompts), `florestefano1975/comfyui-portrait-master`, `okooo5km/rembrandt-portrait-lighting`.

---

## 3 · Fantasy & Mythology

**Must-haves** — a **mythic logic** (which pantheon, which rule is being broken), a scale reference, and
one mundane object to anchor the impossible.
**Skeleton** — low camera, subject occupying 60–80%, sky or void for the negative space; or the
documentary frame (see `topic-analysis.md` §3.6).
**Light + palette** — one directional key with volumetric haze; palette of 2 earths + 1 impossible hue.
**Angles** — (a) *the god after worship*: unadorned, tired, in a modern room; (b) myth as field
report — expedition framing, measuring tape, annotated find; (c) the creature's shadow doing the
storytelling, the creature half out of frame.
**Traps** — dragons over castles, glowing runes, floating rocks, generic "epic", three light sources,
armour that looks like plastic, no scale reference at all.
**Sources** — `Litreily/codex-skill-eastern-beauty-director` for non-Western mythological styling;
aggregator fantasy cases; `Yunwuxin-666/Wuxin-Film-Skill` for creature continuity.

---

## 4 · Cinematic Photography

**Must-haves** — a shot size named (wide / medium / close), a lens, a motivated light, and colour grade
language (teal-orange, bleach bypass, warm night). Cinema is **coverage**, not vignetting.
**Skeleton** — 2.39:1 with a subject at one third and headroom for a title; or 1.85:1 for TV drama.
**Light + palette** — practicals in frame, one hard backlight for separation, smoke for beams; two-colour
grade maximum.
**Angles** — (a) *the moment before the line*: nobody speaking, tension held in posture; (b) a frame from
a film that doesn't exist — with a plausible credit line, not a fake famous actor; (c) documentary
insert shot: the object that will matter later.
**Traps** — "cinematic" as a synonym for dark, orange-teal on everything, no practicals, Dutch angles
without reason, faces lit from two contradictory sides.
**Sources** — `smixs/visual-skills` (art-director voice, Murch-based dramaturgy), `Ethanxwang/tvc-director`
for the 7-phase pipeline, `Yunwuxin-666/Wuxin-Film-Skill` for lens/coverage discipline.

---

## 5 · 3D Art & Pixar Style

**Must-haves** — a declared render class (subsurface-scattered character / clay / stylised PBR / toy),
an eye rig that reads, and a scale tell (toy-scale seams, floor grain).
**Skeleton** — character at 0.55–0.7 height, three-quarter turn, ground plane with a soft contact
shadow, one prop for context.
**Light + palette** — big soft key 45°, strong rim, bounce from the floor; saturated but limited — 3 hues
+ neutral.
**Angles** — (a) *the character mid-ordinary-task*, not mid-hero-pose; (b) material joke — a plush
character in a glass world; (c) turnaround sheet with 3 views and 4 expressions, labelled.
**Traps** — "Pixar style" plus glossy plastic everything, no subsurface, eyes as flat decals, fingers
merged, hair as a helmet, no ground contact.
**Sources** — aggregator 3D cases; `aimikoda/nano-banana-pro-prompts` for material transformation;
character-sheet skills for turnaround consistency.

---

## 6 · Fashion & Aesthetic

**Must-haves** — garment **construction** named, fabric behaviour (drape, slub, sheen), and a pose built
from the body's weighting, not from "posing".
**Skeleton** — full-body or 3/4 with negative space for type; or the flat-lay set (see
`category-playbooks.md` §4).
**Light + palette** — direct flash for edge, north window for quiet; one accent colour in the garment
against a neutral set.
**Angles** — (a) *cast-off clothing*, uninhabited, arranged as if just removed; (b) garment photographed
like a museum object — spec label, archival ground; (c) street-cast portrait, real face, wrong light.
**Traps** — latex-fabric, plastic skin, logo-laden garments, "elegant" with no construction, impossible
hems, hands merged with pockets.
**Sources** — `we1jia/editorial-allure-prompting`, `cuigh/awesome-nano-banana-prompts` (editorial cases),
`aimikoda` flat-lay constraints.

---

## 7 · Nature & Landscapes

**Must-haves** — a geological or meteorological reason for the scene (which range, which weather system,
which season), a foreground anchor, and a time of day with a real sun angle.
**Skeleton** — 1/3–2/3 split, foreground rock or branch at the lower corner, one distant subject.
**Light + palette** — golden or blue hour, one atmospheric layer (mist, dust, haze) for depth; 2 dominant
natural hues, no invented saturation.
**Angles** — (a) *the weather doing the composition*: one bank of fog cutting the range in half;
(b) landscape with a single human artefact, unexplained; (c) long exposure where only the water moves.
**Traps** — oversaturated sunsets, mirror-perfect lake with no wind, mountains with no erosion, three
suns, "breathtaking" with no weather.
**Sources** — aggregator landscape cases; `cuigh` cinematic cases for camera discipline. GitHub has no
serious landscape-specific prompt repo — this is design-first.

---

## 8 · Architecture & Interior Design

**Must-haves** — a style with structure (Baumschlager, Japandi, brutalist, Art Deco), real materials with
thickness (reveals, shadow gaps), and a light plan (which windows, which hour).
**Skeleton** — one-point perspective from the room's corner; or elevation-style flat-on view; or axonometric.
**Light + palette** — sun patch on the floor as the proof of architecture; 3 materials max; one plant or
object for scale.
**Angles** — (a) *the room in use*: one displaced cushion, a cup, nobody present; (b) section cut showing
structure and services, annotated; (c) exterior at dusk with two interior lights on — the "someone lives
here" frame.
**Traps** — impossible structure, floating furniture, no shadow gaps, materials without thickness, 5
light sources, "luxury" with no plan, stairs that lead nowhere.
**Sources** — GitHub coverage is thin and mostly archviz tools; technique written from architectural
photography practice — perspective, reveal, sun angle, material thickness.

---

## 9 · Logos & Graphic Design

**Must-haves** — a construction logic (geometric / monoline / negative-space / lettermark), a grid or
ratio (golden, 8-pt, circle-pack), and one clear reduction test (legible at 16 px).
**Skeleton** — mark centred on a tint, wordmark beneath, one descriptor line; or the presentation board:
mark + 3 applications + palette + type spec.
**Light + palette** — flat colour only; 2 colours + black; no gradients, no bevel, no drop shadow.
**Angles** — (a) *the mark as system*: 9 variants on a grid, showing the rule; (b) sign-in-context: the
logo on frosted glass at night, unremarkable and real; (c) the negative-space joke that still reads at
16 px.
**Traps** — swoosh-and-orbit clichés, gradients, mockup-on-a-macbook, 3D bevels, "minimal" with 11 shapes,
text baked into a mark that must survive resizing.
**Sources** — `designrique/ai-graphic-design-skill` (brand archetypes, colour-role intent),
`lidge-jun/design-isms` for movement vocabulary; `Raadsl/Logo-generator` only as a weak prior.

---

## 10 · Cute Animals & Pets

**Must-haves** — species-true anatomy first (ear set, muzzle length, paw proportion), then one
anthropomorphic touch maximum, then a catchlight.
**Skeleton** — eye-level, close crop, shallow depth; or environment portrait with the animal small.
**Light + palette** — window softness, warm neutrals, one saturated prop.
**Angles** — (a) *caught being serious*: no costume, no smile, the animal photographed like a CEO;
(b) the object they destroyed, with the animal half out of frame; (c) portrait lighting on a pet —
Rembrandt triangle, dignity intact.
**Traps** — cartoon eyes on a photo body, human teeth, extra toes, wet-nose gloss everywhere, "cute" as
the only idea.
**Sources** — `okooo5km/rembrandt-portrait-lighting` (works on pets), aggregator pet cases.

---

## 11 · Historical Recreations

**Must-haves** — period accuracy as a **checklist** (garment construction, tool, hairstyle, one period
object), a plausible light technology for the era (no electric fill), and a documentary stance.
**Skeleton** — the "found photograph" frame; or museum-plate framing with annotation.
**Light + palette** — era-plausible: oil-lamp amber, overcast daylight, sepia only if the print process
justifies it.
**Angles** — (a) *the ordinary Tuesday* of the period, not the famous moment; (b) the artefact photographed
today, on a lab table, with a scale bar; (c) two eras in one frame without comment.
**Traps** — modern postures, zippers, machine stitching, electric lighting in 1600, "epic battle" clichés,
sepia used as a synonym for old.
**Sources** — aggregator historical cases; technique from material-culture research practice.

---

## 12 · Product Photography

**Must-haves** — a light recipe named, a ground plane, one material behaviour, one imperfection, and the
label legible.
**Skeleton** — hero on seamless (45–60% of frame), or in-context with a practical, or the flat-lay family.
**Light + palette** — 3-point studio, or hard sun, or direct flash; one accent prop max; background one
stop under the product.
**Angles** — (a) *the macro of the one detail that justifies the price*; (b) product in use, hands only;
(c) the exploded view with 5 labelled parts.
**Traps** — floating product, two conflicting shadows, invented packaging text, no contact shadow, gloss
on a matte material, "premium" with no material fact.
**Sources** — `cliprise/awesome-ai-product-photography-prompts`,
`JeremyGDM/awesome-ai-product-photography-prompts`; base skeleton in `ad-master.md`.

---

## 13 · Tattoo Designs

**Must-haves** — a tattoo **style** (fine line / blackwork / Irezumi / neo-traditional / dotwork), line
weight discipline at body scale, and negative space that reads on skin.
**Skeleton** — flat design on white, no body, no mockup; or the stencil sheet: outline + shading pass +
placement diagram.
**Light + palette** — black on white only; if colour, 3 inks maximum; no gradients that can't be inked.
**Angles** — (a) *the stencil, not the tattoo*: the transfer sheet with registration marks; (b) one motif
repeated at three scales — the sleeve logic; (c) the design wrapped on a limb silhouette, in grey, to
prove it flows.
**Traps** — photo-real shading that would blur in 5 years, hairline detail below 0.3 mm, mockup on a
stock arm, colours that don't exist as ink, no flow direction.
**Sources** — GitHub has no serious tattoo prompt repo (only try-on tools). Design-first, from tattoo
practice: line weight, flow, negative space, ageing.

---

## 14 · Game Characters

**Must-haves** — a role read at silhouette (tank / rogue / healer), a readable material hierarchy (armour
vs cloth vs skin), and a class-specific prop.
**Skeleton** — character sheet: front / 3-4 / back on one plate, plus 4 expressions and 3 props; or a key
art frame with HUD absent.
**Light + palette** — rim + key for silhouette separation; palette coded by faction.
**Angles** — (a) *the character off-duty*; (b) equipment layout, exploded, labelled; (c) concept-art
turnaround with designer's margin notes.
**Traps** — over-detailed noise at the silhouette, floating pauldrons, no ground shadow, five materials
competing, anime face on a dark-fantasy body.
**Sources** — `lexlex47/game-art-prompt-kit` (profiles for game art, pixel spritesheets),
`PlevanTem/awesome-game-prompt`, `ukr8b3g-cmyk/Anima-Character-Sheet-Designer`.

---

## 15 · Memes & Viral Social Art

**Must-haves** — a recognisable **format grammar** (top/bottom text, two-panel, label-on-object), one
legible joke, and platform-correct framing (9:16, 1:1, 4:5).
**Skeleton** — the object is the frame; text in a heavy system sans with a 3 px stroke; safe margins 8%.
**Light + palette** — deliberately ordinary; low-fi is the aesthetic.
**Angles** — (a) the corporate version of the joke, deadpan; (b) the meme as a real-world print artefact;
(c) the format applied to an absurdly high-stakes subject.
**Traps** — trying to be funny about a brand without permission, unreadable text, emoji confetti, invented
formats that read as an ad, no punchline.
**Sources** — no serious repos; design-first. Note the legal line: no real people, no copyrighted characters.

---

## 16 · Food Photography

**Must-haves** — freshness evidence (steam, crumb, sheen, one drip), a surface with texture, and a light
that rakes across the surface at a low angle.
**Skeleton** — 45° three-quarter with one hand entering frame; or overhead flat-lay on a dark ground.
**Light + palette** — hard side key for texture, one bounce card; warm palette with one cool accent
(herb, ceramic, cloth).
**Angles** — (a) *the messy truth*: crumbs, a used spoon, half-eaten — appetite lives in evidence;
(b) macro of the one texture that sells it; (c) the dish deconstructed into its 5 ingredients, flat-lay.
**Traps** — plastic sheen, no steam, perfect symmetry, everything in focus, colour-graded to neon, no
crumbs, "delicious" with no evidence.
**Sources** — `cliprise/awesome-ai-ugc-video-prompts` (creator framing), aggregator food cases;
technique from food-styling practice: rake light, freshness cues, negative fill.

---

## 17 · Dark Fantasy

**Must-haves** — a specific world-rule (which corruption, which god, which cost), one beautiful thing
among the horror, and desaturation with one violent accent.
**Skeleton** — figure small in a large frame; or the relic close-up with a scale reference.
**Light + palette** — single cold key, deep shadow, one warm or blood accent; volumetric fog for depth.
**Angles** — (a) *the beautiful thing*: a garden growing out of armour; (b) the aftermath with no monster
visible; (c) the relic as museum photograph, catalogued.
**Traps** — skulls as decoration, purple-black-everything, gore as the only idea, no scale, "creepy" with
no rule, tentacles for their own sake.
**Sources** — aggregator dark-fantasy cases; `Yunwuxin-666/Wuxin-Film-Skill` for creature logic.

---

## 18 · Minimalist Illustrations

**Must-haves** — a rule the image obeys (one line, two shapes, one colour), generous negative space
(60%+), and a conceptual jump rather than a literal drawing.
**Skeleton** — centred with 30% margins; or the New Yorker register: large white field, small figure,
caption-scale type.
**Light + palette** — flat, 2–3 colours, no gradients, no shadow except one cast ellipse.
**Angles** — (a) *the metaphor, not the object*; (b) the negative-space pun that reads in 1 second;
(c) editorial spot illustration for a serious article.
**Traps** — "minimal" meaning empty, 11 shapes when one would do, tiny type, pastel soup, no idea.
**Sources** — `orange2ai/orange-line-illustration` (461★, New Yorker-style editorial skill),
`GunaTeja777/DesiSketch-Illustrations-AI`.

---

## 19 · 3D Typography

**Must-haves** — a typeface class, a letter treatment that only works in 3D (extrusion, inflation, glass,
ribbon, cloth), and a material that behaves (refraction, fuzz, specular).
**Skeleton** — one word filling 60–80% of height, cropped by the frame; camera at a low 3/4 so at least
two faces of the geometry read.
**Light + palette** — one key + one rim to define edges; metallic needs an environment to reflect — name it.
**Angles** — (a) the word as a **material study** — same word in five materials on one plate;
(b) type interacting with a physical constraint (squeezed by glass, inflated until it strains);
(c) type as architecture — the viewer is inside the letterform.
**Traps** — extruded-flat (no true 3D read), mirror-perfect metal with nothing to reflect, no bevel
discipline, letters colliding, "3D" as a filter over 2D type.
**Sources** — `bennettfeely/ztext` and `countertype/three-text` are web rendering, not prompts — read for
geometry discipline only. Prompt technique is design-first.

---

## Coverage honesty

| Category | GitHub has | I took |
|---|---|---|
| Portraits · Fashion · Product · Game · Logo · Minimalist · Cinematic | real specialist repos | technique, as cited |
| Anime · Fantasy · Food · 3D · Dark fantasy · Historical | aggregator cases with previews | technique + examples |
| Landscapes · Architecture · Tattoo · Memes · 3D typography | nothing serious | design-first, labelled as such |

Nineteen categories, **10 specialist repos** freshly mined this round, and every category carrying a
must-have list, three angles and a trap list — the parts that actually change an image.
