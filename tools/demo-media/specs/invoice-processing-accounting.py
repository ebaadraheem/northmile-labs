from kit import *
import json

BR = ("#4338ca", "#6366f1", "#eef0fd")
SIDE = ("#111827", "#aab3c0", "#1f2937")

side = sidebar("LA", "Ledgerline", "Document inbox", ["#Documents", ("Inbox", 14, "on"), ("Needs review", 3, "warn"), ("Approved", ""), ("Exported", ""), "#Clients", ("All clients",), ("Rules &amp; vendors",)],
               foot=("Reading documents", "Email inbox + client upload portal"))

docs = [
    ("Northside Plumbing Supply", "INV-20931", "Brightway Bakery", "$1,248.60", "Jun 30", 99, "green"),
    ("Metro Office Depot", "88-4421", "Calder Dental", "$312.18", "Jun 25", 98, "green"),
    ("Greenleaf Landscaping", "GL-1187", "Harbor Café", "$2,450.00", "Jul 05", 97, "green"),
    ("City Water Utilities", "W-0062-115", "Brightway Bakery", "$186.44", "Jun 21", 96, "green"),
    ("Apex Freight Ltd", "AF/23/771", "Kiln &amp; Co.", "$3,912.50", "Jul 10", 71, "amber"),
    ("Prime Packaging", "PP-55102", "Kiln &amp; Co.", "$864.00", "Jun 28", 99, "green"),
]
rows_, attrs = [], []
for i, (v, n, c, amt, due, conf, tone) in enumerate(docs):
    t_in = 0.8 + i * 1.6
    status = f'<span data-swap=\'[[{t_in+1.2},{json.dumps(bd("Ready to approve","green") if tone=="green" else bd("Check amount","amber"))}]]\'>{bd("Reading…","blue")}</span>'
    cf = f'<span data-swap=\'[[{t_in+1.2},"{conf}%"]]\'>—</span>'
    rows_.append([two(v, f"{n} · PDF"), c, f'<span class="mono">{amt}</span>', due, cf, status])
    attrs.append(f'data-in="{t_in}" id="r{i}"')
old = [[two("Lakeside Electric", "LE-3301 · PDF"), "Harbor Café", '<span class="mono">$540.00</span>', "Jun 19", "99%", bd("Approved", "gray")],
       [two("Sunrise Linen", "SL-0921 · photo"), "Calder Dental", '<span class="mono">$129.90</span>', "Jun 18", "94%", bd("Approved", "gray")]]
tbl = table(["Document", "Client", "n:Amount", "Due", "n:Confidence", "Status"], rows_[::-1] + old, attrs[::-1] + ["", ""])

main = topbar("Document inbox", "Invoices and receipts from email and the client portal", '<span class="btn">Rules</span><span class="btn p" id="appr">Approve 5 &amp; export to accounting</span>') + \
    kpis([("Read today", '<span data-count="0.8:10:41:47">41</span>', "Average 9 seconds per document"),
          ("Ready to approve", '<span data-count="2:10.5:9:14">9</span>', "Confidence above 95%"),
          ("Needs a human check", '<span data-swap=\'[[9.6,"3"]]\'>2</span>', "Low confidence or new vendor"),
          ("Hours saved this month", "31.5", "vs. manual data entry")]) + \
    f'<div class="cols" style="grid-template-columns:1fr">{card("Incoming", tbl, chips(["All","Needs review","Ready","Approved"]), "grow")}</div>'

toast = ntoast("#16a34a", "✓", "5 documents approved", "Exported to the accounting system · 2 clients", 13.6, 17.5)
VIDEO = (page(dashboard(side, main) + toast + flag("DEMO"), 1440, 900, BR, SIDE,
              script='window.CURSOR=[[11.4,13.0,"#appr",13.2]];'), 1440, 900, 17, 12.5)
SHOT1 = (page(dashboard(side, main) + flag(), 1600, 900, BR, SIDE), 10.8)

