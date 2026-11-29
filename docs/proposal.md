# Proposal — how to make the skill sharper and the repo worth trusting

Written against the repo as it actually is today: **66 files, 46 tracked, 1.6 MB, 3,812 lines of
references across 24 files**. Not a wishlist — each item says what breaks without it, the effort, and
what "done" looks like. Ordered by impact per hour.

---

## 0 · The uncomfortable fact first

**20 files are untracked.** The public repo still reflects roughly v3.0; everything since — Gate 0,
the genre playbooks, taxonomy, escalation, ad-master, poster-master, topic-analysis, the 19 verticals,
adapters, plugin manifests, the validator — exists only in this workspace. Every hour of new work adds
to the gap.

Before any enhancement: **commit and push what exists.** A v4.1 that lives in one folder on one machine
is a v0.

```bash
git add -A && git commit -m "feat: v4.1 — gate 0, taxonomy, escalation, verticals, adapters, plugin"
git tag v4.1.0 && git push origin main --tags
```

---

## 1 · Skill enhancements

### P1 · A prompt linter — `scripts/lint-prompt.py` *(effort: half a day, impact: highest)*

The quality law is 11 rules long and nothing enforces it. A linter turns the law into a gate that runs
in under a second, before any render is spent.

```bash
$ python3 scripts/lint-prompt.py prompts/cafe-poster.txt
FAIL  no hex palette                     — add 4–6 hexes with roles
FAIL  no written negatives               — add CONSTRAINTS
WARN  only 1 zone with a %               — named zones are the top lever
WARN  no imperfection named              — perfection reads as CGI
PASS  text quoted once, 6 strings
PASS  aspect stated (4:5)
score 3/10 — do not render
```

Checks, all regex/parse-able: ≥4 hexes with distinct roles · quoted strings each appearing once ·
aspect present · ≥3 zones with `%` · one light recipe keyword · one imperfection clause ·
negatives present · no banned filler ("masterpiece, 8k, trending on artstation") · ≤12 real strings ·
brand wordmark locked if a real brand is named.

**Done when:** `lint-prompt.py` runs in CI on the golden set and rejects three deliberately bad prompts.

### P2 · An eval harness + golden set *(1 day, impact: highest)*

Right now quality claims are anecdotes from single renders. Twenty cases with written checklists turn
that into a number you can watch move.

```
evals/
├── cases/001-riso-gig-poster.json      # input, expected checklist, drift log
├── cases/002-dropyaar-ad.json
├── ...
├── run.py                              # renders (optional), checks, writes results.json
└── results.json                        # string accuracy, aspect, palette drift, verdict
```

Automated where possible: aspect ratio, palette drift (mean nearest-hex distance against the declared
palette), file existence, string presence by percentage of listed strings found. Human-scored where not:
the 7-criteria rubric from `escalation.md` §7.

**Done when:** a table exists in `docs/` saying "string accuracy 94% over 20 cases, palette drift ΔE 6.2"
— and every release regenerates it.

### P3 · Typeset-in-post pipeline — `scripts/composite.py` *(1 day, impact: very high for ads/posters)*

The single biggest failure mode is on-image text. The fix is boring and reliable: **ask the model for a
type-free plate, then set the type yourself.**

```
1. render plate   → "no text anywhere, leave the top 22% empty for type"
2. composite      → PIL/HTML: real font, exact strings, measured hierarchy, safe margins
3. verify         → zero spelling risk, zero invented copy, pixel-exact CTA
```

Also gives: multilingual type (Devanagari/JP) that image models mangle, true brand fonts, and
re-editable copy without re-rendering the image.

**Done when:** one ad is produced end-to-end this way and the prompt-linter stops being necessary for
that class of work.

### P4 · Brand memory + Gate 0 cache *(half a day)*

Gate 0 already fetches a brand; it should also **remember** it.

```
brands/<slug>.json   { wordmark, typeface class, palette[{hex, role}], voice, cta, cautions, fetched_at }
brands/<slug>.md     the one-screen brief, human-readable
```

Next session: no re-fetch, no re-guess, and a ten-creative set can't drift. Invalidate on `fetched_at`
older than 30 days.

### P5 · `scripts/compile.py` — one canonical prompt, six model dialects *(half a day)*

The skill writes one canonical prompt; models want different syntax. Compile step:

