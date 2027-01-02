#!/usr/bin/env python3
"""Tests for sorting a client's files (not shipped). Run: python3 dev/test_sort_files.py

A small reference of what references/sort-files asks for, driven by the shipped JSON and run
on a made-up messy client folder: recognise, plan, record, move, undo, and the sorted copy.
It checks the data and the rules' logic; it is not a live assistant run."""
import json
import os
import re
import shutil
import tempfile

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "plugins", "tax-preparer-assistant", "skills", "tax-preparer-assistant")


def load(name):
    with open(os.path.join(SKILL, "structure", name), encoding="utf-8") as f:
        return json.load(f)


INTAKE, SORT = load("email-intake.json"), load("sort-files.json")
FOLDERS = INTAKE["folders"]
YEAR = 2026


def compact(s):
    return re.sub(r"[^a-z0-9&]", "", s.lower())


def words(s):
    return [w for w in re.split(r"[^a-z0-9&]+", re.sub(r"[-().]", "", s.lower())) if w]


def has_words(name, listed):
    return any(re.search(r"(?<![a-z0-9])" + re.escape(w.lower()) + r"(?![a-z0-9])", name.lower()) for w in listed)


def hit(name, kw):
    k = compact(kw)
    if len(k) <= 4:
        return k in words(name)
    if k not in compact(name):
        return False
    if re.search(r"\d", k) and k[-1].isalpha():  # 1098-T: the letter must end a word
        ends, n = set(), 0
        for w in re.findall(r"[a-z0-9&]+", name.lower()):
            n += len(w)
            ends.add(n)
        c = compact(name)
        return any(m.start() + len(k) in ends for m in re.finditer("(?=" + re.escape(k) + ")", c))
    return True


def recognise(name):
    """(document entry, winning keyword) or (None, None)"""
    stem = os.path.splitext(name)[0]
    hits = [(bool(re.search(r"\d", k)), len(compact(k)), k, d)
            for d in INTAKE["documents"] for k in d["match"] if hit(stem, k)]
    if not hits:
        return None, None
    best = max(hits, key=lambda h: h[:2])
    return best[3], best[2]


def test_keywords():
    for d in INTAKE["documents"]:  # every keyword still finds its own folder
        for k in d["match"]:
            got, _ = recognise(k + ".pdf")
            assert got and got["folder"] == d["folder"], (k, d["doc"], got and got["doc"])
    for name, doc in {
        "W-2 - Mercy Hospital - Anita.pdf": "W-2", "T4 - Bright Dental - Ravi.pdf": "T4",
        "W-2c - Acme.pdf": "W-2", "W-2 - Google.pdf": "W-2", "W-2G - Casino.pdf": "W-2G",
        "1098 - Truist.pdf": "1098 mortgage interest", "1098-T - State College.pdf": "1098-T",
        "1098T State College.pdf": "1098-T", "1099-G - EDD.pdf": "1099-G", "1099-INT - Chase.pdf": "1099-INT",
        "1099-R Fidelity.pdf": "1099-R", "Consolidated 1099 - Fidelity.pdf": "Consolidated 1099",
        "T4A(P).pdf": "T4A(P)", "1095-A Marketplace.pdf": "1095-A",
    }.items():
        got, _ = recognise(name)
        assert got and got["doc"] == doc, (name, doc, got and got["doc"])
    assert recognise("scan001.pdf")[0] is None and recognise("Noah.pdf")[0] is None


