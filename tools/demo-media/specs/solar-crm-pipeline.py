from kit import *

BR = ("#ca8a04", "#eab308", "#fdf6dc")
SIDE = ("#1a1708", "#c7c0a1", "#2c2710")
side = sidebar("BF", "Brightfield", "Sales CRM", ["#Sales", ("Pipeline", 38, "on"), ("Quotes", 12), ("Site surveys", 5), ("Installs", 7), "#Tools", ("Quote builder",), ("Follow-ups", 4, "warn")], foot=("Synced", "Calendar, email &amp; e-signature"))

def deal(name, town, kw, val, foot, tone="gray", badge="", cls="", attrs=""):
    b = bd(badge, tone, True) if badge else ""
    return f'<div class="kc {cls}" {attrs}><div style="display:flex;justify-content:space-between"><b>{name}</b>{b}</div><small>{town} · {kw} kW</small><div class="ft"><span style="font-weight:600;color:var(--fg)">{val}</span><span>{foot}</span></div></div>'
kan = kanban([
    ("New lead", "#94a3b8", [deal("The Morales family", "Oakridge", "≈7", "$21k", "Web · today", "blue", "New"), deal("Dr. Sun", "Hillcrest", "≈10", "$29k", "Referral"), deal("Kim household", "Maple Bay", "≈6", "$18k", "Ad · 2 d")]),
    ("Survey booked", "#3b82f6", [deal("Patel residence", "Oakridge", "8.2", "$24k", "Thu 10 AM"), deal("Greene Farm", "Rural", "22", "$58k", "Fri 2 PM", "violet", "Commercial")]),
    ("Proposal sent", "#ca8a04", [deal("J. &amp; R. Walsh", "Hillcrest", "9.6", "$27.8k", "Opened 3×", "amber", "Hot", "hl"), deal("Lopez home", "Maple Bay", "7.4", "$22k", "Sent Mon"), deal("Carter Dental", "Downtown", "14", "$39k", "Follow-up due", "red", "Due")]),
    ("Signed", "#16a34a", [deal("Okafor home", "Oakridge", "8.8", "$25.6k", "Deposit paid", "green", "Won"), deal("B. Hughes", "Hillcrest", "6.4", "$19.2k", "Permit filed", "green", "Won")]),
], 4)
main = topbar("Pipeline", "Q3 · residential + small commercial", '<span class="btn">Forecast</span><span class="btn p">+ New lead</span>') + \
    kpis([("Pipeline value", "$331k", "38 open deals", spark([10, 12, 15, 14, 18, 21, 24, 27])), ("Proposals out", "12", "4 opened in the last 48 h"), ("Close rate · 90 days", "31%", "Up from 22% (faster follow-up)"), ("Signed this month", "$44.8k", "2 installs scheduled")]) + \
    f'<div class="cols">{card("Deals", kan, chips(["My deals","All reps","Residential","Commercial"]), "grow")}</div>'
SHOT1 = page(dashboard(side, main) + flag(), 1600, 660, BR, SIDE)

