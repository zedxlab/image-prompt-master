#!/usr/bin/env bash
# Install the image-prompt skill where a given agent looks for skills.
#
#   ./scripts/install.sh                      # default: Claude Code → ~/.claude/skills
#   ./scripts/install.sh --agent openclaude   # same tree, OpenClaude reads ~/.claude/skills
#   ./scripts/install.sh --agent codex        # ~/.codex/skills + pointer in ~/.codex/AGENTS.md
#   ./scripts/install.sh --agent gemini       # ~/.gemini/skills + pointer in ~/.gemini/GEMINI.md
#   ./scripts/install.sh --agent cursor       # .cursor/rules/image-prompt.mdc in the current repo
#   ./scripts/install.sh --dir /some/where    # explicit target directory
#
# Symlinks by default (so `git pull` updates the install). Pass --copy to copy instead.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO/skills/image-prompt"
AGENT="claude"
MODE="link"
DEST=""

while [ $# -gt 0 ]; do
  case "$1" in
    --agent) AGENT="${2:?--agent needs a value}"; shift 2 ;;
    --dir)   DEST="${2:?--dir needs a value}";   shift 2 ;;
    --copy)  MODE="copy"; shift ;;
    -h|--help) sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown argument: $1"; exit 1 ;;
  esac
done

[ -f "$SRC/SKILL.md" ] || { echo "✗ SKILL.md not found at $SRC"; exit 1; }

pointer() { # file, line
  local f="$1" line="$2"
  mkdir -p "$(dirname "$f")"
  touch "$f"
  grep -qF "image-prompt" "$f" 2>/dev/null || printf '\n%s\n' "$line" >> "$f"
  echo "  pointer → $f"
}

place() { # target path
  local target="$1"
  mkdir -p "$(dirname "$target")"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "✗ refusing to overwrite existing $target (move it first)"; exit 1
  fi
  if [ "$MODE" = "copy" ]; then rm -rf "$target"; mkdir -p "$target"; cp -R "$SRC/." "$target/"
  else rm -f "$target"; ln -sfn "$SRC" "$target"; fi
  echo "✓ $MODE $target → $SRC"
}

RULE="For every image request, follow the image-prompt skill at $SRC/SKILL.md and the standing rule in $REPO/AGENTS.md. Never prompt an image model bare — enhance first."

case "$AGENT" in
  claude|claude-code|openclaude)
    place "${DEST:-$HOME/.claude/skills/image-prompt}"
    [ "$AGENT" = "openclaude" ] && pointer "${DEST:-$HOME/.claude}/AGENTS.md" "$RULE"
    ;;
  codex)
    place "${DEST:-$HOME/.codex/skills/image-prompt}"
    pointer "$HOME/.codex/AGENTS.md" "$RULE"
    ;;
  gemini|gemini-cli)
    place "${DEST:-$HOME/.gemini/skills/image-prompt}"
    pointer "$HOME/.gemini/GEMINI.md" "$RULE"
    ;;
  cursor)
    RULEFILE="${DEST:-$PWD}/.cursor/rules/image-prompt.mdc"
    mkdir -p "$(dirname "$RULEFILE")"
    cat > "$RULEFILE" <<EOF
---
description: Route every image generation request through the image-prompt skill
alwaysApply: true
---
$RULE

Master skill: $SRC/SKILL.md
Gate 0 (real brands, fetch + brief first): $SRC/references/preflight-brief.md
Genre playbooks (ad / poster / website / fashion / casual / realistic): $SRC/references/category-playbooks.md
EOF
    echo "✓ wrote $RULEFILE"
    ;;
  *)
    echo "unknown agent: $AGENT (claude | openclaude | codex | gemini | cursor)"; exit 1 ;;
esac

cat <<EOF

next:
  1. bind an image tool — native → MCP → \$IMAGE_API_URL → CLI → prompt-only
  2. record it in .image-prompt-adapter.md
  3. adopt the standing rule in AGENTS.md: every image request goes through the skill
  corpus (optional): $REPO/scripts/fetch-corpus.sh
EOF
