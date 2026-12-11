---
name: business-numbers
description: "Turn a CSV export (bank, invoices, shop, ads, analytics) into a monthly summary: revenue, costs, profit, margin, top cost lines or KPI trends with conversion rates, plus a short plain-language read of what changed and why it matters. Read-only and offline. Use when someone asks how the business is doing, where money goes, what changed month to month or for a KPI scoreboard. Polish triggers: koszty, marża, przychody, zysk, eksport CSV, wyciąg z banku, faktury, KPI, konwersja, lejek, wyniki miesięczne."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Business numbers

**Inputs:** a CSV export the owner supplied (bank statement, invoice list, shop orders, ad or analytics report), the period and the question behind it ("why is the margin down?", "what does a lead cost?").

## Steps
1. **Check the file first.** Open the header row and five data rows. Confirm what one row means (one transaction, one invoice, one day). Remove nothing; note columns you will ignore.
2. **Run the summary** (standard Python, no internet):
   - money: `py -3 .agents/skills/business-numbers/scripts/numbers.py <file.csv>` (detects `date`/`data`, `amount`/`kwota`, `type`/`typ`, `category`/`kategoria`; pass `--date`, `--amount`, `--type`, `--category` when the names differ);
   - KPIs: `numbers.py <file.csv> --kpi --ratio orders/visits --ratio leads/visits`;
   - add `--json` and save the result as `output/<ID>/numbers.json`.
3. **Read the data checks** at the bottom: skipped rows, exact duplicates, months with no data. Report each one; never fill a gap with a guess.
4. **Explain in five lines,** in the owner's language: the headline number, the biggest change and its likely driver (with the row or category that proves it), one risk, one action worth testing, one question for the owner.
5. **Save** `output/<ID>/summary.md` with the table, the five lines and the exact command used, so anyone can re-run it.

## Rules
- Every number in the summary comes from the script output or a cell the reader can find. Label estimates as estimates.
- Name the currency and whether amounts are net or gross; ask when the file does not say.
- Strip personal data (customer names, account numbers) from anything saved in the workspace; keep only totals and categories.

## Done when
- `summary.md` holds the table, the five-line read, the data checks and the command, and every figure traces back to the file.

## Never
- Make transfers, pay invoices, change prices, edit the accounting system or file anything with a tax office. Never give tax or legal advice as final; point to the accountant.