# ── shot 2: document + extracted fields
inv = '''<div style="background:#fff;border-radius:6px;box-shadow:0 20px 50px -20px #0f172a55;padding:34px 38px;width:560px;height:720px;font-size:12px;color:#334155;position:relative">
<div style="display:flex;justify-content:space-between"><div><b style="font-size:20px;color:#0f172a">Apex Freight Ltd</b><div style="margin-top:4px;line-height:1.5">Unit 4, Riverside Trade Park<br>accounts@apexfreight.example</div></div>
<div style="text-align:right"><b style="font-size:22px;color:#0f172a;letter-spacing:.06em">INVOICE</b><div style="margin-top:6px;line-height:1.6">No. <b class="hl1">AF/23/771</b><br>Date <b>June 10</b><br>Due <b class="hl2">July 10</b></div></div></div>
<div style="margin-top:28px;line-height:1.5"><b style="color:#0f172a">Bill to</b><br>Kiln &amp; Co. Ceramics<br>22 Potter Street</div>
<table style="margin-top:26px;font-size:12px"><thead><tr><th style="padding:8px 6px;background:#f1f5f9">Description</th><th style="padding:8px 6px;background:#f1f5f9;text-align:right">Qty</th><th style="padding:8px 6px;background:#f1f5f9;text-align:right">Rate</th><th style="padding:8px 6px;background:#f1f5f9;text-align:right">Amount</th></tr></thead>
<tbody><tr><td style="padding:9px 6px">Pallet freight · regional</td><td style="text-align:right">6</td><td style="text-align:right">$412.50</td><td style="text-align:right">$2,475.00</td></tr>
<tr><td style="padding:9px 6px">Fragile handling surcharge</td><td style="text-align:right">6</td><td style="text-align:right">$85.00</td><td style="text-align:right">$510.00</td></tr>
<tr><td style="padding:9px 6px">Fuel surcharge</td><td style="text-align:right">1</td><td style="text-align:right">$275.00</td><td style="text-align:right">$275.00</td></tr></tbody></table>
<div style="margin-top:18px;margin-left:auto;width:230px;line-height:2"><div style="display:flex;justify-content:space-between"><span>Subtotal</span><b>$3,260.00</b></div><div style="display:flex;justify-content:space-between"><span>Tax 20%</span><b>$652.00</b></div>
<div style="display:flex;justify-content:space-between;border-top:2px solid #0f172a;margin-top:4px;padding-top:4px;font-size:14px"><span>Total</span><b style="outline:2px solid #f59e0b;outline-offset:3px;border-radius:2px">$3,912.00</b></div></div>
<div style="position:absolute;left:38px;bottom:30px;font-size:11px;color:#94a3b8">Bank transfer · Ref AF23771</div></div>'''
def field(label, val, conf, warn=False):
    col = "#b45309" if warn else "#15803d"
    return f'<div style="border:1px solid {"#fcd9a5" if warn else "var(--line)"};background:{"#fffaf1" if warn else "#fff"};border-radius:10px;padding:10px 12px"><div style="display:flex;justify-content:space-between;font-size:12px;color:var(--subtle)"><span>{label}</span><span style="color:{col}">{conf}</span></div><div style="font-size:15px;font-weight:500;margin-top:3px">{val}</div></div>'
fields = card("Extracted fields", f'''<div class="pad">
{field("Vendor", "Apex Freight Ltd", "99%")}{field("Invoice number", "AF/23/771", "99%")}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{field("Invoice date", "June 10", "98%")}{field("Due date", "July 10", "98%")}</div>
{field("Total", "$3,912.50 → $3,912.00", "71% · check", True)}
<div class="note" style="background:#fffaf1;border-color:#fcd9a5"><div class="t" style="color:#b45309">Why it needs a look</div>Line items + tax add up to <b>$3,912.00</b>, but the amount read from the total line was $3,912.50. Confirm the correct total before approving.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{field("Category", "Freight &amp; shipping", "95%")}{field("Tax", "$652.00 (20%)", "97%")}</div>
<div style="display:flex;gap:8px;margin-top:4px"><span class="btn p">Confirm $3,912.00 &amp; approve</span><span class="btn">Edit</span><span class="btn">Ask client</span></div></div>''', bd("Needs review", "amber"))
review = f'''<div style="display:grid;grid-template-columns:1fr 460px;height:100%;gap:0">
<div style="background:#e9ecf1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px"><div style="font:500 12px GeistMono,monospace;color:#64748b">AF-23-771.pdf · page 1 of 1</div>{inv}</div>
<div style="padding:22px;display:flex;flex-direction:column;gap:14px;background:#f4f6f9">{topbar("Kiln &amp; Co. · review", "Document 5 of 14")}{fields}</div></div>'''
SHOT2 = page(review + flag(), 1600, 900, BR)

SHOTS = [("inbox", SHOT1[0], 1600, 900, 10.8), ("review", SHOT2, 1600, 900, 0)]
