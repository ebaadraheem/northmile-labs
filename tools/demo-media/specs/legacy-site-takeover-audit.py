from kit import *
import json

BR = ("#0369a1", "#38bdf8", "#e0f2fe")
SIDE = ("#0b1a2a", "#a7bccf", "#132b44")
side = sidebar("CK", "Takeover audit", "Coastal Kayak Tours", ["#Audit", ("Overview", "", "on"), ("Security", 4, "warn"), ("Speed", 3), ("SEO", 5), ("Accessibility", 6), "#Plan", ("Fix plan",), ("Monthly care",)], foot=("Audit week", "Read-only access · no changes yet"))

FINDINGS = [
    ("critical", "red", "Security", "WordPress core 4 major versions behind", "Known vulnerabilities; site last updated 2023"),
    ("critical", "red", "Security", "3 plugins abandoned by their authors", "Booking form plugin has a public exploit"),
    ("high", "amber", "Backups", "No off-site backups found", "Only host snapshots, kept 3 days"),
    ("high", "amber", "Speed", "Homepage 6.8 MB, 11 s on mobile 4G", "Uncompressed hero video and 40 images"),
    ("medium", "blue", "SEO", "No sitemap; 23 broken links", "Old tour pages return 404"),
    ("medium", "blue", "Accessibility", "Low contrast + missing alt text", "Fails WCAG AA on 14 pages"),
    ("low", "gray", "Email", "Contact form sends from the server", "Often lands in spam"),
]
def findings_table(t=None):
    rs, at = [], []
    for i, (sev, tone, area, title, sub) in enumerate(FINDINGS):
        rs.append([bd(sev.capitalize(), tone), area, two(title, sub), bd("Fix in week 1" if sev == "critical" else "Fix in plan", "gray", True)])
        at.append(f'data-in="{t + 0.5 + i*0.55:.2f}"' if t is not None else "")
    return table(["Severity", "Area", "Finding", "Plan"], rs, at)

def main_html(t=None):
    g = lambda v, l, c, k: gauge(v, l, c, 120, (t + 0.4 + k*0.3) if t is not None else None)
    scores = card("Scores", f'<div class="pad" style="flex-direction:row;justify-content:space-around;padding:18px">{g(34,"Security","#dc2626",0)}{g(41,"Speed (mobile)","#d97706",1)}{g(58,"SEO","#d97706",2)}{g(62,"Accessibility","#d97706",3)}</div>')
    scan = ""
    if t is not None:
        steps = ["Inventory plugins &amp; versions", "Check known vulnerabilities", "Test backups &amp; restore", "Measure page speed", "Crawl links &amp; SEO", "Accessibility checks"]
        scan = card("Scan", rows([(f'<span data-swap=\'[[{t+0.5+i*0.65:.2f},"<span class=\\"check\\">✓</span>"]]\'><span class="check" style="background:#cbd5e1">·</span></span>', s, "", "") for i, s in enumerate(steps)]))
    summ = card("In plain English", '<div class="pad" style="font-size:13.5px;line-height:1.6;color:#334155"><p>The site works, but it is <b>out of date and exposed</b>. The booking form uses a plugin with a known security hole, there are no real backups, and the homepage is too heavy for phones. None of this is unusual for a site left alone for 2 years, and all of it is fixable in about two weeks.</p></div>')
    return topbar("Audit overview", "coastalkayaktours.example · WordPress · audited June 2–6", '<span class="btn">Download PDF</span><span class="btn p">Approve fix plan</span>') + \
        f'<div class="cols" style="grid-template-columns:1.5fr 1fr"><div class="stack">{scores}{card("Findings", findings_table(t), "7 issues", "grow")}</div><div class="stack">{scan if t is not None else summ}{card("Fix plan · 2 weeks", rows([("<b>1</b>", "Week 1: security", "Back up, update core + plugins, replace booking plugin", bd("Fixed fee", "gray", True)), ("<b>2</b>", "Week 2: speed + SEO", "Compress media, sitemap, redirects for old tours", bd("Fixed fee", "gray", True)), ("<b>3</b>", "Then: monthly care", "Updates, backups, monitoring, small changes", bd("Monthly", "brand", True))]), "", "grow")}</div></div>'
SHOT1 = page(dashboard(side, main_html()) + flag(), 1600, 900, BR, SIDE)
VIDEO = (page(dashboard(side, main_html(0.3)) + flag("DEMO"), 1440, 900, BR, SIDE), 1440, 900, 7, 6.7)

# shot2: before / after
def metric(label, before, after, good=True):
    return f'<div style="display:grid;grid-template-columns:1.2fr 1fr 1fr;padding:11px 18px;border-bottom:1px solid #eef1f5;font-size:14px;align-items:center"><span style="color:var(--muted)">{label}</span><span style="color:#b91c1c;font-weight:500">{before}</span><span style="color:#15803d;font-weight:600">{after}</span></div>'
ba = card("Before → after the fix plan", '<div style="display:grid;grid-template-columns:1.2fr 1fr 1fr;padding:10px 18px;background:#fafbfd;border-bottom:1px solid var(--line);font-size:12px;color:var(--subtle)"><span>Metric</span><span>June 2 (before)</span><span>June 20 (after)</span></div>' +
          metric("Mobile load time (4G)", "11.0 s", "2.1 s") + metric("Homepage weight", "6.8 MB", "1.1 MB") + metric("Known vulnerabilities", "9", "0") + metric("Off-site backups", "None", "Daily, 30 days") +
          metric("Broken links", "23", "0") + metric("Accessibility issues (AA)", "41", "3 (content edits pending)") + metric("Security score", "34", "92"), "", "grow")
gauges = card("Scores now", f'<div class="pad" style="flex-direction:row;justify-content:space-around;padding:18px">{gauge(92,"Security","#16a34a",110)}{gauge(88,"Speed","#16a34a",110)}{gauge(91,"SEO","#16a34a",110)}{gauge(86,"Accessibility","#16a34a",110)}</div>')
log = card("Change log", rows([("<b>Jun 9</b>", "Full off-site backup + restore test", "Before touching anything", bd("Done", "green")), ("<b>Jun 9</b>", "WordPress core + 14 plugins updated", "On a staging copy first, then live", bd("Done", "green")),
                                 ("<b>Jun 10</b>", "Booking plugin replaced", "Same form, maintained plugin, bookings tested", bd("Done", "green")), ("<b>Jun 16</b>", "Images + video compressed", "Hero video → poster image on mobile", bd("Done", "green")),
                                 ("<b>Jun 18</b>", "Sitemap + 23 redirects", "Old tour URLs now point to current tours", bd("Done", "green"))]), "", "grow")
side2 = sidebar("CK", "Care plan", "Coastal Kayak Tours", ["#Audit", ("Overview",), ("Security",), ("Speed",), ("SEO",), ("Accessibility",), "#Plan", ("Results", "", "on"), ("Monthly care",)], foot=("Fix plan complete", "Monthly care starts July 1"))
SHOT2 = page(dashboard(side2, topbar("Results", "Coastal Kayak Tours · fix plan completed June 20", '<span class="btn p">Start monthly care</span>') + f'<div class="cols" style="grid-template-columns:1.1fr 1fr"><div class="stack">{gauges}{ba}</div>{log}</div>') + flag(), 1600, 640, BR, SIDE)
SHOTS = [("audit-overview", SHOT1, 1600, 900, 0), ("before-after", SHOT2, 1600, 640, 0)]
