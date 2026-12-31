#!/usr/bin/env python3
"""Package the Agensi edition of the tax preparer skill as a .zip to upload.

Not part of the plugin (the plugin directory refuses scripts, so this stays outside
plugins/). The Agensi edition is its own SKILL.md and references/assistant-differences.md
in agensi/skill/, plus the plugin's references/, structure/ and templates/ copied at
build time, so one yearly update covers both. Nothing under plugins/ is changed.

  python3 dev/build_agensi.py            # writes dist/tax-preparer-assistant-agensi-<version>.zip
  python3 dev/build_agensi.py --check    # build in memory and run the checks only
  python3 dev/build_agensi.py --out x.zip

Agensi buyers use Claude, ChatGPT, Codex, Cursor and other assistants, so in the copied
text "Claude" becomes "your assistant" ("Your assistant" at the start of a sentence),
after the FIXES below reword the places where that alone would read wrong. The invite
template's part before template B is replaced by agensi/invite-email-head.md.

Agensi-only changes: a file in agensi/overrides/ (same path as in the skill) replaces the
plugin's file before the FIXES and the renaming run, so the Claude plugin, and its
directory listing, stay unchanged. agensi/edition.json holds the Agensi version number
and, for each override, the SHA-256 of the plugin file it was made from. When that
plugin file changes, the build stops: merge the change into the override, then run

  python3 dev/build_agensi.py --accept-plugin-changes
"""
import hashlib
import argparse
import io
import json
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
PLUGIN = os.path.join(ROOT, "plugins", "tax-preparer-assistant")
SKILL = os.path.join(PLUGIN, "skills", "tax-preparer-assistant")
OWN = os.path.join(ROOT, "agensi", "skill")
OVERRIDES = os.path.join(ROOT, "agensi", "overrides")
EDITION = os.path.join(ROOT, "agensi", "edition.json")
SHARED_DIRS = ["references", "structure", "templates"]
TOP = "tax-preparer-assistant/"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MB = 1024 * 1024
# Agensi packaging (agensi.io/docs/packaging): one zip, SKILL.md at the top of its folder
# (one wrapping folder is fine), name in the front matter, text files only, no
# executables or bundled dependencies, 50 MB by website upload; the buyer's assistant
# receives SKILL.md plus up to 200 other text files, within 6 million characters.
MAX_FILES = 201
MAX_CHARS = 6_000_000
SIZE_LIMIT = 50 * MB
EXTENSIONS = (".json", ".md", ".txt")

INVITE = "templates/invite-email.md"
INVITE_SPLIT = "## B. Client gets the Excel organizer"
INVITE_HEAD = os.path.join(ROOT, "agensi", "invite-email-head.md")

# (file, old, new), applied to the plugin's text before "Claude" is renamed. Each old
# text must still be in the file, so a wording change in the plugin fails the build
# instead of slipping through.
FIXES = [
    ("templates/follow-up-emails.md", "If you use Claude,\n",
     "If you use an AI assistant\nwith your tax organizer, "),
    ("templates/follow-up-emails.md", "In Claude you can say", "In your AI assistant you can say"),
    ("references/invite.md",
     "the preparer says the client uses Claude and wants them to use the\n"
     "     organizer plugin. A names that plugin (same author; disclosed in the\n"
     "     README), so tell the preparer that before they pick it.",
     "the preparer says the client uses an AI assistant and wants them to use\n"
     "     the tax organizer. A names that organizer (same author as this skill; disclosed\n"
     "     in the listing), so tell the preparer that before they pick it."),
    ("references/invite.md", "B never mentions a plugin.", "B never mentions the organizer or any AI tool."),
    ("references/invite.md",
     "If the `tax-intake-organizer-us` plugin is available here, use its skill to build a",
     "If a tax organizer skill is available to you (`assistant-differences.md`,\n"
     "     \"The client's organizer\"), use it to build a"),
    ("references/practice-setup.md",
     "so they need Claude running there (desktop app or Claude\n   Code)",
     "so they need an assistant\n   running on this computer with access to that folder"),
    ("references/practice-setup.md",
     "\"The free organizer is in the plugin directory:\n"
     "   tax-intake-organizer-us for US clients, tax-intake-organizer-ca for Canadian\n"
     "   clients.\"",
     "\"The free organizer is at https://tax.canyontechs.ai:\n"
     "   Tax Organizer & Document Checklist (US) for US clients, Tax Organizer & Document\n"
     "   Checklist (Canada) for Canadian clients. The same organizer is also in\n"
     "   Claude's plugin directory as tax-intake-organizer-us and tax-intake-organizer-ca.\""),
    ("references/practice-setup.md",
     "the preparer the decisions listed at its top, and fill in its TIGTA email placeholder)",
     "the preparer the decisions listed at its top)"),
    ("references/client-roster.md", "needs Claude on that computer",
     "needs an assistant running on that computer"),
]


