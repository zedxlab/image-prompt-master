#!/usr/bin/env bash
# Symlink this skill into the Claude Code skills directory (or any SKILL.md loader).
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)/skills/image-prompt"
DEST="${1:-$HOME/.claude/skills}"
case "$DEST" in */skills) TARGET="$DEST/image-prompt" ;; *) TARGET="$DEST" ;; esac
mkdir -p "$(dirname "$TARGET")"
if [ -e "$TARGET" ] && [ ! -L "$TARGET" ]; then
  echo "refusing to overwrite existing $TARGET (move it first)"; exit 1
fi
ln -sfn "$SRC" "$TARGET"
echo "✓ linked $TARGET -> $SRC"
echo "  corpus (optional): $(dirname "$0")/fetch-corpus.sh"
