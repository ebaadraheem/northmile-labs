from kit import *

BR = ("#b45309", "#f59e0b", "#fef3e2")
SIDE = ("#1f1610", "#cdbba9", "#33251a")

def tile(emoji, bg, text="", size=None, fs=46, tfs=12):
    t = f'<span style="position:absolute;left:8px;right:8px;bottom:8px;font-size:{tfs}px;font-weight:600;color:#fff;text-shadow:0 1px 4px #0007;line-height:1.2">{text}</span>' if text else ""
    sz = f"width:{size}px;height:{size}px;" if size else "aspect-ratio:1;"
    return f'<div style="{sz}background:{bg};position:relative;display:grid;place-items:center;font-size:{fs}px;overflow:hidden">{emoji}{t}</div>'

TILES = [("🥐", "linear-gradient(135deg,#f6d9a8,#e9a95b)", "Butter croissants, 7 AM"), ("🍞", "linear-gradient(135deg,#d9b38c,#a4703f)", "Sourdough Saturday"), ("🎂", "linear-gradient(135deg,#f9d5e5,#f1a7c7)", "Custom cakes"),
         ("👩‍🍳", "linear-gradient(135deg,#e8e1d7,#bfae96)", "Meet Rosa, head baker"), ("🍪", "linear-gradient(135deg,#f3dcc0,#d49a5e)", ""), ("☕", "linear-gradient(135deg,#d7c3ad,#8a6446)", "Coffee + pastry $6"),
         ("🥖", "linear-gradient(135deg,#f0dcb8,#c99a5c)", ""), ("🧁", "linear-gradient(135deg,#fde2c8,#f5b38a)", "Weekend special"), ("🍓", "linear-gradient(135deg,#fbd3d3,#e98b8b)", "Strawberry tarts are back")]

# shot1: content calendar
C = {"post": ("#b45309", "#fef3e2"), "reel": ("#7c3aed", "#f1ecfd"), "story": ("#0e7490", "#e6f6fa"), "promo": ("#b91c1c", "#fdecec")}
ev = {1: [("Post · New week menu", *C["post"])], 2: [("Story · Fresh out 7 AM", *C["story"])], 3: [("Reel · Laminating dough", *C["reel"])], 5: [("Post · Meet Rosa", *C["post"])],
      6: [("Promo · Sourdough Saturday", *C["promo"]), ("Story · Queue cam", *C["story"])], 8: [("Post · Custom cakes", *C["post"])], 10: [("Reel · Croissant ASMR", *C["reel"])],
      12: [("Post · Coffee + pastry", *C["post"])], 13: [("Promo · Father's Day box", *C["promo"])], 15: [("Story · Behind the counter", *C["story"])], 17: [("Reel · Cake decorating", *C["reel"])],
      19: [("Post · Strawberry tarts", *C["post"])], 20: [("Promo · Weekend special", *C["promo"])], 22: [("Post · Customer of the week", *C["post"])], 24: [("Reel · 4 AM bake", *C["reel"])],
      26: [("Post · Summer menu teaser", *C["post"])], 27: [("Story · Farmers market", *C["story"])], 29: [("Post · Thank you June", *C["post"])]}
cal = calendar(ev, start_offset=0, total=35, today=10, month_days=30)
legend = "".join(f'<span class="ev" style="color:{c};background:{b};border:0">{n}</span>' for n, (c, b) in [("Post", C["post"]), ("Reel", C["reel"]), ("Story", C["story"]), ("Promo", C["promo"])])
side = sidebar("GC", "Golden Crumb", "Social workspace", ["#Content", ("Calendar", "", "on"), ("Approvals", 3, "warn"), ("Library", 86), ("Inbox", 5), "#Reports", ("June report",), ("Brand kit",)], foot=("Managed for you", "Instagram · Facebook · TikTok"))
main = topbar("June content plan", "19 posts · approved by Maria on May 28", f'<div style="display:flex;gap:6px">{legend}</div><span class="btn p">Export plan</span>') + \
    kpis([("Scheduled", "19", "3–4 per week + promos"), ("Approved", "16", "3 waiting for you"), ("Replies handled", "142", "Comments + DMs this month"), ("Enquiries from social", "27", "Cake orders and catering")]) + \
    f'<div class="cols">{card("June", cal, chips(["Month","Week","List"]), "grow")}</div>'
SHOT1 = page(dashboard(side, main) + flag(), 1600, 900, BR, SIDE)

