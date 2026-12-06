from kit import *

BR = ("#b91c1c", "#ef4444", "#fdecec")
SIDE = ("#18181b", "#b4b4bb", "#27272a")
side = sidebar("IW", "Ironworks Auto", "Shop board", ["#Shop", ("Job board", 14, "on"), ("Appointments",), ("Estimates", 3), ("Parts orders", 2), "#Customers", ("Vehicles",), ("Reminders",)], foot=("4 bays · 3 technicians", "Customers get text updates"))

def car(plate, model, cust, tech="", foot="", tone=None, badge="", attrs="", cls=""):
    b = bd(badge, tone, True) if badge else ""
    return f'''<div class="kc {cls}" {attrs}><div style="display:flex;justify-content:space-between;align-items:center"><b class="mono" style="font-size:12.5px;background:#f4f4f5;border:1px solid #e4e4e7;padding:1px 6px;border-radius:5px">{plate}</b>{b}</div>
<b>{model}</b><small>{cust}</small><div class="ft"><span>{tech}</span><span>{foot}</span></div></div>'''

def board(t_move=None):
    move_out = f'data-out="{t_move}"' if t_move else ""
    move_in = f'data-in="{t_move+0.3}" data-anim="pop"' if t_move else 'style="display:none"'
    return kanban([
        ("Checked in", "#64748b", [car("8KXT-221", "2019 Honda CR-V", "M. Rossi · oil + brakes squeal", "", "8:05 AM"), car("4PLM-907", "2016 Ford F-150", "D. Grant · check engine light", "", "8:40 AM")]),
        ("Diagnosing", "#2563eb", [car("7HRW-310", "2020 Toyota Camry", "S. Lee · AC warm", "Bay 2 · Luis", "45 min"), car("6ZBD-552", "2017 Subaru Outback", "K. Novak · noise front left", "Bay 3 · Jess", "20 min")]),
        ("Waiting approval", "#d97706", [car("5MCA-118", "2018 Mazda CX-5", "A. Brooks · front pads + rotors", "Estimate $642", "Sent 9:52", "amber", "Texted", f'id="cx5" {move_out}'), car("3TNE-460", "2015 VW Jetta", "R. Diaz · timing belt", "Estimate $890", "Sent 9:10", "amber", "Texted")]),
        ("In repair", "#16a34a", [car("5MCA-118", "2018 Mazda CX-5", "A. Brooks · front pads + rotors", "Bay 1 · Marco", "Approved 10:14", "green", "Approved", move_in, "hl"),
                                  car("9GHJ-774", "2021 Kia Telluride", "P. Owens · 60k service", "Bay 4 · Marco", "1 h 10 left"), car("2LQP-003", "2014 Honda Civic", "J. Park · alternator", "Bay 2 · Luis", "Parts arrived")]),
        ("Ready for pickup", "#7c3aed", [car("1AVS-819", "2019 Nissan Rogue", "T. Fox · tires + alignment", "Paid online", "Texted 9:30", "violet", "Ready")]),
    ], 5)

def main_html(t_move=None):
    k = kpis([("Cars in the shop", "9", "4 bays busy"),
              ("Waiting on approval", f'<span data-swap=\'[[{t_move},"1"]]\'>2</span>' if t_move else "2", "Estimates sent by text"),
              ("Approved today", f'<span data-swap=\'[[{t_move},"$2,184"]]\'>$1,542</span>' if t_move else "$1,542", "Average approval time 22 min"),
              ("Ready for pickup", "1", "Customer notified")])
    return topbar("Job board", "Tuesday · 10:12 AM", '<span class="btn">Print work orders</span><span class="btn p">+ Check in vehicle</span>') + k + \
        f'<div class="cols">{card("Vehicles", board(t_move), chips(["All","Bay 1","Bay 2","Bay 3","Bay 4"]), "grow")}</div>'

