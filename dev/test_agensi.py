#!/usr/bin/env python3
"""Tests for the Claude plugin and the Agensi edition (not shipped). Run: python3 dev/test_agensi.py

- the plugin folder passes the directory-policy checks (dev/check_plugin_policy.py)
- no value in the plugin's structure files is still marked verify
- the package builds and passes Agensi's packaging checks
- the override guard stops the build when a plugin file changes under an override
- e-file and extension transitions in roster.json are consistent
- a reference upgrade of an older roster (references/filing-status.md, "Older rosters")
  keeps every value, fills the new columns, and the Dashboard Filing counts recalculate
  in LibreOffice with no formula errors and the Rejected flag on
- no value in the overrides is still marked verify
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

import openpyxl
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_agensi as B  # noqa: E402

ROOT = B.ROOT
OLD_ROSTER = os.path.join(HERE, "fixtures", "roster-0.5.8.json")  # layout before the e-file columns
NEW_ROSTER = os.path.join(B.SKILL, "structure", "roster.json")
RED = PatternFill("solid", fgColor="FFC7CE")
results = []


def test(fn):
    try:
        fn()
        results.append((fn.__name__, None))
    except AssertionError as e:
        results.append((fn.__name__, str(e) or "failed"))
    return fn


@test
def package_builds_and_passes_checks():
    files, bad = B.collect()
    bad += B.check(files)
    assert not bad, bad
    names = {k[len(B.TOP):] for k in files}
    assert "references/filing-status.md" in names
    assert not [k for k in files if k.endswith(".md") and "{tigta_email}" in files[k].decode()], "Agensi keeps the address"
    consent = files[B.TOP + "templates/consent-7216.md"].decode()
    assert consent.count("complaints@tigta.treas.gov") == 2, "TIGTA statement in both consents"
    assert "one year from the date of signature" in consent


@test
def override_guard_stops_on_plugin_change():
    tmp = tempfile.mkdtemp()
    try:
        skill = os.path.join(tmp, "skill")
        shutil.copytree(B.SKILL, skill)
        with open(os.path.join(skill, "templates", "consent-7216.md"), "a") as f:
            f.write(" ")
        saved, B.SKILL = B.SKILL, skill
        try:
            bad = B.check_overrides()
        finally:
            B.SKILL = saved
        assert any("templates/consent-7216.md changed" in b for b in bad), bad
        assert not B.check_overrides(), "guard fires on an unchanged plugin"
    finally:
        shutil.rmtree(tmp)


def roster_spec():
    with open(NEW_ROSTER) as f:
        return json.load(f)


@test
def filing_transitions_are_consistent():
    spec = roster_spec()
    cols = {c["id"]: c for c in spec["sheets"][0]["columns"]}
    fs = spec["filing_status"]
    stages = {s["name"] for s in spec["stages"]}
    for field in ("extension", "efile_status"):
        choices = cols[field]["choices"]
        assert set(fs[field]) == set(choices), f"{field}: transitions cover {set(fs[field])}, choices {choices}"
        for state, nxt in fs[field].items():
            assert set(nxt) <= set(choices), f"{field}: {state} -> {nxt}"
        seen, todo = set(), [choices[0]]  # every state reachable from the first
        while todo:
            s = todo.pop()
            if s not in seen:
                seen.add(s)
                todo += fs[field][s]
        assert seen == set(choices), f"{field}: unreachable {set(choices) - seen}"
    ef = fs["efile_status"]
    assert ef["Accepted"] == [], "Accepted is final"
    assert "Transmitted" in ef["Rejected"], "a rejected return can be sent again"
    assert set(ef["Transmitted"]) == {"Accepted", "Rejected"}
    assert set(fs["efile_stage"].values()) <= stages
    assert set(fs["upgrade"]["extension"].values()) <= set(cols["extension"]["choices"])
    assert set(fs["upgrade"]["efile_status_from_stage"]) <= stages
    assert set(fs["upgrade"]["efile_status_from_stage"].values()) <= set(cols["efile_status"]["choices"])


# --- roster upgrade (a reference of what filing-status.md "Older rosters" asks for) ---

OLD_ROWS = [
    {"client_id": "C001", "household": "Patel, Ravi & Anita", "stage": "Accepted", "extension": "None", "notes": "keep me"},
    {"client_id": "C002", "household": "Lee", "stage": "E-filed", "extension": "Filed", "notes": ""},
    {"client_id": "C003", "household": "Gomez", "stage": "In prep", "extension": "Planned", "notes": "x"},
    {"client_id": "C004", "household": "Brown", "stage": "Post-filing", "extension": "", "notes": ""},
    {"client_id": "C005", "household": "Singh", "stage": "Collecting docs", "extension": "None", "notes": ""},
]


def build_old(path):
    with open(OLD_ROSTER) as f:
        old = json.load(f)
    cols = [c for c in old["sheets"][0]["columns"] if not c.get("team")]
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Clients"
    ws.append([c["header"] for c in cols])
    for r in OLD_ROWS:
        ws.append([r.get(c["id"], f"{c['id']}-{r['client_id']}" if c["type"] == "text" else None) for c in cols])
    head = {c["id"]: get_column_letter(i + 1) for i, c in enumerate(cols)}
    dv = DataValidation(type="list", formula1='"None,Planned,Filed"')
    ws.add_data_validation(dv)
    dv.add(f"{head['extension']}2:{head['extension']}200")
    d = wb.create_sheet("Dashboard")
    d.append(["Extensions planned", f'=COUNTIF(Clients!{head["extension"]}:{head["extension"]},"Planned")'])
    d.append(["In prep", f'=COUNTIF(Clients!{head["stage"]}:{head["stage"]},"In prep")'])
    wb.save(path)
    return [c["header"] for c in cols]


def upgrade(path):
    spec = roster_spec()
    up = spec["filing_status"]["upgrade"]
    new = [c for c in spec["sheets"][0]["columns"] if c["id"] in
           ("extension_date", "efile_status", "efile_date", "efile_note")]
    wb = openpyxl.load_workbook(path)
    ws = wb["Clients"]
    headers = [c.value for c in ws[1]]
    assert "E-file status" not in headers
    ext = headers.index("Extension") + 1
    stage = headers.index("Stage") + 1
    ws.insert_cols(ext + 1, len(new))
    for i, c in enumerate(new):
        ws.cell(1, ext + 1 + i, c["header"])
    # validation lists: replace Extension's, add E-file status'
    ws.data_validations.dataValidation = []
    ext_col = get_column_letter(ext)
    ef_col = get_column_letter(ext + 2)
    for col, choices in ((ext_col, "Not needed,Planned,Filed,Approved"),
                         (ef_col, "Not filed,Transmitted,Accepted,Rejected")):
        dv = DataValidation(type="list", formula1=f'"{choices}"')
        ws.add_data_validation(dv)
        dv.add(f"{col}2:{col}200")
    filled = 0
    for row in range(2, ws.max_row + 1):
        v = ws.cell(row, ext).value or ""
        ws.cell(row, ext).value = up["extension"].get(v, v)
        st = ws.cell(row, stage).value
        ws.cell(row, ext + 2).value = up["efile_status_from_stage"].get(st, "Not filed")
        filled += st in up["efile_status_from_stage"]
    ws.conditional_formatting.add(f"A2:{get_column_letter(ws.max_column)}200",
                                  FormulaRule(formula=[f'${ef_col}2="Rejected"'], fill=RED))
    d = wb["Dashboard"]
    stage_col = get_column_letter(stage)
    d["B1"] = f'=COUNTIF(Clients!{ext_col}:{ext_col},"Planned")'  # formulas that pointed at moved columns
    d["B2"] = f'=COUNTIF(Clients!{stage_col}:{stage_col},"In prep")'
    d.append(["Filing"])
    d.append(["Accepted", f'=COUNTIF(Clients!{ef_col}:{ef_col},"Accepted")'])
    d.append(["Rejected - needs action", f'=COUNTIF(Clients!{ef_col}:{ef_col},"Rejected")'])
    d.append(["On extension", f'=COUNTIFS(Clients!{ext_col}:{ext_col},"Filed",Clients!{ef_col}:{ef_col},"<>Accepted")'
                              f'+COUNTIFS(Clients!{ext_col}:{ext_col},"Approved",Clients!{ef_col}:{ef_col},"<>Accepted")'])
    d.conditional_formatting.add("B5", CellIsRule(operator="greaterThan", formula=["0"], fill=RED))
    wb.save(path)
    return filled


def recalc(path, outdir):
    r = subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", outdir, path],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    return openpyxl.load_workbook(os.path.join(outdir, os.path.basename(path)), data_only=True)


def set_status(path, client_id, efile):
    """A later command: the preparer marks a client's e-file status (checked against filing_status)."""
    spec = roster_spec()["filing_status"]
    wb = openpyxl.load_workbook(path)
    ws = wb["Clients"]
    h = [c.value for c in ws[1]]
    for row in range(2, ws.max_row + 1):
        if ws.cell(row, 1).value == client_id:
            cur = ws.cell(row, h.index("E-file status") + 1).value
            assert efile in spec["efile_status"][cur], f"{cur} -> {efile} not allowed"
            ws.cell(row, h.index("E-file status") + 1).value = efile
            ws.cell(row, h.index("Stage") + 1).value = spec["efile_stage"][efile]
    wb.save(path)