MESSY = {  # path: (size, expected decision)
    "00 START HERE - Tax Organizer 2026 (Patel).xlsx": (50, None),
    "00 For your preparer.txt": (5, None),
    "W-2 Acme Ravi.pdf": (11, "02 Income"),
    "W-2 Acme Ravi (1).pdf": (11, "duplicate"),
    "09 Unsorted/1098 - Truist.pdf": (12, "05 Home & Property"),
    "09 Unsorted/scan001.pdf": (13, "ask"),
    "02 Income/1099-INT - Chase.pdf": (14, "right"),
    "02 Income/Ravi/W-2 - Mercy Hospital - Ravi.pdf": (15, "right"),
    "02 Income/Consolidated 1099 - Fidelity.pdf": (16, "right"),
    "02 Income/Daycare receipts - Sunny.pdf": (17, "07 Education & Childcare"),
    "Quarterly.pdf": (18, "ask"),
    "Donation - Red Cross v2.pdf": (19, "ask"),
    "Donation - Red Cross 2023.pdf": (20, "year"),
    "05 Home & Property/W-2 - Acme - Anita.pdf": (21, "taken"),
    "02 Income/W-2 - Acme - Anita.pdf": (22, "right"),
}


def build(root):
    for rel, (size, _) in MESSY.items():
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b"x" * size)


def listing(root):
    return {os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/"): os.path.getsize(os.path.join(d, f))
            for d, _, fs in os.walk(root) for f in fs}


def bare(name):
    stem = os.path.splitext(name)[0]
    for m in sorted(SORT["copy_marks"], key=len, reverse=True):
        if stem.lower().endswith(m.lower()):
            return stem[:-len(m)]
    return stem


def plan(root):
    out, files = {}, listing(root)
    for rel, size in files.items():
        folder, name = os.path.split(rel)
        if name.startswith(("00 ", ".", "~$")):
            continue
        doc, kw = recognise(name)
        years = [int(y) for y in re.findall(r"(?<!\d)20\d\d(?!\d)", name)]
        original = next((r for r, s in files.items() if r != rel and s == size and bare(name) != os.path.splitext(name)[0]
                         and os.path.splitext(os.path.basename(r))[0] == bare(name)), None)
        target = doc and FOLDERS[doc["folder"]]
        here = folder.split("/")[0][:2]
        ok = {doc["folder"]} if doc else set()
        if doc and doc["doc"] == "Consolidated 1099":
            ok = {"02", "03"}
        if original:
            out[rel] = "duplicate"
        elif not doc or has_words(name, SORT["maybe_corrected"]) or (kw in SORT["vague_words"] and here not in ok):
            out[rel] = "ask"
        elif here in ok:
            out[rel] = "right"
        elif years and not {YEAR, YEAR + 1} & set(years) and doc["folder"] != "01":
            out[rel] = "year"
        else:
            out[rel] = target
    return out


def sort(root, moves, book, dest=None):
    """moves: {rel: (folder, name)}. dest = a sorted copy; otherwise move in place."""
    cols = [c["header"] for c in SORT["moves_sheet"]["columns"]]
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = SORT["moves_sheet"]["name"]
    ws.append(cols)
    base, taken = dest or root, set(listing(dest or root))
    for rel, (folder, name) in moves.items():
        stem, ext = os.path.splitext(name)
        n, new = 1, f"{folder}/{name}"
        while new.lower() in {t.lower() for t in taken}:
            n += 1
            new = f"{folder}/{stem} - {n}{ext}"
        taken.add(new)
        ws.append([1, None, "Copied" if dest else "Moved", os.path.dirname(rel) or "(top)", os.path.basename(rel),
                   folder, os.path.basename(new), os.path.getsize(os.path.join(root, rel)), None, None, "Planned", None])
    wb.save(book)  # the record comes before any move
    for r in ws.iter_rows(min_row=2):
        v = dict(zip(cols, [c.value for c in r]))
        src = os.path.join(root, "" if v["Original folder"] == "(top)" else v["Original folder"], v["Original name"])
        new = os.path.join(base, v["New folder"], v["New name"])
        os.makedirs(os.path.dirname(new), exist_ok=True)
        assert not os.path.exists(new), new
        (shutil.copy2 if dest else shutil.move)(src, new)
        r[cols.index("Status")].value = "Done"
    wb.save(book)