def plugin_version():
    with open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
        return json.load(f)["version"]


def edition():
    with open(EDITION, encoding="utf-8") as f:
        return json.load(f)


def version():
    return edition()["version"]


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def override_files():
    """{path in the skill: override file path}"""
    out = {}
    for dp, _, fs in os.walk(OVERRIDES):
        for f in fs:
            p = os.path.join(dp, f)
            out[os.path.relpath(p, OVERRIDES).replace(os.sep, "/")] = p
    return out


def check_overrides():
    bad, ed, ov = [], edition(), override_files()
    if ed.get("plugin_version") != plugin_version():
        bad.append(f"agensi/edition.json plugin_version {ed.get('plugin_version')} != plugin {plugin_version()}: "
                   "check the overrides against the plugin's changes, then --accept-plugin-changes")
    for rel in ov:
        src = os.path.join(SKILL, rel)
        if not os.path.exists(src):
            bad.append(f"agensi/overrides/{rel} replaces nothing in the plugin")
        elif ed["overrides"].get(rel) != sha(src):
            bad.append(f"plugin {rel} changed since agensi/overrides/{rel} was made from it: merge the change, "
                       "then --accept-plugin-changes")
    for rel in ed["overrides"]:
        if rel not in ov:
            bad.append(f"agensi/edition.json lists {rel}, which has no override file")
    return bad


def accept_plugin_changes():
    ed = edition()
    ed["plugin_version"] = plugin_version()
    ed["overrides"] = {rel: sha(os.path.join(SKILL, rel)) for rel in sorted(override_files())}
    with open(EDITION, "w", encoding="utf-8") as f:
        f.write(json.dumps(ed, indent=2) + "\n")


def years():
    with open(os.path.join(SKILL, "structure", "deadlines.json"), encoding="utf-8") as f:
        return [str(json.load(f)["tax_year"])]


def rename(text):
    text = text.replace("[Claude:", "[Assistant:")

    def sub(m):
        raw = m.string[:m.start()]
        before = raw.rstrip()
        new_paragraph = re.search(r"\n[ \t]*\n[ \t]*$", raw)
        cap = not before or new_paragraph or before[-1] in '.!?:"(`-|#*'
        return "Your assistant" if cap else "your assistant"

    return re.sub(r"\bClaude\b(?! Code)(?!'s plugin)", sub, text)


def collect():
    """Return ({path in zip: bytes}, problems)."""
    files, bad, used = {}, check_overrides(), set()
    overrides = override_files()
    for d in SHARED_DIRS:
        for dp, _, fs in os.walk(os.path.join(SKILL, d)):
            for f in sorted(fs):
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, SKILL).replace(os.sep, "/")
                with open(overrides.get(rel, p), encoding="utf-8") as fh:
                    text = fh.read()
                for i, (where, old, new) in enumerate(FIXES):
                    if where == rel:
                        if old not in text:
                            bad.append(f"{rel}: wording changed, update FIXES: {old[:50]!r}")
                        text = text.replace(old, new)
                        used.add(i)
                if rel == INVITE:
                    if INVITE_SPLIT not in text or "## A. Client uses Claude" not in text:
                        bad.append(f"{rel}: template headings changed, update agensi/invite-email-head.md")
                    else:
                        with open(INVITE_HEAD, encoding="utf-8") as fh:
                            head = fh.read()
                        old_head = text[:text.index(INVITE_SPLIT)]
                        missing = set(re.findall(r"\{\w+\}", old_head)) - set(re.findall(r"\{\w+\}", head))
                        if missing:
                            bad.append(f"agensi/invite-email-head.md lacks {sorted(missing)} used by the plugin's template A")
                        files[TOP + rel] = (head + rename(text[text.index(INVITE_SPLIT):])).encode("utf-8")
                        continue
                files[TOP + rel] = rename(text).encode("utf-8")
    for i, (where, _, _) in enumerate(FIXES):
        if i not in used:
            bad.append(f"FIXES names {where}, which isn't in the plugin")
    for dp, _, fs in os.walk(OWN):
        for f in sorted(fs):
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, OWN).replace(os.sep, "/")
            if TOP + rel in files:
                sys.exit(f"agensi/skill/{rel} would replace a shared file; give it another name")
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
            if rel == "SKILL.md":
                text = text.replace("{{VERSION}}", version()).replace("{{YEARS}}", ", ".join(years()))
            files[TOP + rel] = text.encode("utf-8")
    with open(os.path.join(ROOT, "LICENSE"), "rb") as fh:
        files[TOP + "LICENSE.txt"] = fh.read()
    return files, bad


