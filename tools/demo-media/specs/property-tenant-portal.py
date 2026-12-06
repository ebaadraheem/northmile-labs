from kit import *

BR = ("#0e7490", "#06b6d4", "#e6f6fa")

# ── shot1: tenant portal desktop
portal = f'''<div style="position:absolute;inset:0;background:#f5f7f9">
<header style="display:flex;align-items:center;gap:28px;padding:16px 40px;background:#fff;border-bottom:1px solid var(--line)"><div style="display:flex;align-items:center;gap:10px;font-weight:600"><div class="logo" style="width:30px;height:30px">NG</div>Northgate Residents</div>
<nav style="display:flex;gap:22px;font-size:14px;color:var(--muted);margin-left:20px"><span style="color:var(--fg);font-weight:500">Home</span><span>Payments</span><span>Requests</span><span>Documents</span><span>Messages</span></nav>
<div style="margin-left:auto;display:flex;align-items:center;gap:10px;font-size:14px">Unit 4B · Maple Court {avatar("JL","#0e7490")}</div></header>
<div style="padding:28px 40px;display:grid;grid-template-columns:1.2fr 1fr;gap:20px">
<div style="display:flex;flex-direction:column;gap:20px">
<div><div style="font-size:24px;font-weight:600">Good morning, Jamie</div><div style="color:var(--muted);margin-top:4px">Here's what's happening with your home.</div></div>
<div class="card" style="padding:22px;display:flex;flex-direction:row;align-items:center;gap:20px;background:linear-gradient(135deg,#0e7490,#0891b2);color:#fff;border:0">
<div style="flex:1"><div style="opacity:.8;font-size:13px">July rent</div><div style="font-size:34px;font-weight:600;letter-spacing:-.02em">$1,850.00</div><div style="opacity:.85;font-size:13px;margin-top:2px">Due July 1 · AutoPay is on (bank ••4821)</div></div>
<span class="btn" style="background:#fff;color:#0e7490;border:0">Pay now</span></div>
{card("Maintenance requests", rows([
    ('<span class="av" style="background:#f59e0b">🔧</span>', "Kitchen faucet dripping", "Submitted today · technician Thu 9–11 AM", bd("Scheduled", "blue")),
    ('<span class="av" style="background:#16a34a">✓</span>', "Bedroom smoke alarm chirping", "Completed June 2 · battery replaced", bd("Done", "green")),
    ('<span class="av" style="background:#64748b">❄</span>', "AC filter change", "Every 3 months · next in August", bd("Planned", "gray")),
]), '<span class="btn p" style="font-size:12.5px;padding:6px 11px">+ New request</span>')}
</div>
<div style="display:flex;flex-direction:column;gap:20px">
{card("Payment history", table(["Month","Amount","Paid","Status"], [["June","$1,850.00","May 30",bd("Paid","green")],["May","$1,850.00","Apr 30",bd("Paid","green")],["April","$1,850.00","Mar 31",bd("Paid","green")],["March","$1,850.00","Mar 1",bd("Paid","green")]]), "Download receipts")}
{card("From your building", rows([
    ('<span class="av" style="background:#0e7490">📣</span>', "Pool opens Saturday", "Hours 9 AM – 9 PM · key fob required", ""),
    ('<span class="av" style="background:#7c3aed">🚗</span>', "Parking lot resurfacing June 20", "Please use Lot B for the day", ""),
]))}
{card("Documents", rows([('<span class="av" style="background:#e2e8f0;color:#334155">📄</span>', "Lease agreement 2026–27", "Signed Jan 14", '<span style="color:var(--brand);font-size:13px">View</span>'), ('<span class="av" style="background:#e2e8f0;color:#334155">📄</span>', "Renters insurance", "Expires Dec 2026", '<span style="color:var(--brand);font-size:13px">View</span>')]))}
</div></div></div>'''
SHOT1 = page(portal + flag(), 1600, 760, BR)

# ── shot2: manager dashboard (requests kanban)
def req(title, unit, meta, pri, tone, cls=""):
    return kcard(title, unit, bd(pri, tone, True), meta, cls=cls)
kan = kanban([
    ("New", "#06b6d4", [req("Kitchen faucet dripping", "Maple Court · 4B · photo attached", "8 min ago", "Normal", "gray", "hl"), req("Garage door sensor", "Birch House · 12", "1 h ago", "Normal", "gray"), req("No hot water", "Maple Court · 2A", "2 h ago", "Urgent", "red")]),
    ("Scheduled", "#3b82f6", [req("Dishwasher not draining", "Cedar Row · 7", "Thu 1–3 PM · Rivera Plumbing", "Normal", "gray"), req("Hallway light out", "Birch House · common area", "Fri AM · in-house", "Low", "gray"), req("Window latch broken", "Maple Court · 6C", "Mon 9–11 AM", "Normal", "gray")]),
    ("In progress", "#f59e0b", [req("AC not cooling", "Cedar Row · 3", "Tech on site", "Urgent", "red"), req("Bathroom fan noisy", "Maple Court · 1D", "Parts ordered", "Low", "gray")]),
    ("Done this week", "#16a34a", [req("Smoke alarm chirping", "Maple Court · 4B", "Resident rated ★★★★★", "Closed", "green"), req("Leaking toilet", "Birch House · 8", "Invoice $140 attached", "Closed", "green")]),
], 4)
side = sidebar("NG", "Northgate PM", "Manager console", ["#Portfolio", ("Requests", 3, "on"), ("Rent roll", ""), ("Leases", ""), ("Residents", ""), "#Vendors", ("Contractors",), ("Invoices",)], foot=("Resident portal live", "126 units · 4 buildings"))
main = topbar("Maintenance requests", "All buildings · this week", '<span class="btn">Vendor schedule</span><span class="btn p">+ Create request</span>') + \
    kpis([("Rent collected · June", "98.4%", "$231,250 of $235,000", spark([10, 14, 18, 22, 26, 28, 29, 30])), ("Paid online", "91%", "Up from 54% by check"), ("Open requests", "11", "2 urgent"), ("Avg. time to fix", "2.3 days", "Was 6+ days by phone/email")]) + \
    f'<div class="cols">{card("Requests board", kan, chips(["All buildings","Maple Court","Birch House","Cedar Row"]), "grow")}</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 940, BR)

