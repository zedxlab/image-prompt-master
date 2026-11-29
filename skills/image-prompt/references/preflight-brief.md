# Gate 0 — Brief before pixels

For a **real, named brand** — a domain, a product page, an app, a repo, a shop — never design from
memory. Fetch first, brief second, pixels third. Ten lines of truth beat a beautiful poster that
promotes the wrong product.

This gate exists because of a specific failure: a promo was pasted in the chat, ten creatives were
built from it, all consistent, all beautiful — and then the site was opened. The wordmark was
`DropYaar` set in **serif**, the identity was **navy + violet mascot**, and the brand voice was
"Hey, yaar 👋" in three languages. The creatives had invented a blue/mint grotesk system for a brand
that never used it. The copy was right; the brand was fiction.

---

## 1 · When Gate 0 fires

**Fires** on any of these:

- the ask names a real product, brand, app, site, domain, repo, film, person or company;
- a URL appears anywhere in the request, the pasted copy, or the previous message;
- the words *their / its / the site / the logo / launch / pricing / plan* point at something real;
- the artifact is an **ad, hero, OG card, email header, social creative, landing page, poster for a
  real event or brand, app-store shot, banner**.

**Does not fire** for fictional brands (keep inventing freely), for pure style work ("a cyberpunk
street, no brand"), or for edit mode where the user's own supplied image is the only source of truth.
Even then, if a real mark is visible in their image, describe it, don't restyle it.

**Fires once per brand per session.** Write the brief to `briefs/<brand>-brief.md` and reuse it; the
whole set of ten creatives then shares one factual base.

---

## 2 · What to fetch, in this order

| # | Target | Why |
|---|---|---|
| 1 | Home page | the product's own one-line description, hero claim, voice |
| 2 | `/pricing` (or `/plans`, `/pro`) | **real numbers**: plan names, storage, per-file caps, link counts, currency, billing |
| 3 | `/faq`, `/about`, `/terms` | limits, caveats, what the product refuses to do — this is where the caution line comes from |
| 4 | `og:image` / social card | usually the cleanest real **wordmark lockup** on the whole site |
| 5 | Logo, favicon, mascot, illustration assets | shape, colour, and whether a character exists |
| 6 | Their own copy, verbatim | register: formal? chummy? Hinglish? which languages are offered? |
| 7 | Store listing / README / press page | positioning in one sentence, top three features, social proof |

**Tool reality:** `curl` on a Cloudflare-fronted site returns a 403 parking page — use `fetch_page`
for HTML and `curl -o` for asset URLs (assets usually download fine even when HTML is blocked). If
the page is a JS shell, fetch `/pricing` and `/faq` directly and read the meta description. Sample
brand colours **from the downloaded asset with PIL**, never by eye:

```python
from PIL import Image; from collections import Counter
im = Image.open("refs/og.png").convert("RGB")
Counter(im.getdata()).most_common(5)     # real background + fill hexes
```

---

## 3 · What the brief must answer

One screen, no prose padding. If a field is unknown, write `unknown` — never fill it with a guess.

```markdown
# <Brand> — pre-flight brief
fetched: <url> · <date>   ·   assets: briefs/refs/<files>

**What it actually does** — one line, in their words, quoted.
**Category** — what the viewer thinks it competes with.
**Real offer** — plan names, storage, per-file cap, link count, price, currency, billing cadence.
**Caveats they admit** — the caution line, verbatim.
**Identity**
  wordmark: exact casing + typeface class (serif / grotesk / mono) + weight
  mark: shape described in words, or "wordmark only"
  mascot: yes/no + what it is
  palette: 4–6 hexes with the element each one owns
  type system: one display face class + one text face class
**Voice** — register, language(s), an example sentence of theirs.
**Audience** — who they are actually selling to.
**Channels & aspects** — where this creative will live, and the aspect each needs.
**The one thing** — the single most persuasive true fact. The headline is built on this.
**Must be on the image** — CTA: coupon code + destination URL, or the real action.
**Do not say** — claims the site doesn't support, numbers not on `/pricing`, features absent.

---

## 4 · Logo rules — the part that is easy to get wrong

1. **Real mark exists → do not invent one.** Reproduce the wordmark *in type*, exactly: casing
   (`DropYaar`, not `DROPYAAR`, not `DROP YAAR`), serif vs grotesk, weight, tracking. If the site
   writes the name two ways (lockup vs prose), follow the **lockup** on the image and say which you
   followed in the assumptions line.
2. **A mascot is a brand asset, not a decoration.** If one exists, treat it as a specified element
   with a fixed position — or leave it out deliberately. Never substitute a generic 3D blob, coin,
   rocket or mascot-like shape for it.
3. **`generate_image` cannot paste a pixel-perfect logo.** So either (a) leave a clean, described
   logo zone with the wordmark rendered in type, telling the user the real asset drops in there, or
   (b) ask for the actual SVG/PNG path and composite it afterwards with PIL. Say which you did.
4. **Fictional brand → full freedom.** No fetching, no caution. Invent mark, palette, voice.
5. **Never** trace, approximate or "evoke" a real trademark for a different company, and never put
   a real brand's mark on invented product claims.

---

## 5 · Numbers, quotes, cautions

- A pasted promo is **inbound copy, not a spec sheet**. Cross-check every number against `/pricing`
  before it goes on an image. If they disagree, use the site's number and flag the discrepancy in
  the assumptions line — a wrong storage figure is a false ad.
- Keep their **exact** product nouns (`share links`, `Trash`, `My Vault`), not your synonyms.
- The caution line lives on the image, bottom, small, always: if the product only suits temporary
  or non-sensitive files, the ad says so. Trust converts better than omission.
- **A creative with no CTA is a wallpaper.** Coupon code and destination URL are image elements,
  not caption furniture — captions get stripped when an image is forwarded.

---

## 6 · Then, and only then

Run the normal 6 gates, with gate 5's palette **inherited from the brief** and no colour allowed
outside it. Add to CONSTRAINTS, verbatim:

> Use only the brand palette listed. Reproduce the wordmark exactly as specified. Do not invent a
> logo, emblem or mascot that is not described here.

After rendering, verify against the brief — not against memory:

- wordmark casing matches the lockup,
- every number matches `/pricing`,
- the CTA and the caution line are both present,
- nothing outside the brief's palette appears.

A creative that fails the brief is a re-do, however good it looks.
