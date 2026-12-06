from kit import *
import json

BR = ("#4f46e5", "#818cf8", "#eef0fd")
SIDE = ("#111827", "#aab3c0", "#1f2937")
side = sidebar("FN", "Care plan", "Fieldnote Inspections app", ["#App health", ("Overview", "", "on"), ("Crashes", 2), ("Releases",), ("Devices &amp; OS",), "#Maintenance", ("Updates log",), ("Store reviews", 1), ("Requests",)], foot=("iOS + Android", "1,940 active inspectors"))

crash = [99.2, 99.3, 99.1, 99.4, 99.5, 99.4, 99.6, 99.5, 99.7, 99.6, 99.7, 99.8, 99.7, 99.8]
os_rows = [["iOS 26 (beta)", bd("Tested ✓", "green"), "Camera permission text updated", "Ready for launch"], ["iOS 25", bd("Supported", "green"), "62% of inspectors", "—"], ["iOS 24", bd("Supported", "green"), "14%", "—"],
           ["Android 17 (beta)", bd("Testing", "amber"), "Background upload change", "Fix in 3.8.2"], ["Android 16", bd("Supported", "green"), "17%", "—"], ["Android 13–15", bd("Supported", "green"), "7%", "—"]]
def main_html():
    k = kpis([("Crash-free users", "99.8%", "Up from 98.1% in January", spark([12, 14, 17, 20, 22, 25, 27, 29])), ("Store rating", "4.7 ★", "iOS 4.8 · Android 4.6"), ("Last release", "3.8.1", "May 28 · both stores"), ("Open crash issues", "2", "Both low impact")])
    chart = card("Crash-free users · last 14 weeks", f'<div style="flex:1;min-height:0;padding:16px 18px 8px">{linechart([c-98.6 for c in crash], 600, 160, "var(--brand)", True, 1.4)}</div><div class="cfoot">Goal 99.5%+ · alerts if any release drops below 99%</div>')
    rel = card("Release history", rows([(bd("3.8.1", "brand", True), "Offline photo queue fix", "May 28 · iOS + Android · 0 new crashes", bd("Live", "green")),
                                        (bd("3.8.0", "gray", True), "New PDF report layout (client request)", "May 6 · staged rollout 10% → 100%", bd("Live", "green")),
                                        (bd("3.7.4", "gray", True), "Android 16 camera crash fix", "Apr 15 · hotfix within 24 h of report", bd("Live", "green"))]))
    return topbar("App health", "Fieldnote Inspections · React Native · maintained since January", '<span class="btn">Crash report</span><span class="btn p">Request a change</span>') + k + \
        f'<div class="cols" style="grid-template-columns:1fr 1fr"><div class="stack">{chart}{rel}</div>{card("OS &amp; device readiness", table(["Platform","Status","Notes","Action"], os_rows), "", "grow")}</div>'
SHOT1 = page(dashboard(side, main_html()) + flag(), 1600, 700, BR, SIDE)

# video + shot2: release pipeline 3.8.2
STAGES = [("Build", "Version 3.8.2 · Android background upload fix", "8 min"), ("Automated tests", "214 tests · iOS + Android simulators", "6 min"), ("Device testing", "8 real devices incl. Android 17 beta", "40 min"),
          ("Beta testers", "12 inspectors · 2 days", "Feedback: 0 issues"), ("Store review", "App Store + Google Play", "Approved"), ("Staged rollout", "10% → 50% → 100%", "Crash-free 99.8%")]
def pipeline(t=None):
    rows_ = []
    for i, (n, sub, meta) in enumerate(STAGES):
        if t is None:
            icon = '<span class="check">✓</span>'; status = bd("Done", "green")
            mt = meta
        else:
            a = t + i * 1.4
            icon = f'<span data-swap=\'[[{a},"<span class=\\"check\\" style=\\"background:#4f46e5\\">…</span>"],[{a+1.2},"<span class=\\"check\\">✓</span>"]]\'><span class="check" style="background:#cbd5e1">{i+1}</span></span>'
            status = f'<span data-swap=\'[[{a},{json.dumps(bd("Running","blue"))}],[{a+1.2},{json.dumps(bd("Done","green"))}]]\'>{bd("Waiting","gray")}</span>'
            mt = f'<span data-swap=\'[[{a+1.2},"{meta}"]]\'>—</span>'
        rows_.append(f'<div class="row" style="padding:14px 0">{icon}<div class="grow"><b>{n}</b><small>{sub}</small></div><span class="mono" style="font-size:12.5px;color:var(--muted);width:150px;text-align:right">{mt}</span><span style="width:110px;text-align:right">{status}</span></div>')
    return f'<div class="rows">{"".join(rows_)}</div>'
def rel_page(t=None):
    roll = f'<span data-count="{t+7.4}:{t+8.6}:0:100:0" data-suf="%">0%</span>' if t is not None else "100%"
    side_cards = f'''<div class="stack">{card("Rollout", f'<div class="pad"><div style="font-size:34px;font-weight:600">{roll}</div><small style="color:var(--muted)">of users on 3.8.2</small>{prog(100, None, "100%") if t is None else ""}<div class="kv"><span>Crash-free (3.8.2)</span><b style="color:#15803d">99.8%</b></div><div class="kv"><span>Halt automatically if</span><b>below 99%</b></div></div>')}
{card("Release notes (stores)", '<div class="pad" style="font-size:13.5px;line-height:1.55;color:#334155">• Photos keep uploading in the background on Android 17<br>• Faster report export on older phones<br>• Small fixes and improvements</div>')}</div>'''
    return topbar("Release 3.8.2", "Android 17 readiness fix · planned in monthly maintenance", '<span class="btn">Changelog</span>') + f'<div class="cols" style="grid-template-columns:1.5fr 1fr">{card("Release pipeline", pipeline(t), "", "grow")}{side_cards}</div>'
SHOT2 = page(dashboard(side, rel_page()) + flag(), 1600, 640, BR, SIDE)
VIDEO = (page(dashboard(side, rel_page(0.5)) + ntoast("#16a34a", "✓", "3.8.2 live for everyone", "Both stores · crash-free 99.8% · client notified", 9.4, 13) + flag("DEMO"), 1440, 810, BR, SIDE), 1440, 810, 11.5, 11)
SHOTS = [("app-health", SHOT1, 1600, 700, 0), ("release-pipeline", SHOT2, 1600, 640, 0)]
