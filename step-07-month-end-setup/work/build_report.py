#!/usr/bin/env python3
"""Copperleaf month-end receivables report. DRAFT, NOT SENT. Reads files, writes one report, sends nothing."""
import argparse, csv, re, sys
from collections import defaultdict
from datetime import date
from decimal import Decimal as D
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--run-date", required=True)
ap.add_argument("--inputs", default="/mnt/user-data/uploads")
ap.add_argument("--corrections", default=str(Path(__file__).with_name("corrections.csv")))
ap.add_argument("--out", default=str(Path(__file__).with_name("october-report.md")))
a = ap.parse_args()
run = date.fromisoformat(a.run_date)
inp = Path(a.inputs)

def rows(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

d2 = lambda x: D(x).quantize(D("0.01"))
money = lambda x: f"{x:,.2f}"

# Only the columns we need are read; contact emails are never used.
customers = {r["customer_id"]: (r["name"], d2(r["credit_limit"])) for r in rows(inp / "customers.csv")}
name_to_id = {v[0]: k for k, v in customers.items()}
invoices = {}
for r in rows(inp / "invoices.csv"):
    openamt = d2(r["amount"]) - d2(r["amount_paid"])
    if r["status"] in ("Open", "Disputed") and openamt > 0:
        invoices[r["invoice_no"]] = dict(cust=r["customer_id"], due=date.fromisoformat(r["due_date"]),
                                         open=openamt, status=r["status"], date=r["invoice_date"])
all_inv_nos = {r["invoice_no"] for r in rows(inp / "invoices.csv")}
policy_text = (inp / "credit-and-collections-policy.md").read_text(encoding="utf-8")
policy_version = re.search(r"\|\s*Version\s*\|\s*([\d.]+)", policy_text).group(1)

# Corrections count only if a named person and a date are recorded.
corr = defaultdict(list)
for r in rows(a.corrections):
    if r["confirmed_by"].strip() and r["date"].strip():
        corr[r["payment_id"]].append((r["invoice_no"], d2(r["amount"])))

payments = sorted(rows(inp / "payments-week-44.csv"), key=lambda r: (r["date_received"], r["payment_id"]))
applied, unallocated = [], []
for p in payments:
    amt, ref = d2(p["amount"]), p["reference"].strip()
    if p["payment_id"] in corr:
        lines = corr[p["payment_id"]]
        if sum(x for _, x in lines) <= amt and all(i in invoices and x <= invoices[i]["open"] for i, x in lines):
            for i, x in lines:
                invoices[i]["open"] -= x
                applied.append((p["payment_id"], i, x, "correction"))
            rest = amt - sum(x for _, x in lines)
            if rest > 0:
                unallocated.append((p["payment_id"], p["payer_name"], rest, "Part not covered by the correction"))
            continue
    inv = invoices.get(ref)
    cid = name_to_id.get(p["payer_name"])
    if inv and cid == inv["cust"] and inv["open"] == amt:
        applied.append((p["payment_id"], ref, amt, "exact match"))
        inv["open"] = D("0.00")
        continue
    # Reason is for the person who reads the list; no guess is applied.
    if ref in all_inv_nos and (ref not in invoices or invoices[ref]["open"] == 0):
        why = "Invoice already paid or cleared" + (" earlier in this run (possible duplicate)" if ref in invoices else "")
    elif ref not in all_inv_nos and re.fullmatch(r"INV-\d+", ref):
        why = "Invoice number does not exist"
    elif len(re.findall(r"INV-\d+", ref)) > 1:
        why = "Reference names several invoices"
    elif not re.fullmatch(r"INV-\d+", ref):
        why = "Reference is not an invoice number" + ("" if cid else "; payer not in customer list")
    elif cid != inv["cust"]:
        why = "Payer is not the invoice's customer"
    elif amt < inv["open"]:
        why = f"Part payment (open {money(inv['open'])})"
    else:
        why = f"Overpayment (open {money(inv['open'])})"
    unallocated.append((p["payment_id"], p["payer_name"], amt, why))

open_inv = {k: v for k, v in invoices.items() if v["open"] > 0}
bands = ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]
def band(days):
    return bands[0] if days <= 0 else bands[1] if days <= 30 else bands[2] if days <= 60 else bands[3] if days <= 90 else bands[4]
