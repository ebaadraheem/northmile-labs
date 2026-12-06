from kit import *

BR = ("#1f3a2e", "#3f7d5e", "#e9f2ed")

art = '''<div style="width:520px;height:440px;border-radius:24px;background:linear-gradient(160deg,#dfe8e2,#b9cbbf);position:relative;overflow:hidden">
<div style="position:absolute;left:60px;top:70px;width:400px;height:300px;border-radius:16px;background:#fff;box-shadow:0 20px 50px -20px #1f3a2e55;padding:24px">
<div style="font:500 11px GeistMono,monospace;color:#3f7d5e;letter-spacing:.08em">FREE CASE REVIEW</div><div style="font-size:20px;font-weight:600;margin:8px 0 14px;color:#1f2a37">Tell us what happened</div>
<div style="height:38px;border:1px solid #dfe3e9;border-radius:9px;margin-bottom:10px"></div><div style="height:38px;border:1px solid #dfe3e9;border-radius:9px;margin-bottom:10px"></div><div style="height:70px;border:1px solid #dfe3e9;border-radius:9px;margin-bottom:12px"></div>
<div style="height:40px;border-radius:9px;background:#1f3a2e"></div></div></div>'''
home = site("Calder &amp; Moss", "C&amp;M", ["Practice areas", "Our attorneys", "Results", "Resources", "Contact"], "Employment &amp; family law · Serving the metro area",
            "Clear legal advice when it matters most.", "Speak with an attorney about workplace disputes, divorce or custody. Start with a free, confidential case review. We reply within one business day.",
            "Start a free case review", "Call (555) 010-4410", feats=[("Employment law", "Wrongful termination, wage claims, discrimination."), ("Family law", "Divorce, custody, support and mediation."), ("Transparent fees", "Fixed-fee options explained upfront.")],
            art=art, cta="Free case review", sitebg="#f7f7f4", sitefg="#1b2420", h1size=48)
SHOT1 = page(home + flag("DEMO SITE"), 1440, 900, BR)

side = sidebar("CM", "Calder &amp; Moss", "Client intake", ["#Intake", ("New reviews", 7, "on"), ("Consults booked", 12), ("Not a fit", ""), ("Referred out", ""), "#Settings", ("Practice areas",), ("Conflict checks",)], light=True)
rows_ = [
    ["9:12 AM", two("R. Thompson", "Wrongful termination"), "Employment", bd("Strong fit", "green"), bd("Conflict check clear", "green", True), "Consult Thu 2 PM"],
    ["8:40 AM", two("M. Alvarez", "Unpaid overtime, 14 months"), "Employment", bd("Strong fit", "green"), bd("Clear", "green", True), "Call today"],
    ["Yesterday", two("J. Kim", "Custody modification"), "Family", bd("Good fit", "blue"), bd("Clear", "green", True), "Consult Fri 10 AM"],
    ["Yesterday", two("D. Patel", "Uncontested divorce"), "Family", bd("Good fit", "blue"), bd("Clear", "green", True), "Fixed-fee quote sent"],
    ["Yesterday", two("S. Brooks", "Landlord dispute"), "Housing", bd("Outside practice", "gray"), "—", "Referred to partner firm"],
    ["Mon", two("A. Nguyen", "Non-compete review"), "Employment", bd("Needs info", "amber"), bd("Pending", "amber", True), "Asked for contract copy"],
    ["Mon", two("L. Ward", "Child support"), "Family", bd("Good fit", "blue"), bd("Clear", "green", True), "Consult booked"],
]
det = card("R. Thompson", f'''<div class="pad">{bd("Employment · strong fit","green",True)}
<div class="note"><div class="t">Intake summary</div>Terminated May 28 after 6 years, two weeks after reporting a safety issue to HR. Has emails and performance reviews. Wants to know options before signing a severance agreement (deadline June 18).</div>
<div class="kv"><span>Key date</span><b style="color:#b91c1c">Severance deadline June 18</b></div><div class="kv"><span>Documents</span><b>3 uploaded</b></div><div class="kv"><span>Assigned</span><b>A. Calder</b></div><div class="kv"><span>Consult</span><b>Thu, June 11 · 2:00 PM</b></div>
<span class="btn p" style="align-self:flex-start">Open case file</span></div>''', bd("Urgent", "red"))
main = topbar("New case reviews", "Submitted through the website", '<span class="btn">Export</span>') + kpis([("Reviews this week", "23", "Up from ~9 by phone only"), ("Replied within 1 day", "100%", "Auto-acknowledged instantly"), ("Consults booked", "12", "52% of reviews"), ("Outside practice", "4", "Referred, with a polite reply")]) + \
    f'<div class="cols" style="grid-template-columns:1fr 400px">{card("Triage", table(["Received","Prospect","Area","Fit","Conflicts","Next step"], rows_, ["class=sel"]), chips(["All","Employment","Family"]))}{det}</div>'
