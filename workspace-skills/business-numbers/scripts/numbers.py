"""Monthly money and KPI summary from a CSV export, offline and read-only.

Usage: py -3 numbers.py <file.csv> [--date COL] [--amount COL] [--type COL] [--category COL]
                        [--kpi] [--ratio leads/visits ...] [--json]
Exit code 0 = summary ready, 1 = the file has no usable rows, 2 = usage error.

Money mode (default when an amount column is found): revenue, costs, profit and margin per month,
month-over-month change and the top cost categories. A row is a cost when its type column says so
(cost, expense, koszt, wydatek...) or when the amount is negative.
KPI mode (--kpi, or no amount column): the sum of every numeric column per month with the change;
--ratio A/B adds a conversion rate (A divided by B, in percent) per month, for example orders/visits.

Handles comma or semicolon separators, decimal commas, spaces in thousands and dates such as
2026-03-14, 14.03.2026, 14/03/2026 or 2026-03. Every skipped row is counted, never guessed.
The file is only read; nothing is sent, changed or stored.
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MAX_BYTES = 20 * 1024 * 1024
DATE_NAMES = ("date", "data", "month", "miesiac", "miesiąc", "period", "okres", "day", "dzien", "dzień")
AMOUNT_NAMES = ("amount", "kwota", "value", "wartosc", "wartość", "net", "netto", "gross", "brutto", "total", "suma")
TYPE_NAMES = ("type", "typ", "kind", "rodzaj", "direction", "kierunek")
CATEGORY_NAMES = ("category", "kategoria", "account", "konto", "group", "grupa", "description", "opis")
COST_WORDS = ("cost", "expense", "outflow", "debit", "koszt", "wydatek", "wydatki", "rozchod", "rozchód", "zakup")
INCOME_WORDS = ("income", "revenue", "sale", "sales", "inflow", "credit", "przychod", "przychód", "sprzedaz", "sprzedaż", "wplyw", "wpływ")


def parse_number(text):
    raw = (text or "").strip().replace(" ", "").replace(" ", "")
    raw = re.sub(r"(zł|pln|eur|usd|gbp|€|\$|£)$", "", raw, flags=re.I).strip()
    if not raw:
        return None
    negative = raw.startswith("(") and raw.endswith(")")
    raw = raw.strip("()")
    if "," in raw and "." in raw:
        raw = raw.replace(".", "").replace(",", ".") if raw.rfind(",") > raw.rfind(".") else raw.replace(",", "")
    elif "," in raw:
        # "1,234" and "1,234,567" are thousands; anything else ("12,5", "1234,56") is a decimal comma.
        raw = raw.replace(",", "") if re.fullmatch(r"-?\d{1,3}(?:,\d{3})+", raw) else raw.replace(",", ".")
    try:
        value = float(raw)
    except ValueError:
        return None
    if not math.isfinite(value):  # "NaN", "inf" and similar markers mean "no value"
        return None
    return -value if negative else value


def parse_month(text):
    raw = (text or "").strip()
    for pattern, order in ((r"(\d{4})-(\d{1,2})(?:-(\d{1,2}))?", "ymd"), (r"(\d{1,2})[./-](\d{1,2})[./-](\d{4})", "dmy"),
                           (r"(\d{4})/(\d{1,2})(?:/(\d{1,2}))?", "ymd"), (r"(\d{1,2})[./](\d{4})", "my")):
        m = re.match(pattern, raw)
        if not m:
            continue
        g = m.groups()
        if order == "ymd":
            year, month = g[0], g[1]
        elif order == "dmy":
            year, month = g[2], g[1]
        else:
            year, month = g[1], g[0]
        year, month = int(year), int(month)
        if 1900 < year < 2200 and 1 <= month <= 12:
            return f"{year:04d}-{month:02d}"
    return None


def pick(headers, wanted, explicit):
    if explicit:
        for h in headers:
            if h.strip().lower() == explicit.strip().lower():
                return h
        raise SystemExit(f"error: column '{explicit}' not found; columns: {', '.join(headers)}")
    for name in wanted:
        for h in headers:
            if h.strip().lower() == name:
                return h
    for name in wanted:
        for h in headers:
            if name in h.strip().lower():
                return h
    return None


def change(new, old):
    if old in (None, 0) or new is None:
        return None
    return round((new - old) / abs(old) * 100, 1)


def next_month(month):
    y, m = map(int, month.split("-"))
    return f"{y + 1:04d}-01" if m == 12 else f"{y:04d}-{m + 1:02d}"


def missing_months(months):
    if len(months) < 2:
        return []
    y, m = map(int, months[0].split("-"))
    end, gaps = months[-1], []
    while f"{y:04d}-{m:02d}" < end:
        key = f"{y:04d}-{m:02d}"
        if key not in months:
            gaps.append(key)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return gaps


def read_rows(path):
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit("error: file larger than 20 MB; export a shorter period")
    text = data.decode("utf-8-sig", errors="replace")
    try:
        dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t")
    except csv.Error:
        # One short or broken row can confuse the sniffer; trust the header line instead.
        header = next((line for line in text.splitlines() if line.strip()), "")
        dialect = type("HeaderDialect", (csv.excel,), {"delimiter": max(",;\t", key=header.count)})
    rows = list(csv.reader(text.splitlines(), dialect))
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        return [], []
    return [h.strip() for h in rows[0]], rows[1:]


def summarize(path, date_col=None, amount_col=None, type_col=None, category_col=None, kpi=False, ratios=()):
    headers, rows = read_rows(path)
    if not headers:
        return {"ok": False, "error": "empty file"}
    dcol = pick(headers, DATE_NAMES, date_col)
    if not dcol:
        raise SystemExit(f"error: no date column found; pass --date. Columns: {', '.join(headers)}")
    acol = None if kpi else pick(headers, AMOUNT_NAMES, amount_col)
    tcol = pick(headers, TYPE_NAMES, type_col) if acol else None
    ccol = pick(headers, CATEGORY_NAMES, category_col) if acol else None
    idx = {h: i for i, h in enumerate(headers)}
    skipped, seen, duplicates = 0, set(), 0
    result = {"file": path.name, "rows": len(rows), "date_column": dcol}

    if acol:
        months = defaultdict(lambda: {"revenue": 0.0, "costs": 0.0})
        categories = defaultdict(float)
        for row in rows:
            row = row + [""] * (len(headers) - len(row))
            month, value = parse_month(row[idx[dcol]]), parse_number(row[idx[acol]])
            if not month or value is None:
                skipped += 1
                continue
            key = tuple(row)
            duplicates += key in seen
            seen.add(key)
            kind = row[idx[tcol]].strip().lower() if tcol else ""
            is_cost = value < 0 or any(w in kind for w in COST_WORDS)
            if any(w in kind for w in INCOME_WORDS) and value >= 0:
                is_cost = False
            if is_cost:
                months[month]["costs"] += abs(value)
                categories[(row[idx[ccol]].strip() if ccol else "") or "(none)"] += abs(value)
            else:
                months[month]["revenue"] += value
        ordered, table, prev = sorted(months), [], None
        for month in ordered:
            if prev and next_month(prev["month"]) != month:
                prev = None  # after a gap month the change would span two months
            rev, cost = round(months[month]["revenue"], 2), round(months[month]["costs"], 2)
            profit = round(rev - cost, 2)
            table.append({"month": month, "revenue": rev, "costs": cost, "profit": profit,
                          "margin_pct": round(profit / rev * 100, 1) if rev else None,
                          "revenue_change_pct": change(rev, prev["revenue"]) if prev else None,
                          "costs_change_pct": change(cost, prev["costs"]) if prev else None})
            prev = table[-1]
        total_rev = round(sum(r["revenue"] for r in table), 2)
        total_cost = round(sum(r["costs"] for r in table), 2)
        result.update(mode="money", amount_column=acol, type_column=tcol, category_column=ccol, months=table,
                      totals={"revenue": total_rev, "costs": total_cost, "profit": round(total_rev - total_cost, 2),
                              "margin_pct": round((total_rev - total_cost) / total_rev * 100, 1) if total_rev else None},
                      top_costs=[{"category": k, "amount": round(v, 2)}
                                 for k, v in sorted(categories.items(), key=lambda kv: -kv[1])[:5]])
    else:
        numeric = [h for h in headers if h != dcol]
        months = defaultdict(lambda: defaultdict(float))
        counts = defaultdict(int)
        seen_cells = defaultdict(set)
        gaps = defaultdict(int)
        for row in rows:
            row = row + [""] * (len(headers) - len(row))
            month = parse_month(row[idx[dcol]])
            if not month:
                skipped += 1
                continue
            key = tuple(row)
            duplicates += key in seen
            seen.add(key)
            for h in numeric:
                value = parse_number(row[idx[h]])
                if value is not None:
                    months[month][h] += value
                    seen_cells[month].add(h)
                    counts[h] += 1
                else:
                    gaps[(month, h)] += 1
        metrics = [h for h in numeric if counts[h]]
        ordered, table, prev = sorted(months), [], None
        for month in ordered:
            if prev and next_month(prev["month"]) != month:
                prev = None  # after a gap month the change would span two months
            entry = {"month": month}
            for h in metrics:
                # A month with no readable value is unknown, never zero.
                entry[h] = round(months[month][h], 2) if h in seen_cells[month] else None
                entry[f"{h}_change_pct"] = change(entry[h], prev[h]) if prev else None
            table.append(entry)
            prev = entry
        pairs = []
        for ratio in ratios:
            top, _, bottom = ratio.partition("/")
            names = {h.lower(): h for h in metrics}
            a, b = names.get(top.strip().lower()), names.get(bottom.strip().lower())
            if not a or not b:
                raise SystemExit(f"error: --ratio {ratio}: both columns must be numeric metrics ({', '.join(metrics)})")
            pairs.append((f"{a}/{b}", a, b))
        for entry in table:
            for label, a, b in pairs:
                ok_ab = entry[a] is not None and entry[b]
                entry[label + " %"] = round(entry[a] / entry[b] * 100, 2) if ok_ab else None
        missing_values = [{"month": m, "metric": h, "cells": n} for (m, h), n in sorted(gaps.items()) if h in metrics]
        result.update(mode="kpi", metrics=metrics, ratios=[p[0] + " %" for p in pairs], months=table,
                      missing_values=missing_values)
    result.update(skipped_rows=skipped, duplicate_rows=duplicates, missing_months=missing_months(sorted(months)),
                  ok=bool(result.get("months")), generated=date.today().isoformat())
    return result


def fmt(value, pct=False):
    if value is None:
        return "-"
    return f"{value:+.1f}%" if pct else f"{value:,.2f}".replace(",", " ")


def print_text(r):
    print(f"{r['file']}: {r['rows']} rows, mode {r['mode']}, date column '{r['date_column']}'")
    if r["mode"] == "money":
        print(f"amount '{r['amount_column']}', type '{r['type_column'] or '-'}', category '{r['category_column'] or '-'}'\n")
        print(f"{'month':8} {'revenue':>14} {'costs':>14} {'profit':>14} {'margin':>8} {'rev Δ':>8} {'cost Δ':>8}")
        for m in r["months"]:
            margin = "-" if m["margin_pct"] is None else f"{m['margin_pct']:.1f}%"
            print(f"{m['month']:8} {fmt(m['revenue']):>14} {fmt(m['costs']):>14} {fmt(m['profit']):>14} {margin:>8} "
                  f"{fmt(m['revenue_change_pct'], True):>8} {fmt(m['costs_change_pct'], True):>8}")
        t = r["totals"]
        margin = "-" if t["margin_pct"] is None else f"{t['margin_pct']:.1f}%"
        print(f"{'total':8} {fmt(t['revenue']):>14} {fmt(t['costs']):>14} {fmt(t['profit']):>14} {margin:>8}")
        if r["top_costs"]:
            print("\ntop costs: " + "; ".join(f"{c['category']} {fmt(c['amount'])}" for c in r["top_costs"]))
    else:
        print("metrics: " + ", ".join(r["metrics"]) + "\n")
        for m in r["months"]:
            parts = [f"{h} {fmt(m[h])} ({fmt(m[h + '_change_pct'], True)})" for h in r["metrics"]]
            parts += [f"{label} {'-' if m[label] is None else format(m[label], '.2f')}" for label in r["ratios"]]
            print(f"{m['month']}: " + "; ".join(parts))
    notes = []
    if r["skipped_rows"]:
        notes.append(f"{r['skipped_rows']} row(s) skipped (no readable date or amount)")
    if r["duplicate_rows"]:
        notes.append(f"{r['duplicate_rows']} exact duplicate row(s) counted (check the export)")
    for gap in r.get("missing_values", []):
        notes.append(f"{gap['cells']} empty or unreadable '{gap['metric']}' cell(s) in {gap['month']}")
    if r["missing_months"]:
        notes.append("no data for " + ", ".join(r["missing_months"]))
    print("\ndata checks: " + ("; ".join(notes) if notes else "clean"))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Monthly money and KPI summary from a CSV export (read-only).")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--date")
    parser.add_argument("--amount")
    parser.add_argument("--type")
    parser.add_argument("--category")
    parser.add_argument("--kpi", action="store_true", help="sum every numeric column per month")
    parser.add_argument("--ratio", action="append", default=[], help="conversion rate A/B per month (KPI mode)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.csv.is_file():
        parser.error(f"file not found: {args.csv}")
    result = summarize(args.csv, args.date, args.amount, args.type, args.category, args.kpi, args.ratio)
    if not result.get("ok"):
        print(json.dumps(result, ensure_ascii=False) if args.json else f"{args.csv.name}: no usable rows")
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_text(result)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
