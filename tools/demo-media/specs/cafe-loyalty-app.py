from kit import *

BR = ("#92400e", "#d97706", "#fdf3e2")
BG = "radial-gradient(900px 500px at 50% 0%,#fdf3e2,transparent 70%),#f4f2ee"

def cup(size, c="#b45309"):
    return f'<div style="width:{size}px;height:{size}px;border-radius:16px;background:linear-gradient(135deg,#f4e6d2,#e2c9a6);display:grid;place-items:center;flex-shrink:0"><div style="width:{size*0.42}px;height:{size*0.5}px;background:{c};border-radius:4px 4px {size*0.12}px {size*0.12}px;position:relative"><div style="position:absolute;left:-3px;right:-3px;top:-5px;height:6px;border-radius:3px;background:#fff"></div></div></div>'

def stamps(n, total=8, new_at=None):
    s = []
    for i in range(total):
        if i < n: s.append('<div style="width:30px;height:30px;border-radius:50%;background:#fff;color:#92400e;display:grid;place-items:center;font-size:15px">☕</div>')
        elif i == n and new_at is not None: s.append(f'<div data-cls=\'[[{new_at},"stp"]]\' class="st0" style="width:30px;height:30px;border-radius:50%;border:1.5px dashed #ffffff80;display:grid;place-items:center;font-size:15px"></div>')
        else: s.append('<div style="width:30px;height:30px;border-radius:50%;border:1.5px dashed #ffffff80"></div>')
    return '<style>.stp{background:#fff!important;border:0!important}.stp::after{content:"☕"}</style><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;justify-items:center">' + "".join(s) + "</div>"

def home(n=6, new_at=None):
    return ah("Good morning, Leah", "Daybreak · Riverside") + pbody(f'''<div class="pc" style="background:linear-gradient(135deg,#78350f,#b45309);color:#fff;border:0;gap:12px">
<div style="display:flex;justify-content:space-between"><small style="color:#ffffffcc">Rewards card</small><small style="color:#ffffffcc" {f"data-swap='[[{new_at},\"7 of 8\"]]'" if new_at else ""}>{n} of 8</small></div>{stamps(n, 8, new_at)}<small style="color:#ffffffdd">Your 8th drink is on us</small></div>
<div class="sectitle">Order again</div>
<div class="pc row2" id="again">{cup(56)}<div style="flex:1"><b>Oat flat white</b><br><small>Large · extra shot</small></div><b>$5.40</b></div>
<div class="pc row2">{cup(56, "#7c2d12")}<div style="flex:1"><b>Cold brew</b><br><small>Regular · splash of milk</small></div><b>$4.60</b></div>
<div class="pc row2" style="background:var(--brandsoft);border-color:transparent"><span style="font-size:22px">🥐</span><small style="flex:1;color:#92400e;font-size:13px">Today: any pastry $2 with a drink before 10 AM</small></div>''') + tabbar(["Home", "Menu", "Orders", "Rewards"])

