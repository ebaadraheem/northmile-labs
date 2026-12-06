from kit import *

BR = ("#047857", "#10b981", "#e6f6ef")
BG = "radial-gradient(900px 500px at 50% 0%,#e6f6ef,transparent 70%),#f3f4f6"

jobs = ah("Today", "Nadia · 4 jobs · Thu, June 11") + pbody(f'''
<div class="pc sel" id="job1"><div style="display:flex;justify-content:space-between"><b>8:30 – 11:00</b>{bd("Next","green",True)}</div><b style="font-size:15px">Deep clean · 3 bed house</b><small>The Hendersons · 42 Willow Way · 12 min away</small><small>🔑 Lockbox 4471 · dog friendly</small></div>
<div class="pc"><div style="display:flex;justify-content:space-between"><b>11:45 – 1:15</b>{bd("Recurring","gray",True)}</div><b style="font-size:15px">Standard clean · apartment</b><small>R. Osei · Harbor Lofts 5C</small></div>
<div class="pc"><div style="display:flex;justify-content:space-between"><b>2:00 – 4:00</b>{bd("Move-out","blue",True)}</div><b style="font-size:15px">Move-out clean</b><small>Lakeside Rentals · 9 Pine St</small></div>
<div class="pc"><div style="display:flex;justify-content:space-between"><b>4:30 – 5:30</b>{bd("Office","gray",True)}</div><b style="font-size:15px">Office tidy</b><small>Kestrel Design · Suite 210</small></div>''') + tabbar(["Today", "Schedule", "Messages", "Me"])

def item(t, done_at=False, iid=""):
    timed = not isinstance(done_at, bool)
    c = f' data-cls=\'[[{done_at},"dn"]]\'' if timed else ""
    return f'<div class="ck{" dn" if done_at is True else ""}"{c} {f"id={iid}" if iid else ""} style="display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;font-size:14px"><span class="bx"></span>{t}</div>'
CKCSS = '<style>.ck .bx{width:20px;height:20px;border-radius:6px;border:1.5px solid #cbd5e1;flex-shrink:0}.ck.dn .bx{background:var(--brand);border-color:var(--brand);box-shadow:inset 0 0 0 3px #fff}.ck.dn{color:var(--subtle);text-decoration:line-through}</style>'
def checklist(times=None):
    t = times or [False] * 5
    return ah("Deep clean", "42 Willow Way · started 8:34", True) + pbody(CKCSS + f'''<div class="sectitle">Kitchen</div>
{item("Degrease hob and oven front", t[0], "k1")}{item("Inside microwave", t[1], "k2")}{item("Wipe cabinets and handles", t[2], "k3")}
<div class="sectitle">Bathrooms (2)</div>{item("Descale shower screens", t[3], "b1")}{item("Disinfect toilets and sinks", t[4], "b2")}
<div class="sectitle">Photos</div><div style="display:flex;gap:8px"><div style="width:70px;height:70px;border-radius:10px;background:linear-gradient(135deg,#d9e4dd,#9fb8a8)"></div><div style="width:70px;height:70px;border-radius:10px;background:linear-gradient(135deg,#e6e1d6,#b9ab92)"></div>
<div {f'data-in="{t[4]+0.6}" data-anim="pop"' if not isinstance(t[4], bool) else ""} style="width:70px;height:70px;border-radius:10px;background:linear-gradient(135deg,#dfe9f1,#a6bfd3)"></div><div id="cam" style="width:70px;height:70px;border-radius:10px;border:1.5px dashed var(--line2);display:grid;place-items:center;color:var(--subtle);font-size:22px">+</div></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="finish">Finish &amp; get signature</div></div>''')
sig = ah("Client sign-off", "The Hendersons", True) + pbody(f'''<div class="pc"><div class="kv"><span>Tasks</span><b>24 of 24 ✓</b></div><div class="kv"><span>Photos</span><b>9 before/after</b></div><div class="kv"><span>Time on site</span><b>2 h 21 min</b></div></div>
<div class="sectitle">Signature</div><div style="height:150px;border:1px solid var(--line2);border-radius:14px;position:relative;background:#fafafa">
<svg viewBox="0 0 280 150" style="position:absolute;inset:0;width:100%;height:100%"><path id="sigp" pathLength="420" d="M30 100 C 50 40, 70 40, 80 95 S 110 120, 120 70 S 150 40, 160 90 S 190 120, 205 75 S 230 60, 250 85" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/></svg>
<small style="position:absolute;left:14px;bottom:10px">Sign above</small></div>
<small style="font-size:12.5px;line-height:1.5">A summary with photos is emailed to the client and the office.</small>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="done">Complete job</div></div>''')
fin = pbody('''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:70px"><span class="check" style="width:64px;height:64px;font-size:30px">✓</span>
<b style="font-size:21px">Job complete</b><small style="font-size:14px;line-height:1.5">Report sent to the Hendersons.<br>Next: Harbor Lofts 5C at 11:45</small></div><div class="pbtn" style="margin-top:24px">Start navigation</div>''')