| target | what changes |
|---|---|
| `--model mj` | `--ar`, `--style`, `--no` list, `::` weights |
| `--model flux` | no negatives (drop the section), shorter clauses |
| `--model gemini` | plain prose, ordered sections, role-labelled references |
| `--model gpt-image` | full structure, negatives as CONSTRAINTS prose |
| `--model api-string` | 11-line compact form, ≤250 words, hexes early |

**Done when:** `compile.py --model mj prompt.md` emits something you'd paste without editing.

### P6 · Reference consolidation *(1 day, impact: navigability)*

24 files is past the point where an agent reliably picks the right one, and there is real overlap:

| Overlap | Files | Recommendation |
|---|---|---|
| Reverse prompting | `reverse-prompt.md` + `-framework.md` + `-categories.md` (185 lines) | merge → one 200-line file |
| Archetypes | `templates.md` (495) + `anatomy.md` (153) + `archetypes.md` (154) | merge anatomy+archetypes into templates → one 600-line library with a table of contents |
| Category content | `category-playbooks.md` (161) + `verticals.md` (329) | keep both but re-scope: playbooks = **commercial furniture**; verticals = **subject physics**; add a 6-line pointer at the top of each so neither is read by mistake |
| Misc | `generation.md` (49) | fold into `protocol.md` |

Target: **24 files → 18**, each with a one-line purpose header and a "read this when" line.

### P7 · Series & consistency contracts *(half a day)*

Campaigns, not single images, are the real use case. Add `references/series.md`: the consistency
contract (what must stay identical across N artifacts: palette roles, type scale, logo zone, one brand
device, grain level), the character-consistency rules (role-labelled references, invariants list), and
a per-series checklist. Ten DropYaar creatives showed exactly where this hurts.

### P8 · Negative library + fragment library *(half a day)*

Turn prose negatives into data: `library/negatives.json` (by artifact type: poster / ad / portrait /
product / UI / fashion), and `library/fragments.md` — reusable tested blocks (light recipes, material
micro-facts, paper stocks, camera rigs) that prompts cite by name instead of re-describing. Cuts prompt
length ~20% and removes drift between prompts.

### P9 · Post-render critique checklist *(2 hours)*

A 10-tell anti-slop pass the agent must fill in after every render: plastic skin · symmetric
everything · glow instead of light · floating subject · three light directions · invented copy ·
no imperfection · palette outside the list · text cropped at an edge · stock-photo "premium".
Lives in `troubleshooting.md`; referenced by `SKILL.md` verify step.

### P10 · CI + automation *(1 hour)*

`.github/workflows/validate.yml` on every push: `validate-skill.py` · `lint-prompt.py` on the golden
set · markdown link check · `count-capabilities.py` printed in the summary · assert the plugin version
matches `SKILL.md` metadata.version. Failing CI on a broken reference link is worth more than any
documentation about keeping links working.

---

## 2 · Repo cleanliness

### Current problems

1. **20 untracked files** — the public repo lags a full version.
2. **`image-prompt-skill.zip` (164 K) is committed** — a build artifact that goes stale silently; will
   confuse `/plugin` installs and bloats every clone.
3. **No `.gitignore`, no `CHANGELOG`, no `CONTRIBUTING`** — while the frontmatter claims 4.1.0.
4. **Examples live in four places**: `assets/`, `examples/`, `skills/image-prompt/demo/`, and doc
   references. A reader can't tell which is canonical.
5. **`assets/monsoon-press-poster.jpg` is 636 K** — 40% of the repo for one hero image.
6. **References flat in one folder** (24 files).
7. **No `docs/media` naming convention** — future galleries will collide.

### Proposed tree

