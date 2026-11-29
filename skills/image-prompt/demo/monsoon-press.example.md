# Worked example — MONSOON PRESS riso poster

Proof-of-adaptation run: one line of idea → nine blocks → rendered image, first pass, no retries.
Render: `monsoon-press-poster.png` · archetype = Poster · aspect = 2:3 · model = generate_image.

**What it demonstrates:** named zones with size %, hex-mapped palette (4 inks + paper), real font
families per role, every string quoted and rendered exactly once, an authentic print-finish cue
(risograph grain + misregistration) instead of generic "polished" adjectives, and IP-safety.
Note the trick that makes the palette hold: the prompt says *"only the two ink colours plus
paper"* — a hard constraint, not a preference.

---

## The prompt as sent

Vertical 2:3 portrait risograph print-fair poster for a fictional Kolkata print studio "MONSOON PRESS" — a limited-run screen-printed gig poster aesthetic, in the spirit of 1970s Bengali print-shop signage crossed with Swiss two-colour risograph. Intended use: printed A2 poster, also shown as a design portfolio piece.

BACKGROUND / CANVAS: vertical 2:3 portrait; warm cream paper #F2E8D5 as the dominant field, with visible paper fibre grain and a faint halftone rosette across the whole sheet; a thin hand-drawn charcoal #1A1A1A keyline border sits 4% inside the trim, slightly uneven like a hand-inked frame.

LAYOUT / COMPOSITION (named zones, top to bottom):
1. TOP BANNER — top 8% of the sheet: a hairline charcoal rule, and above it a single right-aligned line of tracked uppercase monospace type.
2. HERO — from 12% to 58% of the height, full bleed to the keyline: a flat two-colour risograph illustration of a monsoon cloudburst over a Kolkata rooftop — a low indigo cloud bank with a halftone dot gradient bleeding downward, diagonal rain drawn as short vermilion dashes, foreground silhouettes of a rooftop water tank on stilts, a stairhead, sagging tram wires and two perched crows, all in cream negative space. The second colour is visibly misregistered by about 1.5 mm, so the indigo dots sit slightly off the vermilion — authentic hand-fed riso imperfection.
3. WORDMARK — centre, starting at 60% height: massive stacked two-line wordmark set in a heavy condensed grotesk with flat terminals, extremely tight tracking, charcoal #1A1A1A, slight ink starvation in the counters, letters very slightly misaligned like separate hand-placed type.
4. STICKER — overlapping the right end of the wordmark, a vermilion #E2452A circle rotated -8 degrees with a cream two-line label inside and a soft ink edge; a small cream paper tab peels at its corner.
5. INFO BLOCK — lower third, left column ~55% width: a short paragraph in small text serif, four lines, charcoal, generous leading; directly beneath it, one uppercase mono line of address and hours.
6. FOOTER STRIP — bottom 5%: a solid charcoal band running the full width with one line of small cream monospace meta type, letter-spaced.

TYPOGRAPHY & TEXT (render each string exactly once, exactly as written):
- "RISO FAIR · 12–14 DEC · KOLKATA" — top banner, uppercase monospace, letter-spaced wide, charcoal #1A1A1A, small.
- "MONSOON" / "PRESS" — the two stacked wordmark lines, heavy condensed grotesk (like Druk Wide Bold), charcoal #1A1A1A, tight tracking, with a faint ink-skip texture.
- "2 COLOUR" / "HAND FED" — inside the vermilion circle sticker, cream #F2E8D5, small uppercase grotesk, two centred lines.
- "Three days of two-colour printing, live presses, and cheap paper." — info block, small serif (like Tiempos Text), charcoal, sentence case, four lines of width.
- "14 HARE STREET · 11AM–8PM · ENTRY FREE" — beneath the paragraph, uppercase monospace, charcoal, letter-spaced.
- "MONSOON PRESS · KOLKATA · @MONSOONPRESS" — footer band, cream monospace on charcoal, small and wide-tracked.
No other words anywhere on the sheet.

PALETTE: warm cream #F2E8D5 (paper field), deep indigo #1F3A6E (cloud bank, halftone gradient), vermilion #E2452A (rain dashes, sticker, one small accent tick), charcoal #1A1A1A (type, keyline, footer band), paper white #FFFFFF (sparing highlight in the cloud).

MOOD: humid, civic, hand-printed, understated, 1970s Bengali print-shop meets contemporary independent publishing; confident but quiet.

FINISH: authentic risograph texture — visible soy-ink grain, halftone dots with slight dot gain, second-colour misregistration, paper fibre, faint edge wear at the trim, no gloss and no digital gradient smoothing.

CONSTRAINTS: original design; no real logos, trademarks or watermarks; any glyph-like element must read as generic and not resemble any existing brand. Flat two-colour printing logic throughout — only the two ink colours plus paper. Crisp, correctly spelled lettering; render each quoted string exactly once; absolutely no extra or invented text. Behance-quality independent print-fair poster.

---

## Render check (the five failure modes)

| Check | Result |
|---|---|
| Text accuracy | Pass — all six strings correct, en-dashes intact, nothing invented |
| Zone drift | Pass — banner / hero / wordmark / sticker / info / footer all where specified |
| Palette bleed | Pass — strict two-ink-plus-paper logic held |
| Geometry | Pass — water tank, stairhead, tram wires, crows all coherent |
| Texture | Pass — halftone rosette + slight misregistration read as real riso, not filter |

**Knobs if you want a variant:** swap the hero to a tram interior or a printing press close-up;
move the sticker to overlap the "N"; run it as a 3-colour (add a mustard #E8A33D third pass).

**Reusable style layer** — worth saving as a preset (`save this style as kolkata-riso`):
MEDIUM hand-fed two-colour risograph · PAPER cream #F2E8D5 + fibre grain · INKS indigo
#1F3A6E + vermilion #E2452A · LINE flat, halftone-dot fills only · FONTS Druk Wide Bold +
Tiempos Text + mono · COMPOSITION generous cream negative space, type stacked low · FINISH dot
gain + 1.5 mm misregistration · AVOID soft digital gradients, gloss, 3D, airbrushed shading.