checkout = ah("Your order", "Pickup at Riverside", True) + pbody(f'''<div class="pc row2">{cup(56)}<div style="flex:1"><b>Oat flat white</b><br><small>Large · extra shot</small></div><b>$5.40</b></div>
<div class="pc row2" id="pastry"><span style="font-size:26px;width:56px;text-align:center">🥐</span><div style="flex:1"><b>Almond croissant</b><br><small>Morning deal</small></div><b data-swap=\'[[3.0,"$2.00 ✓"]]\'>+ $2.00</b></div>
<div class="sectitle">Pickup time</div><div class="pills"><span class="pill on">ASAP · ~6 min</span><span class="pill">8:30</span><span class="pill">8:45</span></div>
<div class="pc"><div class="kv"><span>Total</span><b data-swap=\'[[3.0,"$7.40"]]\'>$5.40</b></div><div class="kv"><span>Stamps earned</span><b style="color:var(--brand)">+1 ☕</b></div></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="pay">Pay with saved card</div></div>''')
status = ah("Order #A-217", "Riverside · pickup", True) + pbody(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 0">{cup(110)}<b style="font-size:20px" data-swap=\'[[9.0,"Ready at the pickup shelf ✓"]]\'>Being made by Sam</b><small data-swap=\'[[9.0,"Look for the shelf by the window"]]\'>Ready in about 5 minutes</small></div>
<div style="height:6px;border-radius:3px;background:#f1ede7"><div style="height:100%;border-radius:3px;background:var(--brand);width:45%" data-cls=\'[[9.0,"full"]]\'></div></div>
<style>.full{{width:100%!important}}</style>
<div class="pc" style="margin-top:8px"><div class="kv"><span>Oat flat white</span><b>Large</b></div><div class="kv"><span>Almond croissant</span><b>Warmed</b></div></div>''')

SHOT1 = page(scene([("Home &amp; rewards", phone(screen(home()), "7:58")), ("Order ahead", phone(screen(checkout.replace("+ $2.00", "$2.00 ✓").replace("$5.40</b></div><div class=\"kv\"><span>Stamps", "$7.40</b></div><div class=\"kv\"><span>Stamps")), "7:59")),
                    ("Live order status", phone(screen(status), "8:01"))], 44) + flag(), 1600, 1000, BR, bg=BG)

side = sidebar("DB", "Daybreak Coffee", "Owner dashboard", ["#Overview", ("Today", "", "on"), ("Orders",), ("Menu",), ("Rewards", ""), ("Offers",), "#Locations", ("Riverside",), ("Old Town",)], light=True)
hours = [3, 9, 16, 22, 18, 11, 8, 10, 12, 7, 5, 3]
bars = '<div style="display:flex;align-items:stretch;gap:10px;flex:1;min-height:0;padding:16px 18px 10px">' + "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px"><small style="font-size:11px;color:var(--muted)">{h*6}</small><div style="width:100%;height:{h/22*82:.0f}%;border-radius:6px 6px 0 0;background:{"var(--brand)" if i in (2,3,4) else "#e7d6bd"}"></div><small style="font-size:11px;color:var(--subtle)">{6+i}:00</small></div>' for i, h in enumerate(hours)) + '</div>'
main = topbar("Today", "Riverside · Wednesday, June 10", '<span class="btn">Send offer</span>') + \
    kpis([("App orders", "142", "38% of all orders", spark([6, 9, 12, 15, 17, 20, 24, 27])), ("Avg. app order", "$8.90", "vs. $6.10 at the counter"), ("Rewards members", "1,284", "+96 this month"), ("Pastry deal uptake", "31%", "of morning app orders")]) + \
    '<div class="cols" style="grid-template-columns:1.3fr 1fr">' + card("App orders by hour · last 7 days", bars + '<div class="cfoot">Peak 8–10 AM · order-ahead keeps the queue under 4 minutes</div>') + \
    card("Top app items", rows([(cup(36), "Oat flat white", "312 this week", bd("#1", "brand", True)), (cup(36, "#7c2d12"), "Cold brew", "244 this week", bd("#2", "gray", True)), ('<span style="font-size:22px;width:36px;text-align:center">🥐</span>', "Almond croissant", "198 this week", bd("#3", "gray", True)), (cup(36, "#a16207"), "Chai latte", "151 this week", bd("#4", "gray", True))])) + '</div>' + \
    '<div class="cols" style="grid-template-columns:1fr 1fr 1fr;flex:none">' + "".join(card(t, f'<div class="pad"><b style="font-size:22px">{v}</b><small style="color:var(--subtle)">{s}</small></div>') for t, v, s in [("Lapsed regulars win-back", "41 returned", "From a free-pastry push"), ("Reward redemptions", "88", "This month"), ("Average rating", "4.8 ★", "From 612 app reviews")]) + '</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 900, BR)

ph = phone_flow([(home(6, 7.4), None), (checkout, 1.4), (status, 5.8)], "7:58")
# stamp animation happens on home after order: show a toast on status screen then home again
home2 = home(6, 11.4)
ph = phone_flow([(home(6), None), (checkout, 1.4), (status, 5.8), (home2, 10.6)], "7:58",
                extra='<div class="toast" data-in="11.6" data-out="13.4" data-anim="pop"><span class="check" style="background:#d97706">☕</span><div><b style="font-size:13px">Stamp added: 7 of 8</b><div style="font-size:12px;opacity:.8">One more for a free drink</div></div></div>')
steps = [("Reorder the usual", "One tap from the home screen.", 0, 1.4), ("Add the morning deal", "Offers that lift the average order.", 1.4, 5.8), ("Live status, no queue", "Pick up when it's ready.", 5.8, 10.6), ("Stamp lands automatically", "Loyalty without paper cards.", 10.6, 99)]
VIDEO = (page(flow("Order-ahead app · café demo", "Skip the queue, collect the stamp.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[1.0,"#again"],[3.0,"#pastry"],[5.2,"#pay"]];'), 1280, 800, 14.5, 14)
SHOTS = [("app-screens", SHOT1, 1600, 1000, 0), ("owner-dashboard", SHOT2, 1600, 900, 0)]
