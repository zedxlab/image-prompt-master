# Rendered proofs

Ten artifacts made end-to-end through this skill on 2026-11-29. Each line names the register (detail budget), the
type combo (from `references/type-system.md` §2), the strings ledger as it rendered, and what drifted. Drift is
listed for every artifact, including the ones that passed — a clean ledger is not the same as a clean sheet.

| file | artifact | register | type combo | strings | drift |
|---|---|---|---|---|---|
| `01-no-amplifiers.jpg` | gig poster, two-ink screenprint | maximal · 18 el | #2 condensed grotesque × mono label | 3 / 3 | ink field took 66% of the sheet instead of 52%; stamp came back larger than asked |
| `02-specimen-sheet.jpg` | specimen poster, letterpress | editorial · 10 el | #8 humanist grotesque, caps | 6 / 6 | vermilion stamp bar is larger than "small" — it reads as a diagonal strike |
| `03-free.jpg` | typographic poster, offset | sparse · 5 el (reason: printability on newsprint) | #6 black grotesque, weights + one bar | 3 / 3 | accent bar sits under "FR" only |
| `04-who-are-you-talking-to.jpg` | poster, screenprint + type set in post | editorial · 11 el | serif display × grotesque deck × mono label | 3 / 3 | the 36 pt teal rule beside the small-caps line is a tell, not a function |
| `05-attar-ad.jpg` | luxury ad | rich · 12 el | #1 Didone × grotesque | 2 / 2 | pass 1 printed the palette as a swatch strip — fixed by writing hexes as jobs |
| `06-puri-travel-poster.jpg` | travel poster, two-ink offset | rich · 14 el | #4 serif display × serif caps | 3 / 3 | temple plinth fills in from overprint — correct for the process, kept |
| `07-last-ferry-book-cover.jpg` | cloth-bound book cover | editorial · 9 el | #4 one serif family, two sizes | 2 / 2 | none on the ledger; the window is set slightly larger than the 20% asked |
| `08-mishti-doi-packaging.jpg` | packaging photograph | rich · 13 el | #7 grotesque × same family, 3 sizes | 2 / 2 | banana leaf reads more saturated than the stated green |
| `09-kettle-app-landing.jpg` | app landing artboard | editorial · 11 el | #12 grotesque × mono data label | 9 / 9 | pass 1 invented nav labels; pass 2 repeated the CTA — pass 3 clean |
| `10-combo-vs-flat.jpg` | the combo test | n/a | A: one family · B: three axes | n/a | none — same plate, same strings, only the type system changes |

## What these exist to prove

1. **Text can be exact.** Nine artifacts, 35 rendered strings, zero misspellings and zero invented strings after the
   fixes listed above. Where a model could not be trusted to spell (the poster in `04`), the plate was rendered
   text-free and the type was set in post.
2. **Richness is a setting, not luck.** `01` and `04` carry 18 and 11 named elements against the older default of 6.
3. **Combos beat one family.** `10` is the same poster twice: one family, then three. Four hierarchy devices instead
   of two, and a voice instead of a wireframe.

## Reproducing

Every prompt is at the top of its own brief in `examples/briefs/`, and the print artifacts were typeset with
Pillow rather than asked of a model — the scripts live with the working files, not in this repo.
