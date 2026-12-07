"""Odd Archive long-form: The Pig War (1859). Shared world: set pieces, characters, props.
World is 1920x1080 (landscape). Captions sit at y~995, keep faces above ~900."""
from scenery import *
from rig2 import shade

LOOK = dict(base="day", sat=0.86, hi=(1.0, 0.96, 0.86), sh=(0.05, 0.03, 0.02), vig=0.45, grain=0.03)
DUSK = dict(base="dusk", sat=0.7, hi=(1.0, 0.9, 0.78), vig=0.55)
NIGHT = dict(base="night", sat=0.7, amb=0.55)
DOF = 2.0
SERIF = "DejaVu Serif"


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


# ---------------------------------------------------------------- uniforms / extras
def epaulettes(gold="#d8b048"):
    return E(-84, -352, 30, 12, gold, 5) + E(84, -352, 30, 12, gold, 5) + "".join(C(0, -330 + k * 34, 6, gold, 3) for k in range(5))


def buttons(col="#d8b048", n=5):
    return "".join(C(0, -330 + k * 32, 6, col, 3) for k in range(n))


def crossbelts():
    return (P("M-70,-352 L62,-190", "none", 16, 'stroke="#eee8d8"') + P("M70,-352 L-62,-190", "none", 16, 'stroke="#eee8d8"')
            + C(0, -272, 12, "#d8b048", 4))


def badge():
    pts = " ".join(f"{(22 if k % 2 == 0 else 9) * math.sin(k * math.pi / 5) + 40:.0f},{-(22 if k % 2 == 0 else 9) * math.cos(k * math.pi / 5) - 300:.0f}" for k in range(10))
    return f'<polygon points="{pts}" fill="#e0c050" stroke="{OL}" stroke-width="4"/>'


CUTLAR = dict(top="#7a5636", legs="#4a4650", hair="#5a3a20", style="short", hat="wide", hat_col="#6a5440", whiskers="tache", shoes="#2a2020")
GRIFFIN = dict(top="#2e3a30", legs="#3a3530", hair="#8a7a6a", style="bald", hat="top", hat_col="#2a2420", whiskers="mutton", whisk_col="#9a8a78", shoes="#1e1a1a")
OFFICIAL = dict(top="#3a2e2a", legs="#2a2628", hair="#4a3020", style="short", hat="top", hat_col="#1e1a1a", whiskers="tache", shoes="#1e1a1a")
SOLDIER = dict(top="#2c3a66", legs="#6f82aa", hair="#5a3a20", style="short", hat="kepi", hat_col="#2c3a66", shoes="#1a1a1e")
SOLDIER2 = dict(top="#2c3a66", legs="#6f82aa", hair="#2a1a12", style="short", hat="kepi", hat_col="#2c3a66", shoes="#1a1a1e", whiskers="tache")
PICKETT = dict(top="#24305a", legs="#6f82aa", hair="#8a5a2a", style="long", hat="kepi", hat_col="#24305a", whiskers="goatee", shoes="#1a1a1e")
HARNEY = dict(top="#24305a", legs="#6f82aa", hair="#e0dcd4", style="short", whiskers="beard", shoes="#1a1a1e")
CASEY = dict(top="#24305a", legs="#6f82aa", hair="#3a2a20", style="bald", whiskers="beard", hat="kepi", hat_col="#24305a", shoes="#1a1a1e")
MARINE = dict(top="#a8262a", legs="#20232c", hair="#6a4a2a", style="short", hat="marine", hat_col="#1e2028", shoes="#141414")
MARINE2 = dict(top="#a8262a", legs="#20232c", hair="#2a1a12", style="short", hat="marine", hat_col="#1e2028", shoes="#141414", whiskers="mutton")
SAILOR = dict(top="#1e2a4a", legs="#e8e4d8", hair="#4a3020", style="short", cap="#1e2a4a", shoes="#141414")
HORNBY = dict(top="#1e2440", legs="#1e2440", hair="#6a4a2a", style="short", hat="bicorne", hat_col="#16182a", whiskers="mutton", shoes="#141414")
BAYNES = dict(top="#1e2440", legs="#1e2440", hair="#e8e4dc", style="bald", hat="bicorne", hat_col="#16182a", whiskers="mutton", shoes="#141414")
DOUGLAS = dict(top="#26262c", legs="#26262c", hair="#cfcac2", style="short", shoes="#141414")
BUCHANAN = dict(top="#22222a", legs="#22222a", hair="#eeeae2", style="short", shoes="#141414")
SCOTT = dict(top="#24305a", legs="#6f82aa", hair="#eeeae2", style="short", shoes="#141414")
KAISER = dict(top="#2a3442", legs="#1e2228", hair="#eeeae2", style="bald", hat="pickel", hat_col="#1a1c22", whiskers="mutton", shoes="#141414")
JUDGE = dict(top="#22222a", legs="#22222a", hair="#9a9088", style="bald", whiskers="beard", glasses=True, shoes="#141414")
JUDGE2 = dict(top="#2a2a34", legs="#2a2a34", hair="#5a4030", style="short", whiskers="mutton", shoes="#141414")
SHERIFF = dict(top="#6a4a2a", legs="#3a3430", hair="#3a2618", style="short", hat="wide", hat_col="#3a2a1e", whiskers="tache", shoes="#2a2020")
MINER = dict(top="#8a3a2a", legs="#4a4a5a", hair="#6a4a2a", style="short", hat="wide", hat_col="#7a6a50", whiskers="beard", shoes="#2a2020")
MINER2 = dict(top="#4a5a6a", legs="#3a3a46", hair="#2a1a12", style="short", hat="wide", hat_col="#4a3a2a", whiskers="tache", shoes="#2a2020")
SETTLER_W = dict(top="#6a2f3e", legs="#4a2430", hair="#3a2618", style="bun", shoes="#2a2020")
SETTLER_M = dict(top="#3f5a46", legs="#3a3a42", hair="#7a4a24", style="short", hat="flatcap", hat_col="#5a5048", shoes="#2a2020")
TOURIST = dict(top="#2f7ab8", legs="#3a4a6a", hair="#3a2618", style="pony", shoes="#e8e8e8")
TOURIST2 = dict(top="#e0a020", legs="#4a4a52", hair="#1a1210", style="short", shoes="#e8e8e8", cap="#c03030")


def man(t, kit, x, y, s, flip=False, **k):
    orig = kit; kit = dict(kit); extra = k.pop("extra", "")
    if orig is SCOTT or orig is HARNEY or orig is CASEY: extra = epaulettes() + extra
    elif kit.get("top") in ("#2c3a66", "#24305a"): extra = buttons() + extra
    if kit.get("top") == "#a8262a": extra = crossbelts() + extra
    if kit.get("top") == "#1e2440": extra = epaulettes() + buttons() + extra
    if kit is SHERIFF: extra = badge() + extra
    kit.update(k)
    return g(person(t, extra_front=extra, **kit), x, y, s, flip=flip)