SHOT2 = page(dashboard(side, main) + flag(), 1600, 900, BR)

# ── video: mobile intake form
def field(label, fid, t0, t1, text, ph=""):
    return f'<div><div style="font-size:12.5px;font-weight:500;margin-bottom:6px">{label}</div><div id="{fid}" style="border:1px solid var(--line2);border-radius:12px;padding:12px;font-size:14px;min-height:44px"><span data-type="{t0}:{t1}" data-text="{text}" data-ph="{ph}"></span></div></div>'
s1 = ah("Free case review", "Step 1 of 3 · about you") + pbody(f'''{prog(33,None,"100%")}
<div class="sectitle">What do you need help with?</div><div class="pills"><span class="pill" id="emp" data-cls=\'[[1.6,"on"]]\'>Employment</span><span class="pill">Family</span><span class="pill">Something else</span></div>
{field("Full name","nm",2.2,3.4,"Rachel Thompson")}{field("Email","em",3.8,5.0,"rachel.t@example.com")}
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="n1">Continue</div></div>''')
s2 = ah("Free case review", "Step 2 of 3 · what happened", True) + pbody(f'''{prog(66,None,"100%")}
<div class="sectitle">Briefly describe your situation</div>
<div style="border:1px solid var(--line2);border-radius:12px;padding:12px;font-size:14px;line-height:1.45;height:150px;white-space:normal"><span data-type="6.6:10.2" data-text="I was let go two weeks after reporting a safety issue to HR. They offered severance but I have to sign by June 18."></span></div>
<div class="sectitle">Any deadlines?</div><div class="pills"><span class="pill" data-cls=\'[[10.6,"on"]]\' id="dl">Yes, within 2 weeks</span><span class="pill">No</span></div>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="n2">Continue</div></div>''')
s3 = ah("Free case review", "Step 3 of 3 · documents", True) + pbody(f'''{prog(100,None,"100%")}
<div class="sectitle">Upload anything useful (optional)</div>
<div class="pc row2" data-in="12.4"><div style="width:34px;height:42px;border-radius:5px;background:#fde2e2;color:#b91c1c;font-size:10px;font-weight:700;display:grid;place-items:center">PDF</div><div style="flex:1"><b style="font-size:14px">Severance_offer.pdf</b><br><small>184 KB</small></div><span class="check">✓</span></div>
<div class="pc row2" data-in="13.0"><div style="width:34px;height:42px;border-radius:5px;background:#e0ecff;color:#1d4ed8;font-size:10px;font-weight:700;display:grid;place-items:center">EML</div><div style="flex:1"><b style="font-size:14px">HR_report_email.eml</b><br><small>22 KB</small></div><span class="check">✓</span></div>
<small style="font-size:12px;line-height:1.5">Your information is confidential and protected by attorney–client privilege rules once we take your case.</small>
<div style="margin-top:auto;padding-bottom:22px"><div class="pbtn" id="n3">Submit for review</div></div>''')
s4 = pbody('''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:70px"><span class="check" style="width:64px;height:64px;font-size:30px;background:var(--brand)">✓</span>
<b style="font-size:21px">Thanks, Rachel</b><small style="font-size:14px;line-height:1.5;max-width:250px">An attorney will review your case and reply within one business day. Because you mentioned a deadline, we've marked it urgent.</small></div>
<div class="pc" style="margin-top:22px"><div class="kv"><span>Reference</span><b>CR-2214</b></div><div class="kv"><span>Next</span><b>Book a consult time</b></div></div><div class="pbtn ghost" style="margin-top:6px">Choose a consult time</div>''')
ph = phone_flow([(s1, None), (s2, 5.9), (s3, 11.6), (s4, 15.0)], "9:10")
steps = [("Pick the legal area", "Routes the enquiry to the right team.", 0, 5.9), ("Describe the situation", "Plain-language questions, no legal jargon.", 5.9, 11.6),
         ("Upload documents", "Securely, straight into the case file.", 11.6, 15), ("Instant confirmation", "Urgent deadlines are flagged for an attorney.", 15, 99)]
VIDEO = (page(flow("Website intake · law firm demo", "A clear, mobile-friendly case review that sorts itself.", steps, ph) + flag("DEMO"), 1280, 800, BR,
              script='window.TAPS=[[1.6,"#emp"],[5.5,"#n1"],[10.6,"#dl"],[11.2,"#n2"],[14.5,"#n3"]];'), 1280, 800, 19, 18.5)
SHOTS = [("website", SHOT1, 1440, 900, 0), ("intake-triage", SHOT2, 1600, 900, 0)]