# ── video: resident logs a request on mobile
home = ah("Hi Jamie", "Unit 4B · Maple Court") + pbody(f'''<div class="pc" style="background:linear-gradient(135deg,#0e7490,#0891b2);color:#fff;border:0"><small style="color:#ffffffcc">July rent · due July 1</small><b style="font-size:26px">$1,850.00</b><small style="color:#ffffffcc">AutoPay on</small></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><div class="pc" id="newreq" style="align-items:flex-start"><span style="font-size:22px">🔧</span><b style="font-size:14px">Report an issue</b></div><div class="pc"><span style="font-size:22px">💳</span><b style="font-size:14px">Payments</b></div><div class="pc"><span style="font-size:22px">📄</span><b style="font-size:14px">Documents</b></div><div class="pc"><span style="font-size:22px">💬</span><b style="font-size:14px">Messages</b></div></div>''') + tabbar(["Home", "Pay", "Requests", "Profile"])
pick = ah("What needs fixing?", "", True) + pbody('''<div class="sectitle">Choose a category</div>
<div class="pc row2" id="plumb"><span style="font-size:20px">🚰</span><b style="font-size:14px;flex:1">Plumbing &amp; water</b>›</div><div class="pc row2"><span style="font-size:20px">⚡</span><b style="font-size:14px;flex:1">Electrical &amp; lights</b>›</div>
<div class="pc row2"><span style="font-size:20px">❄️</span><b style="font-size:14px;flex:1">Heating &amp; AC</b>›</div><div class="pc row2"><span style="font-size:20px">🚪</span><b style="font-size:14px;flex:1">Doors, windows &amp; locks</b>›</div>
<div class="pc row2" style="border-color:#fecaca;background:#fff5f5"><span style="font-size:20px">🚨</span><div style="flex:1"><b style="font-size:14px">Emergency?</b><br><small>Flooding, gas smell, no heat: call 24/7 line</small></div></div>''')
detail = ah("Plumbing", "Tell us a bit more", True) + pbody(f'''<div style="border:1px solid var(--line2);border-radius:12px;padding:12px;font-size:14px;line-height:1.45;height:96px"><span data-type="4.6:7.2" data-text="Kitchen faucet keeps dripping even when fully closed."></span></div>
<div class="sectitle">Photos</div><div style="display:flex;gap:8px"><div id="photo" style="width:84px;height:84px;border-radius:12px;border:1.5px dashed var(--line2);display:grid;place-items:center;font-size:24px;color:var(--subtle)">+</div>
<div data-in="8.4" data-anim="pop" style="width:84px;height:84px;border-radius:12px;background:linear-gradient(135deg,#b9c7d3,#6f8596);position:relative"><div style="position:absolute;left:30px;top:18px;width:24px;height:40px;border-radius:6px 6px 2px 2px;background:#dfe6ec"></div></div></div>
<div class="sectitle">Can we enter if you're out?</div><div class="pills"><span class="pill on">Yes</span><span class="pill">Call me first</span></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="sub">Submit request</div></div>''')
status = ah("Request #3318", "Kitchen faucet dripping", True) + pbody(f'''<div class="pc" style="gap:12px">
<div style="display:flex;gap:10px;align-items:center"><span class="check">✓</span><div><b style="font-size:14px">Submitted</b><br><small>Today 8:42 AM</small></div></div>
<div style="display:flex;gap:10px;align-items:center" data-in="12.6"><span class="check">✓</span><div><b style="font-size:14px">Assigned to Rivera Plumbing</b><br><small>Today 8:57 AM</small></div></div>
<div style="display:flex;gap:10px;align-items:center" data-in="14.0"><span class="check" style="background:var(--brand)">📅</span><div><b style="font-size:14px">Visit scheduled</b><br><small>Thu, June 11 · 9–11 AM</small></div></div></div>
<div class="pc" data-in="14.6" style="background:var(--brandsoft);border-color:transparent"><small style="color:var(--brand);font-size:13px">We'll text you when the technician is on the way.</small></div>''')
ph = phone_flow([(home, None), (pick, 1.6), (detail, 3.6), (status, 10.6)], "8:41")
steps = [("Report from the app", "No phone tag or lost emails.", 0, 3.6), ("Describe it, add a photo", "The right details the first time.", 3.6, 10.6), ("Assigned and scheduled", "Manager approves; vendor gets the job.", 10.6, 99)]
VIDEO = (page(flow("Resident portal · property management demo", "Repairs logged in 30 seconds, tracked to done.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[1.2,"#newreq"],[3.2,"#plumb"],[8.0,"#photo"],[10.0,"#sub"]];'), 1280, 800, 17, 16.5)
SHOTS = [("tenant-portal", SHOT1, 1600, 760, 0), ("manager-board", SHOT2, 1600, 940, 0)]
