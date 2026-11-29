# OpenClaude

An open-source, Claude Code-derived CLI (`Twigpine/openclaude`, mirrors on GitLawb) that runs the same
skill format against OpenAI / Gemini / DeepSeek / Ollama / Codex and 200+ OpenAI-compatible backends.

**Skill path** — identical tree: `~/.claude/skills/image-prompt/`. OpenClaude reads Claude-Code-style
skills out of the box, so there is nothing to convert.

```bash
git clone https://github.com/zedxlab/image-prompt-master.git
./scripts/install.sh --agent openclaude     # symlinks into ~/.claude/skills/image-prompt
```

Or point at this repo directly instead of copying:

```
# in your project, so OpenClaude picks the rule up contextually
ln -s "$(pwd)/image-prompt-master/AGENTS.md" ./AGENTS.md
```

**Also reads `AGENTS.md`** at the repo root — ours is written as an agent bootstrap, so it does double
duty: install instructions plus the standing rule that every image request goes through the skill.

**Provider note** — image generation depends on which provider you route to. If the current provider
has no image tool, drop to the HTTP or CLI rung of the binding ladder in `AGENTS.md` §1 step 3, or fall
back to prompt-only mode. Say which one you used; don't pretend.

**Prompt-length warning** — most OpenAI-compatible image endpoints take a plain string and truncate
around 250 words. Use the 11-line compact form in
`skills/image-prompt/references/category-playbooks.md`, and keep hex palettes and quoted text early in
the string so they survive truncation.
