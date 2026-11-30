# Claude Code

**Skill path** — `~/.claude/skills/image-prompt/` (personal) or `.claude/skills/image-prompt/` (per project).

```bash
git clone https://github.com/zedxlab/image-prompt-master.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/image-prompt-master/skills/image-prompt" ~/.claude/skills/image-prompt
# or: ./scripts/install.sh --agent claude
```

Or as a plugin, which also gets you updates:

```
/plugin marketplace add zedxlab/image-prompt-master
/plugin install image-prompt@image-prompt-master
```

**Loads automatically** from the frontmatter `description` (724 chars, spec max 1024). Force it with
`/image-prompt`, or just ask for a poster/ad/UI and it should fire on its own.

**Verify:** `python3 scripts/validate-skill.py .` → all checks passed.

**Notes** — Claude Code has a native image tool, so priority 1 in the AGENTS.md binding ladder usually
applies: render directly, no API key needed. `allowed-tools: Read Write Edit Bash WebFetch WebSearch`
is declared in the frontmatter; the grant clears when the human sends their next message.
