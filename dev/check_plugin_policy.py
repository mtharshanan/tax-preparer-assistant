#!/usr/bin/env python3
"""Directory-policy checks on the Claude plugin folder (not shipped). The plugin directory
has refused versions for: scripts, web or email addresses and domain-like names (a
Markdown name such as "team.md" counts), the word "install", download wording, fenced
code blocks, and naming other plugins' marketplaces. Run: python3 dev/check_plugin_policy.py"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PLUGIN = os.path.join(ROOT, "plugins", "tax-preparer-assistant")
ALLOWED = (".md", ".json", ".txt")  # plus LICENSE
LIMIT = 500 * 1024
RULES = [
    ("web address", re.compile(r"https?://|www\.", re.I)),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("domain-like name", re.compile(r"\b[\w-]+\.(?:com|org|net|gov|io|ai|md|co|us|ca|app|dev|edu|info|me|ly)\b", re.I)),
    ("install wording", re.compile(r"\binstall", re.I)),
    ("download wording", re.compile(r"\bdownload", re.I)),
    ("code block", re.compile(r"^\s*(```|~~~)", re.M)),
    ("other marketplace", re.compile(r"\bagensi\b", re.I)),
]


def main():
    bad, total = [], 0
    for dp, _, fs in os.walk(PLUGIN):
        for f in fs:
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, PLUGIN)
            total += os.path.getsize(p)
            if not (f.endswith(ALLOWED) or f == "LICENSE"):
                bad.append(f"{rel}: file type not allowed")
                continue
            text = open(p, encoding="utf-8").read()
            if text.startswith("#!"):
                bad.append(f"{rel}: script")
            for name, rx in RULES:
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    bad.append(f"{rel}:{line}: {name}: {m.group(0)!r}")
    for b in bad:
        print(b)
    print(f"plugin: {total / 1024:.1f} KiB of {LIMIT // 1024} KiB; {len(bad)} policy findings")
    sys.exit(1 if bad or total > LIMIT else 0)


if __name__ == "__main__":
    main()