SHOT1 = page(scene([("Today's jobs", phone(screen(jobs), "8:12")), ("Checklist &amp; photos", phone(screen(checklist([True, True, True, False, False])), "10:02")), ("Client sign-off", phone(screen(sig.replace('stroke-dashoffset="420"', 'stroke-dashoffset="0"')), "10:55"))], 44) + flag(), 1600, 1000, BR, bg=BG)

side = sidebar("BN", "BrightNest", "Dispatch", ["#Operations", ("Today", "", "on"), ("Schedule",), ("Teams", 6), ("Clients",), "#Quality", ("Reports &amp; photos",), ("Issues", 1, "warn")], foot=("6 cleaners on shift", "Live job status from the app"))
mapart = '''<div style="position:relative;flex:1;min-height:0;background:linear-gradient(135deg,#eef3ef,#e3ebe6)">
<svg viewBox="0 0 600 380" style="position:absolute;inset:0;width:100%;height:100%" preserveAspectRatio="xMidYMid slice"><path d="M0 120 L600 90 M0 260 L600 300 M150 0 L120 380 M380 0 L420 380 M0 40 L250 380" stroke="#fff" stroke-width="14"/><path d="M60 330 Q 300 200 560 40" stroke="#cfe0d4" stroke-width="22" fill="none"/></svg>
''' + "".join(f'<div style="position:absolute;left:{x}%;top:{y}%;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center"><span style="background:{c};color:#fff;font-size:11px;font-weight:600;padding:3px 8px;border-radius:999px;white-space:nowrap;box-shadow:0 4px 10px #0003">{n}</span><span style="width:2px;height:10px;background:{c}"></span></div>'
                for x, y, c, n in [(22, 40, "#047857", "Nadia · on site"), (55, 28, "#047857", "Leo · on site"), (70, 62, "#2563eb", "Sam · driving"), (38, 75, "#047857", "Ivy · on site"), (82, 35, "#d97706", "Omar · running late"), (15, 80, "#64748b", "Kim · break")]) + '</div>'
rows_ = [["8:30", two("Deep clean · 42 Willow Way", "The Hendersons"), "Nadia", prog(60, None, "80px"), bd("On site", "green")],
         ["9:00", two("Standard · Elm Court 3", "J. Ruiz"), "Leo", prog(80, None, "80px"), bd("On site", "green")],
         ["9:30", two("Office · Kestrel Design", "Suite 210"), "Omar", prog(0, None, "80px"), bd("12 min late", "amber")],
         ["10:00", two("Move-out · 9 Pine St", "Lakeside Rentals"), "Sam", prog(0, None, "80px"), bd("Driving", "blue")],
         ["10:30", two("Standard · Harbor Lofts 2A", "M. Chen"), "Ivy", prog(35, None, "80px"), bd("On site", "green")],
         ["11:00", two("Deep clean · 7 Birch Rd", "The Okafors"), "Kim", prog(0, None, "80px"), bd("Scheduled", "gray")]]
main = topbar("Today", "Thursday, June 11 · 23 jobs", '<span class="btn">Message all</span><span class="btn p">+ Add job</span>') + \
    kpis([("Jobs done", "7 / 23", "On track"), ("On time", "96%", "1 late arrival flagged"), ("Photo reports sent", "7", "Automatically after sign-off"), ("Re-clean requests", "0", "This month")]) + \
    f'<div class="cols" style="grid-template-columns:1.05fr 1fr">{card("Live map", mapart, chips(["All","On site","Driving"]))}{card("Jobs", table(["Start","Job","Cleaner","Progress","Status"], rows_))}</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 860, BR, ("#0f1f19", "#a9c3b6", "#183128"))

cl = checklist([2.4, 3.0, 3.6, 4.4, 5.0])
sigv = sig.replace('stroke-dashoffset="420"', 'stroke-dashoffset="420" id="sigpath"')
ph = phone_flow([(jobs, None), (cl, 1.6), (sigv, 8.2), (fin, 13.4)], "10:02")
script = '''window.TAPS=[[1.2,"#job1"],[2.4,"#k1"],[3.0,"#k2"],[3.6,"#k3"],[4.4,"#b1"],[5.0,"#b2"],[5.5,"#cam"],[7.6,"#finish"],[12.8,"#done"]];
const _r=window.render; document.addEventListener('DOMContentLoaded',()=>{const r=window.render; window.render=function(t){r(t); const p=document.getElementById('sigp'); if(p){const k=Math.max(0,Math.min(1,(t-9.4)/2.4)); p.setAttribute('stroke-dashoffset', 420*(1-k));}}; window.render(0);});'''
steps = [("See the day's jobs", "Addresses, access notes and timings in one place.", 0, 1.6), ("Tick off the checklist", "Room by room, with before/after photos.", 1.6, 8.2),
         ("Client signs on the phone", "No paper job sheets.", 8.2, 13.4), ("Report sent automatically", "Office and client see it instantly.", 13.4, 99)]
VIDEO = (page(flow("Field app · cleaning company demo", "Every job checked, photographed and signed off.", steps, ph) + flag("DEMO"), 1280, 800, BR, script=script), 1280, 800, 16, 15.5)
SHOTS = [("app-screens", SHOT1, 1600, 1000, 0), ("dispatch", SHOT2, 1600, 860, 0)]
