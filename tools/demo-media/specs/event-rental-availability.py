from kit import *
import json

BR = ("#7c3aed", "#a78bfa", "#f1ecfd")
SIDE = ("#17122a", "#b9b0d6", "#261d45")
side = sidebar("PE", "Peak Event Rentals", "Bookings", ["#Bookings", ("Availability", "", "on"), ("Orders", 31), ("Quotes", 6), ("Deliveries", 9), "#Inventory", ("Items", 214), ("Maintenance", 2, "warn")], foot=("Live stock", "Website quotes check this calendar"))

days = ["Thu 11", "Fri 12", "Sat 13", "Sun 14", "Mon 15", "Tue 16", "Wed 17"]
items = [("Chiavari chairs · gold", 400), ("Round tables 60\"", 50), ("Marquee 10×20 m", 2), ("Dance floor 6×6 m", 1), ("String lights 50 m", 12), ("Linen · ivory", 120)]
# bookings: item index -> list of (start_day, end_day, label, qty, color)
bk = {0: [(1, 3, "Rivera wedding", 180, "#7c3aed"), (2, 4, "Elm Park gala", 160, "#0ea5e9")], 1: [(1, 3, "Rivera wedding", 22, "#7c3aed"), (2, 4, "Elm Park gala", 20, "#0ea5e9")],
      2: [(1, 4, "Rivera wedding", 1, "#7c3aed"), (2, 3, "Elm Park gala", 1, "#0ea5e9")], 3: [(2, 4, "Elm Park gala", 1, "#0ea5e9")], 4: [(1, 3, "Rivera wedding", 6, "#7c3aed")], 5: [(1, 3, "Rivera wedding", 30, "#7c3aed"), (2, 4, "Elm Park gala", 24, "#0ea5e9")]}

def gantt(new=None):
    """new: dict item -> (start,end,label,qty,color,t_in)"""
    head = '<div style="display:grid;grid-template-columns:220px repeat(7,1fr);border-bottom:1px solid var(--line);background:#fafbfd">' + '<div style="padding:9px 14px;font-size:12px;color:var(--subtle)">Item · stock</div>' + "".join(f'<div style="padding:9px 10px;font-size:12px;color:{"var(--brand)" if i==2 else "var(--subtle)"};font-weight:{600 if i==2 else 400};border-left:1px solid #eef1f5">{d}</div>' for i, d in enumerate(days)) + '</div>'
    rows_ = []
    for i, (name, stock) in enumerate(items):
        lanes = bk.get(i, []) + ([new[i]] if new and i in new else [])
        bars = []
        for j, b in enumerate(lanes):
            s, e, lab, q, col = b[:5]
            tin = f'data-in="{b[5]}" data-anim="pop"' if len(b) > 5 else ""
            bars.append(f'<div {tin} style="position:absolute;left:calc({s}/7*100% + 3px);width:calc({e-s+1}/7*100% - 6px);top:{8+j*26}px;height:22px;border-radius:6px;background:{col}1f;border:1px solid {col}66;color:{col};font-size:11.5px;font-weight:500;padding:3px 8px;white-space:nowrap;overflow:hidden">{lab} · {q}</div>')
        grid = "".join('<div style="border-left:1px solid #eef1f5"></div>' for _ in range(7))
        h = max(1, len(lanes)) * 26 + 14
        rows_.append(f'<div style="display:grid;grid-template-columns:220px 1fr;border-bottom:1px solid #eef1f5;min-height:{h}px"><div style="padding:10px 14px">{two(name, f"{stock} in stock")}</div><div style="position:relative;display:grid;grid-template-columns:repeat(7,1fr)">{grid}{"".join(bars)}</div></div>')
    return head + "".join(rows_)

main = topbar("Availability", "Week of June 11 · all warehouses", '<span class="btn">Week</span><span class="btn">Month</span><span class="btn p" id="newb">+ New booking</span>')
k = kpis([("Events this week", "9", "2 weddings · 4 corporate · 3 private"), ("Chairs out Sat", "340 / 400", "85% utilisation"), ("Double-bookings", "0", "Checked automatically"), ("Revenue this week", "$18,920", "Deposits collected online")])
SHOT1 = page(dashboard(side, main + k + f'<div class="cols">{card("Calendar", gantt(), chips(["All items","Furniture","Structures","Lighting"]), "grow")}</div>') + flag(), 1600, 680, BR, SIDE)

