from kit import *

BR = ("#9a3412", "#ea580c", "#fdf0e6")

art = f'''<div style="width:560px;height:460px;border-radius:24px;background:linear-gradient(135deg,#3b2a20,#5a3c2a);position:relative;overflow:hidden">
<div style="position:absolute;left:40px;top:40px">{food(240, "#d9822b", "#a4501b")}</div>
<div style="position:absolute;right:40px;top:70px">{food(180, "#e0b04a", "#b77a1f")}</div>
<div style="position:absolute;left:220px;bottom:30px">{food(200, "#c2452d", "#8c2a18", "#f3e3c3")}</div>
<div style="position:absolute;right:24px;bottom:24px;background:#fff;border-radius:14px;padding:12px 14px;font-size:13px;color:#1f2a37;box-shadow:0 10px 30px #0004"><b>Ready in 20–25 min</b><br><span style="opacity:.7">Pickup or local delivery</span></div></div>'''
home = site("Saffron &amp; Salt", "S", ["Menu", "Catering", "Gift cards", "Visit us"], "🔥 Open today 11:30 AM – 10 PM",
            "Wood-fired curries and grills, ordered in a tap.", "Order direct for pickup or delivery. Skip the app fees, earn a free dish every 8 orders, and see exactly when your food is ready.",
            "Order online", "View menu", feats=[("Order direct", "No marketplace fees, so prices are lower."), ("Live order status", "Text updates from kitchen to door."), ("Rewards built in", "Every 8th order: a main on us.")],
            art=art, cta="Order now", sitebg="#fbf7f2", sitefg="#2a1d15", art_style="top:110px")
SHOT1 = page(home + flag("DEMO SITE"), 1440, 900, BR)

# kitchen display
def ticket(no, name, items, t, tone, minutes, cls="", attrs=""):
    li = "".join(f"<div style='display:flex;gap:8px;font-size:13px'><b style='width:18px'>{q}×</b>{it}</div>" for q, it in items)
    return f'''<div class="kc {cls}" {attrs}><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:15px">#{no}</b>{bd(t, tone, True)}</div>
<small>{name}</small><div style="display:flex;flex-direction:column;gap:4px;margin:4px 0">{li}</div><div class="ft"><span>⏱ {minutes}</span><span>{"Pickup" if no % 2 else "Delivery"}</span></div></div>'''
kan = kanban([
    ("New", "#ea580c", [ticket(1048, "Priya · web order", [(1, "Chicken tikka masala · medium"), (1, "Garlic naan")], "Paid", "blue", "1 min", "hl"),
                        ticket(1047, "Marcus · web order", [(1, "Lamb seekh platter"), (2, "Jeera rice")], "Paid", "blue", "3 min")]),
    ("Preparing", "#d97706", [ticket(1046, "Elena · web order", [(1, "Paneer makhani"), (2, "Butter naan")], "8 min left", "amber", "12 min"),
                              ticket(1045, "Table 6", [(3, "Grill sampler"), (1, "Chaat")], "5 min left", "amber", "15 min"),
                              ticket(1044, "Sam · phone", [(2, "Dal tadka"), (2, "Rice")], "3 min left", "amber", "17 min")]),
    ("Ready", "#16a34a", [ticket(1043, "Aisha · web order", [(1, "Biryani family pack")], "Customer texted", "green", "22 min"),
                          ticket(1042, "Driver: Leo", [(4, "Mixed thali")], "Out for delivery", "green", "26 min")]),
], 3)
side = sidebar("S&amp;S", "Saffron &amp; Salt", "Kitchen &amp; orders", ["#Today", ("Kitchen board", 7, "on"), ("Orders", 48), ("Menu &amp; stock",), ("Rewards",), "#Reports", ("Sales",), ("Popular dishes",)], foot=("Online ordering open", "Pickup 20 min · delivery 40 min"))
main = topbar("Kitchen board", "Friday dinner service · 7:18 PM", '<span class="btn">Pause online orders</span><span class="btn p">Set prep time: 20 min</span>') + \
    kpis([("Orders tonight", "48", "31 direct online · 17 phone/table"), ("Direct online sales", "$1,964", "No marketplace commission"), ("Avg. ready time", "19 min", "Target 20 min"), ("Rewards redeemed", "6", "Free mains this week")]) + \
    f'<div class="cols">{card("Live orders", kan, chips(["All","Pickup","Delivery","Dine-in"]), "grow")}</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 940, BR, ("#21150f", "#cbb9ab", "#36241a"))