# ---------------------------------------------------------------- flags
def union_jack(w, h, wave=0.0, t=0):
    o = R(0, 0, w, h, "#1f3a8a", 0)
    o += f'<path d="M0,0 L{w},{h} M{w},0 L0,{h}" stroke="#fff" stroke-width="{h*0.2:.0f}"/>'
    o += f'<path d="M0,0 L{w},{h} M{w},0 L0,{h}" stroke="#c8202a" stroke-width="{h*0.07:.0f}"/>'
    o += f'<path d="M{w/2},0 L{w/2},{h} M0,{h/2} L{w},{h/2}" stroke="#fff" stroke-width="{h*0.33:.0f}"/>'
    o += f'<path d="M{w/2},0 L{w/2},{h} M0,{h/2} L{w},{h/2}" stroke="#c8202a" stroke-width="{h*0.2:.0f}"/>'
    return o


def us_flag(w, h):
    o = R(0, 0, w, h, "#f4f0e6", 0)
    o += "".join(R(0, k * h / 13, w, h / 13, "#b8202a", 0) for k in range(0, 13, 2))
    o += R(0, 0, w * 0.42, h * 7 / 13, "#24306a", 0)
    o += "".join(C(w * 0.42 * (i + 0.5) / 6, h * 7 / 13 * (j + 0.5) / 5, max(1.2, h * 0.022), "#fff", 0) for i in range(6) for j in range(5))
    return o


def flag(kind, x, y, w, h, t=0, pole=0, seed=0):
    """waving flag with its top-left at the pole top (x, y). kind: us | uk | ensign | hbc"""
    if kind == "us": inner = us_flag(w, h)
    elif kind == "uk": inner = union_jack(w, h)
    else:
        inner = R(0, 0, w, h, "#b8202a", 0) + g(union_jack(w * 0.45, h * 0.5), 0, 0, 1)
        if kind == "hbc": inner += T(w * 0.72, h * 0.72, "HBC", h * 0.32, "#fff", family=SERIF)
    cid = f"fl{kind}{int(x)}{int(y)}{seed}"
    n = 8; top = []; bot = []
    for i in range(n + 1):
        u = i / n; dy = osc(t, 0.9, h * 0.09 * u, u * 5 + seed)
        top.append((x + w * u, y + dy)); bot.append((x + w * u, y + h + dy))
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in top) + " L" + " L".join(f"{a:.0f},{b:.0f}" for a, b in reversed(bot)) + " Z"
    o = ""
    if pole: o += R(x - 7, y - 10, 12, pole, "#d8d0c0", 4) + C(x - 1, y - 14, 9, "#d8b048", 4)
    o += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})"><g transform="translate({x},{y + osc(t, 0.9, h*0.05, seed)})">{inner}</g>'
    o += "".join(f'<rect x="{x + w*i/n:.0f}" y="{y-40}" width="{w/n+1:.0f}" height="{h+80}" fill="#000" opacity="{0.12*(0.5+0.5*math.sin(t*5.6 - i*0.8 + seed)):.2f}"/>' for i in range(n))
    o += f'</g><path d="{d}" fill="none" stroke="{OL}" stroke-width="4"/>'
    return o


# ---------------------------------------------------------------- sky, sea, land
def sky(mode="day", seed=0, t=0):
    if mode == "dusk":
        o = vgrad("skd", [(0, "#6a5a8a"), (0.5, "#e8a070"), (1, "#f6d090")])
        o += glow(1400, 520, 340, "#ffd080", 0.8)
    elif mode == "grey":
        o = vgrad("skg", [(0, "#8a9aa8"), (1, "#d8dcd8")])
    else:
        o = vgrad("sky", [(0, "#8fbcdc"), (0.65, "#d6e6ec"), (1, "#f2e8d2")])
        o += glow(1500, 140, 220, "#fff4c8", 0.7)
    o += clouds("#ffffff", 0.4 if mode != "dusk" else 0.25, 150, seed, t)
    return o


def mountains(base, col="#8aa0b4", snow=True, seed=0, h=260):
    pts = [(-220, base)]
    for k in range(12):
        x = -220 + k * 220 + rnd(k, seed) * 80
        pts += [(x + 60, base - h * (0.5 + 0.5 * rnd(k, seed + 1))), (x + 160, base - h * 0.25 * rnd(k, seed + 2))]
    pts += [(2140, base)]
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + " Z"
    o = f'<path d="{d}" fill="{col}"/>'
    if snow:
        for i in range(1, len(pts) - 1, 2):
            x, y = pts[i]; dh = (base - y) * 0.22
            o += f'<path d="M{x-dh*0.8:.0f},{y+dh:.0f} L{x:.0f},{y:.0f} L{x+dh*0.8:.0f},{y+dh:.0f} L{x+dh*0.3:.0f},{y+dh*0.7:.0f} L{x:.0f},{y+dh*1.1:.0f} L{x-dh*0.3:.0f},{y+dh*0.75:.0f} Z" fill="#f4f6f8" opacity="0.9"/>'
    return o


def sea(top, t=0, col_far="#7aa4b8", col_near="#3a6a84", x0=-220, x1=2140, n=9, op=0.5):
    o = vgrad(f"sea{int(top)}", [(0, col_far), (1, col_near)], x0, top, x1 - x0, 1300 - top)
    for j in range(n):
        k = j / n; y = top + 8 + (1300 - top) * k * k * 0.9; L = 40 + 140 * k
        for i in range(int((x1 - x0) / (L * 2.6)) + 2):
            x = x0 + i * L * 2.6 + ((j * 97) % 200) + osc(t, 0.25, 30 * (0.3 + k), i + j)
            o += f'<path d="M{x:.0f},{y:.0f} q{L/2:.0f},{-6-10*k:.0f} {L:.0f},0" stroke="#e8f2f4" stroke-width="{2+4*k:.1f}" fill="none" opacity="{op*(0.4+0.6*k):.2f}" stroke-linecap="round"/>'
    return o


def island(x0, x1, base, h, col="#7a9a5a", trees="#2e4a32", seed=0, prairie="#b8b070"):
    """a low island: green slopes, golden prairie top, conifer clumps"""
    pts = [(x0, base)]
    n = 10
    for i in range(1, n):
        u = i / n; pts.append((lerp(x0, x1, u), base - h * math.sin(u * math.pi) ** 0.7 * (0.8 + 0.25 * rnd(i, seed))))
    pts.append((x1, base))
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + " Z"
    o = f'<path d="{d}" fill="{col}" stroke="{OL}" stroke-width="5"/>'
    o += f'<path d="{d}" fill="{prairie}" opacity="0.45" transform="translate(0,{h*0.08:.0f}) scale(1,1)"/>'
    tr = ""
    for k in range(int((x1 - x0) / 46)):
        u = rnd(k, seed + 3)
        if 0.12 < u < 0.88 and rnd(k, seed + 9) > 0.35:
            x = lerp(x0, x1, u); yy = base - h * math.sin(u * math.pi) ** 0.7 * 0.8 + 10
            tr += pine(x, yy + 8, h * (0.35 + 0.3 * rnd(k, seed + 4)), h * 0.22)
    o += f'<path d="{tr}" fill="{trees}"/>'
    return o