def check(files):
    """Problems with the package, as a list of strings."""
    bad = []
    skill = files.get(TOP + "SKILL.md", b"").decode("utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m:
        return ["SKILL.md has no front matter"]
    front = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    name = front.get("name", "").strip()
    desc = front.get("description", "").strip()
    if not NAME_RE.match(name) or len(name) > 64:
        bad.append(f"SKILL.md name {name!r} must be lowercase words joined by hyphens, at most 64")
    if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
        bad.append("SKILL.md description must be 1-1024 characters without angle brackets")
    if "{{" in skill:
        bad.append("SKILL.md has an unfilled {{...}}")
    if len(skill) > 20000:
        bad.append(f"SKILL.md is {len(skill)} characters; keep it under 20,000")
    # Every file path the edition's own text names must be in the package.
    for key in (TOP + "SKILL.md", TOP + "references/assistant-differences.md"):
        text = files[key].decode("utf-8")
        for ref in set(re.findall(r"`((?:references|structure|templates)/[\w./-]+?\.(?:md|json))`", text)):
            if TOP + ref not in files:
                bad.append(f"{key[len(TOP):]} names {ref}, which isn't in the package")
    for key, data in files.items():
        rel = key[len(TOP):]
        text = data.decode("utf-8")
        # Text the skill writes (emails, workbooks) must not name one assistant.
        if rel.startswith(("templates/", "structure/")) and re.search(r"\bClaude\b(?! Code)", text):
            if rel != "templates/invite-email.md" or text.count("Claude") != 1:
                bad.append(f"{rel} still names Claude")
        if re.search(r"your assistant (plugin|Code)|\bYour assistant Code\b", text):
            bad.append(f"{rel}: rename left a broken phrase")
        if key.endswith(".json"):
            try:
                json.loads(data)
            except ValueError as e:
                bad.append(f"{rel}: {e}")
        if data.startswith(b"#!") or key.endswith((".py", ".sh")):
            bad.append(f"{rel}: no scripts in the Agensi skill")
        if not key.endswith(EXTENSIONS):
            bad.append(f"{rel}: Agensi takes text files only")
    chars = sum(len(v.decode("utf-8")) for v in files.values())
    if chars > MAX_CHARS:
        bad.append(f"{chars:,} characters, over Agensi's {MAX_CHARS:,}")
    if len(files) > MAX_FILES:
        bad.append(f"{len(files)} files, over Agensi's {MAX_FILES}")
    total = sum(len(v) for v in files.values())
    if total > SIZE_LIMIT:
        bad.append(f"package is {total / MB:.1f} MB, over Agensi's 50 MB")
    return bad


def zip_bytes(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for key in sorted(files):
            info = zipfile.ZipInfo(key, date_time=(2026, 1, 1, 0, 0, 0))  # same bytes every build
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[key])
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", help="zip path")
    ap.add_argument("--check", action="store_true", help="check only, write nothing")
    ap.add_argument("--accept-plugin-changes", action="store_true",
                    help="record the plugin's current files and version as merged into agensi/overrides/")
    a = ap.parse_args()
    if a.accept_plugin_changes:
        accept_plugin_changes()
        print("  agensi/edition.json updated")
    files, bad = collect()
    bad += check(files)
    for b in bad:
        print("agensi:", b)
    total = sum(len(v) for v in files.values())
    chars = sum(len(v.decode("utf-8")) for v in files.values())
    print(f"  agensi skill: {len(files)} files, {total / 1024:.1f} KiB, {chars:,} characters, version {version()} (plugin {plugin_version()})")
    if bad:
        sys.exit(1)
    if a.check:
        return
    out = a.out or os.path.join(ROOT, "dist", f"tax-preparer-assistant-agensi-{version()}.zip")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(zip_bytes(files))
    print(f"  wrote {os.path.relpath(out)}")


if __name__ == "__main__":
    main()
