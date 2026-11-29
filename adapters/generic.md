# Any other agent

No skills directory, no `AGENTS.md` convention, no plugin system — that's fine. A skill is text.

## The minimal integration

```
1. Clone the repo somewhere stable.
2. Give the agent this path, once:
      <repo>/AGENTS.md                       ← bootstrap + the standing rule
      <repo>/skills/image-prompt/SKILL.md    ← the master skill
3. Let it read those two files when an image request arrives.
4. Keep <repo>/skills/image-prompt/references/ on disk — the master names the reference it needs per
   request, so the agent loads one or two files, not all 22.
```

## If the agent has no file access at all

Paste `SKILL.md` into the system prompt or project instructions, trimmed to the protocol section
("The protocol, on one page" + "Quality law" + "Text discipline"). That alone fixes most bad output.
Add `references/category-playbooks.md` §1–§6 when the work is commercial.

## If the agent has a vector store / RAG

Index `references/*.md` with the filename as metadata. Route by artifact type before retrieval —
`category-playbooks.md` names the genre, so retrieval can be filtered instead of fuzzy.

## The three things that must survive any integration

1. **Structure before style** — zones with position and size %, then look.
2. **Every string quoted once, spelling locked** — this is the single biggest failure mode.
3. **Negatives written for the artifact** — not a generic wall.

If an integration keeps those three, it behaves like the full skill. If it drops them, it doesn't
matter how much of the library you pasted in.
