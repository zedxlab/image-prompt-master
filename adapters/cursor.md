# Cursor

Cursor reads project rules from `.cursor/rules/*.mdc` (and legacy `.cursorrules`).

```bash
./scripts/install.sh --agent cursor      # writes .cursor/rules/image-prompt.mdc in the current repo
```

The generated rule file is a thin pointer, not a copy — it tells the agent where the skill lives and
repeats the standing rule:

```markdown
---
description: Route every image generation request through the image-prompt skill
alwaysApply: true
---
For any request that produces an image, read
~/image-prompt-master/skills/image-prompt/SKILL.md and follow it before calling any image tool.
Real brand or URL present → run the Gate 0 brief in references/preflight-brief.md first.
Never send a bare user prompt to an image model; enhance it first.
```

**Tools** — Cursor has no built-in image endpoint of its own in most setups; use an MCP image server
(the common choice) or `$IMAGE_API_URL`. Otherwise prompt-only mode, and say so.

**Keep the references local** — Cursor reads files eagerly, so leave `references/` where it is and
reference it by path rather than pasting every reference into context. The master file names exactly which
reference each request needs.
