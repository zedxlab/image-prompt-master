# Topic analysis — think before the prompt

Run this **before** any gate, taxonomy pick or style choice. The failure it prevents is the most
common one in AI imagery: a literal transcription. Somebody says "a dragon over a castle", the tool
draws a dragon over a castle, and the picture says nothing the sentence didn't already say.

An image has to **add** something: a point of view, a fact, a tension, an unexpected scale, a medium
that argues. This file is how you find that something in under a minute.

---

## 1 · The seven-question intake

Answer all seven, in one line each. Skip one and it defaults to the internet's average.

| # | Question | Why it decides something |
|---|---|---|
| 1 | **What is the subject, physically?** Count, size, material, state. | Without it, the model invents its own average object. |
| 2 | **Who is looking, and from where?** A shopper, a god, a child, a satellite. Height, distance, angle. | The viewer's stance is 40% of the image's meaning. |
| 3 | **What moment is it?** Before, during, after, long after. | "After" is nearly always more interesting than "during". |
| 4 | **What must be true in the picture?** The one fact a viewer should leave with. | This becomes the headline or the silhouette. |
| 5 | **What is surprising here?** The one thing that isn't expected. | If nothing surprises, the image is wallpaper. |
| 6 | **Which medium argues for it?** Photo, riso, clay, glass, blueprint, letterpress. | The medium is an argument, not a costume. |
| 7 | **What must not appear?** | Negatives are decisions, and they are free. |

**Then write the thesis in ≤8 words.** "A god who has outlived his temple." "Nine attachments, one
link." "Nobody's watching; that's the point." If the thesis is just the subject restated, you have
answered nothing — go back to question 5.

---

## 2 · The decomposition grid

Fill every cell for the subject. Empty cells are where generic images come from.

|  | Fill with |
|---|---|
| **Object** | material, finish, age, damage, one imperfection, one thing wrong with it |
| **Action** | what it is doing at 1/250 s — even objects have a state (settling, dripping, cooling) |
| **Context** | two props maximum, one of which should be slightly out of place |
| **Emotion** | what the viewer should feel in one word: relief, awe, unease, appetite, longing |
| **Tension** | the contrast pair: old/new, huge/tiny, sacred/cheap, clean/filthy, wild/engineered |
| **Taboo** | what a cautious art director would avoid — scale absurdity, ugliness, decay, boredom, silence |
| **Time** | hour, season, era, and how long since something happened |

**Worked example — "a dragon":** object = 40 m, wet-scaled, one broken horn, ash on the snout · action
= sleeping, mid-exhale, one eyelid not fully closed · context = a satellite dish and a prayer flag ·
emotion = unease · tension = mythic beast / cheap modern hardware · taboo = no knight, no fire breath ·
time = 4:50 am, blue hour, ten years after the last sighting.
Thesis: *the myth has outlived the believers.* That image is not "a dragon over a castle".

---

## 3 · Twelve angle generators (pick one, never two)

When the thesis is weak, run the subject through these until one clicks.

1. **Reversal** — the expected hero is absent; the aftermath is the subject.
2. **Scale violation** — the object at 3–10× plausible, one human for reference.
3. **Material swap** — render the subject in the wrong material: a cathedral in paper, a god in clay.
4. **Anachronism** — put the ancient thing in the modern frame, unremarked.
5. **Viewpoint** — from inside, from below, from a satellite, from the object's own eye.
6. **Documentary of the impossible** — photograph the myth as an ordinary news event.
7. **List as image** — the picture is a count, a spec sheet, a receipt, an inventory.
8. **Absence** — show only the imprint: the dent in the cushion, the ring on the table.
9. **Ritual** — mundane repetition made sacred by framing and light.
10. **Microscopic / macroscopic** — the same subject at a scale nobody uses for it.
11. **Bureaucratic** — the subject as a form, a file, a stamp, a warning label.
12. **Time-lapse in one frame** — three moments stacked in one composition (motion ghosts, layered exposures).

Each generator has a cost: 1–4 are safe and photogenic; 5–8 win awards; 9–12 are risky and memorable.
Say which you chose and why — one sentence.

---

## 4 · Then route

```
thesis (≤8 words)
   → category ............ references/verticals.md   (19 verticals: must-haves + traps)
   → medium/era/skeleton .. references/taxonomy.md    (one value per dimension)
   → escalation .......... references/escalation.md   (4–6 of 15 moves, 6 passes, score)
   → genre detail ........ ad-master.md / poster-master.md when it's commercial
   → gates ............... SKILL.md six gates, text locks, negatives
   → render, then verify by eye
```

The order is not negotiable: **analysis → category → medium → escalation → gates.** Skipping straight
to style is why so much generated work looks like the same image in twelve costumes.

---

## 5 · Two failure modes to name out loud

**Literal transcription.** The prompt restates the request with better adjectives. Test: does the image
say something the request didn't? If no, it is a stock photo with a budget.

**Free association.** The prompt chases mood and forgets the subject — a beautiful haze in which
nothing is legible. Test: can a stranger name the subject in one second? If no, it is a wallpaper
screenshot, not an image.

The narrow road between them: **a specific fact, in an unexpected frame, in a medium that argues for
it.** That is the whole skill, compressed.

---

## 6 · Output shape — put this in your reply before the prompt

Three lines, no more. It proves the analysis happened and lets the human redirect before you spend a
render:

```
Thesis: <≤8 words>.
Angle: <one of the twelve> — chosen because <one clause>.
Medium: <one value per taxonomy dimension, compressed>.
```

Then the gated prompt, then the image. If the human rejects the thesis, you have lost 40 seconds, not a
whole set.