def beach(top, col="#d8c8a0", x0=-220, x1=2140):
    o = R(x0, top, x1 - x0, 1400, col, 0)
    for k in range(6):   # driftwood logs
        x = x0 + 200 + rnd(k, 51) * (x1 - x0 - 400); y = top + 30 + rnd(k, 52) * 160
        o += g(R(-90, -10, 180, 20, "#b8a88a", 4, 10), x, y, 0.7 + 0.6 * rnd(k, 53), rot=(rnd(k, 54) - 0.5) * 20)
    return o


def meadow(top, t=0, seed=0, col="#8aa860", far="#b8b878"):
    o = ground(top, col, far, f"md{seed}")
    o += tufts(top + 20, 1100, shade(col, -0.25), seed, 34, t)
    for k in range(18):   # small flowers
        x = (k * 233 + seed * 61) % 2100 - 90; y = top + 40 + ((k * 127) % 400)
        o += C(x, y, 4 + 2 * rnd(k, seed), "#f0e0a0" if k % 2 else "#e8a0b0", 0)
    return o


def conifers(base, height, col="#2e4a3a", seed=0, n=18):
    return conifer_line(base, height, col, seed, n)


# ---------------------------------------------------------------- buildings / props
def cabin(x, y, s=1.0, smoke=0.0, t=0, door_open=0.0):
    """log cabin, feet line at y. ~420 wide at s=1."""
    o = ""
    for k in range(7):
        o += R(-210, -40 - k * 38, 420, 40, "#8a6440" if k % 2 else "#7a5636", 5, 18)
        o += C(-210, -20 - k * 38, 17, "#b08a5e", 4) + C(210, -20 - k * 38, 17, "#b08a5e", 4)
    o += P("M-250,-300 L0,-440 L250,-300 Z", "#5a4a3a", 7)
    o += "".join(f'<path d="M{-230+k*40},{-300 - (11-abs(k-5.5))*0:.0f} L{-230+k*40+20},{-300}" stroke="#3a2e22" stroke-width="3"/>' for k in range(12))
    o += R(-60, -200, 90, 200, "#4a3424", 6, 4)                        # door
    o += R(80, -200, 90, 80, "#e8d090" if smoke > 0 else "#2a2830", 6) + P("M125,-200 L125,-120 M80,-160 L170,-160", "none", 5)
    o += R(110, -470, 50, 110, "#6a5a4a", 6)                            # chimney
    if smoke > 0:
        for k in range(5):
            ph = (t * 0.25 + k / 5) % 1
            o += C(135 + 60 * ph + osc(t, 0.3, 10, k), -490 - 260 * ph, 22 + 40 * ph, "#e8e4dc", 0, f'opacity="{smoke*0.5*(1-ph):.2f}"')
    return g(o, x, y, s)


def fence(x0, x1, y, s=1.0, col="#9a7a52"):
    o = ""
    n = int((x1 - x0) / (120 * s)) + 1
    for i in range(n):
        x = x0 + i * 120 * s
        o += R(x - 8 * s, y - 120 * s, 16 * s, 124 * s, col, 4)
    o += R(x0 - 10, y - 100 * s, x1 - x0 + 20, 14 * s, shade(col, 0.1), 4) + R(x0 - 10, y - 55 * s, x1 - x0 + 20, 14 * s, shade(col, 0.1), 4)
    return o


def potato_rows(top, t=0, x0=300, x1=1620, rows=4, dug=None, seed=0):
    """garden rows of leafy potato plants seen from a low side angle. dug=(x, amount) makes a dug-up hole there."""
    o = R(-220, top, 2360, 1400, "#6a4a30", 0)
    for j in range(rows):
        y = top + 30 + j * (60 + j * 30); s = 0.6 + j * 0.25
        o += f'<path d="M-220,{y+20*s:.0f} L2140,{y+20*s:.0f}" stroke="#4a3220" stroke-width="{16*s:.0f}" opacity="0.8"/>'
        for i in range(int((x1 - x0) / (90 * s)) + 1):
            x = x0 + i * 90 * s + (j % 2) * 45 * s
            if dug and abs(x - dug[0]) < 150 * s * dug[1] and j >= rows - 2: continue
            sw = osc(t, 0.4, 3, i + j)
            for a in (-40, -15, 15, 40):
                o += E(x + a * 0.6 * s + sw, y - 18 * s, 18 * s, 10 * s, "#5a8a3a" if (i + a) % 3 else "#4a7a30", 3, f'transform="rotate({a} {x:.0f} {y:.0f})"')
            o += C(x + sw, y - 26 * s, 6 * s, "#e8e0f0", 0)                # potato flower
    if dug:
        x, k = dug
        o += E(x, top + 260, 170 * k, 34 * k, "#3a2414", 5)
        for i in range(6):
            o += E(x - 120 * k + i * 50 * k, top + 250 + 10 * (i % 2), 18, 14, "#c8a46a", 4)  # potatoes
    return o


def potato(x, y, s=1.0, rot=0):
    return g(E(0, 0, 26, 19, "#c8a46a", 5) + C(-8, -4, 3, "#8a6a3a", 0) + C(9, 3, 3, "#8a6a3a", 0), x, y, s, rot=rot)


def pig(t, walk=None, root=0.0, chew=0.0, look=0.0, dead=False, eye_close=False, seed=0, col="#3e3438"):
    """the black Hudson's Bay Company pig, side view facing right, feet at origin, ~360 long."""
    o = f'<ellipse cx="0" cy="6" rx="170" ry="18" fill="#000" opacity="0.3"/>'
    sw = math.sin((walk or 0) * math.pi * 2) * 18 if walk is not None else 0
    belly = shade(col, 0.18)
    for i, (lx, ph) in enumerate(((-100, 0), (-60, 1), (80, 1), (120, 0))):
        a = sw * (1 if ph else -1)
        o += g(R(-16, -70, 32, 74, shade(col, -0.15 if i % 2 else 0), 5, 10) + R(-16, -8, 32, 14, "#1a1416", 4, 4), lx, -4, 1, rot=a)
    o += E(0, -110, 170, 90, col)
    o += P("M-150,-90 Q0,-10 150,-90 Q0,-40 -150,-90 Z", belly, 0, 'opacity="0.6" stroke="none"')
    o += "".join(f'<path d="M{-120+k*24},{-188+abs(k-5)*2} l-8,-16" stroke="{OL}" stroke-width="4"/>' for k in range(11))   # bristles
    o += P("M-165,-130 q-36,-14 -26,-40 q10,-22 26,-4 q8,14 -10,18", "none", 6)                                      # curly tail
    hr = 30 * root
    head = E(0, 0, 74, 64, col) + E(64, 12, 30, 34, "#7a6068", 6) + E(56, 6, 5, 8, OL, 0) + E(72, 6, 5, 8, OL, 0)
    head += P(f"M-30,-44 L-6,-100 L22,-48 Z", shade(col, -0.2), 6)                                                     # ear
    if dead or eye_close: head += P("M4,-16 q12,8 24,0", "none", 5)
    else: head += C(16, -16, 11, "#fdfaf4", 4) + C(19 + 3 * look, -15, 6, OL, 0) + C(21 + 3 * look, -18, 2.4, "#fff", 0)
    head += P(f"M40,{38 + 6*chew*abs(math.sin(t*14))} q22,8 40,-4", "none", 5)
    o += g(head, 160, -140, 1, rot=hr + 4 * chew * math.sin(t * 7))
    if dead:
        return g(o, 0, -10, 1, rot=-90 + 0)  # caller rotates; kept simple
    return o


