"""Team task board: TASKS.md with owner, due date, acceptance criteria and evidence.

    py -3 tools/task.py add ID --goal "..." --owner Who --due 2026-12-10 --accept "..." [--deps A,B] [--next "..."]
    py -3 tools/task.py set ID [--status running] [--owner ..] [--due ..] [--accept ..] [--next ..] [--evidence ..]
    py -3 tools/task.py list [--owner Who] [--open]
    py -3 tools/task.py next          # tasks ready to start (dependencies done), by due date
    py -3 tools/task.py check         # overdue, missing fields, "done" without evidence

The board is bilingual. Column names and status labels follow the board language: English by
default, Polish when TASKS.md already has Polish columns or registry.json says "language": "pl".
Status codes (proposed, assigned, running, blocked, review, approved, done, cancelled) and labels
in either language are accepted on input.

Status "done" (also on add) passes only when evidence/<ID>/receipt.json has ok=true (a JSON
boolean) and evidence/<ID>/verify.md exists with line 1 "pass" or "pass: <note>". `next` shows only
proposed/assigned tasks whose dependencies are done. Standard library only.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "TASKS.md"
KEYS = ["id", "goal", "owner", "due", "accept", "status", "deps", "evidence", "next"]
LANG = {
    "en": {
        "cols": ["ID", "Goal", "Owner", "Due", "Acceptance", "Status", "Depends on", "Evidence", "Next step"],
        "status": {"proposed": "Proposed", "assigned": "Assigned", "running": "Running", "blocked": "Blocked",
                   "review": "Review", "approved": "Approved", "done": "Done", "cancelled": "Cancelled"},
        "header": "# Task board\n\nKept by `tools/task.py` (the lead). Manual edits are fine, but keep the columns.\n\n",
        "none": "none",
    },
    "pl": {
        "cols": ["ID", "Cel", "Właściciel", "Termin", "Kryterium odbioru", "Status", "Zależy od", "Dowód", "Następny krok"],
        "status": {"proposed": "Propozycja", "assigned": "Przydzielone", "running": "W toku", "blocked": "Zablokowane",
                   "review": "Do kontroli", "approved": "Zatwierdzone", "done": "Zrobione", "cancelled": "Anulowane"},
        "header": "# Tablica zadań\n\nProwadzona przez `tools/task.py` (Kierownik zespołu). Ręczne zmiany są dozwolone, ale zachowaj kolumny.\n\n",
        "none": "brak",
    },
}
# Any column title or status label in any language maps back to its canonical key or code.
COL_KEY = {"kto": "owner"}
STATUS_CODE = {}
for spec in LANG.values():
    for key, title in zip(KEYS, spec["cols"]):
        COL_KEY[title.lower()] = key
    for code, label in spec["status"].items():
        STATUS_CODE[label.lower()] = code
        STATUS_CODE[code] = code
CLOSED = {"done", "cancelled"}
VERDICT_PASS = re.compile(r"^pass(?::.*)?$", re.IGNORECASE)  # "pass" or "pass: note"; not "passage"
TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,39}$")


def board_language():
    """Polish when the existing board uses Polish columns, else registry.json, else English."""
    if BOARD.exists():
        for line in BOARD.read_text(encoding="utf-8").splitlines():
            if line.startswith("|"):
                head = [c.strip() for c in line.strip("|").split("|")]
                return "pl" if "Cel" in head else "en"
    try:
        lang = json.loads((ROOT / "registry.json").read_text(encoding="utf-8-sig")).get("language")
    except (OSError, ValueError, AttributeError):
        lang = None
    return lang if lang in LANG else "en"


L = LANG[board_language()]


def cell(text):
    return (text or "").replace("|", "/").replace("\n", " ").strip()


def code_of(value):
    value = (value or "").strip()
    return STATUS_CODE.get(value.lower(), value)


def label_of(code):
    return L["status"].get(code, code)


def load():
    rows = []
    if not BOARD.exists():
        return rows
    lines = [l for l in BOARD.read_text(encoding="utf-8").splitlines() if l.startswith("|")]
    if not lines:
        return rows
    head = [COL_KEY.get(c.strip().lower(), c.strip()) for c in lines[0].strip("|").split("|")]
    for line in lines[2:]:
        vals = [c.strip() for c in line.strip().strip("|").split("|")]
        row = {k: "" for k in KEYS}
        for h, v in zip(head, vals):
            if h in row:
                row[h] = v
        row["status"] = code_of(row["status"])
        rows.append(row)
    return rows


def save(rows):
    out = [L["header"] + "| " + " | ".join(L["cols"]) + " |", "|" + "---|" * len(KEYS)]
    for r in rows:
        vals = dict(r, status=label_of(r.get("status", "")))
        out.append("| " + " | ".join(cell(vals.get(k, "")) for k in KEYS) + " |")
    BOARD.write_text("\n".join(out) + "\n", encoding="utf-8")


def find(rows, tid):
    for r in rows:
        if r["id"] == tid:
            return r
    return None


def parse_due(text):
    try:
        return date.fromisoformat(text.strip())
    except (ValueError, AttributeError):
        return None


def done_gate(tid):
    """Return (ok, reason). Done needs a receipt with ok=true and verify.md with a pass verdict."""
    ev = ROOT / "evidence" / tid
    receipt = ev / "receipt.json"
    if not receipt.is_file():
        return False, f"missing evidence/{tid}/receipt.json (run tools/receipt.py)"
    try:
        data = json.loads(receipt.read_text(encoding="utf-8-sig"))
    except (json.JSONDecodeError, OSError, UnicodeDecodeError) as exc:
        return False, f"receipt.json unreadable: {exc}"
    if not isinstance(data, dict) or data.get("ok") is not True:
        return False, "receipt.json does not have ok=true (JSON boolean)"
    verify = ev / "verify.md"
    if not verify.is_file():
        return False, f"missing evidence/{tid}/verify.md (line 1: pass / fail: ... / blocked: ...)"
    try:
        first = verify.read_text(encoding="utf-8-sig").splitlines()[:1]
    except (OSError, UnicodeDecodeError) as exc:
        return False, f"verify.md unreadable: {exc}"
    if not first or not VERDICT_PASS.match(first[0].strip()):
        return False, f"verify.md line 1: {first[0].strip() if first else 'empty'}"
    return True, f"evidence/{tid}/"


def split_deps(text):
    return [d.strip() for d in (text or "").split(",") if d.strip()]


def cmd_add(a, rows):
    if not TASK_ID.match(a.id):
        sys.exit(f"Invalid ID: {a.id}")
    if find(rows, a.id):
        sys.exit(f"{a.id} already exists, use set")
    if a.due and not parse_due(a.due):
        sys.exit("Due date must be YYYY-MM-DD")
    deps = split_deps(a.deps)
    missing = [d for d in deps if not find(rows, d)]
    if missing:
        sys.exit(f"Unknown dependencies: {', '.join(missing)}")
    status = code_of(a.status)
    proof = ""
    if status == "done":
        ok, why = done_gate(a.id)
        if not ok:
            sys.exit(f"refused: {a.id} cannot be done, {why}")
        proof = why
    rows.append({"id": a.id, "goal": a.goal, "owner": a.owner, "due": a.due or "", "accept": a.accept,
                 "status": status, "deps": ", ".join(deps), "evidence": proof, "next": a.next or ""})
    save(rows)
    print(f"added {a.id}")


def cmd_set(a, rows):
    r = find(rows, a.id)
    if not r:
        sys.exit(f"No task {a.id}")
    if a.due and not parse_due(a.due):
        sys.exit("Due date must be YYYY-MM-DD")
    for key in ("owner", "due", "accept", "next", "evidence", "goal"):
        val = getattr(a, key)
        if val is not None:
            r[key] = val
    if a.status:
        status = code_of(a.status)
        if status == "done":
            ok, why = done_gate(a.id)
            if not ok:
                sys.exit(f"refused: {a.id} cannot be done, {why}")
            r["evidence"] = r["evidence"] or why
            r["next"] = a.next or L["none"]
        r["status"] = status
    save(rows)
    print(f"updated {a.id}: {label_of(r['status'])}")


def show(rows):
    for r in rows:
        print(f"{r['id']:<14} {label_of(r['status']):<13} {r['due'] or '-':<11} {r['owner']:<22} {r['goal'] or r['next']}")


def cmd_list(a, rows):
    sel = [r for r in rows if (not a.owner or a.owner.lower() in r["owner"].lower())
           and (not a.open or r["status"] not in CLOSED)]
    show(sel)


def cmd_next(a, rows):
    ready = []
    for r in rows:
        if r["status"] not in ("proposed", "assigned"):
            continue
        if all((find(rows, d) or {}).get("status") == "done" for d in split_deps(r["deps"])):
            ready.append(r)
    ready.sort(key=lambda r: parse_due(r["due"]) or date.max)
    show(ready) if ready else print("nothing waiting to start")


def cmd_check(a, rows):
    today = date.today()
    issues = []
    for r in rows:
        tid, st = r["id"], r["status"]
        if st not in L["status"]:
            issues.append(f"{tid}: unknown status '{st}'")
            continue
        if st == "done":
            ok, why = done_gate(tid)
            if not ok:
                issues.append(f"{tid}: done without valid evidence ({why})")
            continue
        if st in CLOSED:
            continue
        for key, title in zip(KEYS, L["cols"]):
            if key in ("owner", "due", "accept") and not r[key]:
                issues.append(f"{tid}: missing field {title}")
        due = parse_due(r["due"])
        if due and due < today:
            issues.append(f"{tid}: overdue ({r['due']})")
        for d in split_deps(r["deps"]):
            dep = find(rows, d)
            if not dep:
                issues.append(f"{tid}: dependency {d} does not exist")
            elif st == "running" and dep["status"] != "done":
                issues.append(f"{tid}: started while {d} is {label_of(dep['status'])}")
        if st == "blocked" and not r["next"]:
            issues.append(f"{tid}: blocked without a next step")
    text = " ".join(" ".join(r.values()) for r in rows)
    out_root = ROOT / "output"
    if out_root.is_dir():
        for d in sorted(p.name for p in out_root.iterdir() if p.is_dir()):
            if not find(rows, d) and f"output/{d}" not in text:
                issues.append(f"output/{d}: result without a task on the board")
    for i in issues:
        print("- " + i)
    print("check ok" if not issues else f"{len(issues)} issues")
    return 1 if issues else 0


def main():
    p = argparse.ArgumentParser(description="Team task board")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add")
    s.add_argument("id"); s.add_argument("--goal", required=True); s.add_argument("--owner", required=True)
    s.add_argument("--due", required=True); s.add_argument("--accept", required=True)
    s.add_argument("--deps"); s.add_argument("--next"); s.add_argument("--status", default="assigned")
    s = sub.add_parser("set")
    s.add_argument("id")
    for f in ("status", "owner", "due", "accept", "next", "evidence", "goal"):
        s.add_argument("--" + f)
    s = sub.add_parser("list"); s.add_argument("--owner"); s.add_argument("--open", action="store_true")
    sub.add_parser("next"); sub.add_parser("check")
    a = p.parse_args()
    rows = load()
    code = {"add": cmd_add, "set": cmd_set, "list": cmd_list, "next": cmd_next, "check": cmd_check}[a.cmd](a, rows)
    sys.exit(code or 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
