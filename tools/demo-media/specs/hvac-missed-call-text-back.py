from kit import *

BR = ("#c2410c", "#f97316", "#fff1e6")
SIDE = ("#1c1410", "#c9b8ab", "#2d211a")

side = sidebar("SA", "Summit Air", "Lead desk", [
    "#Leads", ("Inbox", 6, "on"), ("Booked", 14), ("Needs a call", 2, "warn"), ("Lost", ""),
    "#Setup", ("Service areas",), ("Price ranges",), ("Hand-off rules",),
], foot=("Text-back on", "Missed calls get a reply in under 10 seconds"))

leads = [
    ["7:42 PM", bd("Missed call", "red"), two("Dana R.", "Westfield · existing"), "AC not cooling", bd("Same day", "red", True), bd("Booked", "green")],
    ["6:15 PM", bd("Web form", "blue"), two("Luis M.", "Carmel · new"), "Furnace tune-up", bd("This week", "amber", True), bd("Booked", "green")],
    ["5:58 PM", bd("Missed call", "red"), two("Priya S.", "Fishers · new"), "Quote: new heat pump", bd("Flexible", "gray", True), bd("Call booked", "blue")],
    ["4:31 PM", bd("Google ad", "violet"), two("Tom B.", "Zionsville · new"), "Thermostat install", bd("This week", "amber", True), bd("Booked", "green")],
    ["2:10 PM", bd("Missed call", "red"), two("Unknown", "(555) 01•• •28"), "No reply yet", "—", bd("Follow-up 2/3", "amber")],
    ["1:47 PM", bd("Web form", "blue"), two("Grace K.", "Noblesville · existing"), "Duct cleaning", bd("Flexible", "gray", True), bd("Booked", "green")],
    ["11:20 AM", bd("Missed call", "red"), two("Ken W.", "Carmel · existing"), "Water leak near furnace", bd("Same day", "red", True), bd("Sent to on-call", "red")],
    ["9:05 AM", bd("Google ad", "violet"), two("Ana P.", "Westfield · new"), "AC tune-up", bd("This week", "amber", True), bd("Booked", "green")],
    ["8:12 AM", bd("Missed call", "red"), two("Mark J.", "Fishers · new"), "Out of service area", "—", bd("Referred", "gray")],
]
detail = card("Dana R. · missed call", f'''<div class="pad">
<div style="display:flex;gap:6px;flex-wrap:wrap">{bd("7:42 PM · after hours","gray",True)}{bd("Replied in 6 s","green",True)}{bd("Existing customer","gray",True)}</div>
<div class="note"><div class="t">Summary</div>AC running but blowing warm air since this afternoon. Unit is ~9 years old, serviced last May. Booked first slot tomorrow, $89 diagnostic fee accepted.</div>
<div style="display:flex;flex-direction:column;gap:7px">
<div class="bub in" style="font-size:12.8px">Hi, this is Summit Air. Sorry we missed your call! What can we help with?</div>
<div class="bub out" style="font-size:12.8px;background:#2f6fe4">AC is blowing warm air</div>
<div class="bub in" style="font-size:12.8px">I can get a technician out tomorrow 8–10 AM. The diagnostic visit is $89. Want me to book it?</div>
<div class="bub out" style="font-size:12.8px;background:#2f6fe4">Yes please</div></div>
<div style="border:1px solid #fed7aa;background:#fff8f1;border-radius:11px;padding:11px 13px">
<div class="kv"><span>Job</span><b>AC diagnostic · same-day priority</b></div>
<div class="kv"><span>When</span><b>Tomorrow · 8–10 AM</b></div>
<div class="kv"><span>Technician</span><b>Marco D.</b></div>
<div class="kv"><span>Status</span><b style="color:#15803d">✓ In schedule · customer texted</b></div></div>
</div>''', bd("Booked", "green"))

main = topbar("Lead inbox", "Today · Tuesday, June 9", f'<div class="seg"><span class="on">Today</span><span>7 days</span><span>30 days</span></div><span class="btn p">+ New lead</span>') + \
    kpis([("Missed calls recovered", "9", "Texted back automatically today", spark([6, 9, 8, 14, 12, 18, 22, 20])),
          ("Average first reply", "7 s", "Was: next morning"),
          ("Jobs booked", "6", "From 9 leads today", spark([4, 6, 10, 9, 14, 16, 20, 24])),
          ("Est. booked value", "$3,240", "Based on average ticket")]) + \
    f'<div class="cols" style="grid-template-columns:1fr 440px">{card("Leads", table(["Time","Source","Customer","Request","Urgency","Status"], leads, ["class=sel"]), chips(["All","Missed calls","Web","Ads"]))}{detail}</div>'

SHOT1 = page(dashboard(side, main) + flag(), 1600, 940, BR, SIDE)