def dead_pig(t):
    """lying on its side, legs out, eyes shut: a quiet, non-gory pose."""
    o = f'<ellipse cx="0" cy="6" rx="190" ry="20" fill="#000" opacity="0.3"/>'
    col = "#3e3438"
    for lx in (-100, -60, 80, 120):
        o += g(R(-16, -70, 32, 74, col, 5, 10), lx, -60, 1, rot=-80)
    o += E(0, -80, 170, 84, col)
    o += P("M-150,-60 Q0,-10 150,-60", "none", 0)
    head = E(0, 0, 74, 64, col) + E(64, 12, 30, 34, "#7a6068", 6) + P("M4,-16 q12,8 24,0", "none", 5) + P("M-30,-44 L-6,-100 L22,-48 Z", shade(col, -0.2), 6)
    o += g(head, 170, -70, 1, rot=12)
    return o


def sheep(t, x, y, s=1.0, graze=0.0, seed=0, walk=None, flip=False):
    sw = math.sin((walk or 0) * math.pi * 2) * 14 if walk is not None else 0
    o = f'<ellipse cx="0" cy="4" rx="110" ry="14" fill="#000" opacity="0.25"/>'
    for i, lx in enumerate((-60, -30, 40, 70)):
        o += g(R(-9, -60, 18, 64, "#2a2426", 4, 6), lx, 0, 1, rot=sw * (1 if i % 2 else -1))
    wool = "".join(C(-80 + i * 32, -100 + 18 * math.sin(i * 1.7 + seed), 40, "#f2eee2", 5) for i in range(6))
    wool += "".join(C(-64 + i * 32, -130 + 10 * math.cos(i * 2.1 + seed), 34, "#faf6ec", 5) for i in range(5))
    o += wool + E(0, -105, 100, 46, "#f6f2e6", 0)
    gz = graze + 0.15 * max(0, math.sin(t * 0.8 + seed * 2)) if graze >= 0 else 0
    head = E(0, 0, 32, 44, "#2a2426") + E(-28, -26, 22, 10, "#2a2426", 5) + C(10, -10, 6, "#fdfaf4", 0) + C(12, -10, 3, OL, 0)
    head += C(0, -40, 22, "#faf6ec", 4)
    o += g(head, 110, -120 + 70 * gz, 1, rot=-20 + 50 * gz)
    return g(o, x, y, s, flip=flip)


def rifle(x, y, ang, s=1.0, flash=0.0):
    o = R(-10, -14, 150, 28, "#6a4a2a", 5, 8) + R(120, -9, 360, 16, "#3a3a40", 5, 3) + R(40, 6, 30, 26, "#4a3a2a", 4, 4)
    if flash > 0:
        o += glow(500, 0, 120 * flash, "#ffe080", 0.95) + P("M480,0 L560,-40 L540,0 L590,10 L540,20 L560,50 Z", "#fff0a0", 4, f'opacity="{flash:.2f}"')
    return g(o, x, y, s, rot=ang)


def coins(x, y, n=3, s=1.0):
    return "".join(E(x + i * 6 * s, y - i * 10 * s, 30 * s, 10 * s, "#e0c050", 4) for i in range(n))


def price_tag(x, y, text, s=1.0, col="#f2e8cc", tcol="#2a1a10", rot=0):
    o = P("M-90,-50 L90,-50 L120,0 L90,50 L-90,50 Z", col, 6) + C(96, 0, 9, "#2a1a10", 3)
    o += T(-10, 26, text, 72, tcol, family=SERIF)
    return g(o, x, y, s, rot=rot)


def paper(x, y, w, h, lines=(), title="", s=1.0, rot=0, col="#efe4c8", tsize=40, seal=False):
    o = R(-w / 2, -h / 2, w, h, col, 6, 4)
    o += f'<rect x="{-w/2+14}" y="{-h/2+14}" width="{w-28}" height="{h-28}" fill="none" stroke="#a89070" stroke-width="2"/>'
    yy = -h / 2 + 70
    if title:
        o += T(0, yy, title, tsize, "#2a1a10", family=SERIF); yy += tsize * 1.1
    for ln in lines:
        if ln == "~":
            o += "".join(f'<line x1="{-w/2+50}" y1="{yy + k*26 - 16}" x2="{w/2-50 - (60 if k==2 else 0)}" y2="{yy + k*26 - 16}" stroke="#8a7a60" stroke-width="5" stroke-linecap="round"/>' for k in range(3)); yy += 80
        else:
            o += T(0, yy, ln, tsize * 0.62, "#3a2a1a", family=SERIF); yy += tsize * 0.78
    if seal: o += C(w / 2 - 70, h / 2 - 70, 36, "#a82020", 5) + C(w / 2 - 70, h / 2 - 70, 22, "#c83030", 0)
    return g(o, x, y, s, rot=rot)


def tent(x, y, s=1.0, col="#ece6d6", t=0):
    o = P("M-150,0 L0,-210 L150,0 Z", col, 6) + P("M0,-210 L40,0 L-40,0 Z", shade(col, -0.25), 5)
    o += P(f"M0,-210 L{-20 + osc(t, 0.4, 4)},0", "none", 4)
    o += R(-4, -240, 8, 34, "#8a7a62", 3)
    return g(o, x, y, s)


def cannon(x, y, s=1.0, rot=0, fire=0.0, flip=False, t=0):
    o = C(-30, -40, 46, "#6a4a2a", 6) + "".join(f'<line x1="-30" y1="-40" x2="{-30+40*math.cos(k*math.pi/4):.0f}" y2="{-40+40*math.sin(k*math.pi/4):.0f}" stroke="{OL}" stroke-width="4"/>' for k in range(8))
    o += P("M-120,-20 L-30,-50 L-30,-30 Z", "#5a3a22", 5)
    barrel = R(-40, -24, 240, 48, "#2e3036", 6, 18) + R(180, -30, 30, 60, "#26282e", 5, 8) + R(-60, -20, 30, 40, "#2e3036", 5, 14)
    if fire > 0:
        barrel += glow(240, 0, 100 * fire, "#ffe080", 0.95)
        for k in range(5):
            barrel += C(250 + 70 * k * (1.2 - fire), -10 * k, 30 + 20 * k, "#e8e4dc", 0, f'opacity="{0.7*fire:.2f}"')
    o += g(barrel, -20, -70, 1, rot=-8 + rot)
    return g(o, x, y, s, flip=flip)