SHOT1 = page(dashboard(side, main_html()) + flag(), 1600, 640, BR, SIDE)
toast = ntoast("#16a34a", "✓", "A. Brooks approved $642", "Front pads + rotors · Mazda CX-5 · via text link", 3.0, 8.5)
smsph = f'''<div data-in="0.6" data-anim="pop" style="position:absolute;left:300px;bottom:24px;z-index:120;transform-origin:bottom left">{sms_phone("IW", "Ironworks Auto", [
    {"who": "a", "html": "Hi Alex, your CX-5 needs front brake pads and rotors. Estimate: <b>$642</b> incl. parts and labour. Photos + details: <u>iw.example/e/5118</u>"},
    {"who": "u", "html": "Approve"}], "10:13", static=True)}</div>'''
smsph = smsph.replace('class="phone"', 'class="phone" style="transform:scale(.8);transform-origin:bottom left"')
VIDEO = (page(dashboard(side, main_html(3.6)) + toast + smsph.replace('data-in="0.6"', 'data-in="0.6" data-out="2.8"') + flag("DEMO"), 1440, 900, BR, SIDE), 1440, 900, 9, 8.6)

# shot2: job detail
est = table(["Item", "n:Qty", "n:Price", "n:Total"], [
    [two("Front brake pads (ceramic)", "Part · OEM equivalent"), "1 set", "$89.00", "$89.00"],
    [two("Front rotors", "Part · machined surfaces worn below spec"), "2", "$96.00", "$192.00"],
    [two("Brake job labour", "1.9 h"), "1.9", "$145.00", "$275.50"],
    [two("Brake fluid flush", "Recommended · 4 years since last"), "1", "$85.50", "$85.50"]])
det = f'''<div class="cols" style="grid-template-columns:1fr 400px">
<div class="stack">{card("Estimate #5118 · Mazda CX-5 · 5MCA-118", est + '<div class="cfoot"><span>Customer approved by text at 10:14 AM</span><span style="margin-left:auto"><b style="color:var(--fg)">Total $642.00</b></span></div>', bd("Approved", "green"))}
{card("Inspection photos", '<div class="pad" style="flex-direction:row;gap:12px">' + "".join(f'<div style="flex:1"><div style="height:120px;border-radius:10px;background:{g}"></div><small style="color:var(--subtle);font-size:12px;display:block;margin-top:6px">{l}</small></div>' for g, l in [("radial-gradient(circle at 50% 50%,#6b7280 0 30%,#9ca3af 31% 60%,#4b5563 61%)", "Rotor scoring, front left"), ("linear-gradient(135deg,#78716c,#a8a29e)", "Pad thickness 2 mm"), ("linear-gradient(135deg,#a16207,#713f12)", "Brake fluid sample")]) + '</div>')}</div>
<div class="stack">{card("Customer", f'<div class="pad"><div class="kv"><span>Name</span><b>Alex Brooks</b></div><div class="kv"><span>Phone</span><b>(555) 010-2271</b></div><div class="kv"><span>Visits</span><b>6 since 2022</b></div><div class="kv"><span>Next reminder</span><b>Oil change · Oct</b></div></div>')}
{card("Timeline", rows([('<span class="check">✓</span>', "Checked in", "8:12 AM · Marco", ""), ('<span class="check">✓</span>', "Inspection + photos", "9:40 AM", ""), ('<span class="check">✓</span>', "Estimate texted", "9:52 AM", ""), ('<span class="check">✓</span>', "Approved by customer", "10:14 AM", ""), ('<span class="check" style="background:#2563eb">⚙</span>', "In repair · Bay 1", "Est. done 12:30 PM", "")]), "", "grow")}</div></div>'''
SHOT2 = page(dashboard(side, topbar("Job #4821", "2018 Mazda CX-5 · 5MCA-118 · 61,240 mi", '<span class="btn">Text customer</span><span class="btn p">Mark ready</span>') + det) + flag(), 1600, 860, BR, SIDE)
SHOTS = [("job-board", SHOT1, 1600, 640, 0), ("job-detail", SHOT2, 1600, 720, 0)]
