# Changelog

All notable changes to **image-prompt**. Versions follow the frontmatter `metadata.version` in
`skills/image-prompt/SKILL.md`, and `scripts/validate-skill.py` fails if this file and the
frontmatter disagree.

---

## 4.7.0 — 2026-11-30 · the fast lane

Speed was never in the render. It was in the writing, so the writing became a compiler.

- **`intake.py --prompt`** assembles a finished prompt from the brief — opening, register and element count, palette
  with jobs, unnumbered elements, type combo, highlight, quoted strings, detail-budget line, negatives — in **~0.1 s**,
  and `--lint` prints the verdict in the same call.
- **`--batch briefs.txt --out prompts.md`** compiles a whole set: six briefs in **71 ms**, all six lint-clean.
- **`SUBJECTS`** — subject-level vocabulary and palettes for ten common products (sneaker, kettle, attar, soap, coffee,
  book, burger, phone, candle, camera). The genre row alone was producing brass-kettle colours for a sneaker.
- **Copy furniture is filtered out** of compiled prompts: "claim-lite copy", "CTA", "legal line" are how invented text
  gets in.
- **`IP_TAIL`** is now standard in every compiled prompt after a real render came back with a swoosh-like mark on the
  shoe. A trademark on the product is a Floor violation, not a detail.
- **Law 17** and the AGENTS.md rule. Validator 59/59.

## 4.6.0 — 2026-11-30 · the gate on the output

Fifty-nine checks watched the skill's own text and none watched a prompt. That is the gap this closes.

- **`scripts/lint-prompt.py`** — lints a *finished prompt* before a render is spent. Blocking: unquoted strings, fewer
  than five negatives, no detail-budget line, a single-family type combo, `(1)…(16)` element lists, hype words, and
  unproven claims printed as fact. Warnings: hex count out of 3–7, no percentages or ratio, missing negative tail, no
  lens/aperture/K on a photographic prompt, over 340 words, no "flat / no mockup" for a flat artefact.
  Scores 0–100 and exits 1 on a blocking failure, so it can sit in CI.
- **Plate mode.** A render that deliberately carries no glyphs ("typeset in post") is judged on geometry, not on type —
  the workflow that made the poster with the exact strings possible is now a first-class citizen.