def rowboat(t, x, y, s=1.0, crew=(), oar=0.0):
    o = P("M-240,-60 L240,-60 Q220,10 160,20 L-180,20 Q-230,10 -240,-60 Z", "#7a5a3a", 6)
    o += P("M-236,-48 L236,-48", "none", 5, 'stroke="#a88a5a"')
    peeps = ""
    for i, k in enumerate(crew):
        peeps += g(person(t, **k, la=(40 + 30 * math.sin(t * 3 + i), 40), ra=(40 + 30 * math.sin(t * 3 + i), 40), blinkseed=i), -150 + i * 100, -20, 0.42)
    a = 30 * math.sin(t * 3 + oar)
    o2 = f'<g transform="rotate({a:.1f} -40 -60)"><line x1="-40" y1="-60" x2="-120" y2="60" stroke="#8a6a42" stroke-width="10"/></g>'
    return g(peeps + o + o2 + f'<path d="M-260,30 q60,-12 120,0 t120,0 t120,0 t120,0" stroke="#e8f2f4" stroke-width="5" fill="none" opacity="0.6"/>', x, y, s)


def warship(t, x, y, s=1.0, flip=False, ports_open=0.0, guns_out=0.0, fire=0.0, smoke=1.0, seed=0, name="", ens="ensign"):
    """Royal Navy steam frigate, side view facing right (bow at +x). waterline at y. ~1000 long at s=1."""
    o = ""
    # masts + rigging behind
    for mx, mh in ((-280, 620), (60, 680), (330, 560)):
        o += R(mx - 9, -mh, 18, mh, "#5a4030", 4)
        for k, yy in enumerate((-mh + 80, -mh + 220, -mh + 360)):
            yw = 150 - k * -40
            o += R(mx - yw, yy - 6, yw * 2, 12, "#5a4030", 3)
            o += E(mx, yy + 8, yw * 0.95, 14, "#ece6d6", 4)                      # furled sails
        o += f'<path d="M{mx},{-mh} L{mx-230},-110 M{mx},{-mh} L{mx+230},-110 M{mx},{-mh+80} L{mx-200},-110 M{mx},{-mh+80} L{mx+200},-110" stroke="#2a2420" stroke-width="2.5" opacity="0.8"/>'
    o += f'<path d="M330,-560 L560,-150" stroke="#2a2420" stroke-width="3"/>'
    # funnel + smoke
    o += R(-110, -330, 60, 220, "#2a2a2e", 5) + R(-112, -310, 64, 18, "#b8a070", 4)
    if smoke > 0:
        for k in range(7):
            ph = (t * 0.18 + k / 7 + seed * 0.1) % 1
            o += C(-80 - 360 * ph, -360 - 200 * ph + 20 * math.sin(k + t), 30 + 70 * ph, "#5a5a60", 0, f'opacity="{smoke*0.55*(1-ph):.2f}"')
    # hull
    hull = "M-500,-120 L520,-120 Q600,-110 640,-160 L610,-60 Q560,0 470,10 L-440,10 Q-500,-20 -500,-120 Z"
    o += P(hull, "#1c1c22")
    o += R(-490, -98, 1060, 34, "#ece6d6", 0) + f'<path d="M-490,-81 L570,-81" stroke="{OL}" stroke-width="2"/>'
    for k in range(15):
        px = -440 + k * 66
        if ports_open > 0:
            o += R(px, -96, 34, 30 * ports_open, "#0c0c10", 0)
            o += R(px, -96 - 26 * ports_open, 34, 26 * ports_open, "#ece6d6", 3)
            if guns_out > 0: o += R(px + 6, -90, 22, 28, "#2e3036", 3) if False else R(px + 4, -86, 26 + 0 * guns_out, 16, "#2e3036", 3, 6)
        else:
            o += R(px, -96, 34, 30, "#1c1c22", 3)
        if fire > 0 and k % 3 == seed % 3:
            o += C(px + 17 + 80 * fire, -80 + 20 * fire, 40 + 60 * (1 - fire), "#ece8e0", 0, f'opacity="{0.8*fire:.2f}"')
    o += P("M-500,-120 L-500,-180 L-430,-180 L-430,-120 Z", "#3a2e26", 5)                          # stern cabin
    o += "".join(R(-490 + k * 22, -170, 14, 26, "#e8d090", 2) for k in range(3))
    o += P("M640,-160 L820,-240", "none", 10, 'stroke="#5a4030"')                                     # bowsprit
    if name: o += T(-300, -20, name, 36, "#d8b048", family=SERIF)
    o += flag(ens, -520, -260, 120, 70, t, 0, seed) + R(-524, -280, 8, 170, "#5a4030", 3)
    o += f'<path d="M-520,10 q60,-14 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" stroke="#e8f2f4" stroke-width="6" fill="none" opacity="0.7"/>'
    return g(o, x, y + osc(t, 0.25, 6, seed), s, rot=osc(t, 0.2, 1.2, seed), flip=flip)


def gunport_close(t, out=1.0, fire=0.0):
    """big close-up of a frigate's side: port lids lift, cannon muzzles roll out."""
    o = R(-220, -220, 2360, 1600, "#1c1c22", 0)
    o += R(-220, 360, 2360, 200, "#ece6d6", 0) + R(-220, 352, 2360, 8, OL, 0) + R(-220, 556, 2360, 8, OL, 0)
    for k in range(5):
        x = 80 + k * 400
        o += R(x, 380, 220, 160, "#08080a", 5)
        o += g(R(0, 0, 220, 150, "#ece6d6", 6), x, 380, 1, rot=0) if out <= 0 else g(R(0, -150, 220, 150, "#ece6d6", 6), x, 380, 1, rot=-35 * ease(out))
        mz = 110 * ease(clamp(out * 1.3 - k * 0.08))
        o += C(x + 110, 460, 62 + 0.3 * mz, "#2e3036", 7) + C(x + 110, 460, 34 + 0.2 * mz, "#0a0a0c", 0)
    o += sea(900, t, "#4a7a94", "#2a5a74")
    return o


# ---------------------------------------------------------------- the map
MAP_VI = "M160,80 L640,80 L700,200 L780,330 L820,480 L800,600 L760,700 L690,770 L560,800 L160,840 Z"
MAP_ML = "M980,80 L1760,80 L1760,1000 L1280,1000 L1250,900 L1240,780 L1210,640 L1160,520 L1080,420 L1040,330 L1000,220 Z"
MAP_OP = "M160,940 L700,900 L1000,880 L1180,900 L1280,940 L1280,1000 L160,1000 Z"
MAP_IS = [(930, 690, 62, 96, -20), (1010, 610, 54, 40, 10), (1070, 690, 44, 70, 30), (980, 770, 38, 26, 0), (1050, 560, 30, 22, 0), (900, 590, 20, 30, 0)]
HARO = [(1000, 440), (900, 520), (850, 620), (830, 760), (760, 860), (500, 890)]
ROSA = [(1000, 440), (1100, 520), (1160, 640), (1170, 780), (1080, 860), (900, 880), (500, 890)]


