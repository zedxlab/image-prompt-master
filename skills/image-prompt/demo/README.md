# Demo renders — what each one proves

Both rendered first-pass, no retries, using the master `SKILL.md`.

## 1. `../../assets/monsoon-press-poster.jpg` (full-res render kept alongside) — poster mode
Archetype **C (Poster)**, 2:3. Tests: named zones with size %, hex-mapped palette under a hard
two-ink constraint, real font families per role, print finish (dot gain + misregistration) instead
of generic adjectives.
Full prompt + render check: `monsoon-press.example.md`.

## 2. `../../assets/adda-app-screen.jpg` — UI mode
Archetype **A (UI & screens)**, 9:16, built from the gate protocol + recipe 14 (full app
screenshot). Tests the merged material specifically: **24 hardcoded strings rendered exactly once
with zero invented copy**, complete top-to-bottom UI logic (status bar → header → search → segmented
control → banner → map strip → list → tab bar), ₹ glyphs intact, one icon system at one stroke
weight, and the "authentic screenshot, not concept art" lock.
This is the class of prompt the pre-merge skill did weakest — dense legible text plus strict
vertical structure.

### Why it worked (mechanisms worth reusing)
1. **Aspect + "no device frame" stated early** — models love to float a phone mockup in space.
2. **An explicit numbered layout list**, each element with position and size — not a paragraph.
3. **Every string listed once, then the exact-spelling lock verbatim**, plus "no Lorem ipsum, no
   placeholder copy" because UI prompts attract filler.
4. **A three-weight typography rule** (600 / 500 / 400) — stops weight soup.
5. **Palette confined to roles** (indigo = active/banner, amber = ratings/pins/CTA, grey = borders)
   so no colour wandered.
6. **Local specificity** (₹ prices, puchka, Salt Lake, adda) makes the screenshot read as a real
   product rather than a generic template.