```
image-prompt-master/
├── README.md                     ← rewritten (see §3)
├── AGENTS.md                     ← agent bootstrap, unchanged role
├── CHANGELOG.md                  ← 3.2.0 → 4.1.0 reconstructed, then per release
├── CONTRIBUTING.md               ← how to add a reference, the one-reference-per-month rule
├── LICENSE
├── .gitignore                    ← *.zip, brand caches, evals/results, .DS_Store
├── .github/workflows/validate.yml
├── .claude-plugin/{plugin,marketplace}.json
├── skills/image-prompt/
│   ├── SKILL.md                  ← 40-line table of contents, details pushed into references
│   ├── references/
│   │   ├── core/                 protocol · taxonomy · escalation · topic-analysis
│   │   ├── genres/               ad-master · poster-master · verticals · category-playbooks · series
│   │   ├── craft/                style-components · fonts-palettes · negatives · fragments
│   │   ├── workflows/            preflight-brief · edit-remix · edit-recipes · reverse-prompt · troubleshooting
│   │   ├── library/              templates · recipes · gold-examples · styles
│   │   └── models/               8 adapters
│   ├── CREDITS.md · LICENSES/
│   └── demo/ → moved to /examples
├── adapters/                     6 runtime notes + README
├── scripts/                      validate-skill · lint-prompt · count-capabilities · compile · install
├── evals/                        cases · run.py · results.json
├── examples/
│   ├── briefs/                   filled Gate 0 briefs
│   ├── renders/                  the proof images, compressed to ≤200 K each
│   └── prompts/                  the exact prompt behind each render
├── brands/                       (gitignored) brand memory from Gate 0
└── docs/
    ├── capability-map.md · repositories.md · proposal.md
    └── media/                    web-sized images used by docs
```

Rules that keep it clean: **one canonical example per claim**, images ≤200 K and always paired with
their prompt, no build artifacts in git (zip lives on the release page), folder purpose stated in a
one-line `README.md` in every directory.

---

## 3 · README — structure that decides in 15 seconds

The current README is accurate but reads like a manual. The rewrite should answer, in this order:
*what is this → can I install it in one command → prove it works → how does it think → where is
everything → who made it.*

```
1  Hero           one image, one line, three badges (version · license · 32/32 validated)
2  One command    the install block, no alternatives yet
3  Proof          three before/after pairs: plain prompt → gated prompt → render
                  (the cat control vs the escalated set is the strongest asset we own)
4  What it does   a 2-column table: 5 modes | 19 verticals (compressed to one line)
5  How it thinks  the pipeline in 8 lines of ASCII:
                     analyse → thesis → angle → route → escalate → gates → render → verify
6  Coverage       the 286-capability counts, one table, linked to docs/capability-map.md
7  Install        all six runtimes, one line each, linked to adapters/
8  Repo map       the tree above, with a one-line purpose per folder
9  Validate       the 6 commands a sceptic can run in 60 seconds
10 Credits        upstream + round-two + round-three + round-four repos, grouped
11 License
```

Above-the-fold rules: **no paragraph longer than three lines**, every claim followed by an artefact
that proves it, no feature without a file link.

---

## 4 · What to delete (the kill list)

Adding is easy; subtracting is what keeps a skill usable.

- `image-prompt-skill.zip` from git → release asset.
- `assets/` folder → `examples/renders/`, images recompressed.
- `generation.md` → merge into `protocol.md`.
- `reverse-prompt-framework.md` + `-categories.md` → merge into `reverse-prompt.md`.
- `anatomy.md` + `archetypes.md` → merge into `templates.md`.
- Duplicated hero images in docs → one canonical per page.
- Any reference not linked from `SKILL.md` or a playbook → either link it or delete it.

Net effect: ~24 references → 18, repo ~1.6 MB → under 900 K, and every file reachable from `SKILL.md`
in one hop.

---

## 5 · Suggested order of work

| # | Item | Effort | Why now |
|---|---|---|---|
| 1 | **Commit + tag + push v4.1** | 10 min | Stop the gap widening |
| 2 | `.gitignore`, remove zip, CHANGELOG | 30 min | Repo hygiene before growth |
| 3 | `lint-prompt.py` | 4 h | Enforces the law we already wrote |
| 4 | README rewrite + repo restructure | 4 h | First impression is the product |
| 5 | CI workflow | 1 h | Locks in everything above |
| 6 | Evals + golden set | 1 day | Turns claims into numbers |
| 7 | Typeset-in-post pipeline | 1 day | Kills the #1 failure mode |
| 8 | Reference consolidation | 1 day | Keeps the skill readable as it grows |
| 9 | Brand memory · compile.py · series contract | 1.5 days | Multi-artifact consistency |
| 10 | Docs site (GH Pages) from references + galleries | 1 day | Distribution, not a rewrite |

Days 1–5 are one working session and change how the repo reads. Everything after is compounding.