def undo(root, book):
    wb = openpyxl.load_workbook(book)
    ws = wb.active
    cols = [c.value for c in ws[1]]
    left = []
    for r in reversed(list(ws.iter_rows(min_row=2))):
        v = dict(zip(cols, [c.value for c in r]))
        if v["Status"] != "Done" or v["Action"] != "Moved":
            continue
        now = os.path.join(root, v["New folder"], v["New name"])
        old = os.path.join(root, "" if v["Original folder"] == "(top)" else v["Original folder"], v["Original name"])
        if not os.path.exists(now) or os.path.getsize(now) != v["Size (bytes)"] or os.path.exists(old):
            left.append(v["New name"])
            continue
        shutil.move(now, old)
        r[cols.index("Status")].value = "Undone"
    wb.save(book)
    return left


def approved(decisions):
    moves = {r: (d, os.path.basename(r)) for r, d in decisions.items() if d[:2] in FOLDERS}
    moves["09 Unsorted/scan001.pdf"] = ("02 Income", "1099-INT - Chase.pdf")  # the preparer's answer; name taken
    return moves


def test_plan_move_undo():
    with tempfile.TemporaryDirectory() as t:
        root, book = os.path.join(t, "Tax-2026"), os.path.join(t, "Workpaper.xlsx")
        build(root)
        d = plan(root)
        for rel, (_, want) in MESSY.items():
            if want == "taken":
                want = "02 Income"
            assert d.get(rel) == want, (rel, want, d.get(rel))
        before = listing(root)
        sort(root, approved(d), book)
        after = listing(root)
        assert sorted(before.values()) == sorted(after.values()), "no file lost or changed"
        for f, size in {"02 Income/W-2 - Acme - Anita - 2.pdf": 21, "02 Income/W-2 - Acme - Anita.pdf": 22,
                        "02 Income/1099-INT - Chase - 2.pdf": 13, "02 Income/1099-INT - Chase.pdf": 14,
                        "05 Home & Property/1098 - Truist.pdf": 12, "W-2 Acme Ravi (1).pdf": 11}.items():
            assert after.get(f) == size, f
        assert undo(root, book) == [] and listing(root) == before, "undo restores every place and name"


def test_undo_leaves_changed_files():
    with tempfile.TemporaryDirectory() as t:
        root, book = os.path.join(t, "Tax-2026"), os.path.join(t, "Workpaper.xlsx")
        build(root)
        sort(root, approved(plan(root)), book)
        with open(os.path.join(root, "05 Home & Property/1098 - Truist.pdf"), "ab") as f:
            f.write(b"changed")
        with open(os.path.join(root, "W-2 Acme Ravi.pdf"), "wb") as f:  # client re-added one at the top
            f.write(b"new")
        assert sorted(undo(root, book)) == ["1098 - Truist.pdf", "W-2 Acme Ravi.pdf"]
        assert listing(root)["W-2 Acme Ravi.pdf"] == 3, "never overwrites"


def test_sorted_copy_leaves_client_folder():
    with tempfile.TemporaryDirectory() as t:
        root, dest = os.path.join(t, "client"), os.path.join(t, "Sorted Tax-2026")
        build(root)
        before = listing(root)
        moves = approved(plan(root))
        sort(root, moves, os.path.join(t, "w.xlsx"), dest)
        assert listing(root) == before and len(listing(dest)) == len(moves)


def test_shipped_text():
    for path in ("SKILL.md", os.path.join("..", "..", "..", "..", "agensi", "skill", "SKILL.md")):
        with open(os.path.join(SKILL, path), encoding="utf-8") as f:
            text = f.read()
        desc = re.search(r"^description: (.*)$", text, re.M).group(1)
        assert len(desc) <= 1024, (path, len(desc))
        assert "references/sort-files" in text
    assert any(s["name"] == SORT["moves_sheet"]["name"] for s in load("workpaper.json")["sheets"])


if __name__ == "__main__":
    failed = 0
    for n, fn in list(globals().items()):
        if n.startswith("test_"):
            try:
                fn()
                print("ok  ", n)
            except AssertionError as e:
                failed += 1
                print("FAIL", n, e)
    raise SystemExit(1 if failed else 0)
