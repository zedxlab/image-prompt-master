#!/usr/bin/env bash
# Fetch the ~5,100-prompt searchable corpus into references/corpus/ (not shipped in this repo:
# it is third-party prompt data with its own upstream licences).
set -euo pipefail
cd "$(dirname "$0")/../skills/image-prompt/references/corpus"
BASE="https://raw.githubusercontent.com/locqueliu/image-prompter-skills/master/.claude/data/prompt-reference"

echo "→ nano-banana prompts (~8 MB gz, ~4,900 prompts)"
curl -fsSL "$BASE/nano-banana/prompts.ndjson" | gzip -9 > prompts.ndjson.gz
echo "→ gpt-image prompts"
curl -fsSL "$BASE/gpt-image-2/prompts.ndjson" | gzip -9 > gpt-image-prompts.ndjson.gz
echo "→ category index"
curl -fsSL "$BASE/nano-banana/categories.json" -o categories.json || true

echo "✓ done"
python3 search_corpus.py --stats
