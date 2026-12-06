from kit import *

BR = ("#1e3a5f", "#3b82f6", "#e8effa")

def house(w, h):
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 520 360" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f5"/><stop offset="1" stop-color="#f4efe6"/></linearGradient></defs>
<rect width="520" height="360" fill="url(#sky)"/><rect y="270" width="520" height="90" fill="#9fb98d"/>
<path d="M110 170 260 80 410 170Z" fill="#3d4a5c"/><rect x="130" y="165" width="260" height="120" fill="#ece5d8"/>
<rect x="160" y="195" width="54" height="44" fill="#a9c6dd" stroke="#fff" stroke-width="4"/><rect x="306" y="195" width="54" height="44" fill="#a9c6dd" stroke="#fff" stroke-width="4"/>
<rect x="238" y="210" width="44" height="75" fill="#6b4f3a"/><rect x="60" y="210" width="14" height="70" fill="#6b5a45"/><circle cx="67" cy="195" r="34" fill="#7fa36b"/>
<circle cx="455" cy="200" r="42" fill="#86ab72"/><rect x="448" y="230" width="12" height="50" fill="#6b5a45"/></svg>'''

listing = site("Harbor &amp; Pine Realty", "H", ["Buy", "Rent", "Sell", "Agents", "About"], "📍 Lakeview · Listed 3 days ago",
               "4-bed family home near Lakeview Park", "$585,000 · 4 bed · 3 bath · 2,340 sq ft. Renovated kitchen, fenced garden, 6 minutes to Lakeview Elementary.",
               "Book a viewing", "Save listing", art=house(560, 380), art_style="right:auto;left:52px;top:330px;display:none", h1size=44, cta="Talk to an agent")
# photo block on the left under hero text, widget on the right
listing = listing.replace('<section class="hero" style="max-width:620px">', '<section class="hero" style="max-width:640px;padding-top:40px">')
gallery = f'<div style="position:absolute;left:52px;top:400px;display:flex;gap:12px"><div style="border-radius:18px;overflow:hidden">{house(430,300)}</div><div style="display:flex;flex-direction:column;gap:12px"><div style="width:190px;height:144px;border-radius:14px;background:linear-gradient(135deg,#e9dfcf,#c9b79a)"></div><div style="width:190px;height:144px;border-radius:14px;background:linear-gradient(135deg,#d7e4ec,#9fb7c9)"></div></div></div>'

ev = [
    {"at": 0.6, "who": "a", "html": "Hi! I can answer questions about this home or set up a viewing. What would you like to know?", "instant": True},
    {"at": 3.4, "who": "u", "html": "Is it still available? We'd love to see it this weekend"},
    {"at": 5.3, "who": "a", "html": "Yes, it's available. Are you looking to buy with a mortgage, and are you already pre-approved?"},
    {"at": 8.3, "who": "u", "html": "Yes, pre-approved up to $620k"},
    {"at": 10.0, "who": "a", "html": "Great. Kelly Morgan, the listing agent, has these viewing times:"},
    optchips(["Sat, June 13 · 10:00 AM", "Sat, June 13 · 2:30 PM", "Sun, June 14 · 11:00 AM"], 10.4, 0, 12.6),
    {"at": 13.0, "who": "u", "html": "Sat, June 13 · 10:00 AM", "instant": True},
    {"at": 14.6, "who": "a", "html": "Booked! What's your name and mobile so Kelly can confirm?"},
    {"at": 17.2, "who": "u", "html": "Jordan Ellis, (555) 010-6620"},
    rcard("Viewing booked", [("Home", "48 Birch Lane, Lakeview"), ("When", "Sat, June 13 · 10:00 AM"), ("Agent", "Kelly Morgan")], 18.8, "Kelly has your details. You'll get a text confirmation shortly."),
]
w_live = widget("Harbor &amp; Pine Assistant", "Online · replies instantly", ev, "HP")
VIDEO = (page(listing + gallery + w_live + flag("DEMO") , 1440, 900, BR, script='window.CURSOR=[[11.4,12.5,"#opt0",12.6]];'), 1440, 900, 22, 21)

# shot 2 = final frame of the same page
SHOT2 = (page(listing + gallery + w_live + flag("DEMO"), 1440, 900, BR), 1440, 900, 21.5)

# ── shot 1: lead inbox with scores
side = sidebar("HP", "Harbor &amp; Pine", "Lead inbox", ["#Leads", ("New", 8, "on"), ("Qualified", 21), ("Viewings", 9), ("Nurture", 64), "#Settings", ("Qualifying questions",), ("Agent routing",), ("Integrations",)],
               foot=("Assistant live", "Website, portals and WhatsApp"))
def score(n):
    col = "#16a34a" if n >= 75 else "#d97706" if n >= 50 else "#94a3b8"
    return f'<div style="display:flex;align-items:center;gap:8px"><b style="width:24px;font-weight:600">{n}</b>{prog(n, col, "70px")}</div>'
rows_ = [
    ["2 min ago", two("Jordan Ellis", "Buyer · pre-approved $620k"), "48 Birch Lane", score(92), bd("Viewing Sat 10 AM", "green"), "Kelly M."],
    ["18 min ago", two("Maria Santos", "Buyer · cash"), "12 Harbor View #4", score(88), bd("Call booked", "blue"), "Dev P."],
    ["41 min ago", two("Sam Whitaker", "Seller · valuation"), "Owns in Northside", score(74), bd("Valuation booked", "blue"), "Kelly M."],
    ["1 h ago", two("Chris O.", "Renter · from June"), "2-bed, Downtown", score(61), bd("Sent rentals list", "gray"), "Rentals team"],
    ["2 h ago", two("Aaliyah B.", "Buyer · not pre-approved"), "48 Birch Lane", score(55), bd("Sent lender intro", "amber"), "Kelly M."],
    ["3 h ago", two("Unknown", "Portal enquiry"), "7 Mill Road", score(30), bd("No reply · follow-up 2/3", "gray"), "—"],
    ["Yesterday", two("Ben Carter", "Buyer · 6–12 months"), "Lakeview area", score(42), bd("Monthly listings email", "violet"), "Nurture"],
    ["Yesterday", two("Helen Park", "Seller · this summer"), "Owns in Lakeview", score(81), bd("Valuation Thu 4 PM", "green"), "Dev P."],
]
detail = card("Jordan Ellis", f'''<div class="pad"><div style="display:flex;gap:6px;flex-wrap:wrap">{bd("Website chat","blue",True)}{bd("Score 92 · hot","green",True)}</div>
<div class="note"><div class="t">Qualification</div>Buying with mortgage, <b>pre-approved to $620k</b>. Family of four, wants to move before school starts. Viewing booked with Kelly for Sat 10 AM.</div>
<div class="kv"><span>Budget</span><b>Up to $620,000</b></div><div class="kv"><span>Timeline</span><b>Within 3 months</b></div><div class="kv"><span>Must-haves</span><b>4 bed · garden · school</b></div><div class="kv"><span>Synced to CRM</span><b style="color:#15803d">✓ Contact + viewing</b></div>
<div class="sectitle" style="color:var(--subtle);font-size:11.5px;font-weight:600;text-transform:uppercase;letter-spacing:.05em">Suggested next step</div>
<div class="note" style="background:#fff">Send 2 similar listings in Lakeview before Saturday: <b>16 Elm Ct</b> ($569k) and <b>3 Fern Way</b> ($599k).</div></div>''', bd("Hot", "green"))
main = topbar("New leads", "Thursday, June 11 · 8 new today", '<span class="btn">Export</span><span class="btn p">Assign leads</span>') + \
    kpis([("Enquiries today", "8", "Website 5 · portals 2 · WhatsApp 1"), ("Median first reply", "4 s", "Every enquiry answered"), ("Qualified", "5", "Budget, timeline and finance confirmed"), ("Viewings booked", "3", "Straight into agent calendars")]) + \
    f'<div class="cols" style="grid-template-columns:1fr 420px">{card("Leads by score", table(["Received","Lead","Interest","Score","Outcome","Agent"], rows_, ["class=sel"]), chips(["All","Buyers","Sellers","Renters"]))}{detail}</div>'
SHOT1 = page(dashboard(side, main) + flag(), 1600, 900, BR, ("#0f1b2d", "#a9b6c9", "#1c2c44"))

SHOTS = [("leads", SHOT1, 1600, 900, 0), ("listing-chat", SHOT2[0], 1440, 900, 21.5)]