# ── phones: customer SMS + technician app
cust = phone(screen(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:5px;padding:8px 0 12px;border-bottom:1px solid var(--line);background:#f8f9fb">
<div class="logo" style="width:48px;height:48px;border-radius:50%;font-size:16px">SA</div><b style="font-size:14px">Summit Air Heating &amp; Cooling</b><small style="font-size:11.5px;color:var(--subtle)">(555) 010-7734</small></div>
<div class="msgs"><div class="inner">
<div class="tsx">Missed call · 7:42 PM</div>
<div class="bub in">Hi, this is Summit Air. Sorry we missed your call! What can we help with today?</div>
<div class="bub out blue">My AC is running but blowing warm air</div>
<div class="bub in">Sorry to hear that! Is it a central AC or a heat pump, and roughly how old?</div>
<div class="bub out blue">Central AC, about 9 years</div>
<div class="bub in">Thanks. I can get a technician out <b>tomorrow 8–10 AM</b>. The diagnostic visit is $89, credited if you go ahead with the repair. Book it?</div>
<div class="bub out blue">Yes please</div>
<div class="bub in">You're booked ✓ Marco will text when he's on the way.</div>
</div></div><div class="compose"><div class="f"><span class="ph">Text Message</span></div><div class="s">↑</div></div>'''), "7:46")

tech = phone(screen(ah("Today's jobs", "Marco D. · Wed, June 10") + pbody(f'''
<div class="pc row2 sel"><div style="width:46px;text-align:center"><b style="font-size:15px">8:00</b><br><small>AM</small></div><div style="flex:1"><b>AC not cooling</b><br><small>Dana R. · 214 Oak Ridge Ct</small></div>{bd("New","red",True)}</div>
<div class="pc row2"><div style="width:46px;text-align:center"><b style="font-size:15px">10:30</b><br><small>AM</small></div><div style="flex:1"><b>Furnace tune-up</b><br><small>Luis M. · Carmel</small></div>{bd("Booked","gray",True)}</div>
<div class="pc row2"><div style="width:46px;text-align:center"><b style="font-size:15px">1:00</b><br><small>PM</small></div><div style="flex:1"><b>Thermostat install</b><br><small>Tom B. · Zionsville</small></div>{bd("Booked","gray",True)}</div>
<div class="pc row2"><div style="width:46px;text-align:center"><b style="font-size:15px">3:30</b><br><small>PM</small></div><div style="flex:1"><b>AC tune-up</b><br><small>Ana P. · Westfield</small></div>{bd("Booked","gray",True)}</div>
<div class="sectitle">Job notes · 8:00 AM</div>
<div class="note" style="font-size:12.8px"><div class="t">From the AI intake</div>Central AC, ~9 years old, blowing warm air since yesterday afternoon. Serviced last May. Customer accepted $89 diagnostic.</div>
''') + tabbar(["Jobs", "Map", "Customers", "Me"])), "6:58")

SHOT2 = page(scene([("Customer · text-back", cust), ("Technician · next morning", tech)], 110) + flag(), 1600, 1000, BR,
             bg="radial-gradient(900px 500px at 50% 0%,#fff1e6,transparent 70%),#f3f4f6")

# ── video: flow with SMS conversation
ev = [
    {"at": 2.2, "who": "a", "html": "Hi, this is Summit Air. Sorry we missed your call! What can we help with today?"},
    {"at": 5.0, "who": "u", "html": "My AC is running but blowing warm air"},
    {"at": 6.9, "who": "a", "html": "Sorry to hear that! Is it a central AC or a heat pump, and roughly how old?"},
    {"at": 9.4, "who": "u", "html": "Central AC, about 9 years"},
    {"at": 11.4, "who": "a", "html": "Thanks. I can get a technician out <b>tomorrow 8–10 AM</b>. The diagnostic visit is $89. Want me to book it?"},
    {"at": 14.0, "who": "u", "html": "Yes please"},
    {"at": 15.6, "who": "a", "html": "You're booked ✓ Marco will text when he's on the way."},
]
bubs, types = chat_events(ev, "in", "out blue")
sms = phone(screen(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:5px;padding:8px 0 12px;border-bottom:1px solid var(--line);background:#f8f9fb">
<div class="logo" style="width:46px;height:46px;border-radius:50%;font-size:15px">SA</div><b style="font-size:14px">Summit Air Heating &amp; Cooling</b></div>
<div class="msgs"><div class="inner"><div class="tsx" data-in="0.6">Missed call · 7:42 PM</div>{bubs}</div></div>
<div class="compose">{compose_box(types, "Text Message")}<div class="s">↑</div></div>'''), "7:42",
    extra='<div class="toast" data-in="17.0" data-anim="pop" style="top:auto;bottom:90px;background:#fff;color:#111;border:1px solid #e5e7eb"><span class="check">✓</span><div><b style="font-size:13px">Added to Marco\'s schedule</b><div style="font-size:12px;color:#6b7280">Wed 8–10 AM · office notified</div></div></div>')

steps = [("Missed call detected", "The office is closed, so the call rings out.", 0.0, 1.8),
         ("Text sent in seconds", "The agent replies by SMS before the customer calls a competitor.", 1.8, 4.6),
         ("Qualifies the job", "Asks about the system, age and urgency, using your rules.", 4.6, 11.0),
         ("Offers a real time slot", "Checks the technician calendar and quotes your diagnostic fee.", 11.0, 15.2),
         ("Books and notifies the team", "Job lands in the schedule with notes for the technician.", 15.2, 99)]
st = "".join(f'<div class="st" data-cls=\'[[{a},"on"],[{b},"-on done"]]\'><span class="n">{i+1}</span><div><b>{t}</b>{s}</div></div>' for i, (t, s, a, b) in enumerate(steps))
flow = f'<div class="flow"><div><div class="fk">AI text-back · HVAC demo</div><h2>A missed call becomes a booked job in under a minute.</h2><div class="steps">{st}</div></div><div>{sms}</div></div>'
VIDEO = (page(flow + flag("DEMO"), 1280, 800, BR), 1280, 800, 20, 18.5)

SHOTS = [("dashboard", SHOT1, 1600, 940, 0), ("phones", SHOT2, 1600, 1000, 0)]
