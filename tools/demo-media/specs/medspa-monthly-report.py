from kit import *

BR = ("#9d5c7a", "#d29bb4", "#f8edf2")

side = sidebar("LS", "Lumen Skin Studio", "Social reports", ["#Reports", ("May 2026", "", "on"), ("April 2026",), ("March 2026",), "#Content", ("Calendar",), ("Design board",), ("Inbox", 2)], light=True)

def bar_chart(vals, labels, t0=None, hi=(), maxv=None):
    m = maxv or max(vals)
    cols = []
    for i, (v, l) in enumerate(zip(vals, labels)):
        anim = f'data-in="{t0 + i*0.06:.2f}"' if t0 is not None else ""
        col = "var(--brand)" if i in hi else "#e9d3de"
        cols.append(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:5px"><div {anim} style="width:100%;height:{v/m*86:.0f}%;border-radius:5px 5px 0 0;background:{col}"></div><small style="font-size:10.5px;color:var(--subtle)">{l}</small></div>')
    return '<div style="display:flex;gap:6px;align-items:stretch;flex:1;min-height:0;padding:14px 16px 10px">' + "".join(cols) + '</div>'

reach = [3.1, 2.8, 4.2, 3.6, 5.8, 6.4, 4.9, 3.9, 4.1, 7.2, 8.8, 6.1, 5.2, 4.7, 4.9, 5.5, 9.6, 12.4, 8.1, 6.3, 5.9, 6.6, 7.0, 6.2, 8.9, 10.8, 7.7, 6.9, 7.4, 8.2, 9.1]
def post_tile(bg, title, sub, metric):
    return f'<div style="display:flex;gap:12px;align-items:center;padding:10px 16px;border-bottom:1px solid #eef1f5"><div style="width:58px;height:58px;border-radius:10px;background:{bg};display:grid;place-items:center;color:#fff;font-size:11px;font-weight:600;text-align:center;padding:4px;flex-shrink:0">{title}</div><div style="flex:1">{two(sub, metric)}</div></div>'

def report(t=None):
    cnt = (lambda a, f, to, dec=0, pre="", suf="": f'<span data-count="{a}:{a+1.4}:{f}:{to}:{dec}" data-pre="{pre}" data-suf="{suf}">{pre}{to:,.{dec}f}{suf}</span>') if t is not None else (lambda a, f, to, dec=0, pre="", suf="": f"{pre}{to:,.{dec}f}{suf}")
    T = t or 0
    k = kpis([("Accounts reached", cnt(T+0.3, 0, 48210), '<span class="up" style="color:#15803d;font-weight:500">↑ 38%</span> vs. April'),
              ("Engagement rate", cnt(T+0.3, 0, 6.4, 1, "", "%"), "Industry typical: 2–4%"),
              ("Profile → website clicks", cnt(T+0.3, 0, 612), "Booking page is #1 link"),
              ("Consult enquiries from social", cnt(T+0.3, 0, 34), "22 by DM · 12 via booking link")])
    chart = card("Daily reach · May", bar_chart(reach, [str(i+1) if i % 3 == 0 else "" for i in range(31)], T+1.2 if t is not None else None, (9, 10, 16, 17, 24, 25)), '<span style="color:var(--muted);font-weight:400">Peaks = Reels</span>', "grow")
    top = card("Top posts", post_tile("linear-gradient(135deg,#9d5c7a,#d29bb4)", "Before / after", "Reel · Hydrafacial results", "12.4k reach · 311 saves") +
               post_tile("linear-gradient(135deg,#6b7f73,#a9bdb0)", "SPF myths", "Carousel · 5 SPF myths", "8.8k reach · 402 shares") +
               post_tile("linear-gradient(135deg,#b08968,#ddb892)", "Meet Dr. Ito", "Reel · Meet the team", "7.7k reach · 96 comments") +
               post_tile("linear-gradient(135deg,#475569,#94a3b8)", "Summer offer", "Post · Summer skin package", "5.1k reach · 41 DMs"), "", "")
    recs = card("What we'll do in June", f'''<div class="pad" {f'data-in="{T+3.4}"' if t is not None else ""}>
<div class="row" style="padding:4px 0;border:0"><span class="check" style="background:var(--brand)">1</span><div class="grow"><b>Two more before/after Reels</b><small>They drove 41% of May's reach</small></div></div>
<div class="row" style="padding:4px 0;border:0"><span class="check" style="background:var(--brand)">2</span><div class="grow"><b>Pin the booking link in Stories</b><small>DMs asking “how do I book?” rose to 19</small></div></div>
<div class="row" style="padding:4px 0;border:0"><span class="check" style="background:var(--brand)">3</span><div class="grow"><b>Pause Thursday static posts</b><small>Lowest engagement day, 2.1%</small></div></div></div>''')
    return topbar("May 2026 report", "Instagram + Facebook · prepared June 2 for Lumen Skin Studio", '<span class="btn">Share link</span><span class="btn p">Download PDF</span>') + k + \
        f'<div class="cols" style="grid-template-columns:1.4fr 1fr">{chart}<div class="stack">{top}{recs}</div></div>'
SHOT1 = page(dashboard(side, report()) + flag(), 1600, 900, BR)
VIDEO = (page(dashboard(side, report(0.2)) + flag("DEMO"), 1440, 900, BR), 1440, 900, 6.5, 6.2)

# shot2: design board of a carousel
def slide(i, bg, title, body, fg="#fff"):
    return f'''<div style="width:268px;height:268px;border-radius:14px;background:{bg};color:{fg};padding:26px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 20px 40px -20px #0004;flex-shrink:0">
<div style="font:500 11px GeistMono,monospace;letter-spacing:.1em;opacity:.8">LUMEN SKIN STUDIO · {i}/5</div><div><div style="font-size:23px;font-weight:600;line-height:1.15;letter-spacing:-.01em">{title}</div><div style="font-size:14px;line-height:1.5;opacity:.9;margin-top:10px">{body}</div></div>
<div style="font-size:12px;opacity:.8">Swipe →</div></div>'''
slides = [slide(1, "linear-gradient(160deg,#9d5c7a,#c98aa6)", "5 SPF myths we hear every week", "Save this before summer ☀️"),
          slide(2, "#f8edf2", "Myth 1: “I don't need SPF indoors”", "UVA passes through windows. If you sit by one, wear it.", "#4a2a3a"),
          slide(3, "#f8edf2", "Myth 2: “Makeup with SPF is enough”", "You'd need 7× the usual amount to get the label SPF.", "#4a2a3a"),
          slide(4, "#f8edf2", "Myth 3: “Dark skin doesn't burn”", "It can, and UV still causes pigmentation and ageing.", "#4a2a3a"),
          slide(5, "linear-gradient(160deg,#6b4458,#9d5c7a)", "Not sure what your skin needs?", "Book a free 15-min skin consult. Link in bio.")]
board = f'''<div style="position:absolute;inset:0;background:#efeef0;padding:36px 44px;display:flex;flex-direction:column;gap:22px">
<div style="display:flex;align-items:center;gap:12px"><div><b style="font-size:21px">Design board · June</b><div style="color:var(--muted);font-size:13px;margin-top:2px">Carousel “5 SPF myths” · brand kit applied · ready for approval</div></div><span class="btn" style="margin-left:auto">Comment</span><span class="btn p">Send for approval</span></div>
<div style="display:flex;gap:18px;overflow:hidden">{"".join(slides[:5])}</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px">
{card("Caption", '<div class="pad" style="font-size:13px;line-height:1.5;color:#334155">Five SPF myths we hear in the treatment room every week. Which one surprised you? 👇 Free skin consults: link in bio.</div>')}
{card("Brand kit", '<div class="pad"><div style="display:flex;gap:8px">' + "".join(f'<span style="width:30px;height:30px;border-radius:8px;background:{c}"></span>' for c in ["#9d5c7a","#c98aa6","#f8edf2","#6b4458","#4a2a3a"]) + '</div><small style="color:var(--subtle)">Geist headings · soft rose palette</small></div>')}
{card("Schedule", '<div class="pad"><div class="kv"><span>Instagram</span><b>Tue 7:30 PM</b></div><div class="kv"><span>Facebook</span><b>Tue 7:30 PM</b></div></div>')}
{card("Checks", '<div class="pad"><div class="kv"><span>Medical claims reviewed</span><b style="color:#15803d">✓ Dr. Ito</b></div><div class="kv"><span>Alt text</span><b style="color:#15803d">✓ Added</b></div></div>')}</div></div>'''
SHOT2 = page(board + flag(), 1600, 590, BR)
SHOTS = [("monthly-report", SHOT1, 1600, 900, 0), ("design-board", SHOT2, 1600, 590, 0)]
