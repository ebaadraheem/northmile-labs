"""Small HTML component kit for demo screens and videos."""
import html as _h, json

E = _h.escape

def page(body, w, h, brand=("#0f766e", "#14b8a6", "#e6f6f4"), side=None, css="", script="", bg=None):
    b1, b2, bs = brand
    sidevars = ""
    if side:
        sidevars = f"--side:{side[0]};--sidefg:{side[1]};--sideon:{side[2]};"
    bgv = f"background:{bg};" if bg else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../kit/kit.css">
<style>:root{{--brand:{b1};--brand2:{b2};--brandsoft:{bs};{sidevars}}} body{{width:{w}px;height:{h}px;{bgv}}} {css}</style></head>
<body>{body}
<svg id="cursor" viewBox="0 0 24 24"><path d="M4 2.5 19 12l-6.6 1.4L9 20Z" fill="#111" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>
<div class="tapdot" id="tapdot"></div>
<script>{script}</script><script src="../../kit/timeline.js"></script></body></html>"""

def bd(text, tone="gray", nodot=False, attrs=""):
    return f'<span class="bd t-{tone}{" nodot" if nodot else ""}" {attrs}>{text}</span>'

def flag(text="DEMO DATA"):
    return f'<div class="demo-flag">{text}</div>'

def a(attrs):
    """attrs dict -> html attribute string (values json-encoded if list)."""
    if not attrs: return ""
    out = []
    for k, v in attrs.items():
        if isinstance(v, (list, dict)): v = json.dumps(v)
        out.append(f"{k}='{v}'" if isinstance(v, str) and '"' in v else f'{k}="{v}"')
    return " ".join(out)

# ───────── dashboard ─────────
def sidebar(initials, name, sub, nav, foot=None, light=False):
    items = []
    for n in nav:
        if isinstance(n, str) and n.startswith("#"):
            items.append(f'<div class="h">{n[1:]}</div>'); continue
        label, *rest = n if isinstance(n, (list, tuple)) else (n,)
        ct = rest[0] if rest else None
        on = len(rest) > 1 and rest[1] == "on"
        warn = len(rest) > 1 and rest[1] == "warn"
        cts = f'<span class="ct{" w" if warn else ""}">{ct}</span>' if ct not in (None, "") else ""
        items.append(f'<a class="{"on" if on else ""}">{label}{cts}</a>')
    footh = ""
    if foot:
        footh = f'<div class="sidefoot"><div class="live"><i></i>{foot[0]}</div><div style="opacity:.75;margin-top:4px">{foot[1]}</div></div>'
    return f'''<aside class="side{' light' if light else ''}"><div class="brandrow"><div class="logo">{initials}</div><div><b>{name}</b><small>{sub}</small></div></div>
<nav class="nav">{"".join(items)}</nav>{footh}</aside>'''

def topbar(title, sub, right=""):
    return f'<div class="top"><div><h1>{title}</h1><div class="sub">{sub}</div></div><div class="r">{right}</div></div>'

def kpis(items, cols=None):
    cells = []
    for k in items:
        label, value, foot = k[0], k[1], k[2]
        extra = k[3] if len(k) > 3 else ""
        cells.append(f'<div class="kpi"><div class="l">{label}</div><div class="v">{value}</div><div class="f">{foot}</div>{extra}</div>')
    return f'<div class="kpis" style="grid-template-columns:repeat({cols or len(items)},1fr)">{"".join(cells)}</div>'

def spark(points, color="var(--brand)"):
    pts = " ".join(f"{i*12} {34-p}" for i, p in enumerate(points))
    return f'<svg class="sp" viewBox="0 0 96 34"><polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/></svg>'

def card(title, body, right="", cls="", attrs=""):
    hd = f'<div class="hd"><b>{title}</b><div class="r">{right}</div></div>' if title else ""
    return f'<div class="card {cls}" {attrs}>{hd}{body}</div>'

def chips(labels, on=0):
    return "".join(f'<span class="chip{" on" if i == on else ""}">{l}</span>' for i, l in enumerate(labels))

def table(cols, rows, row_attrs=None):
    """cols: list of names; prefix 'n:' for numeric-aligned. rows: list of lists (html)."""
    th = "".join(f'<th class="{"n" if c.startswith("n:") else ""}">{c[2:] if c.startswith("n:") else c}</th>' for c in cols)
    trs = []
    for i, r in enumerate(rows):
        tds = "".join(f'<td class="{"n" if cols[j].startswith("n:") else ""}">{v}</td>' for j, v in enumerate(r))
        ra = row_attrs[i] if row_attrs and i < len(row_attrs) and row_attrs[i] else ""
        trs.append(f"<tr {ra}>{tds}</tr>")
    return f'<table><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table>'

def two(title, sub):
    return f'<div class="two"><b>{title}</b><small>{sub}</small></div>'

def rows(items):
    """items: (left_html, title, sub, right_html, attrs)"""
    out = []
    for it in items:
        left, title, sub, right = it[:4]
        at = it[4] if len(it) > 4 else ""
        out.append(f'<div class="row" {at}>{left}<div class="grow"><b>{title}</b><small>{sub}</small></div>{right}</div>')
    return f'<div class="rows">{"".join(out)}</div>'

def avatar(initials, color):
    return f'<span class="av" style="background:{color}">{initials}</span>'

def prog(pct, color=None, w="90px"):
    c = f"background:{color}" if color else ""
    return f'<div class="prog" style="width:{w}"><i style="width:{pct}%;{c}"></i></div>'

def kanban(columns, ncols=None):
    cols = []
    for title, dot, cards in columns:
        cs = "".join(cards)
        cols.append(f'<div class="kcol"><div class="kh"><span style="width:8px;height:8px;border-radius:50%;background:{dot};margin:0;display:inline-block"></span>{title}<span>{len(cards)}</span></div>{cs}</div>')
    return f'<div class="kan" style="grid-template-columns:repeat({ncols or len(columns)},1fr)">{"".join(cols)}</div>'

def kcard(title, sub, foot_left="", foot_right="", attrs="", cls=""):
    return f'<div class="kc {cls}" {attrs}><b>{title}</b><small>{sub}</small><div class="ft"><span>{foot_left}</span><span>{foot_right}</span></div></div>'

def calendar(days, start_offset=0, total=35, today=None, month_days=31, heads=("Mon","Tue","Wed","Thu","Fri","Sat","Sun")):
    """days: dict day_number -> list of (label, color, bg) events"""
    cells = [f'<div class="dh">{d}</div>' for d in heads]
    for i in range(total):
        dn = i - start_offset + 1
        mute = dn < 1 or dn > month_days
        shown = dn if not mute else (dn + 30 if dn < 1 else dn - month_days)
        evs = "".join(f'<div class="ev" style="color:{c};background:{bgc}">{l}</div>' for l, c, bgc in days.get(dn, [])) if not mute else ""
        cells.append(f'<div class="d{" mute" if mute else ""}{" today" if dn == today else ""}"><span class="n">{shown}</span>{evs}</div>')
    return f'<div class="cal" style="grid-template-rows:auto repeat({total//7},1fr)">{"".join(cells)}</div>'

def dashboard(side_html, main_html):
    return f'<div class="dash">{side_html}<main class="main">{main_html}</main></div>'

# ───────── phones ─────────
SIG = '<svg width="17" height="11" viewBox="0 0 17 11"><rect x="0" y="7" width="3" height="4" rx="1" fill="currentColor"/><rect x="4.6" y="5" width="3" height="6" rx="1" fill="currentColor"/><rect x="9.2" y="2.5" width="3" height="8.5" rx="1" fill="currentColor"/><rect x="13.8" y="0" width="3" height="11" rx="1" fill="currentColor"/></svg>'
def BAT(p=86):
    return f'<svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3.3" fill="none" stroke="currentColor" opacity=".45"/><rect x="2" y="2" width="{round(19*p/100,1)}" height="8" rx="2" fill="currentColor"/><rect x="23.5" y="4" width="1.6" height="4" rx=".8" fill="currentColor" opacity=".45"/></svg>'

def phone(screens_html, time="9:41", dark=False, battery=86, pid="", extra=""):
    return f'''<div class="phone" {f'id="{pid}"' if pid else ""}><div class="pscr{' dark' if dark else ''}"><div class="isl"></div>
<div class="sbar"><span>{time}</span><span style="display:flex;gap:6px;align-items:center">{SIG}{BAT(battery)}</span></div>
<div class="screens">{screens_html}</div>{extra}</div></div>'''

def screen(inner, attrs="", style=""):
    return f'<div class="screen" {attrs} style="{style}">{inner}</div>'

def ah(title, sub="", back=False, right=""):
    return f'<div class="ah">{"<span class=back>‹</span>" if back else ""}<div><b>{title}</b>{f"<small>{sub}</small>" if sub else ""}</div><div class="r">{right}</div></div>'

def pbody(inner, style=""):
    return f'<div class="pbody" style="{style}">{inner}</div>'

def tabbar(labels, on=0):
    return '<div class="tabbar">' + "".join(f'<span class="{"on" if i == on else ""}"><i></i>{l}</span>' for i, l in enumerate(labels)) + "</div>"

def img(w, h, grad, label="", radius=12, extra=""):
    lab = f'<span style="position:absolute;left:10px;bottom:8px;font-size:11px;color:#fff;font-weight:500;text-shadow:0 1px 3px #0006">{label}</span>' if label else ""
    return f'<div class="img" style="width:{w};height:{h};background:{grad};border-radius:{radius}px">{extra}{lab}</div>'

def scene(cols, gap=56):
    out = []
    for cap, ph in cols:
        c = f'<div class="pcap"><i></i>{cap}</div>' if cap else ""
        out.append(f'<div class="pcol">{c}{ph}</div>')
    return f'<div class="scene" style="gap:{gap}px">{"".join(out)}</div>'

# ───────── chat (timed) ─────────
def chat_events(events, bubble_in="in", bubble_out="out", compose_id="cmp", user_rate=0.045):
    """events: list of dicts {at, who:'a'|'u', html, raw?}. Returns (bubbles_html, compose_attrs).
    Agent messages get a typing indicator for 1s before; user messages are typed into the compose box."""
    out = []
    types = []
    for e in events:
        at = e["at"]
        if e.get("who") == "a":
            if not e.get("instant"):
                out.append(f'<div class="bub {bubble_in} typing" data-typing="{at-1.0}:{at}"><i></i><i></i><i></i></div>')
            out.append(f'<div class="bub {bubble_in}" data-in="{at}">{e["html"]}</div>')
        elif e.get("who") == "u":
            txt = e.get("raw") or _h.unescape(e["html"])
            if not e.get("instant"):
                dur = min(1.9, user_rate * len(txt))
                types.append((at - dur - 0.15, at - 0.15, txt))
            out.append(f'<div class="bub {bubble_out}" data-in="{at}">{e["html"]}</div>')
        else:
            out.append(e["html"])  # custom timed element (cards, chips) - must carry its own data-in
    return "".join(out), types

def compose_box(types, placeholder="Type a message…", fid="cmp"):
    """Only one typed message at a time is shown; we stack spans each with its own window."""
    spans = []
    for i, (a0, a1, txt) in enumerate(types):
        nxt = types[i + 1][0] if i + 1 < len(types) else 9999
        spans.append(f'<span data-type="{a0:.2f}:{a1:.2f}" data-clear="{a1+0.15:.2f}" data-text="{E(txt)}" data-ph="" data-in="{a0:.2f}" data-out="{a1+0.15:.2f}" data-anim="fade"></span>')
    ph = f'<span class="ph" data-cls=\'[]\'>{placeholder}</span>'
    # placeholder visible when no span is active: handled via swap on a wrapper
    windows = [[round(a0, 2), round(a1 + 0.15, 2)] for a0, a1, _ in types]
    swaps = []
    for a0, a1 in windows:
        swaps.append([a0, ""])
        swaps.append([a1, placeholder])
    return f'<div class="f"><span class="ph" data-swap=\'{json.dumps(swaps)}\'>{placeholder}</span>{"".join(spans)}</div>'

# ───────── higher-level helpers ─────────
def steps_html(steps):
    """steps: (title, sub, t_on, t_off)"""
    return "".join(f'<div class="st" data-cls=\'[[{a},"on"],[{b},"-on done"]]\'><span class="n">{i+1}</span><div><b>{t}</b>{s}</div></div>'
                   for i, (t, s, a, b) in enumerate(steps))

def flow(kicker, title, steps, right, right_w=400):
    return (f'<div class="flow" style="grid-template-columns:1fr {right_w}px"><div><div class="fk">{kicker}</div><h2>{title}</h2>'
            f'<div class="steps">{steps_html(steps)}</div></div><div style="display:flex;justify-content:center">{right}</div></div>')

def sms_header(initials, name, sub=""):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:5px;padding:8px 0 12px;border-bottom:1px solid var(--line);background:#f8f9fb">'
            f'<div class="logo" style="width:46px;height:46px;border-radius:50%;font-size:15px">{initials}</div><b style="font-size:14px">{name}</b>'
            f'{f"<small style=font-size:11.5px;color:var(--subtle)>{sub}</small>" if sub else ""}</div>')

def sms_phone(initials, name, events, time="9:41", pre="", extra="", static=False, ph="Text Message"):
    if static:
        body = pre + "".join(f'<div class="bub {"in" if e["who"]=="a" else "out blue"}">{e["html"]}</div>' for e in events)
        comp = f'<div class="f"><span class="ph">{ph}</span></div>'
    else:
        bubs, types = chat_events(events, "in", "out blue")
        body = pre + bubs
        comp = compose_box(types, ph)
    return phone(screen(f'{sms_header(initials, name)}<div class="msgs"><div class="inner">{body}</div></div><div class="compose">{comp}<div class="s">↑</div></div>'), time, extra=extra)

def widget(name, sub, events, initials="AI", ph="Type your message…", foot="AI assistant · a person can take over any time", static=False, extra_inner=""):
    if static:
        body = "".join(e["html"] if e.get("who") is None else f'<div class="bub {"in" if e["who"]=="a" else "out"}">{e["html"]}</div>' for e in events)
        comp = f'<div class="f"><span class="ph">{ph}</span></div>'
    else:
        body, types = chat_events(events, "in", "out")
        comp = compose_box(types, ph)
    return (f'<div class="widget"><div class="wh"><div class="a">{initials}</div><div><b>{name}</b><small><i></i>{sub}</small></div></div>'
            f'<div class="msgs"><div class="inner">{body}{extra_inner}</div></div><div class="compose">{comp}<div class="s">→</div></div><div class="wfoot">{foot}</div></div>')

def site(name, initials, nav, eyebrow, h1, lead, btn1, btn2, feats=(), art="", cta="Book online", sitebg="#fbfaf7", sitefg="#1f2a37", h1size=50, art_style="", hero_w=620):
    fe = "".join(f'<div class="feat"><b>{t}</b>{s}</div>' for t, s in feats)
    feats_html = f'<div class="feats" style="grid-template-columns:repeat({len(feats)},minmax(0,220px))">{fe}</div>' if feats else ""
    return (f'<div class="site" style="--sitebg:{sitebg};--sitefg:{sitefg}"><header><div class="wl"><i>{initials}</i>{name}</div><nav>{"".join(f"<span>{n}</span>" for n in nav)}</nav><span class="cta">{cta}</span></header>'
            f'<section class="hero" style="max-width:{hero_w}px"><span class="eyb">{eyebrow}</span><h1 style="font-size:{h1size}px">{h1}</h1><p class="lead">{lead}</p>'
            f'<div class="btns"><span style="background:var(--brand);color:#fff">{btn1}</span><span style="border:1px solid #00000022">{btn2}</span></div></section>'
            f'<div class="art" style="{art_style}">{art}</div>{feats_html}</div>')

def optchips(labels, at, pick=None, pick_at=None, ids="opt"):
    cs = []
    for i, l in enumerate(labels):
        cls = f' data-cls=\'[[{pick_at},"on"]]\'' if pick is not None and i == pick else ""
        cs.append(f'<div class="optchip" id="{ids}{i}"{cls}><span>{l}</span><span>›</span></div>')
    return {"who": None, "html": f'<div class="optchips" data-in="{at}">{"".join(cs)}</div>', "at": at}

def rcard(title, kvs, at=None, note=""):
    ins = f'data-in="{at}" data-anim="pop"' if at is not None else ""
    kv = "".join(f'<div class="kv"><span>{k}</span><b>{v}</b></div>' for k, v in kvs)
    nt = f'<p style="font-size:12.3px;color:var(--muted);margin-top:6px;line-height:1.45">{note}</p>' if note else ""
    return {"who": None, "html": f'<div class="rcard" {ins}><div class="rt"><span class="check" style="background:var(--brand)">✓</span>{title}</div>{kv}{nt}</div>', "at": at}

def ntoast(icon_bg, icon, title, sub, at, out=None):
    o = f' data-out="{out}"' if out else ""
    return f'<div class="ntoast" data-in="{at}" data-anim="pop"{o}><span class="av" style="background:{icon_bg};width:34px;height:34px;font-size:15px">{icon}</span><div><b>{title}</b><small>{sub}</small></div></div>'

def phone_flow(screens, time="9:41", extra="", dark=False):
    """screens: list of (inner_html, t_in). First screen t_in may be None (visible from start)."""
    out = []
    for i, (inner, t) in enumerate(screens):
        at = f'data-in="{t}" data-anim="slide"' if t is not None else ""
        out.append(f'<div class="screen" {at} style="z-index:{i+1}">{inner}</div>')
    return phone("".join(out), time, dark=dark, extra=extra)

def food(size, c1, c2, c3="#f6e7c8"):
    """simple top-down plate illustration"""
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:radial-gradient(circle at 50% 50%,{c3} 0 34%,#fff 35% 46%,#ece7df 47% 49%,transparent 50%),transparent;position:relative;flex-shrink:0">'
            f'<div style="position:absolute;inset:{size*0.2}px;border-radius:50%;background:radial-gradient(circle at 35% 35%,{c1},{c2})"></div>'
            f'<div style="position:absolute;left:{size*0.42}px;top:{size*0.3}px;width:{size*0.1}px;height:{size*0.1}px;border-radius:50%;background:#7aa35b"></div>'
            f'<div style="position:absolute;left:{size*0.56}px;top:{size*0.5}px;width:{size*0.08}px;height:{size*0.08}px;border-radius:50%;background:#7aa35b"></div></div>')

def linechart(vals, w=600, h=160, color="var(--brand)", fill=True, ymax=None, marks=()):
    m = ymax or max(vals) * 1.15
    n = len(vals)
    pts = [(i * w / (n - 1), h - v / m * h) for i, v in enumerate(vals)]
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f'<polygon points="0,{h} {d} {w},{h}" fill="{color}" opacity=".08"/>' if fill else ""
    mk = "".join(f'<circle cx="{pts[i][0]:.1f}" cy="{pts[i][1]:.1f}" r="4" fill="{c}"/>' for i, c in marks)
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" style="width:100%;height:100%;display:block">{area}<polyline points="{d}" fill="none" stroke="{color}" stroke-width="2" vector-effect="non-scaling-stroke"/>{mk}</svg>'

def gauge(value, label, color, size=120, count_at=None):
    r = 46; c = 2 * 3.14159 * r
    v = f'<span data-count="{count_at}:{count_at+1.6}:0:{value}:0">{value}</span>' if count_at is not None else str(value)
    dash = f'stroke-dasharray="{c*value/100:.1f} {c:.1f}"'
    return f'''<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="position:relative;width:{size}px;height:{size}px">
<svg viewBox="0 0 110 110" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="55" cy="55" r="{r}" fill="none" stroke="#eef1f5" stroke-width="9"/><circle cx="55" cy="55" r="{r}" fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round" {dash}/></svg>
<div style="position:absolute;inset:0;display:grid;place-items:center;font-size:{size*0.26:.0f}px;font-weight:600">{v}</div></div><small style="font-size:12.5px;color:var(--muted)">{label}</small></div>'''
