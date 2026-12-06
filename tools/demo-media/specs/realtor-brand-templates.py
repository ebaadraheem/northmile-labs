from kit import *

BR = ("#1d4ed8", "#3b82f6", "#e8effd")
NAVY = "#0f1f3d"

def house_bg(c1="#cfe3f5", c2="#f4efe6", roofc="#334155", wall="#efe7da"):
    return f'''<svg viewBox="0 0 300 300" preserveAspectRatio="xMidYMid slice" style="position:absolute;inset:0;width:100%;height:100%"><rect width="300" height="300" fill="{c1}"/><rect y="200" width="300" height="100" fill="#a9c193"/>
<path d="M60 130 150 70 240 130Z" fill="{roofc}"/><rect x="75" y="126" width="150" height="90" fill="{wall}"/><rect x="95" y="150" width="34" height="30" fill="#9dbbd3"/><rect x="171" y="150" width="34" height="30" fill="#9dbbd3"/><rect x="138" y="168" width="24" height="48" fill="#6b4f3a"/>
<circle cx="40" cy="170" r="24" fill="#7fa36b"/><circle cx="262" cy="176" r="28" fill="#86ab72"/></svg>'''

def tmpl(kind, color, line1, line2, line3, size=300, tid="", typed=None):
    l2 = f'<span data-type="{typed[0]}" data-text="{line2}" data-ph="Address"></span>' if typed else line2
    l3 = f'<span data-type="{typed[1]}" data-text="{line3}" data-ph="Price · beds · baths"></span>' if typed else line3
    return f'''<div {f'id="{tid}"' if tid else ""} style="width:{size}px;height:{size}px;border-radius:14px;position:relative;overflow:hidden;box-shadow:0 20px 40px -20px #0f172a55;flex-shrink:0">{house_bg()}
<div style="position:absolute;left:0;right:0;bottom:0;padding:{size*0.06}px;background:linear-gradient(180deg,transparent,{NAVY}ee 40%);color:#fff">
<div style="display:inline-block;background:{color};font:700 {size*0.037}px Geist;letter-spacing:.12em;padding:4px 9px;border-radius:4px">{kind}</div>
<div style="font-size:{size*0.07}px;font-weight:600;margin-top:{size*0.03}px;line-height:1.15;min-height:{size*0.08}px">{l2}</div><div style="font-size:{size*0.045}px;opacity:.85;margin-top:4px;min-height:{size*0.05}px">{l3}</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:{size*0.04}px;font-size:{size*0.037}px;opacity:.9"><span><b>KEYSTONE</b> HOME GROUP</span><span>{line1}</span></div></div></div>'''

kit_grid = f'''<div style="position:absolute;inset:0;background:#f1f3f7;padding:34px 44px;display:flex;flex-direction:column;gap:20px">
<div style="display:flex;align-items:center"><div><b style="font-size:21px">Keystone Home Group · template kit</b><div style="color:var(--muted);font-size:13px;margin-top:2px">8 designs · fill in a listing and they're ready to post in every size</div></div><span class="btn" style="margin-left:auto">Brand colours</span><span class="btn p" style="margin-left:8px">New post from listing</span></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px;justify-items:center">
{tmpl("JUST LISTED", "#3b82f6", "Chris Lane", "27 Aspen Drive, Northside", "$585,000 · 4 bd · 3 ba", 300)}
{tmpl("OPEN HOUSE", "#16a34a", "Sat 11–1", "9 Willow Court", "$569,000 · 3 bd · 2 ba", 300)}
{tmpl("UNDER CONTRACT", "#d97706", "Nina Ruiz", "5 Quarry Lane", "In 6 days · 3 offers", 300)}
{tmpl("SOLD", "#dc2626", "Chris Lane", "41 Cedar Rise", "Sold over asking", 300)}</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px">
{"".join(card(t, f'<div class="pad" style="font-size:13px;color:#334155;line-height:1.5">{d}</div>') for t, d in [("Market update", "Monthly local stats card: median price, days on market, new listings."), ("Agent intro", "Photo, specialties and contact, in brand colours."), ("Testimonial", "Uses real client quotes only, with permission."), ("Sizes", "Feed 1:1, Story 9:16 and LinkedIn 1.91:1 exported together.")])}</div></div>'''
SHOT1 = page(kit_grid + flag(), 1600, 620, BR)