def _poly(pts):
    return "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts)


def map_scene(t, par=0.0, chan=0.0, haro=0.0, rosa=0.0, quest=0.0, islands_hi=0.0, us_flag_=0.0, uk_flag_=0.0, ships=0.0,
              labels=1.0, owner=None, scratch=0.0, farm=0.0, frame=True):
    o = R(-220, -220, 2360, 1520, "#3a2a1e", 0) if frame else ""
    o += R(120, 40, 1680, 1000, "#e9dcb8", 8, 6)
    o += R(160, 80, 1600, 920, "#b9cfc8", 0)
    for k in range(6):   # sea hatching
        o += f'<path d="M{200+k*260},{900} q40,-10 80,0" stroke="#7a9a98" stroke-width="3" fill="none" opacity="0.6"/>'
    land = "#e2d2a4"; edge = "#6a5232"
    o += f'<path d="{MAP_VI}" fill="{land}" stroke="{edge}" stroke-width="5"/>'
    o += f'<path d="{MAP_ML}" fill="{land}" stroke="{edge}" stroke-width="5"/>'
    o += f'<path d="{MAP_OP}" fill="{land}" stroke="{edge}" stroke-width="5"/>'
    icol = mix("#e2d2a4", "#f0c040", islands_hi * (0.5 + 0.5 * math.sin(t * 5)))
    if owner == "us": icol = "#a8b8e0"
    for (x, y, rx, ry, rot) in MAP_IS:
        o += E(x, y, rx, ry, icol, 5, f'stroke="{edge}" transform="rotate({rot} {x} {y})"')
    if farm > 0: o += g(sheep(t, 0, 0, 1, 0.3, 1), 920, 700, 0.22 * farm)
    # mountains glyphs + forests
    for k in range(5):
        x = 1300 + k * 90; y = 200 + (k % 2) * 60
        o += f'<path d="M{x-30},{y+20} L{x},{y-24} L{x+30},{y+20}" fill="none" stroke="{edge}" stroke-width="4"/>'
    for k in range(6):
        x = 280 + k * 70; y = 300 + (k % 3) * 120
        o += f'<path d="M{x-14},{y+16} L{x},{y-18} L{x+14},{y+16} Z" fill="#8a9a6a" stroke="{edge}" stroke-width="2"/>'
    if labels > 0:
        lo = f'opacity="{labels:.2f}"'
        o += T(420, 520, "VANCOUVER ISLAND", 30, "#5a4228", family=SERIF, extra=lo)
        o += T(1440, 560, "WASHINGTON TERRITORY", 30, "#5a4228", family=SERIF, extra=lo)
        o += T(1380, 200, "BRITISH COLUMBIA", 30, "#5a4228", family=SERIF, extra=lo)
        o += T(700, 960, "STRAIT OF JUAN DE FUCA", 26, "#3a5a5a", family=SERIF, extra=lo)
        o += T(620, 820, "Victoria", 24, "#5a4228", family=SERIF, extra=lo) + C(680, 790, 7, "#5a4228", 0)
    # 49th parallel
    if par > 0:
        x_end = lerp(1760, 1000, ease(par))
        o += f'<path d="M1760,420 L{x_end:.0f},420" stroke="#b02020" stroke-width="8" stroke-dasharray="26 12"/>'
        o += T(1600, 400, "49°", 36, "#b02020", family=SERIF, extra=f'opacity="{clamp(par*2):.2f}"')
    def drawpath(pts, k, col, w=8, dash="20 12"):
        if k <= 0: return ""
        L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
        return f'<path d="{_poly(pts)}" stroke="{col}" stroke-width="{w}" fill="none" stroke-dasharray="{L*k:.0f} {L:.0f}" stroke-linecap="round"/>'
    if chan > 0:
        o += drawpath([(1000, 420), (1000, 440)] + [(780, 650), (520, 890)], chan, "#b02020", 7)
    o += drawpath(HARO, haro, "#2a4aa8", 12)
    o += drawpath(ROSA, rosa, "#b02020", 12)
    if haro > 0.8: o += T(770, 640, "HARO", 34, "#2a4aa8", family=SERIF, extra=f'opacity="{clamp((haro-0.8)*5):.2f}" transform="rotate(-70 770 640)"')
    if rosa > 0.8: o += T(1215, 690, "ROSARIO", 34, "#b02020", family=SERIF, extra=f'opacity="{clamp((rosa-0.8)*5):.2f}" transform="rotate(80 1215 690)"')
    if quest > 0:
        o += g(T(0, 0, "?", 220, "#b02020", family=SERIF, extra='stroke="#2a1a10" stroke-width="6"'), 990, 620, ease(quest) * (1 + 0.05 * math.sin(t * 6)))
    if uk_flag_ > 0: o += g(flag("uk", 0, -90, 90, 54, t, 110), 880, 650, ease(uk_flag_))
    if us_flag_ > 0: o += g(flag("us", 0, -90, 90, 54, t, 110), 1050, 700, ease(us_flag_))
    if ships > 0:
        for k, pth in enumerate((HARO, ROSA)):
            u = ((t * 0.12 + k * 0.4) % 1)
            n = len(pth) - 1; i = min(int(u * n), n - 1); f = u * n - i
            x = lerp(pth[i][0], pth[i + 1][0], f); y = lerp(pth[i][1], pth[i + 1][1], f)
            o += g(P("M-30,0 L30,0 L22,12 L-22,12 Z", "#3a2a1e", 3) + P("M0,0 L0,-40 L22,-8 Z", "#f4efe0", 3), x, y, 1.3 * ships)
    if scratch > 0:
        o += f'<path d="M760,500 L1220,820 M1220,500 L760,820" stroke="#b02020" stroke-width="18" stroke-linecap="round" opacity="{scratch:.2f}"/>'
    o += R(120, 40, 1680, 1000, "none", 10, 6, 'stroke="#5a4228"')
    o += R(140, 60, 1640, 960, "none", 3, 4, 'stroke="#8a7050"')
    return o


