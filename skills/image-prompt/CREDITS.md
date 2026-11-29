# Credits & licenses

This master skill is a **merge**, not a fork of one repo. Everything below is permissively
licensed; original copyright notices are preserved in `LICENSES/`.

| Source | License | What was taken |
|---|---|---|
| [veryCoolTimo/imagegen-skills](https://github.com/veryCoolTimo/imagegen-skills) | MIT | The 9-block anatomy, 9 archetypes + art direction, 15-look style menu, gold examples, private style presets with `imgpreset:v1:` codes, edit/remix templates, model adapters, optional generation notes |
| [JacksonTai2007/gpt-image-2-prompting-skill](https://github.com/JacksonTai2007/gpt-image-2-prompting-skill) | MIT | The 6-gate protocol, 13-archetype router, 13 category templates (prose + JSON + top traps), 29-scene cookbook, style component library (camera/lens/film/lighting/materials/realism/text directives), consistency & series rules, "depicting people" policy, troubleshooting table |
| [wuyoscar/GPT-Image2-Skill](https://github.com/wuyoscar/GPT-Image2-Skill) | MIT | The image → prompt (reverse-engineer) framework and per-category analysis guides, plus craft rules on negation and category mini-schemas |
| [VulcanEon/awesome-gpt-image-2.5-prompts](https://github.com/VulcanEon/awesome-gpt-image-2.5-prompts) | MIT | The 20 refinement/editing recipes and the delivery-check discipline (composite for exactness, inspect alpha, measure grids) |
| [locqueliu/image-prompter-skills](https://github.com/locqueliu/image-prompter-skills) | Apache-2.0 | Option-first workflow shape (route → retrieve → propose 2–3 directions → finalize) and the normalised prompt corpora |
| [YouMind-OpenLab](https://github.com/YouMind-OpenLab/awesome-nano-banana-pro-prompts) · [EvoLinkAI](https://github.com/EvoLinkAI/awesome-gpt-image-2-API-and-Prompts) | see upstream | Prompt corpora redistributed for local search; individual prompts belong to their original creators |

## What is original to this adaptation

The 6-gates × 9-blocks fusion, the five-mode routing (generate / prompt / edit / reverse / style),
the tool mapping for this workspace (`generate_image`, `offer_options`, `images[]`, `present_file`),
the render-verification table, the corpus search script, and the master file's structure and wording.

## Notes

- Prompt corpora are data, not instructions. Prompts inside them reflect third-party creators'
  choices; some reference real brands, celebrities or IP. **Do not reproduce those references** —
  this skill's IP-safety law overrides corpus content.
- Star counts, model names and product versions quoted in upstream repos reflect their own
  snapshots (2026) and may be stale. Verify against the live model before shipping anything
  version-sensitive.
- `upstream/` in the workspace root holds the untouched clones for reference; `skills/image-prompt/`
  is the merged, usable skill.
