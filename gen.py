"""Generates the animated SVGs for the HananProjects profile README.

Pure SVG + CSS keyframes (no JS, no external fonts) so GitHub's image proxy renders them.
Run: python gen.py  -> writes ./assets/*.svg
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

BG = "#0a0e16"
PANEL = "#0e1524"
LINE = "#1e293b"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
DIM = "#64748b"
SKY = "#38bdf8"
MINT = "#34d399"
AMBER = "#fbbf24"
ROSE = "#fb7185"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', 'Cascadia Code', Consolas, Menlo, monospace"

BASE_CSS = """
.sans{font-family:%(sans)s}
.mono{font-family:%(mono)s}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
""" % {"sans": SANS, "mono": MONO}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, w, h, body, css, title):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n'
        f"<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n"
    )
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name, len(svg) // 1024, "KB")


def defs_common(w, h, uid):
    return f"""
<defs>
  <pattern id="grid{uid}" width="36" height="36" patternUnits="userSpaceOnUse">
    <path d="M36 0H0V36" fill="none" stroke="#ffffff" stroke-opacity="0.04" stroke-width="1"/>
  </pattern>
  <radialGradient id="glow{uid}" cx="0.85" cy="0.1" r="0.7">
    <stop offset="0" stop-color="{SKY}" stop-opacity="0.18"/>
    <stop offset="1" stop-color="{SKY}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="edge{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{SKY}" stop-opacity="0.55"/>
    <stop offset="0.45" stop-color="{LINE}" stop-opacity="1"/>
    <stop offset="1" stop-color="{LINE}" stop-opacity="1"/>
  </linearGradient>
  <filter id="blur{uid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
  <clipPath id="clip{uid}"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#clip{uid})">
  <rect width="{w}" height="{h}" fill="{BG}"/>
  <rect width="{w}" height="{h}" fill="url(#grid{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
"""


def frame_end(w, h, uid):
    return f'</g>\n<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="17.5" fill="none" stroke="url(#edge{uid})" stroke-width="1.5"/>'


# ---------------------------------------------------------------- HERO
def hero():
    W, H = 1200, 470
    uid = "h"
    css = []
    body = [defs_common(W, H, uid)]

    # Wave arcs drifting behind the call card (nod to OriginKit wave-arcs)
    arcs = []
    for i in range(9):
        y0 = 90 + i * 34
        amp = 26 + i * 3
        d = f"M560 {y0} C 720 {y0-amp}, 860 {y0+amp}, 1000 {y0} S 1180 {y0-amp*0.6}, 1260 {y0}"
        dur = 7 + i * 0.9
        arcs.append(
            f'<path class="arc a{i}" d="{d}" fill="none" stroke="{SKY}" stroke-opacity="{0.05+0.025*(i%4):.3f}" stroke-width="1.2"/>'
        )
        css.append(f".a{i}{{animation:drift {dur:.1f}s ease-in-out {-i*0.7:.1f}s infinite alternate}}")
    css.append("@keyframes drift{from{transform:translateY(-10px)}to{transform:translateY(12px)}}")
    body.append('<g filter="none">' + "".join(arcs) + "</g>")

    # Left column text
    body.append(f"""
<g class="sans">
  <text x="64" y="104" class="mono kick" font-size="15" letter-spacing="3.2" fill="{SKY}">SOFTWARE ENGINEER · AI · CLOUD</text>
  <text x="62" y="176" font-size="64" font-weight="700" fill="{TEXT}" letter-spacing="-1.5" class="rise r1">Hanan Hussain</text>
  <text x="64" y="236" font-size="30" font-weight="600" fill="{MUTED}" class="rise r2">I build AI systems that</text>
  <text x="64" y="276" font-size="30" font-weight="600" fill="{SKY}" class="rise r3">answer real phone calls.</text>
  <text x="64" y="330" font-size="17" fill="{DIM}" class="rise r4">Production voice agents, LLM systems and cloud backends,</text>
  <text x="64" y="354" font-size="17" fill="{DIM}" class="rise r4">shipped for real businesses and running every day.</text>
  <g class="rise r5">
    <rect x="64" y="384" width="318" height="34" rx="17" fill="{MINT}" fill-opacity="0.08" stroke="{MINT}" stroke-opacity="0.35"/>
    <circle cx="86" cy="401" r="5" fill="{MINT}" class="ping"/>
    <circle cx="86" cy="401" r="5" fill="{MINT}"/>
    <text x="100" y="406" class="mono" font-size="13.5" fill="{MINT}">open to SWE roles · Calgary or remote</text>
  </g>
</g>""")
    css.append(".rise{opacity:0;animation:rise .9s cubic-bezier(.2,.7,.2,1) forwards}")
    for i, d in enumerate([0.15, 0.3, 0.45, 0.6, 0.8], 1):
        css.append(f".r{i}{{animation-delay:{d}s}}")
    css.append("@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}")
    css.append(".kick{opacity:0;animation:fade .8s ease forwards}@keyframes fade{to{opacity:1}}")
    css.append(".ping{transform-box:fill-box;transform-origin:center;animation:ping 2s cubic-bezier(0,0,.2,1) infinite}"
               "@keyframes ping{0%{transform:scale(1);opacity:.7}80%,100%{transform:scale(3.2);opacity:0}}")

    # Call card
    cx, cy, cw, ch = 690, 46, 450, 378
    body.append(f"""
<g class="card">
  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{PANEL}" fill-opacity="0.92" stroke="{LINE}"/>
  <rect x="{cx}" y="{cy}" width="{cw}" height="44" rx="16" fill="#111a2c"/>
  <rect x="{cx}" y="{cy+28}" width="{cw}" height="16" fill="#111a2c"/>
  <line x1="{cx}" y1="{cy+44}" x2="{cx+cw}" y2="{cy+44}" stroke="{LINE}"/>
  <circle cx="{cx+22}" cy="{cy+22}" r="5" fill="{ROSE}" class="rec"/>
  <text x="{cx+36}" y="{cy+27}" class="mono" font-size="12.5" fill="{TEXT}" letter-spacing="1.5">LIVE CALL</text>
  <text x="{cx+120}" y="{cy+27}" class="mono" font-size="12.5" fill="{DIM}">main line · 7 clubs</text>
  <text x="{cx+cw-20}" y="{cy+27}" class="mono" font-size="12.5" fill="{DIM}" text-anchor="end">voice-agent</text>
</g>""")
    css.append(".rec{animation:blink 1.4s steps(2,jump-none) infinite}@keyframes blink{50%{opacity:.25}}")

    # Waveform bars
    random.seed(7)
    bars = []
    n = 46
    bx0 = cx + 24
    gap = (cw - 48) / n
    for i in range(n):
        t = i / (n - 1)
        env = math.sin(math.pi * t) ** 0.8
        h = 8 + env * (18 + 30 * abs(math.sin(i * 0.61) + 0.4 * math.cos(i * 1.7)))
        x = bx0 + i * gap
        dur = 0.7 + random.random() * 0.9
        delay = -random.random() * 2
        bars.append(
            f'<rect x="{x:.1f}" y="{cy+84-h/2:.1f}" width="{gap*0.55:.1f}" height="{h:.1f}" rx="2" '
            f'fill="url(#wavefill)" style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s" class="bar"/>'
        )
    body.append(f"""
<defs><linearGradient id="wavefill" x1="0" x2="1"><stop offset="0" stop-color="{SKY}" stop-opacity=".25"/>
<stop offset=".5" stop-color="{SKY}"/><stop offset="1" stop-color="{MINT}" stop-opacity=".5"/></linearGradient></defs>
<g>{''.join(bars)}</g>""")
    css.append(".bar{transform-box:fill-box;transform-origin:center;animation:eq 1s ease-in-out infinite alternate}"
               "@keyframes eq{0%{transform:scaleY(.25)}100%{transform:scaleY(1)}}")

    # Transcript (14s loop). Each line: wipe-reveal like typing.
    CYCLE = 14
    lines = [
        # (who, text, start%, y, kind)
        ("CALLER", "Hey, what time is spin class tomorrow?", 4, 196, "caller"),
        ("TOOL", "→ get_class_schedule(club=\"south\", day=\"tue\")", 22, 234, "tool"),
        ("AGENT", "Spin is at 6:15 a.m. and 5:30 p.m. Want", 34, 278, "agent"),
        ("", "me to text you the 5:30 details?", 41, 302, "agent2"),
        ("CALLER", "Yes please.", 56, 352, "caller"),
        ("OK", "✓ handled end to end · human fallback armed", 68, 398, "ok"),
    ]
    tl = []
    for idx, (who, text, start, y, kind) in enumerate(lines):
        x = cx + 24
        color = {"caller": TEXT, "tool": SKY, "agent": TEXT, "agent2": TEXT, "ok": MINT}[kind]
        size = 17 if kind in ("caller", "agent", "agent2") else 13.5
        font = "sans" if kind in ("caller", "agent", "agent2") else "mono"
        label = ""
        if who in ("CALLER", "AGENT"):
            lc = MUTED if who == "CALLER" else SKY
            label = f'<text x="{x}" y="{y-20}" class="mono" font-size="10.5" letter-spacing="1.6" fill="{lc}">{who}</text>'
        if kind == "agent":
            tl.append(f'<rect x="{x-12}" y="{y-36}" width="{cw-24}" height="76" rx="10" fill="{SKY}" fill-opacity="0.06" stroke="{SKY}" stroke-opacity="0.18" class="ln l{idx}"/>')
        if kind == "ok":
            tl.append(f'<rect x="{x-12}" y="{y-22}" width="{cw-24}" height="34" rx="8" fill="{MINT}" fill-opacity="0.07" stroke="{MINT}" stroke-opacity="0.3" class="ln l{idx}"/>')
        tl.append(f'<g class="ln l{idx}">{label}<text x="{x}" y="{y}" class="{font}" font-size="{size}" fill="{color}">{esc(text)}</text></g>')
        # typing wipe: a panel-coloured cover that slides off to the right
        chars = len(text)
        tw = chars * (8.2 if font == "mono" else 8.9) + 10
        bg = PANEL
        if kind in ("agent", "agent2"):
            bg = "#0f1b2c"
        if kind == "ok":
            bg = "#0e1c22"
        tl.append(
            f'<svg x="{x-2}" y="{y-19}" width="{cw-40}" height="26" overflow="hidden" class="ln l{idx}">'
            f'<rect x="0" y="0" width="{cw}" height="26" fill="{bg}" class="wipe w{idx}"/></svg>'
        )
        type_dur = max(0.4, chars * 0.035)
        s = start / 100 * CYCLE
        p0 = start
        p1 = start + 3
        css.append(
            f".l{idx}{{opacity:0;animation:ln{idx} {CYCLE}s linear infinite}}"
            f"@keyframes ln{idx}{{0%,{p0}%{{opacity:0}}{p1}%,93%{{opacity:1}}98%,100%{{opacity:0}}}}"
        )
        e0 = start
        e1 = start + type_dur / CYCLE * 100
        css.append(
            f".w{idx}{{animation:w{idx} {CYCLE}s steps({max(4, chars//2)}) infinite}}"
            f"@keyframes w{idx}{{0%,{e0:.2f}%{{transform:translateX(0px)}}{e1:.2f}%{{transform:translateX({tw+20:.0f}px)}}{e1+0.05:.2f}%,100%{{transform:translateX(900px)}}}}"
        )
    body.append("".join(tl))

    body.append(frame_end(W, H, uid))
    write("hero.svg", W, H, "".join(body), "".join(css),
          "Hanan Hussain, software engineer: I build AI systems that answer real phone calls")


# ---------------------------------------------------------------- PROOF TILES
def proof():
    W, H = 1200, 356
    uid = "p"
    css = []
    body = [defs_common(W, H, uid)]
    body.append(f'<text x="40" y="50" class="mono" font-size="13" letter-spacing="3" fill="{SKY}">PROOF, NOT LOGOS</text>')
    body.append(f'<text x="{W-40}" y="50" class="mono" font-size="12.5" fill="{DIM}" text-anchor="end">real numbers from production systems and the repos</text>')
    tiles = [
        ("7", "gym locations answered by one", "AI phone line I built and run", "voice agent · production"),
        ("5¢→2¢", "cost per call after prompt", "caching, from per-turn metrics", "latency + cost as metrics"),
        ("~250ns", "p50 order-to-match in a", "lock-free C++20 matching engine", "LOBEngine · TSan clean"),
        ("<2s", "offline ASL ↔ English on a", "Raspberry Pi 5, no internet", "capstone · team of 4"),
        ("$97K", "undercount found in a client's", "spreadsheet while verifying my tool", "bookkeeping · to the penny"),
        ("5", "cloud certifications:", "AWS ×2, Azure, Google Cloud, GitHub", "AWS · Azure · GCP"),
    ]
    tw, th = 361, 122
    for i, (big, l1, l2, tag) in enumerate(tiles):
        col, row = i % 3, i // 3
        x = 40 + col * (tw + 18)
        y = 72 + row * (th + 16)
        accent = [SKY, MINT, AMBER, SKY, ROSE, MINT][i]
        body.append(f"""
<g class="tile t{i}">
  <rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{LINE}"/>
  <rect x="{x}" y="{y+18}" width="3" height="{th-36}" rx="1.5" fill="{accent}"/>
  <text x="{x+24}" y="{y+56}" class="sans" font-size="40" font-weight="700" fill="{TEXT}" letter-spacing="-1">{esc(big)}</text>
  <text x="{x+24}" y="{y+83}" class="sans" font-size="16" fill="{MUTED}">{esc(l1)}</text>
  <text x="{x+24}" y="{y+104}" class="sans" font-size="16" fill="{MUTED}">{esc(l2)}</text>
  <text x="{x+tw-18}" y="{y+30}" class="mono" font-size="11.5" fill="{accent}" text-anchor="end" letter-spacing=".4">{esc(tag)}</text>
  <rect x="{x+1}" y="{y+th-2}" width="{tw-2}" height="1.5" fill="{accent}" class="bar{i}" opacity=".7"/>
</g>""")
        css.append(f".t{i}{{opacity:0;animation:tin .7s cubic-bezier(.2,.7,.2,1) {0.1+i*0.12:.2f}s forwards}}")
        css.append(f".bar{i}{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow 1.2s ease-out {0.5+i*0.12:.2f}s forwards}}")
    css.append("@keyframes tin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}")
    css.append("@keyframes grow{to{transform:scaleX(1)}}")
    # sweeping scanline shimmer
    body.append(f'<rect x="-200" y="60" width="160" height="{H-70}" fill="url(#shine)" class="shine"/>')
    body.append(f'<defs><linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".045"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    css.append(".shine{animation:sweep 6s ease-in-out 2s infinite}@keyframes sweep{0%{transform:translateX(0)}60%,100%{transform:translateX(1600px)}}")
    body.append(frame_end(W, H, uid))
    write("proof.svg", W, H, "".join(body), "".join(css), "Proof: 7 gym locations on one AI phone line, 5 to 2 cents per call, ~250ns p50 matching, under 2s offline ASL translation, $97K spreadsheet bug found, 5 cloud certifications")


# ---------------------------------------------------------------- PROJECT CARDS
def card(name, uid, title, kicker, kcolor, lines, chips, viz_body, viz_css, alt, side="L"):
    W, H = 590, 300
    css = [viz_css]
    ox = 0 if side == "L" else 10
    body = [f'<g transform="translate({ox} 0)">', defs_common(W, H, uid)]
    body.append(f"""
<text x="28" y="42" class="mono" font-size="12" letter-spacing="2" fill="{kcolor}">{esc(kicker)}</text>
<text x="28" y="78" class="sans" font-size="27" font-weight="700" fill="{TEXT}" letter-spacing="-.4">{esc(title)}</text>
""")
    for i, ln in enumerate(lines):
        body.append(f'<text x="28" y="{112+i*24}" class="sans" font-size="16" fill="{MUTED}">{esc(ln)}</text>')
    # chips
    x = 28
    for c in chips:
        w = len(c) * 7.9 + 18
        body.append(f'<rect x="{x}" y="250" width="{w:.0f}" height="27" rx="13.5" fill="#ffffff" fill-opacity=".03" stroke="{LINE}"/>'
                    f'<text x="{x+9}" y="268" class="mono" font-size="12.8" fill="{MUTED}">{esc(c)}</text>')
        x += w + 7
    body.append(viz_body)
    body.append(frame_end(W, H, uid))
    body.append("</g>")
    write(name, 600, H, "".join(body), "".join(css), alt)


VX, VY, VW, VH = 372, 92, 193, 140  # viz box (right side, beside text)


def viz_frame():
    return f'<rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="10" fill="{PANEL}" stroke="{LINE}"/>'


def card_voice():
    # waveform + failover chain AI -> fallback -> human
    random.seed(3)
    bars, css = [], []
    for i in range(22):
        x = VX + 14 + i * 7.6
        h = 6 + 26 * abs(math.sin(i * 0.7)) * math.sin(math.pi * i / 21) + 4
        d = 0.6 + random.random() * 0.8
        bars.append(f'<rect x="{x}" y="{VY+40-h/2:.1f}" width="4" height="{h:.1f}" rx="2" fill="{SKY}" class="vb" style="animation-duration:{d:.2f}s;animation-delay:{-random.random():.2f}s"/>')
    css.append(".vb{transform-box:fill-box;transform-origin:center;animation:eq 1s ease-in-out infinite alternate}@keyframes eq{0%{transform:scaleY(.2)}100%{transform:scaleY(1)}}")
    nodes = [("AI", SKY, VX + 30), ("RETRY", AMBER, VX + 102), ("HUMAN", MINT, VX + 174)]
    ny = VY + 104
    g = []
    g.append(f'<line x1="{VX+30}" y1="{ny}" x2="{VX+174}" y2="{ny}" stroke="{LINE}" stroke-width="2"/>')
    g.append(f'<line x1="{VX+30}" y1="{ny}" x2="{VX+174}" y2="{ny}" stroke="{MINT}" stroke-width="2" stroke-dasharray="6 6" class="flow"/>')
    for i, (lbl, col, x) in enumerate(nodes):
        g.append(f'<circle cx="{x}" cy="{ny}" r="9" fill="{BG}" stroke="{col}" stroke-width="2" class="nd n{i}"/>'
                 f'<text x="{x}" y="{ny+26}" class="mono" font-size="9.5" fill="{DIM}" text-anchor="middle" letter-spacing="1">{lbl}</text>')
        css.append(f".n{i}{{animation:lit 4.5s ease-in-out {i*1.2:.1f}s infinite}}")
    css.append(f"@keyframes lit{{0%,100%{{fill:{BG}}}10%,30%{{fill:currentColor;fill-opacity:.9}}}}")
    css.append(".n0{color:%s}.n1{color:%s}.n2{color:%s}" % (SKY, AMBER, MINT))
    css.append(".flow{animation:dash 1.2s linear infinite}@keyframes dash{to{stroke-dashoffset:-24}}")
    g.append(f'<text x="{VX+VW/2}" y="{VY+72}" class="mono" font-size="9.5" fill="{DIM}" text-anchor="middle" letter-spacing="1">FAILOVER → A HUMAN</text>')
    card("card-voice.svg", "cv", "AI Phone Receptionist", "PRODUCTION · CLIENT WORK", MINT,
         ["Answers the main line for a 7-location", "gym chain: grounded answers, live class", "schedules, warm transfers, outbound", "trial-member calls. Replaced a vendor", "that shut down mid-contract."],
         ["LiveKit", "Deepgram", "Claude", "Telnyx SIP", "AWS"],
         viz_frame() + "".join(bars) + "".join(g), "".join(css),
         "AI phone receptionist: production voice agent for a 7-location gym chain")


def card_lob():
    css, g = [], [viz_frame()]
    mid = VY + VH / 2
    g.append(f'<line x1="{VX+12}" y1="{mid}" x2="{VX+VW-12}" y2="{mid}" stroke="{AMBER}" stroke-opacity=".5" stroke-dasharray="3 4"/>')
    random.seed(11)
    for i in range(6):
        # asks above, bids below
        for side, col, sign in (("a", ROSE, -1), ("b", MINT, 1)):
            y = mid + sign * (12 + i * 10) - 3.5
            w = 30 + random.random() * 110
            g.append(f'<rect x="{VX+VW-16-w:.0f}" y="{y:.1f}" width="{w:.0f}" height="7" rx="2" fill="{col}" fill-opacity="{0.75-i*0.09:.2f}" class="lv" style="animation-delay:{-random.random()*3:.2f}s;animation-duration:{2+random.random()*2:.2f}s"/>')
            px = 101.40 + sign * -0.05 * (i + 1)
            g.append(f'<text x="{VX+16}" y="{y+6.5:.1f}" class="mono" font-size="8.5" fill="{col}" fill-opacity=".8">{px:.2f}</text>')
    g.append(f'<g class="match"><rect x="{VX+VW/2-34}" y="{mid-9}" width="68" height="18" rx="9" fill="{AMBER}"/>'
             f'<text x="{VX+VW/2}" y="{mid+4}" class="mono" font-size="10" font-weight="700" fill="{BG}" text-anchor="middle">MATCH</text></g>')
    css.append(".lv{transform-box:fill-box;transform-origin:right;animation:breathe 3s ease-in-out infinite alternate}@keyframes breathe{from{transform:scaleX(.55)}to{transform:scaleX(1)}}")
    css.append(".match{opacity:0;transform-box:fill-box;transform-origin:center;animation:hit 2.4s ease-out infinite}@keyframes hit{0%,55%{opacity:0;transform:scale(.6)}62%{opacity:1;transform:scale(1.08)}75%{opacity:1;transform:scale(1)}90%,100%{opacity:0}}")
    card("card-lob.svg", "cl", "LOBEngine", "OPEN SOURCE · C++20", AMBER,
         ["Limit order book + matching engine.", "Zero-allocation hot path, lock-free", "SPSC ring, simulated exchange over", "real UDP (FIX-lite in, ITCH-lite out).", "~250 ns p50 order-to-match."],
         ["C++20", "CMake", "GoogleTest", "TSan/ASan", "UDP"],
         "".join(g), "".join(css), "LOBEngine: C++20 limit order book and matching engine", side="R")


def card_fraud():
    css, g = [], [viz_frame()]
    y = VY + 60
    gx = VX + 120
    g.append(f'<line x1="{VX+14}" y1="{y}" x2="{VX+VW-14}" y2="{y}" stroke="{LINE}" stroke-width="2"/>')
    g.append(f'<rect x="{gx-14}" y="{y-26}" width="28" height="52" rx="6" fill="{BG}" stroke="{SKY}" stroke-opacity=".7"/>')
    g.append(f'<text x="{gx}" y="{y+42}" class="mono" font-size="9" fill="{DIM}" text-anchor="middle" letter-spacing="1">SCORE</text>')
    g.append(f'<text x="{VX+30}" y="{y+42}" class="mono" font-size="9" fill="{DIM}" text-anchor="middle" letter-spacing="1">EVENT HUBS</text>')
    g.append(f'<path d="M{gx+14} {y} C {gx+40} {y}, {gx+40} {y+50}, {gx+70} {y+50}" fill="none" stroke="{ROSE}" stroke-opacity=".4" stroke-dasharray="3 3"/>')
    g.append(f'<text x="{gx+72}" y="{y+54}" class="mono" font-size="9" fill="{ROSE}">FLAG</text>')
    for i in range(6):
        bad = i == 3
        g.append(f'<circle cx="0" cy="0" r="4.5" fill="{ROSE if bad else SKY}" class="{"bad" if bad else "ev"}" style="animation-delay:{i*0.55:.2f}s"/>')
    css.append(f".ev{{offset-path:path('M{VX+14} {y} L{VX+VW-14} {y}');animation:go 3.3s linear infinite;opacity:.85}}")
    css.append(f".bad{{offset-path:path('M{VX+14} {y} L{gx+14} {y} C {gx+40} {y}, {gx+40} {y+50}, {gx+70} {y+50}');animation:go 3.3s linear infinite}}")
    css.append("@keyframes go{from{offset-distance:0%}to{offset-distance:100%}}")
    card("card-fraud.svg", "cf", "FraudGuard", "OPEN SOURCE · AZURE", SKY,
         ["Real-time fraud detection: a Go", "scoring service on Container Apps", "reads Event Hubs, autoscales with KEDA,", "streams flags live via Cosmos change", "feed + SignalR. All infra in Terraform."],
         ["Go", "Azure", "Terraform", "KEDA", "OIDC CI/CD"],
         "".join(g), "".join(css), "FraudGuard: event-driven fraud detection pipeline on Azure")


def card_review():
    css, g = [], [viz_frame()]
    for i in range(7):
        y = VY + 18 + i * 15
        w = [120, 90, 150, 70, 130, 100, 60][i]
        col = MINT if i in (2,) else (ROSE if i == 4 else MUTED)
        op = ".55" if i in (2, 4) else ".18"
        g.append(f'<rect x="{VX+14}" y="{y}" width="{w}" height="6" rx="3" fill="{col}" fill-opacity="{op}"/>')
    agents = [("SEC", ROSE), ("PERF", AMBER), ("STYLE", SKY)]
    for i, (a, col) in enumerate(agents):
        x = VX + 40 + i * 62
        g.append(f'<g class="ag"><rect x="{x-24}" y="{VY+VH-30}" width="48" height="18" rx="9" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".6" class="pulse"/>'
                 f'<text x="{x}" y="{VY+VH-17.5}" class="mono" font-size="9.5" fill="{col}" text-anchor="middle">{a}</text></g>')
    g.append(f'<g class="cm"><rect x="{VX+86}" y="{VY+70}" width="108" height="24" rx="6" fill="#1a2335" stroke="{ROSE}" stroke-opacity=".7"/>'
             f'<text x="{VX+94}" y="{VY+86}" class="mono" font-size="9.5" fill="{TEXT}">⚑ hardcoded key</text></g>')
    css.append(".pulse{animation:pl 1.6s ease-in-out infinite}@keyframes pl{50%{fill-opacity:.35}}")
    css.append(".cm{opacity:0;animation:pop 4s ease-out infinite}@keyframes pop{0%,40%{opacity:0;transform:translateY(6px)}50%,88%{opacity:1;transform:none}100%{opacity:0}}")
    card("card-review.svg", "cr", "AI Code Review Pipeline", "OPEN SOURCE · GCP", ROSE,
         ["Multi-agent PR reviewer: security,", "performance and style agents run in", "parallel and pin comments to the exact", "diff line. GitHub webhooks with HMAC", "checks, serverless on Cloud Run."],
         ["Python", "CrewAI", "Claude", "FastAPI", "Cloud Run"],
         "".join(g), "".join(css), "AI Code Review Pipeline: multi-agent pull request reviewer on GCP", side="R")


def card_asl():
    css, g = [], [viz_frame()]
    # stylised hand: wrist + 5 fingers x 4 joints (21 landmarks)
    wx, wy = VX + 80, VY + VH - 18
    pts = [(wx, wy)]
    angles = [-1.05, -0.45, -0.1, 0.22, 0.55]
    lens = [16, 22, 24, 22, 18]
    bones = []
    for f, (a, L) in enumerate(zip(angles, lens)):
        base = (wx + math.sin(a) * 26, wy - math.cos(a) * 26)
        if f == 0:
            base = (wx - 20, wy - 14)
        prev = 0
        cur = base
        idx0 = len(pts)
        pts.append(cur)
        bones.append((0, idx0))
        for j in range(3):
            aa = a * (1.0 + 0.15 * j) if f else a - 0.25 * j
            cur = (cur[0] + math.sin(aa) * L * (1 - j * 0.12), cur[1] - math.cos(aa) * L * (1 - j * 0.12))
            pts.append(cur)
            bones.append((len(pts) - 2, len(pts) - 1))
    g.append('<g class="hand">')
    for a, b in bones:
        g.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" stroke="{SKY}" stroke-opacity=".45" stroke-width="1.5"/>')
    for i, (x, y) in enumerate(pts):
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{MINT if i % 4 == 0 else SKY}" class="lm" style="animation-delay:{i*0.07:.2f}s"/>')
    g.append("</g>")
    words = ["HELLO", "THANK YOU", "HOW ARE YOU"]
    for i, w in enumerate(words):
        g.append(f'<text x="{VX+VW-16}" y="{VY+40+i*30}" class="mono wd wd{i}" font-size="11" fill="{TEXT}" text-anchor="end">{w}</text>')
        css.append(f".wd{i}{{opacity:0;animation:wd 6s ease-in-out {i*2}s infinite}}")
    css.append(f".wd{{}}@keyframes wd{{0%{{opacity:0}}8%,30%{{opacity:1}}40%,100%{{opacity:.15}}}}")
    css.append(".hand{transform-box:fill-box;transform-origin:bottom center;animation:sway 4s ease-in-out infinite alternate}@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}")
    css.append(".lm{animation:tw 1.8s ease-in-out infinite}@keyframes tw{50%{opacity:.35}}")
    card("card-asl.svg", "ca", "Offline ASL ↔ English", "CAPSTONE · EDGE AI", MINT,
         ["Two-way translator on a Raspberry Pi 5,", "fully offline, under 2 s end to end.", "MediaPipe landmarks for recognition,", "Vosk speech-to-text, pose-clip signing.", "Team of 4, $500 hardware budget."],
         ["Python", "MediaPipe", "Vosk", "PySide6", "Pi 5"],
         "".join(g), "".join(css), "Offline English and ASL translator on a Raspberry Pi 5")


def card_horus():
    css, g = [], [viz_frame()]
    ox, oy = VX + VW / 2, VY + VH / 2
    g.append(f'<circle cx="{ox}" cy="{oy}" r="20" fill="{SKY}" fill-opacity=".18" filter="url(#blurch)"/>')
    g.append(f'<circle cx="{ox}" cy="{oy}" r="9" fill="{SKY}" class="core"/>')
    for i, (rx, ry, rot, dur, col) in enumerate([(52, 18, 0, 6, SKY), (52, 18, 60, 9, MINT), (52, 18, -60, 12, AMBER)]):
        g.append(f'<g transform="translate({ox} {oy}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-opacity=".35"/>'
                 f'<circle r="3.5" fill="{col}" class="orb o{i}"/></g>')
        css.append(f".o{i}{{offset-path:path('M{rx} 0 A{rx} {ry} 0 1 1 {-rx} 0 A{rx} {ry} 0 1 1 {rx} 0');animation:go {dur}s linear infinite}}")
    css.append("@keyframes go{from{offset-distance:0%}to{offset-distance:100%}}")
    css.append(".core{transform-box:fill-box;transform-origin:center;animation:beat 2.2s ease-in-out infinite}@keyframes beat{50%{transform:scale(1.25)}}")
    g.insert(0, '<defs><filter id="blurch"><feGaussianBlur stdDeviation="6"/></filter></defs>')
    card("card-horus.svg", "ch", "Horus", "OPEN SOURCE · AGENTS", AMBER,
         ["Voice-driven desktop assistant with a", "real-time React HUD over WebSockets,", "vector memory in ChromaDB and", "sub-agents for research, code and", "tasks, plus guarded computer use."],
         ["Python", "FastAPI", "Claude", "Whisper", "ChromaDB"],
         "".join(g), "".join(css), "Horus: voice-driven agentic desktop assistant", side="R")


def divider(name, label, uid):
    W, H = 1200, 46
    body = f"""
<line x1="0" y1="23" x2="1200" y2="23" stroke="{LINE}"/>
<line x1="0" y1="23" x2="1200" y2="23" stroke="{SKY}" stroke-width="1.5" stroke-dasharray="80 1120" class="run"/>
<rect x="{600-len(label)*5.6-22}" y="8" width="{len(label)*11.2+44}" height="30" rx="15" fill="{BG}" stroke="{LINE}"/>
<text x="600" y="28" class="mono" font-size="13" letter-spacing="3" fill="{MUTED}" text-anchor="middle">{esc(label)}</text>"""
    css = ".run{animation:run 5s linear infinite}@keyframes run{from{stroke-dashoffset:1200}to{stroke-dashoffset:0}}"
    write(name, W, H, body, css, label)


if __name__ == "__main__":
    hero()
    proof()
    card_voice()
    card_lob()
    card_fraud()
    card_review()
    card_asl()
    card_horus()
    divider("div-work.svg", "SELECTED WORK", "dw")
    divider("div-stack.svg", "STACK", "ds")