# quote builder (shot 2 + video)
def bars(t0=None):
    yrs = [("Y1", 2.1), ("Y5", 11.4), ("Y10", 24.6), ("Y15", 39.8), ("Y20", 56.9), ("Y25", 75.6)]
    out = []
    for i, (y, v) in enumerate(yrs):
        h = v / 80 * 100
        anim = f'data-in="{t0 + i*0.15}" data-anim="up"' if t0 is not None else ""
        out.append(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px"><small style="font-size:11.5px;font-weight:600">${v}k</small><div {anim} style="width:100%;height:{h:.0f}%;border-radius:7px 7px 0 0;background:linear-gradient(180deg,#eab308,#ca8a04)"></div><small style="font-size:11.5px;color:var(--subtle)">{y}</small></div>')
    return '<div style="display:flex;gap:14px;align-items:stretch;flex:1;min-height:0;padding:14px 18px 8px">' + "".join(out) + '</div>'

def roof():
    cells = "".join(f'<div style="background:{"linear-gradient(135deg,#1e3a8a,#2563eb)" if (r*8+c) not in (0,7,8,15) else "transparent"};border-radius:2px"></div>' for r in range(3) for c in range(8))
    return f'''<div style="position:relative;height:170px;border-radius:12px;background:linear-gradient(180deg,#cfe3f5,#eef4f9);overflow:hidden">
<div style="position:absolute;left:50%;top:26px;transform:translateX(-50%);width:330px;height:130px;background:#7c5f4a;clip-path:polygon(8% 0,92% 0,100% 100%,0 100%);padding:12px 30px"><div style="display:grid;grid-template-columns:repeat(8,1fr);grid-template-rows:repeat(3,1fr);gap:4px;height:100%">{cells}</div></div>
<span class="bd t-gray nodot" style="position:absolute;left:12px;bottom:10px;background:#fff">South-facing · 28° pitch · 3% shade</span></div>'''

def builder(t=None):
    c = (lambda a, b, f, to, dec=0, pre="", suf="": f'<span data-count="{a}:{b}:{f}:{to}:{dec}" data-pre="{pre}" data-suf="{suf}">{pre}{to:,.{dec}f}{suf}</span>') if t is not None else (lambda a, b, f, to, dec=0, pre="", suf="": f"{pre}{to:,.{dec}f}{suf}")
    panels = f'<span data-swap=\'[[{t+1.0},"24"]]\'>20</span>' if t is not None else "24"
    left = card("System", f'''<div class="pad">{roof()}
<div class="kv"><span>Panels</span><b>{panels} × 400 W</b></div><div class="kv"><span>System size</span><b>{c(t+1.0 if t else 0, t+2.0 if t else 0, 8.0, 9.6, 1, "", " kW")}</b></div>
<div class="kv"><span>Battery</span><b>13.5 kWh · backup for essentials</b></div><div class="kv"><span>Est. production</span><b>{c(t+1.0 if t else 0, t+2.0 if t else 0, 11200, 13440, 0, "", " kWh / yr")}</b></div>
<div class="kv"><span>Covers usage</span><b style="color:#15803d">{c(t+1.0 if t else 0, t+2.0 if t else 0, 83, 100, 0, "", "%")}</b></div>
<div style="display:flex;gap:8px;align-items:center"><small style="color:var(--subtle);flex:1">Panel count</small><div style="width:200px;height:6px;border-radius:3px;background:#eef1f5;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;border-radius:3px;background:var(--brand);width:{'60' if t is None else '50'}%" {f'data-cls=\'[[{t+1.0},"w60"]]\'' if t else ""}></div><span id="knob" style="position:absolute;top:-6px;left:calc({'60' if t is None else '50'}% - 9px);width:18px;height:18px;border-radius:50%;background:#fff;border:2px solid var(--brand)" {f'data-cls=\'[[{t+1.0},"k60"]]\'' if t else ""}></span></div></div>
<style>.w60{{width:60%!important}}.k60{{left:calc(60% - 9px)!important}}</style></div>''')
    right = f'''<div class="stack">{card("Price &amp; financing", f'<div class="pad"><div class="kv"><span>System price</span><b>{c(t+1.0 if t else 0, t+2.0 if t else 0, 30400, 34200, 0, "$")}</b></div><div class="kv"><span>Federal tax credit (30%)</span><b style="color:#15803d">−{c(t+1.0 if t else 0, t+2.0 if t else 0, 9120, 10260, 0, "$")}</b></div><div class="kv" style="border-top:1px solid var(--line);padding-top:8px"><span style="color:var(--fg);font-weight:600">Net cost</span><b style="font-size:17px">{c(t+1.0 if t else 0, t+2.0 if t else 0, 21280, 23940, 0, "$")}</b></div><div class="kv"><span>Loan · 20 yrs · 6.49%</span><b>{c(t+1.0 if t else 0, t+2.0 if t else 0, 159, 178, 0, "$", " / mo")}</b></div><div class="kv"><span>Current power bill</span><b>$214 / mo</b></div></div>')}
{card("Estimated savings over 25 years", bars(t + 2.4 if t is not None else None), f'<b style="color:#15803d">{c(t+2.4 if t else 0, t+3.6 if t else 0, 0, 75.6, 1, "$", "k")}</b>', "grow")}</div>'''
    return topbar("Proposal · J. &amp; R. Walsh", "14 Hillcrest Rd · avg. bill $214/mo · roof checked from satellite", '<span class="btn">Preview PDF</span><span class="btn p" id="send">Send for e-signature</span>') + \
        f'<div class="cols" style="grid-template-columns:1fr 1.15fr">{left}{right}</div>'
SHOT2 = page(dashboard(side, builder()) + flag(), 1600, 760, BR, SIDE)
toast = ntoast("#ca8a04", "✉", "Proposal sent to J. &amp; R. Walsh", "E-signature link emailed · follow-up reminder set for Thursday", 7.6, 11.5)
VIDEO = (page(dashboard(side, builder(0.6)) + toast + flag("DEMO"), 1440, 810, BR, SIDE,
              script='window.CURSOR=[[0.2,1.0,"#knob",1.1],[5.6,7.0,"#send",7.2]];'), 1440, 810, 11, 10.6)
SHOTS = [("pipeline", SHOT1, 1600, 660, 0), ("quote-builder", SHOT2, 1600, 760, 0)]
