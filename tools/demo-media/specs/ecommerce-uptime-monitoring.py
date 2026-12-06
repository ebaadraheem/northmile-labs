from kit import *
import json

BR = ("#0f766e", "#14b8a6", "#e6f6f4")
SIDE = ("#0b1220", "#a3b1c6", "#16213a")
side = sidebar("W&amp;T", "Care plan", "Willow &amp; Thread", ["#Monitoring", ("Status", "", "on"), ("Incidents", ""), ("Uptime checks", 9), ("Backups",), "#Maintenance", ("Updates log",), ("Monthly reports",), ("Requests", 2)], foot=("All systems monitored", "Checks every 60 seconds"))

def check_rows(t=None):
    data = [("Homepage", "willowandthread.example", "212 ms", None),
            ("Product pages", "/products/*", "248 ms", None),
            ("Checkout", "/checkout → payment page", "391 ms", "co"),
            ("Payment webhooks", "Stripe → order created", "OK · 64 today", None),
            ("Order emails", "Confirmation + shipping", "OK · 61 sent", None),
            ("SSL certificate", "Renews automatically", "71 days left", None),
            ("Domain", "Auto-renew on", "Expires Mar 2027", None),
            ("Nightly backup", "Database + media", "Restored test ✓ Jun 1", None)]
    out = []
    for name, sub, val, key in data:
        if key == "co" and t is not None:
            st = f'<span data-swap=\'[[{t},{json.dumps(bd("Errors 12%","red"))}],[{t+8.4},{json.dumps(bd("Healthy","green"))}]]\'>{bd("Healthy","green")}</span>'
            v = f'<span data-swap=\'[[{t},"2,140 ms"],[{t+8.4},"402 ms"]]\'>{val}</span>'
            attrs = f'data-cls=\'[[{t},"hl"],[{t+8.6},"-hl"]]\''
        else:
            st, v, attrs = bd("Healthy", "green"), val, ""
        out.append(([two(name, sub), f'<span class="mono" style="font-size:12.5px">{v}</span>', "100%" if key != "co" else ("99.97%" if t is None else f'<span data-swap=\'[[{t+8.4},"99.97%"]]\'>100%</span>'), st], attrs))
    return table(["Check", "Latest", "30-day uptime", "Status"], [r for r, _ in out], [a for _, a in out])

resp = [220, 214, 230, 208, 260, 241, 236, 225, 219, 243, 238, 251, 229, 233, 245, 228, 222, 240, 236, 231, 226, 239, 247, 232, 229, 236, 241, 234, 228, 230]
def main_html(t=None):
    k = kpis([("Uptime · 30 days", "99.97%" if t is None else f'<span data-swap=\'[[{t+8.4},"99.97%"]]\'>100%</span>', "One 14-min checkout incident" if t is None else f'<span data-swap=\'[[{t+8.4},"One 14-min checkout incident"]]\'>No incidents this month</span>'),
              ("Avg. response", "236 ms", "Fast on mobile"),
              ("Updates applied", "23", "Security + dependencies this month"),
              ("Open requests", "2", "Banner change, new size guide")])
    chart = card("Response time · last 30 days", f'<div style="flex:1;min-height:0;padding:16px 18px 8px">{linechart(resp, 600, 200, "var(--brand)", True, 420)}</div><div class="cfoot">Target under 400 ms · measured from US East, US West and London</div>', bd("Healthy", "green"))
    inc = card("Incident log", rows([('<span class="check" style="background:#16a34a">✓</span>', "Checkout slow / errors", "Jun 4 · resolved in 14 min · root cause: payment SDK update", bd("Resolved", "green"), f'data-in="{t+8.6}"' if t is not None else ""),
                                     ('<span class="check" style="background:#16a34a">✓</span>', "SSL renewed", "May 22 · automatic", bd("Info", "gray")),
                                     ('<span class="check" style="background:#16a34a">✓</span>', "Backup restore test", "Jun 1 · full restore in 6 min", bd("Passed", "green"))]))
    return topbar("Status", "Willow &amp; Thread · custom Next.js online store", '<span class="btn">Status page</span><span class="btn p">Request a change</span>') + k + \
        f'<div class="cols" style="grid-template-columns:1.2fr 1fr">{card("Uptime checks", check_rows(t), "", "grow")}<div class="stack">{chart}{inc}</div></div>'
SHOT1 = page(dashboard(side, main_html()) + flag(), 1600, 900, BR, SIDE)