# shot2: profile grid + comment replies (phones)
grid = "".join(tile(e, b, "", None, 34) for e, b, _ in TILES)
profile = ah("goldencrumb.bakery", "Bakery · Riverside") + pbody(f'''<div style="display:flex;align-items:center;gap:14px"><div class="logo" style="width:64px;height:64px;border-radius:50%;font-size:20px">GC</div>
<div style="display:flex;gap:16px;text-align:center;flex:1;justify-content:space-around">{"".join(f'<div><b style="font-size:16px">{v}</b><br><small>{l}</small></div>' for v,l in [("214","posts"),("8,412","followers"),("190","following")])}</div></div>
<small style="font-size:13px;line-height:1.45;color:var(--fg)"><b>Golden Crumb Bakery</b><br>Small-batch sourdough &amp; pastries 🥐 Open daily 7 AM · Order cakes ↓</small>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin:0 -16px">{grid}</div>''') + tabbar(["Home", "Search", "Post", "Shop", "Profile"], 4)
post = ah("Post", "", True) + pbody(f'''{tile("🍓", TILES[8][1], "Strawberry tarts are back", None, 90, 16)}
<small style="font-size:13px;color:var(--fg);line-height:1.45"><b>goldencrumb.bakery</b> They're back 🍓 Fresh strawberry tarts, Fri–Sun only. Pre-order for pickup at the link in bio.</small>
<div style="display:flex;flex-direction:column;gap:8px;font-size:13px">
<div><b>jess.k</b> Are these gluten free?? 😍</div><div style="padding-left:14px;color:var(--muted)"><b style="color:var(--fg)">goldencrumb.bakery</b> Not these ones, Jess, but our almond cake is! Ask at the counter 🙂</div>
<div><b>marco_eats</b> Can I order 12 for Sunday?</div><div style="padding-left:14px;color:var(--muted)"><b style="color:var(--fg)">goldencrumb.bakery</b> Yes! Sent you a DM with the order link 🍓</div></div>''')
SHOT2 = page(scene([("Profile · consistent look", phone(screen(profile), "9:20")), ("Comments answered same day", phone(screen(post), "9:21"))], 110) + flag(), 1600, 1000, BR,
             bg="radial-gradient(900px 500px at 50% 0%,#fef3e2,transparent 70%),#f4f2ee")

# video: owner approves next week's posts on the phone
def appr_card(i, e, bg, txt, cap, day):
    return f'''<div class="pc" style="padding:0;overflow:hidden;gap:0">{tile(e, bg, txt, None, 80, 15)}<div style="padding:12px;display:flex;flex-direction:column;gap:6px"><small style="color:var(--brand);font-weight:600">{day}</small><small style="font-size:13px;color:var(--fg);line-height:1.45">{cap}</small></div></div>'''
s1 = ah("Approvals", "Next week · 3 posts") + pbody(appr_card(0, "🍞", TILES[1][1], "Sourdough Saturday", "Our 48-hour sourdough is back this Saturday. Doors at 7, loaves usually gone by 10 🍞", "Sat 7:00 AM · Post + Story") +
                                                     '<div style="display:flex;gap:10px;margin-top:auto;padding-bottom:22px"><div class="pbtn ghost" style="flex:1">Change</div><div class="pbtn" style="flex:1" id="ap1">Approve</div></div>')
s2 = ah("Approvals", "Next week · 2 left") + pbody(appr_card(1, "🎂", TILES[2][1], "Custom cakes", "Birthdays, weddings, just-because. Order a custom cake 5 days ahead, link in bio 🎂", "Mon 11:00 AM · Post") +
                                                    '<div style="display:flex;gap:10px;margin-top:auto;padding-bottom:22px"><div class="pbtn ghost" style="flex:1">Change</div><div class="pbtn" style="flex:1" id="ap2">Approve</div></div>')
s3 = ah("Approvals", "Next week · 1 left") + pbody(appr_card(2, "🥐", TILES[0][1], "Butter croissants, 7 AM", "Laminated for three days, baked at 5 AM. Here's how 🎥", "Wed 8:00 AM · Reel") +
                                                    '<div style="display:flex;gap:10px;margin-top:auto;padding-bottom:22px"><div class="pbtn ghost" style="flex:1">Change</div><div class="pbtn" style="flex:1" id="ap3">Approve</div></div>')
s4 = pbody(f'''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:40px"><span class="check" style="width:64px;height:64px;font-size:30px;background:var(--brand)">✓</span>
<b style="font-size:21px">Next week is ready</b><small style="font-size:14px">3 posts scheduled · we'll handle replies</small></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:16px">{tile("🍞", TILES[1][1], "", None, 30)}{tile("🎂", TILES[2][1], "", None, 30)}{tile("🥐", TILES[0][1], "", None, 30)}</div>
<div class="pc" style="background:var(--brandsoft);border-color:transparent;margin-top:6px"><small style="color:var(--brand);font-size:13px">Last week: 3 cake enquiries came from Instagram DMs.</small></div>''')
ph = phone_flow([(s1, None), (s2, 3.0), (s3, 5.8), (s4, 8.6)], "8:15")
steps = [("We plan and design the month", "On-brand posts, reels and stories.", 0, 0.8), ("You approve from your phone", "One tap per post, or ask for a change.", 0.8, 8.6), ("We publish and reply", "Comments and DMs answered the same day.", 8.6, 99)]
VIDEO = (page(flow("Social media management · bakery demo", "Consistent posting, without it taking over your week.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[2.4,"#ap1"],[5.2,"#ap2"],[8.0,"#ap3"]];'), 1280, 800, 12, 11.6)
SHOTS = [("content-calendar", SHOT1, 1600, 900, 0), ("profile-replies", SHOT2, 1600, 1000, 0)]
