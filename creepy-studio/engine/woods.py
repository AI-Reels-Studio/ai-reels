from env import *
from scenery import *

SKIES = {"day": ("#bcd6e8", "#e8efe0"), "dusk": ("#e98a5a", "#f2c890"), "night": ("#0b1226", "#18223e"), "dawn": ("#9aa8b8", "#d8d0c0")}
LEAF = ["#d9a030", "#c9602a", "#e8c050", "#a8401e"]


def sky(mode):
    a, b = SKIES[mode]
    return (f'<linearGradient id="sk{mode}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            f'<rect x="-200" y="-200" width="{W+400}" height="1100" fill="url(#sk{mode})"/>')


def trunk(x, y_top, y_bot, w, col="#4a3424", mark=None, drip=0.0, scratches=0.0, mark_col="#2f6fd6"):
    o = P(f"M{x-w/2-w*0.35},{y_bot+4} Q{x-w/2},{y_bot-w*0.25} {x-w/2},{y_bot-w*0.6} L{x-w/2*0.85},{y_top} L{x+w/2*0.85},{y_top} "
          f"L{x+w/2},{y_bot-w*0.6} Q{x+w/2},{y_bot-w*0.25} {x+w/2+w*0.35},{y_bot+4} Z", col)
    o += f'<path d="M{x+w*0.18:.0f},{y_top} L{x+w/2*0.85:.0f},{y_top} L{x+w/2:.0f},{y_bot-w*0.6:.0f} Q{x+w/2:.0f},{y_bot-w*0.2:.0f} {x+w/2+w*0.3:.0f},{y_bot:.0f} L{x+w*0.25:.0f},{y_bot:.0f} Z" fill="#000" opacity="0.28"/>'
    o += f'<path d="M{x-w*0.38:.0f},{y_top} L{x-w*0.40:.0f},{y_bot-w*0.5:.0f}" stroke="#ffffff" stroke-opacity="0.10" stroke-width="{max(3,w*0.08):.0f}"/>'
    for k in range(3):
        o += f'<path d="M{x-w*0.2+k*w*0.2:.0f},{y_bot-20} Q{x-w*0.25+k*w*0.2:.0f},{(y_top+y_bot)/2:.0f} {x-w*0.15+k*w*0.2:.0f},{y_top+30}" stroke="#00000033" stroke-width="4" fill="none"/>'
    if mark is not None:
        my = mark
        o += R(x - w * 0.18, my, w * 0.36, w * 0.5, mark_col, 3, 2)
        if drip > 0:
            L = 15 + 60 * drip
            o += f'<path d="M{x:.0f},{my + w*0.5:.0f} L{x:.0f},{my + w*0.5 + L:.0f}" stroke="{mark_col}" stroke-width="{max(3, w*0.05):.0f}" stroke-linecap="round"/>'
            o += C(x, my + w * 0.5 + L + 4, max(4, w * 0.04), mark_col, 0)
            o += f'<rect x="{x - w*0.16:.0f}" y="{my+4:.0f}" width="{w*0.08:.0f}" height="{w*0.2:.0f}" fill="#ffffff" opacity="0.45"/>'
    if scratches > 0:
        top = y_bot - (y_bot - y_top) * scratches
        for k in range(4):
            sx = x - w * 0.25 + k * w * 0.16
            o += f'<path d="M{sx:.0f},{y_bot-10} L{sx+8:.0f},{top:.0f}" stroke="#e8d8b8" stroke-width="5" stroke-linecap="round"/>'
    return o


def canopy(x, y, r, mode, seed=0):
    cols = {"day": LEAF, "dusk": ["#a85a2a", "#c97a3a", "#8a4a22"], "night": ["#0f1a18", "#132220", "#0c1614"], "dawn": ["#5a6a58", "#6a7a5a", "#4a5a48"]}[mode]
    o = ""
    for k in range(5):
        a = k * 1.3 + seed
        o += C(x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.35, r * (0.55 + 0.1 * (k % 2)), cols[(k + seed) % len(cols)], 5)
    return o


def forest(t, mode="day", fog=0.0, seed=0, marks=None, path=True, leaves=True, thick=False, ground=None, extra_trunks=(), fg=False):
    """layered forest with atmospheric depth. marks: dict trunk_index -> (mark_y, drip). fg=True adds dark foreground framing."""
    import scenery as _sc
    o = sky(mode)
    skb = SKIES[mode][1]
    if mode == "night":
        o += "".join(f'<circle cx="{(k*173+seed*37) % 2000 - 40}" cy="{(k*97) % 380}" r="{1.5 + (k % 3) * 0.8}" fill="#cfd8ff" opacity="{0.35 + (k % 4) * 0.15:.2f}"/>' for k in range(45))
        o += glow(1500, 170, 260, "#bcd0ff", 0.35) + C(1500, 170, 46, "#e8ecff", 0) + C(1486, 160, 9, "#cfd6ee", 0) + C(1514, 186, 6, "#cfd6ee", 0)
    else:
        o += _sc.clouds("#ffffff" if mode != "dusk" else "#ffd8b0", 0.22, 150, seed, t)
    far = {"day": "#8aa08a", "dusk": "#8a5a4a", "night": "#0e1828", "dawn": "#8a96a0"}[mode]
    o += _sc.conifer_line(600, 300, _sc.mix(far, skb, 0.55), seed + 3, 26)
    o += _sc.conifer_line(690, 260, far, seed, 20)
    gcol = ground or {"day": "#7a6a3a", "dusk": "#5a4030", "night": "#141a16", "dawn": "#5a6050"}[mode]
    o += _sc.ground(660, _sc.mix(gcol, "#000000", 0.35), _sc.mix(gcol, skb, 0.30), f"gr{mode}{seed}")
    if path:
        pc = {"day": "#a8905a", "dusk": "#7a5a3a", "night": "#20261e", "dawn": "#7a7a68"}[mode]
        o += P("M820,1300 Q900,900 940,700 L1000,700 Q1080,900 1240,1300 Z", pc, 0)
        o += P("M880,1300 Q930,900 955,700 L985,700 Q1030,900 1120,1300 Z", _sc.mix(pc, "#ffffff", 0.08), 0)
    o += _sc.rocks(760, 1060, _sc.mix(gcol, "#888888", 0.35), seed, 6)
    o += _sc.tufts(700, 1080, _sc.mix(gcol, "#000000", 0.25), seed, 30, t)
    if fog > 0:
        o += (f'<linearGradient id="fogb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8dce0" stop-opacity="0"/>'
              f'<stop offset="0.55" stop-color="#d8dce0" stop-opacity="{0.6*fog:.2f}"/><stop offset="1" stop-color="#d8dce0" stop-opacity="0"/></linearGradient>'
              f'<rect x="-200" y="300" width="{W+400}" height="560" fill="url(#fogb)"/>')
    trunks = [(-40, 140), (260, 90), (520, 60), (700, 40), (1240, 45), (1420, 70), (1680, 100), (1960, 150)]
    if thick: trunks += [(110, 60), (880, 30), (1100, 30), (1820, 70)]
    trunks += list(extra_trunks)
    trunks.sort(key=lambda a: a[1])
    for i, (x, w) in enumerate(trunks):
        yb = 700 + w * 3.2
        mk = None; dr = 0
        if marks and i in marks: mk, dr = marks[i][0], marks[i][1]
        o += trunk(x, -200, yb, w, "#3a2a1e" if mode == "night" else "#4a3424", mk if mk is None else yb - mk, dr)
        if w < 80: o += canopy(x, -60 + (i * 31) % 80, 140 + w, mode, i + seed)
    if leaves and mode in ("day", "dusk"):
        for k in range(18):
            lx = (k * 211 + seed * 7) % (W + 200) - 100 + osc(t, 0.4, 40, k)
            ly = ((k * 157 + t * (50 + k % 5 * 12)) % 1300) - 100
            o += g(E(0, 0, 12, 6, LEAF[k % 4], 2), lx, ly, 1.0, rot=t * 90 + k * 40)
    if fog > 0:
        for k in range(4):
            fx = ((k * 600 + t * 25 * (1 + k % 2)) % 2800) - 400
            o += E(fx, 760 + k * 60, 520, 70, "#e8ecef", 0, f'opacity="{0.25*fog:.2f}"')
    if mode == "night": o += dark(0.15)
    if fg: o += fg_frame("#060508", t)
    return o


def torch_beam(x, y, ang, length=900, spread=18, op=0.35):
    a1 = math.radians(ang - spread); a2 = math.radians(ang + spread)
    return (f'<path d="M{x},{y} L{x + length*math.cos(a1):.0f},{y + length*math.sin(a1):.0f} L{x + length*math.cos(a2):.0f},{y + length*math.sin(a2):.0f} Z" fill="#fff6c8" opacity="{op}"/>')


def tent(x, y, s=1.0, col="#3f6b45", open_=0.0, glow_=0.0, shake=0.0):
    sh = osc(1, 1, 0)
    o = P("M-260,0 L0,-300 L260,0 Z", col) + P("M-260,0 L0,-300 L-120,0 Z", "#00000022", 0)
    o += f'<line x1="0" y1="-300" x2="0" y2="0" stroke="{OL}" stroke-width="5"/>'
    if open_ > 0:
        o += P(f"M0,-290 L{-120*open_:.0f},0 L{120*open_:.0f},0 Z", "#0a0a0c" if glow_ == 0 else "#2a2414")
    if glow_ > 0: o += glow(0, -120, 260, "#ffd27a", 0.5 * glow_)
    o += P("M-260,0 L-300,30 M260,0 L300,30", "none", 5)
    return g(o, x, y, s)


def campfire(x, y, t, on=1.0, s=1.0):
    o = R(-70, -14, 140, 22, "#4a3020", 5, 8) + P("M-60,0 L60,-30 M-60,-30 L60,0", "none", 14, 'stroke="#5a3a24"')
    if on > 0:
        o += glow(0, -60, 380, "#ff9a3a", 0.55 * on)
        for k, (c, h) in enumerate((("#ff6a1a", 1.0), ("#ffb03a", 0.7), ("#fff0a0", 0.4))):
            fh = 110 * h * on * (0.85 + 0.15 * math.sin(t * 9 + k))
            o += P(f"M{-50*h},0 Q{-40*h},{-fh*0.6} 0,{-fh} Q{40*h},{-fh*0.6} {50*h},0 Z", c, 3)
    else:
        for k in range(3):
            ph = (t * 0.4 + k / 3) % 1
            o += C(osc(t, 0.3, 20, k), -40 - ph * 200, 20 + ph * 40, "#bbbbbb", 0, f'opacity="{0.35*(1-ph):.2f}"')
    return g(o, x, y, s)


def backpack(col="#7a3a2a"):
    return R(-60, -490, 120, 170, col, SW, 18) + R(-45, -400, 90, 50, "#00000022", 0, 8)


def deer(t, stand=0.0, tilt=0.0, glow_eyes=False, walk=None, look=0.0, col="#6e6a62", face_front=False):
    """side-view deer facing right ~ 330 tall at shoulder; stand 0..1 rises onto hind legs (rotates about hip)"""
    legc = "#5a564e"
    hip = (-110, -230)
    ang = -78 * ease(stand)
    lw = (lambda ph: 18 * math.sin(ph)) if walk is not None else (lambda ph: 0)
    ph = (walk or 0) * 2 * math.pi
    # hind legs (fixed)
    o = limb([(-120, -240), (-100 + lw(ph), -120), (-120 + lw(ph), 0)], legc, 20) + limb([(-90, -240), (-80 - lw(ph), -120), (-95 - lw(ph), 0)], legc, 20)
    up = ""
    up += E(0, -260, 150, 70, col)                                    # body
    up += E(-150, -250, 18, 12, "#f2f2ee", 4)                         # tail
    if stand < 0.5:
        up += limb([(100, -230), (110 - lw(ph), -120), (100 - lw(ph), 0)], legc, 20) + limb([(130, -230), (130 + lw(ph), -120), (140 + lw(ph), 0)], legc, 20)
    else:
        th = math.radians(-ang); dx, dy = -math.sin(th), math.cos(th)
        sw_ = osc(t, 0.5, 0.06)
        for sx0 in (100, 130):
            e = (sx0 + dx * 115, -230 + dy * 115); hnd = (e[0] + (dx + sw_) * 110, e[1] + dy * 110)
            up += limb([(sx0, -230), e, hnd], legc, 20)
    # neck + head (counter-rotate so head stays upright-ish)
    head = P("M120,-300 L150,-420 L200,-410 L190,-290 Z", col)
    hh = f'<g transform="rotate({-ang*0.85 + tilt:.1f} 175 -420)">'
    hh += E(205, -440, 62, 36, col) + P("M255,-440 L285,-430 L255,-415 Z", "#2a2420", 4)
    hh += E(170, -478, 12, 24, col, 5) + E(150, -470, 10, 22, col, 5)
    eye = "#ffde59" if glow_eyes else "#111"
    hh += C(222 + look * 4, -452, 9, eye, 3)
    if glow_eyes: hh += glow(222, -452, 40, "#ffde59", 0.7)
    for side in (-1, 1):   # antlers like dead branches
        bx = 185 + side * 12
        hh += f'<path d="M{bx},-475 L{bx-20+side*10},-560 L{bx-40+side*20},-620 M{bx-14+side*6},-540 L{bx+20+side*10},-590 M{bx-30+side*14},-590 L{bx-70+side*10},-610 M{bx-24+side*10},-575 L{bx+10},-650" stroke="#c8b898" stroke-width="10" fill="none" stroke-linecap="round"/>'
    hh += '</g>'
    up += head + hh
    o += f'<g transform="rotate({ang:.1f} {hip[0]} {hip[1]})">{up}</g>'
    return o


def deer_front_face(t, glow_=1.0):
    """grainy front-on deer face for the final trail-cam photo"""
    o = E(0, 0, 230, 300, "#8a8a84") + E(0, 180, 120, 120, "#a8a8a2")
    o += C(-110, -40, 34, "#111", 4) + C(110, -40, 34, "#111", 4)
    o += C(-110, -40, 16, "#f4f4e8", 0) + C(110, -40, 16, "#f4f4e8", 0)
    o += glow(-110, -40, 90, "#ffffff", 0.45 * glow_) + glow(110, -40, 90, "#ffffff", 0.45 * glow_)
    o += E(0, 250, 60, 40, "#222", 4)
    o += E(-260, -200, 60, 120, "#8a8a84", SW, 'transform="rotate(-30 -260 -200)"') + E(260, -200, 60, 120, "#8a8a84", SW, 'transform="rotate(30 260 -200)"')
    for side in (-1, 1):
        o += f'<path d="M{side*120},-280 L{side*200},-460 L{side*320},-560 M{side*170},-400 L{side*90},-520 M{side*250},-500 L{side*360},-470" stroke="#c8c8b8" stroke-width="22" fill="none" stroke-linecap="round"/>'
    return o


def beanie(col):
    return P("M-70,-600 Q-66,-668 0,-670 Q66,-668 70,-600 Z", col) + R(-74, -612, 148, 24, col, 5, 8)


def beard(col="#6a6a6a", dy=0):
    return g(P("M-62,-560 Q-60,-480 0,-470 Q60,-480 62,-560 Q40,-520 0,-528 Q-40,-520 -62,-560 Z", col, 5), 0, dy)


def ranger_hat():
    return E(0, -630, 120, 22, "#6b5a3a") + P("M-60,-635 Q-56,-700 0,-700 Q56,-700 60,-635 Z", "#7a6a48")