tot = {b: D("0.00") for b in bands}; disputed = D("0.00"); disp_list = []
for k, v in open_inv.items():
    v["days"] = (run - v["due"]).days
    if v["status"] == "Disputed":
        disputed += v["open"]; disp_list.append(k)
    else:
        tot[band(v["days"])] += v["open"]
total_open = sum(tot.values()) + disputed

bal = defaultdict(lambda: D("0.00"))
for v in open_inv.values(): bal[v["cust"]] += v["open"]
holds = []
for c, b in bal.items():
    limit = customers[c][1]
    old = [k for k, v in open_inv.items() if v["cust"] == c and v["status"] != "Disputed" and v["days"] > 60]
    over = b > limit * D("1.10")
    if old or over:
        holds.append((c, b, limit, old, over))
final = sorted((k, v) for k, v in open_inv.items() if v["status"] != "Disputed" and 45 <= v["days"] <= 59)
unalloc_total = sum(x[2] for x in unallocated)

L = []
w = L.append
w("# Copperleaf Supply: month-end receivables report")
w("\n**DRAFT, NOT SENT. SIMULATED run (free route). For Rosa's review; nothing has been sent, paid, refunded or deleted.**\n")
w(f"- Run date: {run.isoformat()}")
w(f"- Policy version used: {policy_version} (credit-and-collections-policy.md)")
w("- Files used: invoices.csv, payments-week-44.csv, customers.csv, credit-and-collections-policy.md, corrections.csv")
w(f"- Confirmed corrections applied: {sum(len(v) for v in corr.values())} row(s)")
w("\n## Totals")
w(f"- **Total open: {money(total_open)}**")
w("\n| Band | Amount |\n| --- | ---: |")
for b in bands: w(f"| {b} | {money(tot[b])} |")
w(f"| Disputed (not banded) | {money(disputed)} |")
w(f"| **Total** | **{money(total_open)}** |")
w(f"\nDisputed invoices: {', '.join(disp_list) or 'none'}. Reminders are paused for these (policy 6.2).")
w("\n## Payments applied")
w(f"{len(applied)} application(s), total {money(sum(x[2] for x in applied))}.")
w("\n## Unallocated payments (held, nothing guessed; policy 8.1, 8.2)")
w("\n| Payment | Payer | Amount | Why held |\n| --- | --- | ---: | --- |")
for x in unallocated: w(f"| {x[0]} | {x[1]} | {money(x[2])} | {x[3]} |")
w(f"| | **Total** | **{money(unalloc_total)}** | |")
w("\nThe Credit Controller contacts each payer within 5 working days. Any refund needs the Finance Manager's approval and goes only to the bank account on file (policy 8.3).")
w("\n## Five largest balances against credit limit")
w("\n| Customer | Balance | Limit | % of limit |\n| --- | ---: | ---: | ---: |")
for c, b in sorted(bal.items(), key=lambda t: -t[1])[:5]:
    w(f"| {customers[c][0]} | {money(b)} | {money(customers[c][1])} | {b / customers[c][1] * 100:.1f}% |")
w("\n## Accounts that meet the hold rule (policy 4.1; proposal for Rosa to approve)")
if holds:
    w("\n| Customer | Balance | Limit | Reason |\n| --- | ---: | ---: | --- |")
    for c, b, lim, old, over in holds:
        r = []
        if old: r.append("over 60 days overdue: " + ", ".join(f"{k} ({open_inv[k]['days']} days)" for k in sorted(old)))
        if over: r.append("balance more than 10% over limit")
        w(f"| {customers[c][0]} | {money(b)} | {money(lim)} | {'; '.join(r)} |")
    if any(customers[h[0]][1] > 10000 for h in holds):
        w("\nA limit above 10,000 is involved: the Owner is told the same day a hold is approved (policy 4.3).")
else:
    w("\nNone.")
w("\n## Final-notice stage (45 to 59 days overdue; Finance Manager signs, policy 5.1)")
if final:
    w("\n| Invoice | Customer | Open | Days overdue |\n| --- | --- | ---: | ---: |")
    for k, v in final: w(f"| {k} | {customers[v['cust']][0]} | {money(v['open'])} | {v['days']} |")
else:
    w("\nNone.")
w("\n## Needs a person")
w("- Every unallocated payment above.\n- Each hold above (Finance Manager approves).\n- Final notices above (Finance Manager signs and sends outside this worker).\n- Any customer message: drafts only, read and released by Rosa.")
Path(a.out).write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {a.out}")