# ---------------------------------------------------------------- interiors
def office(t, window="harbour", col="#6a4a3a", lamp=False):
    """period office wall with a window and a desk across the bottom."""
    o = R(-220, -220, 2360, 1520, col, 0)
    o += "".join(R(-220 + k * 160, -220, 6, 1520, shade(col, -0.15), 0) for k in range(16))
    o += R(-220, 700, 2360, 30, shade(col, -0.3), 0)
    wx, wy, ww, wh = 1180, 140, 520, 440
    o += R(wx - 20, wy - 20, ww + 40, wh + 40, "#4a3424", 6)
    inner = ""
    if window == "harbour":
        inner += vgrad("wsk", [(0, "#a8c8dc"), (1, "#e8e4d4")], wx, wy, ww, wh) + sea(wy + 260, t, "#7aa4b8", "#5a8aa0", wx, wx + ww, 4, 0.4)
        inner += g(warship(t, 0, 0, 0.22, seed=3), wx + 260, wy + 300, 1)
        inner += conifers(wy + 250, 80, "#5a7a6a", 3, 10)
    elif window == "city":
        inner += vgrad("wsk2", [(0, "#b8c8d8"), (1, "#e8e0d0")], wx, wy, ww, wh)
        inner += R(wx + 120, wy + 180, 280, 260, "#e8e4dc", 5) + P(f"M{wx+100},{wy+180} L{wx+260},{wy+110} L{wx+420},{wy+180} Z", "#d8d4cc", 5)
        inner += "".join(R(wx + 140 + k * 46, wy + 210, 18, 200, "#f4f0ea", 3) for k in range(6))
    elif window == "lake":
        inner += vgrad("wsk3", [(0, "#a8c8e4"), (1, "#eef0f0")], wx, wy, ww, wh)
        inner += mountains(wy + 260, "#9ab0c4", True, 7, 160)
        inner += R(wx, wy + 260, ww, 200, "#6a9ab8", 0) + "".join(f'<path d="M{wx+40+k*90},{wy+300+k%2*40} q20,-4 40,0" stroke="#fff" stroke-width="3" opacity="0.5" fill="none"/>' for k in range(5))
    o += f'<clipPath id="wcl"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath><g clip-path="url(#wcl)">{inner}</g>'
    o += R(wx + ww / 2 - 6, wy, 12, wh, "#4a3424", 0) + R(wx, wy + wh / 2 - 6, ww, 12, "#4a3424", 0)
    o += R(wx - 40, wy + wh + 10, ww + 80, 26, "#5a4030", 5)
    o += P(f"M{wx-60},{wy-40} Q{wx-20},{wy+200} {wx-50},{wy+wh+40} L{wx-110},{wy+wh+40} L{wx-110},{wy-40} Z", "#7a2a2a", 5)  # curtain
    o += P(f"M{wx+ww+60},{wy-40} Q{wx+ww+20},{wy+200} {wx+ww+50},{wy+wh+40} L{wx+ww+110},{wy+wh+40} L{wx+ww+110},{wy-40} Z", "#7a2a2a", 5)
    o += g(R(-80, -110, 160, 220, "#c8b48a", 6) + R(-60, -90, 120, 180, "#8a7a6a", 0) + E(0, -30, 30, 40, "#5a4a3a", 0) + E(0, 50, 50, 40, "#5a4a3a", 0), 520, 300, 1)  # portrait
    if lamp: o += glow(300, 600, 260, "#ffcc80", 0.4)
    return o


def desk(y=860, col="#5a3a22"):
    return R(-220, y, 2360, 400, col, 7) + R(-220, y, 2360, 26, shade(col, 0.2), 0)


def quill_letter(t, text_lines=("General Harney,", "~", "~", "Send help."), write=1.0, title=""):
    o = R(-220, -220, 2360, 1520, "#5a3a22", 0) + "".join(f'<path d="M-220,{k*90} L2140,{k*90+30}" stroke="#4a2e1a" stroke-width="5" opacity="0.5"/>' for k in range(14))
    o += paper(960, 520, 900, 760, (), "", 1, -2)
    shown = ""
    yy = 260
    n = len(text_lines)
    for i, ln in enumerate(text_lines):
        k = clamp(write * n - i)
        if k <= 0: break
        if ln == "~":
            shown += f'<line x1="620" y1="{yy}" x2="{620 + 680*k:.0f}" y2="{yy}" stroke="#2a1a3a" stroke-width="5" stroke-linecap="round"/>'
        else:
            shown += f'<clipPath id="ql{i}"><rect x="560" y="{yy-70}" width="{800*k:.0f}" height="100"/></clipPath><g clip-path="url(#ql{i})">' + T(600, yy, ln, 58, "#2a1a3a", "start", family="Dancing Script") + "</g>"
        yy += 110
    o += g(shown, 0, 0, 1, rot=-2)
    i = min(int(write * n), n - 1); k = clamp(write * n - i)
    qx = 620 + 680 * k if text_lines[i] == "~" else 600 + 640 * k; qy = 260 + i * 110
    fg = g(P("M0,0 L-14,-30 Q60,-260 220,-330 Q140,-180 10,-20 Z", "#f4f0e6", 5) + P("M0,0 L-14,-30", "none", 6), qx, qy - 10 + 6 * math.sin(t * 20), 1)
    fg += g(R(-60, 0, 120, 80, "#2a2a30", 6, 10) + E(0, 2, 60, 14, "#1a1a20", 5), 1500, 820, 1)
    return o, fg


# ---------------------------------------------------------------- composite set pieces
def wide_island(t, ships=0, camp=0.0, fort=0.0, mode="day", ship_x0=1200, ports=0.0, smoke=1.0, seed=0, mist=0.0):
    """from the water: the island with its hill (American camp), the bay with warships in front."""
    bg = sky(mode, seed, t) + mountains(520, "#9aaec0" if mode != "dusk" else "#8a7a98", True, seed + 2, 240)
    bg += sea(500, t)
    bg += island(-200, 1500, 640, 260, seed=seed)
    if camp > 0:
        for k in range(int(6 * camp)):
            bg += tent(380 + k * 70, 470 + (k % 2) * 16, 0.28)
        bg += flag("us", 600, 330, 70, 42, t, 150)
    if fort > 0:
        bg += P("M300,520 Q520,470 760,520 L760,540 L300,540 Z", "#8a7a4a", 4)
        bg += "".join(g(cannon(0, 0, 1, 0, 0, False, t), 360 + k * 90, 520, 0.16) for k in range(int(5 * fort)))
    fg = ""
    for k in range(ships):
        x = ship_x0 + k * 260 - (k % 2) * 120; y = 690 + (k % 3) * 60 + k * 18
        fg += warship(t, x, y, 0.3 + 0.04 * k, flip=True, ports_open=ports, guns_out=ports, smoke=smoke, seed=k)
    if mist: fg += tint("#e8eef0", mist)
    return bg, fg


def landing(t, k=1.0):
    """rowboats with US soldiers reaching the beach by the company wharf; men wading ashore."""
    bg = sky("day", 2, t) + mountains(470, "#9aaec0", True, 4, 200) + sea(470, t)
    bg += island(500, 2300, 620, 200, seed=7)
    bg += R(1150, 560, 520, 26, "#8a6a4a", 5) + "".join(R(1170 + i * 70, 586, 14, 90, "#6a4a32", 3) for i in range(8))   # wharf
    bg += beach(720)
    fg = ""
    for i in range(3):
        bx = lerp(-300 - i * 200, 500 + i * 340, ease(clamp(k * 1.2 - i * 0.12))); by = 820 + i * 50
        fg += rowboat(t + i, bx, by, 0.9, [SOLDIER, SOLDIER2, SOLDIER], i)
    for i in range(3):
        wk = clamp((k - 0.55) * 2.5 - i * 0.2)
        if wk > 0:
            fg += man(t, SOLDIER if i % 2 else SOLDIER2, 900 + i * 220 + 200 * wk, 960, 0.6, walk=t * 1.2 + i, la=(20, 40), ra=(150, 60), blinkseed=i, face="neutral")
    return bg, fg