- **`examples/prompts/`** — two prompts that pass the gate, one poster (combo #2) and one product ad (combo #1).
- **Docs stop lying.** README, AGENTS.md and the three adapters hardcoded "17/17", "46 checks", "32/32", "22 files" and
  "24 references" — numbers that were wrong for two versions. They now print the real count, and the validator **fails
  if a hardcoded count reappears**. Total: 59 checks.
- Regression finding: the linter flags two of our own delivered poster prompts for running one type family. They were
  written before the combo law existed; the finding stands rather than being smoothed over.

## 4.5.0 — 2026-11-30 · type combos

The old rule said "two families, and one is fine for UI/editorial", which in practice produced one grotesque at four
sizes across a whole shelf of work. That is not typography, it is a wireframe with words.

- **Twelve numbered combos** in `references/type-system.md` §2, each with its contrast axis, what it signals, and what
  it is for — Didone × grotesque, condensed × mono, slab × grotesque × tabular, serif × small-caps, hairline × typewriter,
  black × extended, geometric × slab, humanist × old-style, high-contrast × tracked mono, hand-lettered × grotesque,
  grotesque × italic accent, and the three-family broadsheet combo.
- **Five roles** (display · deck · body · label · accent) with size and tracking per role, and a role map for each artefact.
- **The contrast test:** two roles may not share family *and* weight *and* case. A combo that collapses into one face at
  several sizes is a defect.
- **One family now needs a written reason** — and then all five levers (weight, case, size, tracking, colour) must be used.
- `scripts/intake.py` returns a combo number, the three families and the axis; **law 15** and `AGENTS.md` rewritten;
  validator 57/57.

## 4.4.0 — 2026-11-29 · intake, type system, highlight ladder

- **`scripts/intake.py`** — a loose prompt goes in; out comes the same keywords the user used, each one modified
  into a rendering instruction, plus register, element vocabulary for the nearest topic, type system, one highlight
  technique, the strings ledger, the negatives, and related reference images scored from a local index.
- **`scripts/build-ref-index.py`** — tags local images from filename + sidecar, writes `references/ref-index.json`
  (157 images, 229 tags). No embeddings: a token index you can read is worth more than a vector you cannot.
- **`references/type-system.md`** — two families with jobs, three sizes on a 1.5× ladder, tracking that tightens as
  size grows, and the highlight ladder with its banned combinations.
- **Laws 15 and 16** in `SKILL.md`, mirrored in `AGENTS.md`. Validator 57/57.
- **Measured failure, folded back in:** a 16-element budget written as `(1)…(16)` came back printed with sixteen
  numbered badges, and a "max size" title came back rotated 90°. Element lists are now unnumbered and the anti-number
  negative is standard. The fix was re-rendered in the same session and passed.

## 4.3.0 — 2026-11-29 · the detail budget

A measured failure, not a hunch. Four briefs were run twice — once as a one-line prompt, once through
this skill. The skill was correct 4/4 and the one-liners 1/4, but the one-liners *looked better*: 19
visible elements against 6. Counted by hand from the renders, in `evals/` of the working repo. The
cause was mechanical, not aesthetic — a short prompt is high entropy, so the model fills the frame
from its prior; eighteen negatives delete eighteen classes of element.

- **The density dial** — `sparse` 3–5 · `editorial` 6–9 · `rich` 10–16 · `maximal` 17–30 elements,
  declared before writing. `sparse` now needs a written reason; restraint is a decision, not a default.
- **The element vocabulary, per topic** — 27 topic rows × four columns (hero detail · secondary
  elements · typographic furniture · honest imperfection), so a budget can be filled with material
  instead of with invented copy. → `references/detail-budget.md`
- **The budget line** — every prompt now closes with *"Detail budget: the N elements listed above,
  nothing else added."*
- **Law 14** in `SKILL.md`, the same rule in `AGENTS.md`, and four new validator checks (50 total).

## 4.2.0 — 2026-11-29 · the enforcement release

Five ideas taken from five repos, each one fixing something this skill could describe but not
enforce. No new files in `references/` — the library got denser, not bigger.

**Tiered gates.** The eleven quality laws were all shouting at the same volume, so none of them bit.
Gates now come in three tiers — **Floor** (never ships, a violation is a re-do), **Reflex** (the
model's default, overridable only with a stated reason), **Finish** (craft, never blocks).
*From `Nutlope/hallmark`.* → `SKILL.md` § Tiers, `references/protocol.md` § Tiers.

**The carrier rule.** Every poster/ad prompt must name what physically holds the image — photo crop,
ink block, paper cutout, specimen, texture window, printed illustration, or the type itself. Without
a carrier the model invents a glossy render. *From `LiamGvchi/gc-minimal-zine-poster`.*
→ law 12, `references/poster-master.md` §9.

**The ink budget.** One dominant plate, one narrowly assigned accent; two inks means two inks; grey
is a halftone plate, not a gradient; the paper stock counts as a hex. *From
`yanliudesign/mono-color-skill`.* → `references/poster-master.md` §10.

**The evidence ledger.** Ad copy may only say what the brief can prove. Every claim is tiered
*proven / soft / banned* before a single adjective is written; banned claims leave the brief rather
than getting softened in the prompt. One frame resolves one purchase decision. Marketplace musts
(white ground, ≥85% fill, no overlay text) are prompt fields, not post-render patches. *From
`feichanggege/ecommerce-visual-copywriting-skill` and `motiful/product-shots`.*
→ law 13, `references/ad-master.md` §9–10.

**Three reverse-mode checks.** Leak check (a borrowed style drags its subject along), the
ten-dimension style fingerprint, and root-cause repair — change only the 1–2 sentences that caused
the miss, keep what worked. Plus a zero-fabrication rule for camera and software names. *From
`LunarXuan/image-prompt-reverse`.* → `references/reverse-prompt.md`.

**Retrieval instead of recall.** `scripts/find.py <keyword>` greps all 24 references and returns the
top three *sections* with line numbers; `--list` prints the index. Headings score 3× body text, so a
section *about* risograph outranks one that mentions it once.

**Housekeeping.** `image-prompt-skill.zip` (164 K) removed from the tree — it is a release asset and
it goes stale silently. `.gitignore` extended (python, OS, `dist/`). `assets/` re-encoded 840 K → 372 K.
Validator 32 → 46 checks, now including the doctrine that must never silently disappear.

---

## 4.1.0 — 2026-11-28 · analyse first, then design

- **`references/topic-analysis.md`** — the mandatory step before any prompt: thesis in eight words,
  one creative angle from twelve generators, then the medium. *"A dragon"* is not a prompt; *"the
  myth has outlived the believers"* is. Shown to the human as three lines before rendering.
- **`references/verticals.md`** — 19 verticals (anime, portrait, fantasy, cinematic, 3D, fashion,
  landscape, architecture, logo, pets, historical, product, tattoo, game, memes, food, dark fantasy,
  minimal, 3D typography), each with must-haves, traps and a starter block.
- **Affect lock** (`references/escalation.md` §6b) — a named feeling is a requirement, not a
  starting point. Escalate *inside* cute/cosy/calm/epic/funny/premium; never against it with irony.
- Gate 0 extended to sample the wordmark and palette off a real site before designing.

## 4.0.0 — 2026-11-27 · ad and poster depth

- **`references/ad-master.md`** — seven phases compressed into one session, the psychology pillar
  map, twenty archetypes with copy systems, four-slot copy hierarchy, lighting/material recipes, UGC
  honesty mode, and a four-variant test matrix.
- **`references/poster-master.md`** — the distance contract, eighteen genres with their native
  furniture, seven grids, typography furniture, print process → prompt language, ten ownable devices.
- **`references/escalation.md`** — fifteen escalation moves for turning an ordinary prompt into an
  extraordinary one, with the affect lock and a scoring row for brief fidelity.
- **`references/taxonomy.md`**, `category-playbooks.md` — classification before design.

## 3.1.0 — 2026-11-26 · Gate 0

- Pre-flight brief for any real named brand: fetch the home page, `/pricing`, `/faq`, the `og:image`
  and the logo; sample real hexes with PIL; write a one-screen brief before any pixels.
- `references/preflight-brief.md`; the "real brand = fetched brand" law.

## 3.0.0 — 2026-11-25 · the merge

- Six-gate protocol × nine-block skeleton, thirteen archetypes, twenty-nine scene recipes, twenty
  edit recipes, reverse-prompt framework, verify-the-render loop.
- Merged from the best of the image-prompting skill repos rather than wrapping one — see
  `docs/repositories.md` for the sources and what each contributed.
