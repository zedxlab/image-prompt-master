# Capability map — what this skill can actually make

Counted by parsing the reference files, not estimated. Re-run the count with
`python3 scripts/count-capabilities.py`.

| Dimension | Count | Examples |
|---|---|---|
| **Verticals (your 19)** | **19** | anime · portraits · fantasy · cinematic · 3D/Pixar · fashion · landscapes · architecture · logos · pets · historical · product · tattoo · game characters · memes · food · dark fantasy · minimalist · 3D typography |
| 2D media | 18 | riso · screenprint · letterpress · halftone · woodcut · gouache · watercolour · collage · isometric · pixel · blueprint · Y2K · Memphis… |
| 3D media | 13 | clay · glass/caustics · soft-body · diorama · toy/miniature · liquid · metallic type · paper-craft · low-poly · voxel · hyperreal still-life… |
| Photographic media | 10 | editorial portrait · direct flash · documentary · on-location product · food · macro material · film-look · long exposure · underwater · available-light night |
| Hybrid languages | 7 | photo+vector · type-as-image · 3D in a photographed room · riso over photo · collage+photo hero · letterpress over render · hand annotation on render |
| Eras / movements | 14 | Swiss · Bauhaus · Constructivist · Art Deco · mid-century · psychedelic · punk/xerox · postmodern · Y2K · brutalist · Scandinavian · Japanese quiet · editorial luxury · corporate tech |
| Composition skeletons | 15 | centred axis · 12-col Swiss · type-as-image · diagonal split · frame-in-frame · grid of modules · scale contrast · hero+echo · cutaway · isolation · overlap stack · vertical band · circular · typographic frame · repetition wall |
| Ad archetypes | 20 | hero · in-use · exploded · ingredient · before/after · testimonial · spec-sheet · absurd scale · single-feature macro · packaging family · seasonal · price-led · ritual · cultural in-joke · material focus · typographic · social proof · unboxing · refill · problem dramatised |
| Poster genres | 18 | gig · film key art · festival lineup · cultural · exhibition · theatre · club · sports · conference · fair · sale · travel · public-service · political · anniversary · product launch · art print · typographic manifesto |
| Print processes | 9 | riso · screenprint · offset CMYK · letterpress · foil · spot-UV · newsprint · xerox · thermal receipt |
| Poster grids | 7 | Swiss 12-col · centred axis · type-as-image · banded · modular · diagonal · circular |
| Poster devices | 10 | huge numeral · cropped type · duotone · rule-as-graphic · evidence mark · misregistration-as-idea · scale violation · exposed grid · one photo + one flat · border-as-type |
| Genre playbooks | 6 | ad · poster · website ad · fashion · casual · realistic |
| Creative angle generators | 12 | reversal · scale violation · material swap · anachronism · viewpoint · documentary-of-the-impossible · list-as-image · absence · ritual · micro/macro · bureaucratic · time-lapse-in-one-frame |
| Escalation moves | 15 | named medium · counts · measurement · physical fact · imperfection · material behaviour · named skeleton · zones with % · grid break · contrast pair · problem dramatised · occlusion · real copy · hexes with jobs · stated process |
| Scene recipes | 29 | short-film still · toy scene · infrastructure diagram · claymation · food macro · heist corridor… |
| Archetype templates | 13 | poster · UI · logo · infographic · character sheet · product shot… |
| Style menu looks | 15 | editorial · brutalist · K-pop clean · retro print · luxury macro… |
| Edit / refinement recipes | 20 | protect a face · remove stray type · relight · swap background · extend canvas… |
| Model adapters | 8 | GPT Image · Gemini / Nano Banana · Midjourney · FLUX · Recraft · + others |
| Ad lighting recipes | 8 | seamless studio · hard sun · direct flash · north window · tube light · practical in frame · rim only · gradient wall |
| Searchable corpus | 5,100 | fetched on demand (`scripts/fetch-corpus.sh`), never vendored |

**Total named capabilities: 286.**

## The multiplication, stated honestly

- **media × vertical** = 48 × 19 = **912 addressable cells** — nearly every one is a real thing a
  person buys (riso gig poster, clay pet portrait, blueprint-style architecture explainer…).
- **× composition skeleton** = 912 × 15 = **13,680** medium × vertical × skeleton combinations.
  Roughly 60% are worth doing; the rest are category errors (a thermal-receipt food photo, a Swiss-grid
  anime fight). The skill's job is partly to refuse those.
- Eras, palettes, type systems and processes multiply further, but that number would be **marketing**,
  not capability. A style list that claims 10,000 looks is claiming the ability to make 9,900 bad ones.

## What it deliberately cannot do

- **A real brand's identity from memory** — Gate 0 makes it fetch. Without a reachable site it will say so
  and design a fictional brand instead.
- **Pixel-perfect reproduction of a supplied logo** — `generate_image` cannot paste assets; the skill
  leaves a described logo zone or asks for the SVG to composite afterwards.
- **Long paragraphs of on-image body copy** — past ~12 real strings, quality collapses; it requests
  simulated text blocks instead of inventing prose.
- **Faces of real people, real trademarks, or fake endorsements** — negatives are written for every artifact.
- **Renders without a tool** — falls back to prompt-only mode and says which model the prompt targets.
