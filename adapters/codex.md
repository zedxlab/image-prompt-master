# Codex CLI (and ChatGPT / Codex agents)

Codex reads **`AGENTS.md`** natively — that file is already at the repo root, written as a bootstrap.
So the shortest possible install is: clone, then let Codex read it.

```bash
git clone https://github.com/zedxlab/image-prompt-master.git
cd image-prompt-master
codex "read AGENTS.md and adopt the image-prompt skill"
```

**Skill path** — `~/.codex/skills/image-prompt/` for a persistent install:

```bash
./scripts/install.sh --agent codex
# copies the tree to ~/.codex/skills/image-prompt and appends a pointer to ~/.codex/AGENTS.md
```

**Per-project install** — drop a one-line `AGENTS.md` in the project root:

```markdown
For every image request, follow the image-prompt skill at
~/image-prompt-master/skills/image-prompt/SKILL.md plus the standing rule in
~/image-prompt-master/AGENTS.md. Never prompt an image model bare.
```

**Tools** — Codex itself has no image endpoint. Bind one of: an MCP image server, `$IMAGE_API_URL`
with `$IMAGE_API_KEY`, or the `openai images generate` / `gemini` CLI. Otherwise work in prompt-only
mode and hand over the finished prompt + negatives.

**Why the AGENTS.md route matters here** — Codex tends to be terse and literal. The standing rule in
`AGENTS.md` §2 exists precisely to stop it forwarding a one-line request straight to a model, which is
the default behaviour you do not want for visual work.
