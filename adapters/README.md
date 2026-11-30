# Adapters — one skill, six runtimes

The skill is plain markdown, so "porting" it is only a question of *where the runtime looks*. Every
adapter below installs the same tree from `skills/image-prompt/`; none of them forks the content.

| Agent | Reads | Install | Adapter |
|---|---|---|---|
| **Claude Code** | `SKILL.md` frontmatter → auto-invoke, or `/image-prompt` | `./scripts/install.sh --agent claude`, or `/plugin marketplace add zedxlab/image-prompt-master` | [claude-code.md](claude-code.md) |
| **OpenClaude** | `~/.claude/skills/` + `AGENTS.md` | `./scripts/install.sh --agent openclaude` | [openclaude.md](openclaude.md) |
| **Codex CLI / ChatGPT agents** | `AGENTS.md` (native) | `./scripts/install.sh --agent codex` | [codex.md](codex.md) |
| **Cursor** | `.cursor/rules/*.mdc` | `./scripts/install.sh --agent cursor` | [cursor.md](cursor.md) |
| **Gemini CLI** | `GEMINI.md` + `~/.gemini/skills/` | `./scripts/install.sh --agent gemini` | [gemini-cli.md](gemini-cli.md) |
| **Anything else** | `SKILL.md` by path | clone and point the agent at the file | [generic.md](generic.md) |

## The five-step bootstrap, in one place

Every adapter is a variation on the same sequence — it is spelled out in full in
[`../AGENTS.md`](../AGENTS.md):

1. clone + `python3 scripts/validate-skill.py .` (expect all checks passed)
2. install the tree where your runtime looks for skills
3. bind an image tool — native → MCP → HTTP (`$IMAGE_API_URL`) → CLI → prompt-only
4. record the binding in `.image-prompt-adapter.md` so the next session reuses it
5. adopt the standing rule: **every image request goes through the skill, bare prompts get enhanced**

## What "binding" means, and why it is a step

The skill produces prompts. Something else has to render them, and the render path decides how much of
the prompt survives:

- **native image tool** — full structure survives (stops, hex lists, negatives). Best case.
- **MCP server** — depends on its schema; usually full prompt + an aspect field.
- **plain HTTP endpoint** — a single string, commonly truncated near 250 words. Use the 11-line
  compact form, put palette and quoted text early.
- **CLI** — flags differ per tool; check whether it accepts `--aspect` / `--size` or only a prompt.
- **nothing** — prompt-only mode is a legitimate outcome. Deliver the prompt, name the model it targets,
  and stop. Never invent a render.

Whichever rung you land on, write it into `.image-prompt-adapter.md`. An agent that re-detects its
tools every session wastes the human's time and eventually drifts off the skill.