@test
def roster_upgrade_keeps_data_and_counts():
    tmp = tempfile.mkdtemp()
    try:
        path = os.path.join(tmp, "Client Roster 2026.xlsx")
        old_headers = build_old(path)
        before = {r[0].value: {h: c.value for h, c in zip(old_headers, r)}
                  for r in openpyxl.load_workbook(path)["Clients"].iter_rows(min_row=2)}
        filled = upgrade(path)
        assert filled == 3, filled
        set_status(path, "C002", "Rejected")  # E-filed (Transmitted) -> Rejected
        wb = openpyxl.load_workbook(path)
        ws = wb["Clients"]
        h = [c.value for c in ws[1]]
        assert h[h.index("Extension") + 1:h.index("Extension") + 5] == [
            "Extension date", "E-file status", "E-file date", "E-file note"], h
        assert [x for x in h if x not in ("Extension date", "E-file status", "E-file date", "E-file note")] == old_headers
        for r in ws.iter_rows(min_row=2):
            row = {hh: c.value for hh, c in zip(h, r)}
            old = before[row["Client ID"]]
            for k, v in old.items():
                if k == "Extension":
                    assert row[k] == {"None": "Not needed", None: "Not needed", "": "Not needed"}.get(v, v), (k, v, row[k])
                elif k != "Stage" or row["Client ID"] != "C002":
                    assert row[k] == v, (row["Client ID"], k, v, row[k])
        out = recalc(path, os.path.join(tmp, "out"))
        d = {r[0].value: r[1].value for r in out["Dashboard"].iter_rows() if r[0].value}
        errors = [c.coordinate for s in out for row in s.iter_rows() for c in row
                  if isinstance(c.value, str) and c.value.startswith("#")]
        assert not errors, f"formula errors at {errors}"
        assert d["Accepted"] == 2, d  # C001 Accepted, C004 Post-filing
        assert d["Rejected - needs action"] == 1, d
        assert d["On extension"] == 1, d  # C002 Filed, not accepted
        assert d["Extensions planned"] == 1 and d["In prep"] == 1, d
        rules = [r for rng in openpyxl.load_workbook(path)["Dashboard"].conditional_formatting for r in rng.rules]
        assert rules and rules[0].dxf.fill.fgColor.rgb.endswith("FFC7CE"), "Rejected count not flagged red"
        results.append(("no formula errors after recalc (0 found)", None))
    finally:
        shutil.rmtree(tmp)