# ── video: phone ordering flow
menu = ah("Menu", "Saffron &amp; Salt · pickup in 20 min") + pbody(f'''<div class="pills"><span class="pill on">Popular</span><span class="pill">Curries</span><span class="pill">Grill</span><span class="pill">Breads</span></div>
<div class="pc row2" id="dish1">{food(64,"#d9822b","#a4501b")}<div style="flex:1"><b>Chicken tikka masala</b><br><small>Smoky, creamy tomato sauce</small><div style="font-weight:600;margin-top:4px">$16.50</div></div></div>
<div class="pc row2">{food(64,"#c2452d","#8c2a18")}<div style="flex:1"><b>Lamb seekh platter</b><br><small>Charcoal grilled, mint chutney</small><div style="font-weight:600;margin-top:4px">$19.00</div></div></div>
<div class="pc row2">{food(64,"#e0b04a","#b77a1f")}<div style="flex:1"><b>Paneer makhani</b><br><small>Vegetarian · mild</small><div style="font-weight:600;margin-top:4px">$15.00</div></div></div>
<div class="pc row2">{food(64,"#e6c27a","#c79b45")}<div style="flex:1"><b>Garlic naan</b><br><small>From the tandoor</small><div style="font-weight:600;margin-top:4px">$4.00</div></div></div>''') + tabbar(["Menu", "Orders", "Rewards", "Account"])
item = ah("Chicken tikka masala", "", True) + pbody(f'''<div style="display:flex;justify-content:center;padding:8px 0">{food(170,"#d9822b","#a4501b")}</div>
<small style="font-size:13px;color:var(--muted);line-height:1.5">Tandoor-roasted chicken in a smoky tomato and cream sauce. Served with basmati rice.</small>
<div class="sectitle">Spice level</div><div class="pills"><span class="pill">Mild</span><span class="pill on" id="spice">Medium</span><span class="pill">Hot</span></div>
<div class="sectitle">Add a side</div><div class="pc row2" style="padding:10px 12px" id="naan"><div style="flex:1"><b style="font-size:14px">Garlic naan</b></div><small>+$4.00</small><span class="bd t-gray nodot" data-swap=\'[[3.6,"✓ Added"]]\'>Add</span></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="addbtn">Add to order · $20.50</div></div>''')
cart = ah("Your order", "Pickup · ready in ~20 min", True) + pbody(f'''<div class="pc"><div class="kv" style="font-size:14px"><span style="color:var(--fg)">1× Chicken tikka masala (medium)</span><b>$16.50</b></div><div class="kv" style="font-size:14px"><span style="color:var(--fg)">1× Garlic naan</span><b>$4.00</b></div></div>
<div class="pc"><div class="kv"><span>Subtotal</span><b>$20.50</b></div><div class="kv"><span>Tax</span><b>$1.64</b></div><div class="kv"><span>Rewards</span><b style="color:var(--brand)">7 of 8 ✓</b></div><div class="kv" style="font-size:15px;border-top:1px solid var(--line);padding-top:8px;margin-top:4px"><span style="color:var(--fg);font-weight:600">Total</span><b>$22.14</b></div></div>
<div class="sectitle">Pay with</div><div class="pc row2"><div style="width:38px;height:26px;border-radius:5px;background:#1f2937"></div><div style="flex:1"><b style="font-size:14px">Card ending 4242</b></div><small>Change</small></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="paybtn">Place order · $22.14</div></div>''')
done = pbody(f'''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:40px"><span class="check" style="width:64px;height:64px;font-size:30px">✓</span>
<b style="font-size:21px">Order #1048 confirmed</b><small style="font-size:14px">We'll text you when it's ready</small></div>
<div class="pc" style="margin-top:20px"><div class="kv"><span>Status</span><b data-swap=\'[[14.2,"🔥 Preparing"]]\'>Received</b></div><div class="kv"><span>Ready at</span><b>7:41 PM</b></div><div class="kv"><span>Pickup</span><b>118 Mill Street</b></div></div>
<div class="pc" style="background:var(--brandsoft);border-color:transparent"><b style="color:var(--brand);font-size:14px">1 more order until a free main 🎉</b></div>''')
ph = phone_flow([(menu, None), (item, 1.8), (cart, 6.2), (done, 11.0)], "7:18")
steps = [("Browse the menu", "Fast, photo-led menu with live availability.", 0, 1.8), ("Customise the dish", "Spice level and sides, priced as you go.", 1.8, 6.2),
         ("Check out in seconds", "Saved card, tax and rewards shown upfront.", 6.2, 11), ("Order goes straight to the kitchen", "Appears on the kitchen board with a ready time.", 11, 99)]
VIDEO = (page(flow("Online ordering · restaurant demo", "Direct orders, without marketplace fees.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[1.4,"#dish1"],[2.9,"#spice"],[3.5,"#naan"],[5.6,"#addbtn"],[10.4,"#paybtn"]];'), 1280, 800, 16, 15.5)
SHOTS = [("website", SHOT1, 1440, 900, 0), ("kitchen", SHOT2, 1600, 940, 0)]