T = 1.0
tl = f'''<div class="card" style="position:absolute;right:26px;top:108px;width:420px;z-index:60;box-shadow:0 30px 60px -20px #0f172a55" data-in="{T+0.8}" data-anim="pop" data-out="{T+11}">
<div class="hd"><b>Incident · Checkout errors</b><div class="r"><span data-swap=\'[[{T+8.4},{json.dumps(bd("Resolved","green"))}]]\'>{bd("Investigating","red")}</span></div></div><div class="rows">
<div class="row" data-in="{T+0.9}"><span class="check" style="background:#dc2626">!</span><div class="grow"><b>Alert: checkout error rate 12%</b><small>9:41 PM · SMS + Slack to on-call engineer</small></div></div>
<div class="row" data-in="{T+2.6}"><span class="check" style="background:#2563eb">👀</span><div class="grow"><b>Acknowledged by Ebaad</b><small>9:43 PM · 2 min after alert</small></div></div>
<div class="row" data-in="{T+4.4}"><span class="check" style="background:#d97706">⚙</span><div class="grow"><b>Cause found</b><small>Payment SDK auto-updated; card form failing on Safari</small></div></div>
<div class="row" data-in="{T+6.4}"><span class="check" style="background:#0f766e">↺</span><div class="grow"><b>Rolled back + version pinned</b><small>9:53 PM · deploy tested on Safari, Chrome, iOS</small></div></div>
<div class="row" data-in="{T+8.4}"><span class="check">✓</span><div class="grow"><b>Resolved · 14 minutes</b><small>Store owner emailed a plain-English summary</small></div></div></div></div>'''
toast = ntoast("#dc2626", "!", "Checkout errors detected", "Error rate 12% for 2 min · on-call engineer paged", T, T+3)
VIDEO = (page(dashboard(side, main_html(T)) + toast + tl + flag("DEMO"), 1440, 900, BR, SIDE), 1440, 900, 13, 12.6)

# shot2: monthly report (document style)
upd = table(["Update", "Type", "n:Date"], [["Next.js 15.4 → 15.5", bd("Framework", "blue", True), "Jun 3"], ["Payment SDK pinned to 4.2.1", bd("Fix", "amber", True), "Jun 4"],
                                       ["17 npm dependencies", bd("Security", "red", True), "Jun 10"], ["Image CDN cache rules", bd("Speed", "green", True), "Jun 18"], ["Size guide page added", bd("Request", "violet", True), "Jun 21"]])
doc = f'''<div style="position:absolute;inset:0;background:#e9ecf1;display:flex;justify-content:center;padding:30px 0;overflow:hidden">
<div style="width:900px;background:#fff;border-radius:8px;box-shadow:0 20px 50px -20px #0f172a44;padding:44px 52px;display:flex;flex-direction:column;gap:20px">
<div style="display:flex;justify-content:space-between;align-items:flex-start"><div><div style="font:500 11px GeistMono,monospace;color:var(--brand);letter-spacing:.1em">MONTHLY CARE REPORT · JUNE 2026</div><div style="font-size:28px;font-weight:600;margin-top:8px">Willow &amp; Thread online store</div><div style="color:var(--muted);margin-top:4px">Prepared July 1 · plan: Growth care</div></div><div class="logo" style="width:46px;height:46px;font-size:15px">W&amp;T</div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">{"".join(f'<div style="background:#f7f9fc;border:1px solid var(--line);border-radius:12px;padding:14px"><small style="color:var(--muted)">{l}</small><div style="font-size:24px;font-weight:600;margin-top:4px">{v}</div></div>' for l,v in [("Uptime","99.97%"),("Avg. page load","1.4 s"),("Updates applied","23"),("Requests done","4")])}</div>
<div><b style="font-size:16px">Summary</b><p style="color:#334155;line-height:1.6;margin-top:6px;font-size:14px">A quiet, healthy month. One 14-minute checkout incident on June 4 was caused by an automatic update to the payment library; we rolled it back, pinned the version and added a Safari checkout test so it can't recur silently. Page speed improved 9% after new image caching rules.</p></div>
<div><b style="font-size:16px">What we changed</b><div style="border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-top:8px">{upd}</div></div>
<div><b style="font-size:16px">Recommended next</b><p style="color:#334155;line-height:1.6;margin-top:6px;font-size:14px">Abandoned-cart emails: 38% of checkouts started in June weren't finished. A 2-email sequence typically recovers a few percent of those. We can quote it as a small project.</p></div></div></div>'''
SHOT2 = page(doc + flag(), 1600, 780, BR)
SHOTS = [("status", SHOT1, 1600, 900, 0), ("monthly-report", SHOT2, 1600, 780, 0)]