# shot2: weekly schedule + results
side = sidebar("KH", "Keystone Home Group", "Social", ["#Content", ("This week", "", "on"), ("Calendar",), ("Templates", 8), ("Approvals", 1), "#Results", ("Monthly report",), ("Leads from social", 9)], light=True)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
plan = {0: [("Market update · May", "#1d4ed8")], 1: [("Just listed · 27 Aspen Dr", "#3b82f6")], 2: [("Agent intro · Nina", "#7c3aed")], 3: [("Open house · 9 Willow Ct", "#16a34a")], 4: [("Sold · 41 Cedar Rise", "#dc2626")], 5: [("Story · Open house live", "#16a34a")], 6: []}
week = '<div style="display:grid;grid-template-columns:repeat(7,1fr);flex:1;min-height:0">' + "".join(f'''<div style="border-right:1px solid #eef1f5;padding:10px;display:flex;flex-direction:column;gap:8px"><small style="color:var(--subtle)">{d} {8+i}</small>
{"".join(f'<div style="border-radius:9px;overflow:hidden;border:1px solid var(--line)"><div style="height:80px;position:relative">{house_bg()}<span style="position:absolute;left:6px;top:6px;background:{c};color:#fff;font-size:9.5px;font-weight:700;padding:2px 5px;border-radius:3px">{l.split(" · ")[0].upper()}</span></div><div style="padding:6px 8px;font-size:11.5px">{l}<br><small style="color:var(--subtle)">IG · FB · LinkedIn</small></div></div>' for l, c in plan[i])}</div>''' for i, d in enumerate(days)) + '</div>'
main = topbar("This week", "June 8–14 · 6 posts scheduled", '<span class="btn">Preview grid</span><span class="btn p">+ Post from listing</span>') + \
    kpis([("Followers (all)", "6,920", "+214 this month"), ("Listing post reach", "3.1k avg", "2.4× non-listing posts"), ("Leads from social", "9", "DMs + link-in-bio form"), ("Time to make a listing post", "4 min", "Was ~1 hour by hand")]) + \
    f'<div class="cols">{card("Schedule", week, chips(["Week","Month"]), "grow")}</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 620, BR)

# video: create a post from a listing
form = f'''<div class="stack" style="width:400px">{card("New post from listing", f"""<div class="pad">
<div class="kv"><span>Template</span><b>Just listed</b></div>
<div><small style="color:var(--subtle)">Listing (MLS #)</small><div id="mls" style="border:1px solid var(--line2);border-radius:10px;padding:10px 12px;margin-top:5px;font-size:14px"><span data-type="0.6:1.6" data-text="KHG-20931" data-ph="Paste listing number"></span></div></div>
<div data-in="2.0" class="note"><div class="t">Pulled from listing</div>27 Aspen Drive, Northside · $585,000 · 4 bd · 3 ba · agent Chris Lane · 14 photos</div>
<div data-in="4.6"><small style="color:var(--subtle)">Caption (editable)</small><div style="border:1px solid var(--line2);border-radius:10px;padding:10px 12px;margin-top:5px;font-size:13px;line-height:1.45"><span data-type="4.8:7.2" data-text="Just listed in Northside 🏡 4 beds, renovated kitchen and a fenced garden, 6 minutes to Northside Elementary. Viewings this weekend, DM Chris." data-ph=""></span></div></div>
<div data-in="7.6"><small style="color:var(--subtle)">Post to</small><div class="pills" style="margin-top:6px"><span class="pill on">Instagram</span><span class="pill on">Facebook</span><span class="pill on">LinkedIn</span></div></div>
<span class="btn p" id="sched" style="align-self:flex-start" data-in="7.8">Schedule · Tue 6:30 PM</span></div>""")}</div>'''
preview = f'''<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div class="pcap"><i></i>Live preview · feed 1:1</div>{tmpl("JUST LISTED", "#3b82f6", "Chris Lane", "27 Aspen Drive, Northside", "$585,000 · 4 bd · 3 ba", 430, "pv", ("2.2:3.0", "3.0:3.8"))}
<div style="display:flex;gap:10px" data-in="4.0"><div style="width:80px;height:142px;border-radius:10px;overflow:hidden;position:relative;box-shadow:0 10px 20px -10px #0005">{house_bg()}</div><div style="width:150px;height:78px;border-radius:10px;overflow:hidden;position:relative;box-shadow:0 10px 20px -10px #0005;align-self:flex-end">{house_bg()}</div><small style="align-self:center;color:var(--muted)">+ Story and LinkedIn<br>sizes, made automatically</small></div></div>'''
stage = f'<div style="position:absolute;inset:0;display:grid;grid-template-columns:400px 1fr;gap:60px;align-items:center;padding:0 80px;background:radial-gradient(800px 500px at 70% 10%,#e8effd,transparent 70%),#f3f5f8">{form}{preview}</div>'
toast = ntoast("#1d4ed8", "📅", "Scheduled for Tue 6:30 PM", "Instagram, Facebook and LinkedIn · Chris notified", 9.0, 12)
VIDEO = (page(stage + toast + flag("DEMO"), 1280, 800, BR, script='window.CURSOR=[[0.1,0.5,"#mls",0.55],[8.0,8.6,"#sched",8.7]];'), 1280, 800, 11, 10.6)
SHOTS = [("template-kit", SHOT1, 1600, 620, 0), ("weekly-schedule", SHOT2, 1600, 620, 0)]
