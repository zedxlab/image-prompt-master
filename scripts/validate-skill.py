#!/usr/bin/env python3
"""Validate a Claude Code skill / plugin against the Agent Skills spec.

Checks the things that actually cause silent load failures:
  · frontmatter parses, name + description present
  · name is kebab-case, <=64 chars, and matches its parent directory
  · description <=1024 chars (Claude Code truncates the listing at 1536 with when_to_use)
  · no unknown top-level keys where they would be ignored
  · every relative link in the body resolves on disk
  · plugin layout: .claude-plugin/plugin.json required fields, skills/<name>/SKILL.md

Usage: python3 scripts/validate-skill.py [repo-root]
Exit code 1 if any check fails.
"""
import json
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("pyyaml required: pip install pyyaml")

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Agent Skills standard + Claude Code extensions that are understood, not ignored.
KNOWN = {
    "name", "description", "license", "compatibility", "metadata", "allowed-tools",
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
    "user-invocable", "disallowed-tools", "model", "effort", "agent", "context",
    "paths", "shell", "hooks",
}

results = []


def check(ok, label, detail=""):
    results.append((bool(ok), label, detail))
    return ok


def main(root="."):
    root = pathlib.Path(root).resolve()
    ok_all = True

    # ---------- plugin manifest ----------
    manifest = root / ".claude-plugin" / "plugin.json"
    if manifest.exists():
        try:
            m = json.loads(manifest.read_text())
        except json.JSONDecodeError as e:
            ok_all &= check(False, "plugin.json parses", str(e))
            m = {}
        else:
            ok_all &= check(True, "plugin.json parses")
        for field in ("name", "description", "version"):
            ok_all &= check(bool(m.get(field)), f"plugin.json has {field}", repr(m.get(field))[:60])
        ok_all &= check(bool((m.get("author") or {}).get("name")), "plugin.json has author.name")
        ok_all &= check(bool(NAME_RE.match(m.get("name", ""))), "plugin.json name is kebab-case",
                        m.get("name", ""))
    else:
        check(True, "no .claude-plugin/plugin.json (standalone skill, not a plugin)", "skipped")

    # ---------- find every SKILL.md ----------
    skills = sorted(root.glob("skills/*/SKILL.md")) or sorted(root.glob("*/SKILL.md")) or [root / "SKILL.md"]
    skills = [s for s in skills if s.exists()]
    ok_all &= check(bool(skills), "at least one SKILL.md found", f"{len(skills)}")

    for skill in skills:
        text = skill.read_text()
        rel = skill.relative_to(root)
        if not text.startswith("---"):
            ok_all &= check(False, f"{rel}: opens with ---")
            continue
        raw = text.split("---", 2)[1]
        try:
            fm = yaml.safe_load(raw) or {}
        except yaml.YAMLError as e:
            ok_all &= check(False, f"{rel}: frontmatter parses", str(e)[:120])
            continue
        ok_all &= check(True, f"{rel}: frontmatter parses")

        name = str(fm.get("name", ""))
        ok_all &= check(bool(name), f"{rel}: name present")
        ok_all &= check(len(name) <= 64, f"{rel}: name <= 64 chars", f"{len(name)}")
        ok_all &= check(bool(NAME_RE.match(name)), f"{rel}: name is kebab-case", name)
        ok_all &= check(name == skill.parent.name, f"{rel}: name matches directory",
                        f"{name} vs {skill.parent.name}")

        desc = " ".join(str(fm.get("description", "")).split())
        ok_all &= check(bool(desc), f"{rel}: description present")
        ok_all &= check(len(desc) <= 1024, f"{rel}: description <= 1024 chars",
                        f"{len(desc)} chars, {1024 - len(desc)} to spare")

        unknown = set(fm) - KNOWN
        ok_all &= check(not unknown, f"{rel}: no unknown frontmatter keys",
                        f"ignored: {sorted(unknown)}" if unknown else "")

        # relative links in the body
        body = text.split("---", 2)[2]
        links = set(re.findall(r"`(references/[\w./-]+|scripts/[\w./-]+|assets/[\w./-]+)`", body))
        missing = [l for l in links if not (skill.parent / l).exists()]
        ok_all &= check(not missing, f"{rel}: {len(links)} relative links resolve",
                        f"missing {missing}" if missing else "")

        # size sanity — progressive disclosure guidance
        lines = len(text.splitlines())
        check(lines <= 500, f"{rel}: body <= 500 lines (guidance)", f"{lines} lines")

    # ---------- AGENTS.md bootstrap (what an agent given only the URL reads) ----------
    agents = root / "AGENTS.md"
    if agents.exists():
        text = agents.read_text()
        ok_all &= check(True, "AGENTS.md present", f"{len(text.splitlines())} lines")
        for heading, label in [
            ("## 1 · Bootstrap", "AGENTS.md has a numbered bootstrap"),
            ("## 2 · The standing rule", "AGENTS.md has the standing rule"),
            ("## 3 · Route the request", "AGENTS.md has a routing table"),
            ("## 5 · Do not", "AGENTS.md has a do-not list"),
            ("## 6 · Self-test", "AGENTS.md has an acceptance self-test"),
        ]:
            ok_all &= check(heading in text, label)
        # every repo path mentioned in backticks must exist
        mentioned = set(re.findall(r"`((?:skills|references|scripts|adapters|examples)/[\w./-]+)`", text))
        missing = [m for m in mentioned if not (root / m).exists()]
        ok_all &= check(not missing, f"AGENTS.md: {len(mentioned)} referenced paths exist",
                        f"missing {missing}" if missing else "")
        # every adapter named in the bootstrap table must have a file
        adapters = sorted(x.stem for x in (root / "adapters").glob("*.md")) if (root / "adapters").exists() else []
        ok_all &= check(len(adapters) >= 5, "adapters/ covers the runtimes", ", ".join(adapters) or "none")
        for stem in ("claude-code", "openclaude", "codex", "cursor", "gemini-cli", "generic"):
            ok_all &= check(stem in adapters, f"adapter: {stem}.md")
    else:
        check(True, "no AGENTS.md (skill-only repo)", "skipped")

    # ---------- v4.2 doctrine: the parts that must never silently disappear ----------
    sk = root / "skills" / "image-prompt"
    refs = sk / "references"
    if refs.exists():
        doctrine = [
            ("SKILL.md", "**Floor — never ship past it", "tiered gates: Floor named in SKILL.md"),
            ("SKILL.md", "**Reflex — the model's default", "tiered gates: Reflex named in SKILL.md"),
            ("SKILL.md", "**Finish — craft.", "tiered gates: Finish named in SKILL.md"),
            ("references/protocol.md", "## Tiers", "protocol.md carries the full tier table"),
            ("references/poster-master.md", "## 9 · The carrier", "poster-master §9 carrier rule"),
            ("references/poster-master.md", "## 10 · The ink budget", "poster-master §10 ink budget"),
            ("references/ad-master.md", "## 9 · The evidence ledger", "ad-master §9 evidence ledger"),
            ("references/ad-master.md", "**banned**", "ad-master: banned claim tier exists"),
            ("references/reverse-prompt.md", "The leak check", "reverse-prompt: leak check"),
            ("references/reverse-prompt.md", "Root-cause repair", "reverse-prompt: root-cause repair"),
            ("references/escalation.md", "## 6b", "escalation §6b affect lock"),
            ("references/detail-budget.md", "## 1 · The density dial", "detail-budget: density dial"),
            ("references/detail-budget.md", "## 3 · Element vocabulary", "detail-budget: per-topic vocabulary"),
            ("references/detail-budget.md", "Detail budget: the", "detail-budget: closing budget line"),
            ("SKILL.md", "Declare the detail budget", "law 14 present in SKILL.md"),
            ("SKILL.md", "Commit to a type combo", "law 15 present in SKILL.md"),
            ("SKILL.md", "Intake before writing", "law 16 present in SKILL.md"),
            ("references/type-system.md", "## 2 · Twelve combos", "type-system: combo table"),
            ("references/type-system.md", "The contrast test", "type-system: contrast test"),
            ("references/type-system.md", "## 5 · The highlight ladder", "type-system: highlight ladder"),
            ("references/type-system.md", "Tracking by size", "type-system: tracking table"),
            ("references/detail-budget.md", "Never number the list", "detail-budget: no numbered lists"),
        ]
        for rel, needle, label in doctrine:
            f = (sk / rel) if rel != "SKILL.md" else (sk / "SKILL.md")
            ok_all &= check(f.exists() and needle in f.read_text(), label)

        # retrieval must work, not just exist
        findpy = root / "scripts" / "find.py"
        if check(findpy.exists(), "retrieval present", "scripts/find.py"):
            import subprocess
            r = subprocess.run([sys.executable, str(findpy), "riso", "--limit", "1"],
                               capture_output=True, text=True, timeout=30)
            ok_all &= check(r.returncode == 0 and "top 1" in r.stdout,
                            "find.py returns a section for 'riso'",
                            (r.stdout.strip().splitlines() or ["no output"])[0][:60])

        # a changelog that matches the frontmatter version
        cl = root / "CHANGELOG.md"
        if cl.exists():
            fmv = re.search(r'version:\s*"([\d.]+)"', (sk / "SKILL.md").read_text())
            ver = fmv.group(1) if fmv else "?"
            ok_all &= check(ver in cl.read_text(), "CHANGELOG mentions current version", ver)
        else:
            check(False, "CHANGELOG.md present", "missing")

    # the linter is the only gate on the skill's OUTPUT — its blocking rules must exist
    lp = root / "scripts" / "lint-prompt.py"
    gates = ["strings ledger", "detail budget", "type combo", "negatives present"]
    ok_all &= check(lp.exists() and all(g in lp.read_text() for g in gates),
                    "prompt linter with its blocking gates", "scripts/lint-prompt.py")

    # docs must never hardcode counts that drift as the skill grows
    stale = []
    for f in ["README.md", "AGENTS.md", "adapters/README.md", "adapters/claude-code.md", "adapters/cursor.md"]:
        fp = root / f
        if not fp.exists():
            continue
        t2 = fp.read_text()
        for pat in [r"\b17/17\b", r"\b32/32\b", r"\b46 checks\b", r"\b\d+ references answers\b",
                    r"\b(?:22|24) (?:files|references)\b"]:
            m = re.search(pat, t2)
            if m:
                stale.append(f"{f}:{m.group(0)}")
    ok_all &= check(not stale, "no hardcoded counts in docs", ", ".join(stale) or "clean")

    ok_all &= check((root / "scripts" / "install.sh").exists(), "installer present", "scripts/install.sh")

    width = max(len(l) for _, l, _ in results)
    print(f"\n{'':6}{'CHECK'.ljust(width)}  DETAIL")
    print("-" * (width + 40))
    for ok, label, detail in results:
        print(f"{('PASS' if ok else 'FAIL'):<6}{label.ljust(width)}  {detail}")
    failed = sum(1 for ok, _, _ in results if not ok)
    print("-" * (width + 40))
    print(f"{len(results) - failed}/{len(results)} checks passed"
          + ("" if failed == 0 else f" — {failed} FAILED"))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