# video: new quote checks availability
form = f'''<div class="card" style="position:absolute;right:28px;top:96px;width:400px;z-index:60;box-shadow:0 30px 60px -20px #0f172a55" data-in="1.2" data-anim="pop" data-out="9.2">
<div class="hd"><b>New booking · Harlow anniversary</b></div><div class="pad">
<div class="kv"><span>Date</span><b>Sat 13 → Sun 14</b></div>
<div class="row" style="padding:6px 0"><div class="grow"><b>Chiavari chairs · gold</b><small>120 requested</small></div><span data-swap=\'[[2.6,{json.dumps(bd("60 left · short by 60","red"))}],[5.6,{json.dumps(bd("✓ 120 available","green"))}]]\'>{bd("Checking…","blue")}</span></div>
<div class="row" style="padding:6px 0"><div class="grow"><b>Round tables 60"</b><small>15 requested</small></div><span data-swap=\'[[2.9,{json.dumps(bd("✓ 15 available","green"))}]]\'>{bd("Checking…","blue")}</span></div>
<div class="row" style="padding:6px 0"><div class="grow"><b>String lights 50 m</b><small>4 requested</small></div><span data-swap=\'[[3.2,{json.dumps(bd("✓ 4 available","green"))}]]\'>{bd("Checking…","blue")}</span></div>
<div class="note" data-in="3.4" data-out="5.4" style="background:#fffaf1;border-color:#fcd9a5"><div class="t" style="color:#b45309">Suggestion</div>Elm Park gala returns 160 chairs Sun morning. Swap to <b>white Chiavari</b> (200 free) or deliver Sat afternoon after the gala pickup.</div>
<div class="note" data-in="5.6"><div class="t">Updated</div>Using 60 gold + 60 white Chiavari chairs (client approved the mix).</div>
<span class="btn p" id="conf" style="align-self:flex-start">Confirm booking · $2,140</span></div></div>'''
new = {0: (2, 3, "Harlow anniversary", 60, "#16a34a", 8.8), 1: (2, 3, "Harlow anniversary", 15, "#16a34a", 8.9), 4: (2, 3, "Harlow anniversary", 4, "#16a34a", 9.0)}
toast = ntoast("#16a34a", "✓", "Booking confirmed", "Deposit link sent · delivery added to Saturday's route", 9.4, 13)
vmain = main + k + f'<div class="cols">{card("Calendar", gantt(new), chips(["All items","Furniture","Structures","Lighting"]), "grow")}</div>'
VIDEO = (page(dashboard(side, vmain) + form + toast + flag("DEMO"), 1440, 900, BR, SIDE, script='window.CURSOR=[[0.1,0.9,"#newb",1.0],[7.0,8.2,"#conf",8.4]];'), 1440, 900, 13, 12.6)

# shot2: delivery route sheet
stops = [("7:30 AM", "Warehouse", "Load truck 2 · checklist 46 items", "", "gray", "Loaded ✓"),
         ("8:45 AM", "Rivera wedding · Lakeside Barn", "Marquee, 180 chairs, 22 tables, lights", "Setup crew: 3", "violet", "Delivered"),
         ("11:30 AM", "Elm Park gala · Civic Hall", "160 chairs, 20 tables, dance floor", "Loading dock B", "blue", "On the way"),
         ("2:15 PM", "Harlow anniversary · 18 Grove Ln", "120 chairs (60 gold, 60 white), 15 tables, lights", "Gate code 2210", "green", "Scheduled"),
         ("4:00 PM", "Return to warehouse", "Unload + damage check", "", "gray", "Scheduled")]
route = "".join(f'''<div style="display:grid;grid-template-columns:90px 26px 1fr auto;gap:12px;align-items:flex-start;padding:14px 18px;border-bottom:1px solid #eef1f5">
<b style="font-size:14px">{t}</b><div style="display:flex;flex-direction:column;align-items:center;height:100%"><span style="width:14px;height:14px;border-radius:50%;background:var(--brand);border:3px solid var(--brandsoft)"></span><span style="flex:1;width:2px;background:var(--line);margin-top:4px"></span></div>
<div>{two(n, d)}{f'<small style="font-size:12px;color:var(--muted)">📍 {x}</small>' if x else ""}</div>{bd(s, tone)}</div>''' for t, n, d, x, tone, s in stops)
side2 = card("Truck 2 · Saturday, June 13", route, bd("Driver: Ray", "gray", True), "grow")
checklist = card("Load checklist · Harlow anniversary", rows([('<span class="check">✓</span>', "Chiavari chairs · gold", "60 · cushions included", ""), ('<span class="check">✓</span>', "Chiavari chairs · white", "60 · cushions included", ""), ('<span class="check">✓</span>', "Round tables 60\"", "15 · with linen bags", ""), ('<span class="check" style="background:#cbd5e1">·</span>', "String lights 50 m", "4 · test before loading", ""), ('<span class="check" style="background:#cbd5e1">·</span>', "Extension leads", "6 · outdoor rated", "")]), bd("3 of 5", "amber", True))
SHOT2 = page(dashboard(side, topbar("Deliveries", "Saturday, June 13 · 2 trucks · 7 stops", '<span class="btn">Print sheets</span><span class="btn p">Send ETAs to clients</span>') + f'<div class="cols" style="grid-template-columns:1.4fr 1fr">{side2}<div class="stack">{checklist}{card("Client messages", rows([(avatar("H","#16a34a"), "Harlow · 18 Grove Ln", "“Gate code is 2210, set up by the oak tree”", ""), (avatar("E","#0ea5e9"), "Elm Park gala", "ETA text sent: 11:30–11:45 AM", "")]), "", "grow")}</div></div>') + flag(), 1600, 640, BR, SIDE)
SHOTS = [("availability", SHOT1, 1600, 680, 0), ("deliveries", SHOT2, 1600, 640, 0)]
