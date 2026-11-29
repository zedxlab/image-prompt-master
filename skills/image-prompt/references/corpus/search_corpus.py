#!/usr/bin/env python3
"""Grep a compressed prompt corpus without loading it all into context.

Usage:
  python3 search_corpus.py "risograph poster"            # top 5 matches, prompt text trimmed
  python3 search_corpus.py "haircut" -n 3 -w 60          # 3 matches, 60 words each
  python3 search_corpus.py "infographic" --full          # untrimmed
  python3 search_corpus.py "logo" --corpus gpt           # gpt-image corpus only
  python3 search_corpus.py --stats

Why: the nano-banana corpus is ~59 MB of JSON lines (~10k prompts). Grepping it in-process keeps
the model's context small — you read 5 hits, not 10k prompts.
"""
import argparse
import glob
import gzip
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CORPORA = {
    "nano": os.path.join(HERE, "prompts.ndjson.gz"),
    "gpt": os.path.join(HERE, "gpt-image-prompts.ndjson.gz"),
}


def iter_records(path):
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def locale_view(rec, lang="en"):
    """Both corpora nest the readable strings differently; normalise them."""
    lv = rec.get("locale_variants")
    if isinstance(lv, dict):
        view = lv.get(lang) or next((v for v in lv.values() if isinstance(v, dict)), {})
        if isinstance(view, dict):
            return view
    return rec


def pick_text(rec):
    rec = locale_view(rec)
    for key in ("prompt_text", "content", "prompt", "text", "description"):
        v = rec.get(key)
        if isinstance(v, str) and v.strip():
            return v
    return ""


def pick_title(rec):
    rec = locale_view(rec)
    t = rec.get("title")
    if isinstance(t, str) and t.strip():
        return t
    txt = pick_text(rec)
    return (txt[:60] + "…") if txt else "(untitled)"


def pick_desc(rec):
    d = locale_view(rec).get("description")
    return d if isinstance(d, str) else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("-n", "--num", type=int, default=5)
    ap.add_argument("-w", "--words", type=int, default=90)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--corpus", choices=["nano", "gpt", "all"], default="all")
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    paths = [CORPORA["nano"], CORPORA["gpt"]] if args.corpus == "all" else [CORPORA[args.corpus]]
    paths = [p for p in paths if os.path.exists(p)]
    if not paths:
        sys.exit("no corpus files found next to this script")

    if args.stats:
        for p in paths:
            n = sum(1 for _ in iter_records(p))
            print(f"{os.path.basename(p):32s} {n:>7,d} prompts  {os.path.getsize(p)/1e6:.1f} MB")
        return

    if not args.query:
        sys.exit("give a query, or use --stats")

    terms = [t for t in re.split(r"\s+", args.query.lower()) if t]
    hits = []
    for p in paths:
        for rec in iter_records(p):
            text = pick_text(rec)
            blob = (text + " " + pick_title(rec) + " " + pick_desc(rec)).lower()
            if all(t in blob for t in terms):
                hits.append((os.path.basename(p), pick_title(rec), text or pick_desc(rec), rec.get("prompt_id")))

    if not hits:
        print(f"no matches for {args.query!r}")
        return

    print(f"{len(hits)} matches, showing {min(args.num, len(hits))}:\n")
    for i, (src, title, text, rid) in enumerate(hits[: args.num], 1):
        body = text if args.full else " ".join(text.split()[: args.words])
        print(f"--- [{i}] {title.strip()[:90]}")
        print(f"    source: {src}  id: {rid}")
        print(f"    {body}\n")


if __name__ == "__main__":
    main()
