from kit import *

BR = ("#be185d", "#ec4899", "#fdeaf3")
BG = "radial-gradient(900px 500px at 50% 0%,#fdeaf3,transparent 70%),#f3f4f6"

def cls_row(time, name, coach, spots, tone, rid="", sel=False):
    return f'<div class="pc row2{" sel" if sel else ""}" {f"id={rid}" if rid else ""}><div style="width:52px"><b style="font-size:15px">{time}</b><br><small>45 min</small></div><div style="flex:1"><b style="font-size:14.5px">{name}</b><br><small>{coach}</small></div>{bd(spots, tone, True)}</div>'

days = '<div style="display:flex;gap:6px">' + "".join(f'<div style="flex:1;text-align:center;padding:7px 0;border-radius:12px;{"background:var(--brand);color:#fff" if i==1 else "background:#f3f4f6"}"><div style="font-size:11px;opacity:.8">{d}</div><b style="font-size:15px">{n}</b></div>' for i, (d, n) in enumerate([("Mon", 8), ("Tue", 9), ("Wed", 10), ("Thu", 11), ("Fri", 12)])) + '</div>'
sched = ah("Classes", "Pulse Cycle Studio · Midtown") + pbody(days + cls_row("6:00", "Rhythm Ride", "with Maya", "3 left", "amber") + cls_row("7:15", "Endurance 45", "with Theo", "Waitlist", "gray") +
                                                            cls_row("12:10", "Lunch Express", "with Ana", "9 left", "green") + cls_row("5:45", "Power Climb", "with Maya", "6 left", "green", "c4") + cls_row("7:00", "Low-light Ride", "with Jules", "2 left", "red")) + tabbar(["Classes", "My rides", "Pass", "Profile"])

