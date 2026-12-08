"""Tablica zadań zespołu: TASKS.md z właścicielem, terminem, kryterium odbioru i dowodem.

    py -3 tools/task.py add ID --goal "..." --owner Kto --due 2026-12-10 --accept "..." [--deps A,B] [--next "..."]
    py -3 tools/task.py set ID [--status running] [--owner ..] [--due ..] [--accept ..] [--next ..] [--evidence ..]
    py -3 tools/task.py list [--owner Kto] [--open]
    py -3 tools/task.py next          # zadania gotowe do startu (zależności zrobione), wg terminu
    py -3 tools/task.py check         # przeterminowane, braki, "Zrobione" bez dowodu

Status "Zrobione" (done), także przy add, przechodzi tylko, gdy evidence/<ID>/receipt.json ma
ok=true (wartość logiczna JSON), a evidence/<ID>/verify.md istnieje i jego linia 1 to "pass"
albo "pass: <uwaga>". `next` pokazuje tylko zadania Propozycja/Przydzielone z zakończonymi
zależnościami. Tylko biblioteka standardowa.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "TASKS.md"
COLS = ["ID", "Cel", "Właściciel", "Termin", "Kryterium odbioru", "Status", "Zależy od", "Dowód", "Następny krok"]
STATUS = {
    "proposed": "Propozycja", "assigned": "Przydzielone", "running": "W toku", "blocked": "Zablokowane",
    "review": "Do kontroli", "approved": "Zatwierdzone", "done": "Zrobione", "cancelled": "Anulowane",
}
CLOSED = {"Zrobione", "Anulowane"}
VERDICT_PASS = re.compile(r"^pass(?::.*)?$", re.IGNORECASE)  # "pass" albo "pass: uwaga"; nie "passage"
TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,39}$")
HEADER = "# Tablica zadań\n\nProwadzona przez `tools/task.py` (Koordynator). Ręczne zmiany są dozwolone, ale zachowaj kolumny.\n\n"


def cell(text):
    return (text or "").replace("|", "/").replace("\n", " ").strip()


def load():
    rows = []
    if not BOARD.exists():
        return rows
    lines = [l for l in BOARD.read_text(encoding="utf-8").splitlines() if l.startswith("|")]
    if not lines:
        return rows
    head = [c.strip() for c in lines[0].strip("|").split("|")]
    legacy = {"Kto": "Właściciel"}
    head = [legacy.get(h, h) for h in head]
    for line in lines[2:]:
        vals = [c.strip() for c in line.strip().strip("|").split("|")]
        row = {c: "" for c in COLS}
        for h, v in zip(head, vals):
            if h in row:
                row[h] = v
        rows.append(row)
    return rows


def save(rows):
    out = [HEADER, "| " + " | ".join(COLS) + " |", "|" + "---|" * len(COLS)]
    for r in rows:
        out.append("| " + " | ".join(cell(r.get(c, "")) for c in COLS) + " |")
    BOARD.write_text("\n".join(out).replace(HEADER + "\n", HEADER) + "\n", encoding="utf-8")


def find(rows, tid):
    for r in rows:
        if r["ID"] == tid:
            return r
    return None


def parse_due(text):
    try:
        return date.fromisoformat(text.strip())
    except (ValueError, AttributeError):
        return None


def status_label(value):
    value = value.strip()
    return STATUS.get(value.lower(), value)


def done_gate(tid):
    """Zwraca (ok, powód). Zrobione wymaga paragonu z ok=true i verify.md z werdyktem pass."""
    ev = ROOT / "evidence" / tid
    receipt = ev / "receipt.json"
    if not receipt.is_file():
        return False, f"brak evidence/{tid}/receipt.json (uruchom tools/receipt.py)"
    try:
        data = json.loads(receipt.read_text(encoding="utf-8-sig"))
    except (json.JSONDecodeError, OSError, UnicodeDecodeError) as exc:
        return False, f"receipt.json nieczytelny: {exc}"
    if not isinstance(data, dict) or data.get("ok") is not True:
        return False, "receipt.json nie ma ok=true (wartość logiczna)"
    verify = ev / "verify.md"
    if not verify.is_file():
        return False, f"brak evidence/{tid}/verify.md (linia 1: pass / fail: ... / blocked: ...)"
    try:
        first = verify.read_text(encoding="utf-8-sig").splitlines()[:1]
    except (OSError, UnicodeDecodeError) as exc:
        return False, f"verify.md nieczytelny: {exc}"
    if not first or not VERDICT_PASS.match(first[0].strip()):
        return False, f"verify.md linia 1: {first[0].strip() if first else 'pusty'}"
    return True, f"evidence/{tid}/"


def cmd_add(a, rows):
    if not TASK_ID.match(a.id):
        sys.exit(f"Złe ID: {a.id}")
    if find(rows, a.id):
        sys.exit(f"{a.id} już istnieje, użyj set")
    if a.due and not parse_due(a.due):
        sys.exit("Termin w formacie RRRR-MM-DD")
    deps = [d.strip() for d in (a.deps or "").split(",") if d.strip()]
    missing = [d for d in deps if not find(rows, d)]
    if missing:
        sys.exit(f"Nieznane zależności: {', '.join(missing)}")
    label = status_label(a.status)
    proof = ""
    if label == "Zrobione":
        ok, why = done_gate(a.id)
        if not ok:
            sys.exit(f"odmowa: {a.id} nie może być Zrobione, {why}")
        proof = why
    rows.append({"ID": a.id, "Cel": a.goal, "Właściciel": a.owner, "Termin": a.due or "",
                 "Kryterium odbioru": a.accept, "Status": label, "Zależy od": ", ".join(deps),
                 "Dowód": proof, "Następny krok": a.next or ""})
    save(rows)
    print(f"dodano {a.id}")


def cmd_set(a, rows):
    r = find(rows, a.id)
    if not r:
        sys.exit(f"Nie ma {a.id}")
    if a.due and not parse_due(a.due):
        sys.exit("Termin w formacie RRRR-MM-DD")
    for field, key in [("owner", "Właściciel"), ("due", "Termin"), ("accept", "Kryterium odbioru"),
                       ("next", "Następny krok"), ("evidence", "Dowód"), ("goal", "Cel")]:
        val = getattr(a, field)
        if val is not None:
            r[key] = val
    if a.status:
        label = status_label(a.status)
        if label == "Zrobione":
            ok, why = done_gate(a.id)
            if not ok:
                sys.exit(f"odmowa: {a.id} nie może być Zrobione, {why}")
            r["Dowód"] = r["Dowód"] or why
            r["Następny krok"] = a.next or "brak"
        r["Status"] = label
    save(rows)
    print(f"zmieniono {a.id}: {r['Status']}")


def show(rows):
    for r in rows:
        print(f"{r['ID']:<14} {r['Status']:<13} {r['Termin'] or '-':<11} {r['Właściciel']:<22} {r['Cel'] or r['Następny krok']}")


def cmd_list(a, rows):
    sel = [r for r in rows if (not a.owner or a.owner.lower() in r["Właściciel"].lower())
           and (not a.open or r["Status"] not in CLOSED)]
    show(sel)


def cmd_next(a, rows):
    ready = []
    for r in rows:
        if r["Status"] not in ("Propozycja", "Przydzielone"):
            continue
        deps = [d.strip() for d in r["Zależy od"].split(",") if d.strip()]
        if all((find(rows, d) or {}).get("Status") == "Zrobione" for d in deps):
            ready.append(r)
    ready.sort(key=lambda r: parse_due(r["Termin"]) or date.max)
    show(ready) if ready else print("nic nie czeka na start")


def cmd_check(a, rows):
    today = date.today()
    issues = []
    for r in rows:
        tid, st = r["ID"], r["Status"]
        if st == "Zrobione":
            ok, why = done_gate(tid)
            if not ok:
                issues.append(f"{tid}: Zrobione bez ważnego dowodu ({why})")
            continue
        if st in CLOSED:
            continue
        for key in ("Właściciel", "Termin", "Kryterium odbioru"):
            if not r[key]:
                issues.append(f"{tid}: brak pola {key}")
        due = parse_due(r["Termin"])
        if due and due < today:
            issues.append(f"{tid}: po terminie ({r['Termin']})")
        for d in [d.strip() for d in r["Zależy od"].split(",") if d.strip()]:
            dep = find(rows, d)
            if not dep:
                issues.append(f"{tid}: zależność {d} nie istnieje")
            elif st == "W toku" and dep["Status"] != "Zrobione":
                issues.append(f"{tid}: ruszyło, a {d} jest {dep['Status']}")
        if st == "Zablokowane" and not r["Następny krok"]:
            issues.append(f"{tid}: zablokowane bez następnego kroku")
    text = " ".join(" ".join(r.values()) for r in rows)
    out_root = ROOT / "output"
    if out_root.is_dir():
        for d in sorted(p.name for p in out_root.iterdir() if p.is_dir()):
            if not find(rows, d) and f"output/{d}" not in text:
                issues.append(f"output/{d}: wynik bez zadania na tablicy")
    for i in issues:
        print("- " + i)
    print("check ok" if not issues else f"{len(issues)} uwag")
    return 1 if issues else 0


def main():
    p = argparse.ArgumentParser(description="Tablica zadań zespołu")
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
