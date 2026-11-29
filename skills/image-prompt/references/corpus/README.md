# Prompt corpus (local, searchable)

~5,100 real, community-authored prompts, normalised to one JSON-lines shape and gzipped.
**Search it, don't load it.** Reading the whole thing would blow the context budget; the script
streams it and prints only what matched.

```bash
python3 search_corpus.py --stats
python3 search_corpus.py "risograph poster" -n 3
python3 search_corpus.py "expression grid" -n 2 -w 60
python3 search_corpus.py "logo" --corpus gpt --full
```

| File | Prompts | Schema |
|---|---|---|
| `prompts.ndjson.gz` | ~4,900 | Nano Banana Pro set. Readable strings live in `locale_variants[lang]` → `title`, `description`, `prompt_text` (often a JSON prompt with `{argument name=…}` placeholders) |
| `gpt-image-prompts.ndjson.gz` | ~190 | GPT-Image set. `title`, `category`, `prompt_text`; many rows are metadata-only (`missing_fields` lists what's absent) |
| `categories.json` | — | Category index for the Nano Banana set |

## How to use it well

- **Steal mechanisms, not whole prompts.** A constraint cluster ("strict_identity_lock: true"),
  a JSON shape, a lighting phrase — extract and recombine.
- **Prefer rows with a non-empty `prompt_text`.** Metadata-only rows are previews without prompts.
- **Treat it as evidence of what works, not as truth.** Nothing here is verified against a model
  this workspace can reach; many prompts target models we don't run.
- **IP override.** The corpus contains real brand names, celebrities and IP references. Our own
  IP-safety law wins: never reproduce a real brand, logo, watermark, or a recognizable real person
  unless the user supplied that photo.

## Provenance

Normalised corpora from `locqueliu/image-prompter-skills` (Apache-2.0), derived upstream from
YouMind-OpenLab and EvoLinkAI prompt collections. Individual prompts remain the property of their
original creators. Redistributed here for search only — see `../../CREDITS.md`.