def bikes(sel=None, sel_at=None, taken=(2, 5, 7, 8, 11, 14, 15, 19)):
    cells = []
    for i in range(1, 21):
        st = "background:#e5e7eb;color:#9ca3af" if i in taken else "background:#fff;border:1.5px solid #d1d5db"
        extra = f' id="bike{i}" data-cls=\'[[{sel_at},"on"]]\'' if i == sel and sel_at is not None else (f' id="bike{i}"' if i == sel else "")
        cells.append(f'<div class="bk"{extra} style="height:34px;border-radius:9px;display:grid;place-items:center;font-size:12.5px;font-weight:600;{st}">{i}</div>')
    return (f'<style>.bk.on{{background:var(--brand)!important;color:#fff!important;border-color:var(--brand)!important}}</style>'
            f'<div style="text-align:center;font-size:11px;color:var(--subtle);letter-spacing:.08em;margin-bottom:6px">INSTRUCTOR</div>'
            f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px">{"".join(cells)}</div>')

detail = lambda sel_at=0: ah("Power Climb", "Tue, June 9 · 5:45 PM · Maya", True) + pbody(f'''<div class="img" style="height:120px;background:linear-gradient(135deg,#831843,#ec4899 60%,#f9a8d4)"><div style="position:absolute;left:14px;bottom:12px;color:#fff"><b style="font-size:17px">Power Climb</b><br><small style="color:#ffffffcc">Hills, intervals, big playlist</small></div></div>
<div class="sectitle">Choose your bike</div>{bikes(12, sel_at)}
<div class="pc row2" style="padding:10px 12px"><small style="flex:1;font-size:13px">Uses 1 credit · 7 left on your 10-pack</small></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="book">Book bike 12</div></div>''')
conf = pbody(f'''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:50px"><span class="check" style="width:64px;height:64px;font-size:30px;background:var(--brand)">✓</span>
<b style="font-size:21px">You're in! Bike 12</b><small style="font-size:14px">Power Climb · Tue 5:45 PM with Maya</small></div>
<div class="pc" style="margin-top:16px"><div class="kv"><span>Arrive</span><b>10 min early</b></div><div class="kv"><span>Shoes</span><b>Size 9 reserved</b></div><div class="kv"><span>Free cancellation</span><b>Until 1:45 PM</b></div></div>
<div class="pbtn ghost">Add to calendar</div><div class="pbtn ghost">Invite a friend</div>''')
profile = ah("Your pass", "Pulse Cycle Studio") + pbody(f'''<div class="pc" style="background:linear-gradient(135deg,#1f1325,#4a1d3b);color:#fff;border:0;gap:10px"><small style="color:#ffffffaa">10-class pack</small><b style="font-size:30px">7 <span style="font-size:15px;font-weight:500;opacity:.8">credits left</span></b><small style="color:#ffffffaa">Expires Aug 31</small>
<div style="height:6px;border-radius:3px;background:#ffffff26"><div style="width:30%;height:100%;border-radius:3px;background:#f472b6"></div></div></div>
<div class="sectitle">This month</div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px">{"".join(f'<div class="pc" style="align-items:center;padding:10px"><b style="font-size:20px">{v}</b><small>{l}</small></div>' for v,l in [("6","rides"),("3","streak"),("4.2k","kcal")])}</div>
<div class="sectitle">Upcoming</div>{cls_row("5:45", "Power Climb", "Tue · bike 12", "Booked", "green")}{cls_row("6:00", "Rhythm Ride", "Thu · bike 4", "Booked", "green")}''') + tabbar(["Classes", "My rides", "Pass", "Profile"], 2)
SHOT1 = page(scene([("Schedule", phone(screen(sched), "8:02")), ("Pick a bike", phone(screen(detail()), "8:03")), ("Pass &amp; progress", phone(screen(profile), "8:05"))], 44) + flag(), 1600, 1000, BR, bg=BG)

side = sidebar("PC", "Pulse Cycle", "Studio admin", ["#Studio", ("Today", "", "on"), ("Schedule",), ("Members", 412), ("Waitlists", 3, "warn"), "#Sales", ("Packs &amp; memberships",), ("Promotions",)], foot=("App live", "iOS + Android · 412 members"))
fill = lambda p: f'<div style="display:flex;align-items:center;gap:8px">{prog(p, "#16a34a" if p>=85 else "var(--brand)" if p>=60 else "#94a3b8", "110px")}<span style="width:36px">{p}%</span></div>'
rows_ = [["6:00 AM", "Rhythm Ride", "Maya", fill(85), "17 / 20", "—", bd("In 12 h", "gray")],
         ["7:15 AM", "Endurance 45", "Theo", fill(100), "20 / 20", "4", bd("Full", "red")],
         ["12:10 PM", "Lunch Express", "Ana", fill(55), "11 / 20", "—", bd("Promote", "amber")],
         ["5:45 PM", "Power Climb", "Maya", fill(70), "14 / 20", "—", bd("Booking", "green")],
         ["7:00 PM", "Low-light Ride", "Jules", fill(90), "18 / 20", "—", bd("Booking", "green")],
         ["8:15 PM", "Recovery Spin", "Ana", fill(40), "8 / 20", "—", bd("Promote", "amber")]]
main = topbar("Tuesday, June 9", "Midtown studio · 6 classes", '<span class="btn">Send push</span><span class="btn p">+ Add class</span>') + \
    kpis([("Bookings today", "88", "84% via the app", spark([8, 12, 14, 18, 20, 22, 26, 30])), ("Average fill", "73%", "+11 pts since app launch"), ("Waitlist auto-fills", "9", "This week, no staff needed"), ("Pack sales · June", "$6,420", "In-app checkout")]) + \
    f'<div class="cols" style="grid-template-columns:1fr 380px">{card("Today’s classes", table(["Time","Class","Coach","Fill","n:Booked","n:Waitlist","Status"], rows_))}' + \
    card("Most booked bikes", f'<div class="pad">{bikes()}<small style="color:var(--subtle);font-size:12px">Grey = booked for 5:45 PM Power Climb</small><div class="note"><div class="t">Tip</div>Lunch Express is 55% full. A push to members who rode at lunch last month usually fills 4–6 spots.</div></div>') + '</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 860, BR, ("#1f1325", "#cdb7c6", "#331f3b"))

ph = phone_flow([(sched, None), (detail(4.6), 2.0), (conf, 7.6)], "8:02")
steps = [("Browse the week", "Live spots left for every class.", 0, 2.0), ("Pick your favourite bike", "Seat map updates in real time.", 2.0, 7.6), ("Booked in two taps", "Credits, reminders and calendar handled.", 7.6, 99)]
VIDEO = (page(flow("Booking app · fitness studio demo", "From open app to booked bike in under 10 seconds.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[1.6,"#c4"],[4.6,"#bike12"],[7.0,"#book"]];'), 1280, 800, 12, 11.5)
SHOTS = [("app-screens", SHOT1, 1600, 1000, 0), ("studio-admin", SHOT2, 1600, 860, 0)]