def camp_scene(t, tents=6, raise_=1.0, men=True, ships=0, notice=False):
    """Pickett's camp on the open slope above the bay, flag going up."""
    bg = sky("day", 5, t) + sea(520, t) + mountains(520, "#9aaec0", True, 9, 200)
    if ships: bg += "".join(warship(t, 1500 + k * 220, 560 + k * 14, 0.16, flip=True, seed=k) for k in range(ships))
    bg += meadow(600, t, 3, "#9aa864", "#c8c080")
    for k in range(tents):
        bg += tent(300 + k * 210, 700 + (k % 2) * 40, 0.85, t=t)
    fg = R(1270, 330, 16, 560, "#e0d8c8", 4) + flag("us", 1284, lerp(860, 340, ease(raise_)), 200, 120, t, 0)
    if men:
        fg += man(t, SOLDIER, 1180, 960, 0.62, la=(150, 30), ra=(160, 30), look=(0.6, -1), blinkseed=1)
        fg += man(t, SOLDIER2, 1440, 980, 0.62, la=(10, 20), ra=(178, 10), look=(-0.6, -1), face="smile", blinkseed=2)
        fg += man(t, PICKETT, 760, 1000, 0.7, la=(15, 30), ra=(8, 20), look=(0.8, -0.6), blinkseed=3)
    return bg, fg


def notice_board(t, k=1.0):
    bg = sky("day", 6, t) + sea(560, t) + meadow(640, t, 4, "#9aa864", "#c8c080") + "".join(tent(200 + i * 300, 760, 0.6) for i in range(5))
    fg = R(900, 300, 40, 800, "#7a5a3a", 6)
    fg += paper(920, 470, 780, 520, ("This being United States", "territory, no laws other", "than those of the United States", "will be recognized..."), "PROCLAMATION", 1, -1, tsize=62)
    hk = seg(t, 0, 0.4)
    fg += g(R(-14, -90, 28, 120, "#6a4a2a", 5, 6) + R(-50, -120, 100, 50, "#3a3a40", 5, 6), 600 + 40 * math.sin(t * 9) * (1 - seg(t, 1.0, 1.4)), 260, 1, rot=-30 + 30 * abs(math.sin(t * 9)))
    return bg, fg


def frigate_hero(t, ports=0.0, name="HMS TRIBUNE", mode="day"):
    bg = sky(mode, 8, t) + mountains(560, "#9aaec0", True, 3, 200) + sea(560, t) + island(1200, 2300, 600, 120, seed=2)
    fg = warship(t, 860 + 30 * t, 860, 1.0, ports_open=ports, guns_out=ports, name=name)
    fg += sea(960, t, "#4a7a94", "#2a5a74", n=4, op=0.6)
    return bg, fg


def deck(t, who=HORNBY, scope=0.0, face="neutral", mouth=0.0, ships=1, look=(0.8, -0.2), mode="day", gesture=0.0):
    """on the quarterdeck: officer at the rail, sea and island beyond."""
    bg = sky(mode, 9, t) + mountains(560, "#9aaec0", True, 5, 200) + sea(560, t)
    bg += island(-200, 1100, 640, 180, seed=4) + "".join(tent(240 + k * 60, 520 + (k % 2) * 10, 0.22) for k in range(5))
    if ships: bg += warship(t, 1500, 640, 0.3, flip=True, seed=5)
    fg = R(-220, 860, 2360, 400, "#8a6a42", 6) + "".join(f'<line x1="{-220+k*120}" y1="860" x2="{-220+k*120}" y2="1300" stroke="#6a4e30" stroke-width="4"/>' for k in range(22))
    fg += R(-220, 700, 2360, 24, "#5a4030", 6) + "".join(R(-200 + k * 90, 720, 14, 150, "#5a4030", 4) for k in range(26))
    ra = (lerp(10, 100, scope), lerp(20, 140, scope)) if scope else (10 + 80 * gesture, 30 + 40 * gesture)
    hi = ""
    if scope: hi = g(R(0, -16, 220, 32, "#b89040", 5, 10) + R(200, -22, 40, 44, "#2a2a2e", 5, 6), 120, -470, 1, rot=-18)
    fg += man(t, who, 960, 1120, 1.25, face=face, mouth=mouth, look=look, la=(12, 30), ra=ra, extra=hi, blinkseed=4)
    return bg, fg


def portrait(t, kit, bgfn, face="neutral", look=(0, 0), mouth=0.0, la=(12, 40), ra=(12, 40), tilt=0.0, x=960, s=1.6, extra="", y=1210):
    bg = bgfn(t)
    fg = man(t, kit, x, y, s, face=face, look=look, mouth=mouth, la=la, ra=ra, tilt=tilt, extra=extra, blinkseed=2)
    return bg, fg


def bg_island_hill(t):
    return sky("day", 4, t) + mountains(540, "#9aaec0", True, 6, 220) + sea(560, t) + meadow(620, t, 2, "#9aa864", "#c8c080") + "".join(tent(200 + k * 260, 720 + (k % 2) * 20, 0.5) for k in range(7))


def bg_homestead(t):
    return sky("day", 1, t) + mountains(520, "#9aaec0", True, 1, 200) + conifers(600, 220, "#3e5a46", 1) + meadow(640, t, 1, "#8aa860", "#b8b878") + cabin(1400, 760, 0.9, 1, t) + fence(200, 900, 780, 0.7)


def bg_farm(t):
    return sky("day", 3, t) + mountains(520, "#9aaec0", True, 2, 200) + sea(540, t) + meadow(600, t, 5, "#9ab468", "#c8c888") + farmhouse(1500, 720, 0.7, t)


def farmhouse(x, y, s, t):
    o = R(-260, -260, 520, 260, "#e8e0cc", 6) + P("M-300,-260 L0,-420 L300,-260 Z", "#7a3a2a", 7)
    o += R(-40, -150, 80, 150, "#5a4030", 5) + "".join(R(-220 + k * 330, -200, 90, 80, "#3a4a5a", 5) for k in range(2))
    o += R(-200, -300, 0, 0, "none") + R(340, -500, 12, 500, "#d8d0c0", 4) + flag("hbc", 352, -490, 180, 108, t, 0)
    return g(o, x, y, s)


def bg_victoria(t): return office(t, "harbour", "#6a4a3a")
def bg_dc(t): return office(t, "city", "#4a5a4a")
def bg_geneva(t): return office(t, "lake", "#5a4a5a")