@test
def plugin_passes_directory_policy_checks():
    r = subprocess.run([sys.executable, os.path.join(HERE, "check_plugin_policy.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    consent = open(os.path.join(B.SKILL, "templates", "consent-7216.md")).read()
    assert consent.count("{tigta_email}") == 3, "placeholder in both consents and the note"
    assert consent.count("one year from the date of signature") == 2


@test
def no_verify_left():
    left = []
    files = dict(B.override_files())
    for f in os.listdir(os.path.join(B.SKILL, "structure")):
        files.setdefault("structure/" + f, os.path.join(B.SKILL, "structure", f))
    files.setdefault("templates/consent-7216.md", os.path.join(B.SKILL, "templates", "consent-7216.md"))
    for rel, p in files.items():
        if rel.endswith(".json"):
            def walk(v, where):
                if isinstance(v, dict):
                    if v.get("status") == "verify":
                        left.append(f"{rel}: {v.get('id', where)}")
                    for k, x in v.items():
                        walk(x, f"{where}.{k}")
                elif isinstance(v, list):
                    for i, x in enumerate(v):
                        walk(x, f"{where}[{i}]")
            with open(p) as f:
                walk(json.load(f), rel)
        elif "[verify" in open(p).read():
            left.append(rel)
    assert not left, left


@test
def plugin_upload_is_accepted():
    """Claude's Upload plugin refuses descriptions over 500 characters and angle brackets."""
    with open(os.path.join(B.PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
        assert len(json.load(f)["description"]) <= 500
    front = open(os.path.join(B.SKILL, "SKILL.md"), encoding="utf-8").read().split("---\n")[1]
    assert "<" not in front and ">" not in front


@test
def one_live_workbook():
    """No text converts a workbook or replaces it with a second copy; every writer points to Safe saves."""
    files, _ = B.collect()
    texts = {k[len(B.TOP):]: v.decode() for k, v in files.items()}
    for dp, _, fs in os.walk(B.SKILL):
        for f in fs:
            p = os.path.join(dp, f)
            texts["plugin " + os.path.relpath(p, B.SKILL)] = open(p, encoding="utf-8").read()
    for name, text in texts.items():
        flat = " ".join(text.split())  # a phrase can be split over two lines
        for phrase in ("Save as Google Sheet", "works as a Google Sheet", "conversion on ", "use the new copy"):
            assert phrase.lower() not in flat.lower(), f"{name}: {phrase}"
    for pre in ("", "plugin "):
        team = " ".join(texts[pre + "references/team.md"].split())
        assert "**Creating a file is never an update:**" in team
        for f in ("review", "client-roster", "workpaper", "practice-setup"):
            assert "section 5" in texts[f"{pre}references/{f}.md"], f
        assert "creating a file is never an update" in texts[pre + "SKILL.md"]
        assert "**One live workbook**" in texts[pre + "references/file-contract.md"]


if __name__ == "__main__":
    failed = [(n, e) for n, e in results if e]
    for n, e in results:
        print(("FAIL " if e else "ok   ") + n + (f": {e}" if e else ""))
    print(f"{len(results) - len(failed)} passed, {len(failed)} failed")
    sys.exit(1 if failed else 0)
