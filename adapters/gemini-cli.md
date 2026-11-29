# Gemini CLI (and other GEMINI.md loaders)

Gemini CLI reads **`GEMINI.md`** for persistent context and has a native image model behind
`generate_image`-style tools in most configurations.

```bash
git clone https://github.com/zedxlab/image-prompt-master.git
./scripts/install.sh --agent gemini     # ~/.gemini/skills/image-prompt + a GEMINI.md pointer
```

Manual equivalent, if you prefer no script:

```bash
mkdir -p ~/.gemini/skills
ln -s "$(pwd)/image-prompt-master/skills/image-prompt" ~/.gemini/skills/image-prompt
printf '\n- Image work: follow ~/image-prompt-master/skills/image-prompt/SKILL.md and the standing rule in ~/image-prompt-master/AGENTS.md. Never prompt an image model bare.\n' >> ~/.gemini/GEMINI.md
```

**Model note** — Nano Banana / Gemini image models are the strongest in the set at **on-image text**
and at **multi-reference consistency**, and the weakest at long paragraphs of small type. Keep on-image
copy short, quote every string once, and cap the design at ~12 real strings; past that, ask for
simulated text blocks instead. Per-model adapter: `references/models/`.

**Reference images** — Gemini accepts several inputs at once. Label their roles explicitly
("Image 1 controls identity, Image 2 controls wardrobe, Image 3 controls location") and state the
invariants: "keep pose, face, background and lighting unchanged; change only the garment."
