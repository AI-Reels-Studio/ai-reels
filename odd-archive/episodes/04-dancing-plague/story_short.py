"""Odd Archive #4: the dancing plague of 1518, Strasbourg (portrait Short, retention-test build).
Visible world slice at z=1 is ~608 x 1080 around cx. Captions sit ~y 700 (world, z=1): faces above that."""
from scenery import *
from rig2 import shade

RED = ["couldn't stop", "no music", "thirty more", "four hundred", "overheated blood", "Dance it out", "musicians",
       "more people dance", "banned music", "red shoes", "stress", "it all began"]
HOOK = {"text": "COULDN'T STOP?", "red": ["STOP?"], "seconds": 2.4}
LOOK = dict(base="day", sat=0.86, hi=(1.0, 0.96, 0.86), sh=(0.05, 0.03, 0.02), vig=0.45, grain=0.03)
DOF = 2.2

# ------------------------------------------------------------------ cast (1518 clothes)
TROFFEA = dict(top="#7a4a3a", legs="#5a3a30", hair="#6a4424", style="bun", shoes="#3a2a1e")
NEIGH_W = [dict(top="#4a5a7a", legs="#3a4660", hair="#3a2a1a", style="bun", shoes="#3a2a1e"),
           dict(top="#7a6a3a", legs="#5a4e2e", hair="#8a5a2a", style="bun", shoes="#3a2a1e"),
           dict(top="#5a7a5a", legs="#3e5a42", hair="#2a1e16", style="bun", shoes="#3a2a1e")]
NEIGH_M = [dict(top="#6a3a3a", legs="#3a3a46", hair="#4a3424", style="short", shoes="#2a2018", hat="flatcap", hat_col="#4a3a2e"),
           dict(top="#3a5a6a", legs="#4a3a2a", hair="#8a6a4a", style="short", shoes="#2a2018", hat="flatcap", hat_col="#7a3a2a"),
           dict(top="#7a6a4a", legs="#3a3a30", hair="#2a2018", style="curly", shoes="#2a2018")]
DOCTOR = dict(top="#2a2230", legs="#2a2230", hair="#9a9488", style="short", shoes="#1a1418", hat="wide", hat_col="#1e1a22", whiskers="beard", whisk_col="#8a8478")
COUNCIL = dict(top="#6a1e22", legs="#3a1a1e", hair="#d8d2c6", style="bald", shoes="#1a1418", whiskers="beard", whisk_col="#e0dace")
PRIEST = dict(top="#1e1c22", legs="#1e1c22", hair="#5a4a3a", style="bald", shoes="#1a1418")
PIPER = dict(top="#a8442e", legs="#e0c890", hair="#c88a4a", style="curly", shoes="#2a2018", hat="flatcap", hat_col="#2e5a3a")
DRUMMER = dict(top="#e0c890", legs="#7a2e2e", hair="#2a1e16", style="short", shoes="#2a2018", hat="flatcap", hat_col="#a8442e")
FIDDLER = dict(top="#3e5a3a", legs="#a88a4a", hair="#6a4424", style="spiky", shoes="#2a2018")

DEFS = ('<radialGradient id="dust" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#e8d8b8" stop-opacity="0.7"/>'
        '<stop offset="1" stop-color="#e8d8b8" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="heat" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff5a2a" stop-opacity="0.8"/>'
        '<stop offset="1" stop-color="#ff5a2a" stop-opacity="0"/></radialGradient>')


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


def skirt(col, apron="#e8dcc4", sway=0.0):
    """long 16th-c. skirt + apron drawn over the rig's legs (feet at 0, hip -175)."""
    sw = 22 * sway
    o = P(f"M-74,-200 Q-96,-110 {-118+sw:.0f},-14 Q0,6 {118+sw:.0f},-14 Q96,-110 74,-200 Z", col, 7)
    o += P(f"M-30,-190 Q{-40+sw*0.5:.0f},-90 {-46+sw:.0f},-24 M30,-190 Q{40+sw*0.5:.0f},-90 {46+sw:.0f},-24", "none", 5, f'stroke="{shade(col, -0.3)}"')
    o += P(f"M-50,-196 Q-60,-120 {-62+sw*0.7:.0f},-60 Q0,-48 {62+sw*0.7:.0f},-60 Q60,-120 50,-196 Z", apron, 5)
    return o


def robe(col):
    return P("M-90,-210 Q-104,-100 -110,-10 Q0,6 110,-10 Q104,-100 90,-210 Z", col, 7) + P("M0,-200 L0,-14", "none", 5, f'stroke="{shade(col, -0.35)}"')


def coif(col="#f2ebdc"):
    """white linen cap over the rig's head (head centre y -457, r 104)."""
    return P("M-116,-430 Q-124,-590 0,-596 Q124,-590 116,-430 Q100,-500 0,-508 Q-100,-500 -116,-430 Z", col, 6) + \
        P("M-104,-470 Q0,-540 104,-470", "none", 4, 'stroke="#c8bea8"')


def dancer(t, k=0, cast=None, woman=True, speed=1.0, face="worried", tired=0.0, mouth=None, back=False, ampl=1.0):
    """frantic dance: hopping, arms flailing, head rolling."""
    ph = t * 2.2 * speed + k * 0.37
    la = (120 + 50 * ampl * math.sin(ph * 6.28), -30 + 30 * math.sin(ph * 6.28 + 1))
    ra = (110 + 55 * ampl * math.sin(ph * 6.28 + 2.4), -20 + 30 * math.sin(ph * 6.28 + 3))
    if tired: la = (lerp(la[0], 40, tired), la[1]); ra = (lerp(ra[0], 50, tired), ra[1])
    c = dict(cast or TROFFEA)
    ex = ""
    if woman: ex = skirt(shade(c["top"], -0.1), sway=math.sin(ph * 6.28)) + coif()
    m = mouth if mouth is not None else 0.25 + 0.2 * abs(math.sin(ph * 9))
    fig = person(t, face=face, look=(0.4 * math.sin(ph * 3), -0.3), la=la, ra=ra, tilt=14 * ampl * math.sin(ph * 6.28 + 0.5),
                 walk=ph * 2, mouth=m, back=back, blinkseed=k, extra_front=ex, **c)
    hop = -abs(math.sin(ph * 6.28)) * 26 * ampl
    return g(fig, 0, hop, 1, rot=5 * ampl * math.sin(ph * 3.14))


# ------------------------------------------------------------------ the town
def house(x, base, w, h, wall, beam="#4a2e1e", roof="#8a3a2a", seed=0, shutters="#3e5a4a", lit=False):
    """Alsatian half-timbered house: steep roof, jettied upper floor, beams, small windows."""
    o = R(x, base - h, w, h, wall, 6)
    o += P(f"M{x-24},{base-h} L{x+w/2},{base-h-h*0.75} L{x+w+24},{base-h} Z", roof, 6)
    o += "".join(f'<line x1="{x + w/2 - (k+1)*w/9:.0f}" y1="{base-h-h*0.75 + (k+1)*h*0.75/5:.0f}" x2="{x + w/2 + (k+1)*w/9:.0f}" y2="{base-h-h*0.75 + (k+1)*h*0.75/5:.0f}" stroke="{shade(roof,-0.3)}" stroke-width="4"/>' for k in range(4))
    o += R(x + w * 0.4, base - h - h * 0.5, w * 0.2, h * 0.22, wall, 5) + R(x + w * 0.45, base - h - h * 0.46, w * 0.1, h * 0.14, "#2a2230", 3)   # dormer
    for fl in range(3):
        y = base - h + fl * h / 3
        o += f'<line x1="{x}" y1="{y:.0f}" x2="{x+w}" y2="{y:.0f}" stroke="{beam}" stroke-width="12"/>'
        for k in range(5):
            bx = x + k * w / 4
            o += f'<line x1="{bx:.0f}" y1="{y:.0f}" x2="{bx:.0f}" y2="{y + h/3:.0f}" stroke="{beam}" stroke-width="10"/>'
            if k < 4 and (k + fl + seed) % 2:
                o += f'<line x1="{bx:.0f}" y1="{y + h/3:.0f}" x2="{bx + w/4:.0f}" y2="{y:.0f}" stroke="{beam}" stroke-width="8"/>'
        if fl < 2:
            for k in (0, 2):
                wx = x + (k + 0.5) * w / 4 - 22
                o += R(wx, y + h / 9, 44, h / 7, "#ffd88a" if lit else "#3a3440", 4) + R(wx - 22, y + h / 9, 20, h / 7, shutters, 4) + R(wx + 46, y + h / 9, 20, h / 7, shutters, 4)
                o += f'<line x1="{wx+22}" y1="{y + h/9:.0f}" x2="{wx+22}" y2="{y + h/9 + h/7:.0f}" stroke="{OL}" stroke-width="3"/>'
    o += R(x + w * 0.62, base - h / 3 + 20, w * 0.22, h / 3 - 20, "#4a3020", 5, 6) + C(x + w * 0.66, base - h / 6, 4, "#c8a040", 0)
    o += P(f"M{x},{base-h} L{x+w},{base-h}", "none", 4, 'stroke="#000" stroke-opacity="0.2"')
    return o


def spire(x, base, s=1.0):
    s *= 0.8
    """Strasbourg cathedral far away: one tall pink sandstone tower with an openwork spire."""
    c = "#c89a8a"
    o = R(x - 60 * s, base - 520 * s, 120 * s, 520 * s, c, 4) + R(x - 110 * s, base - 300 * s, 220 * s, 300 * s, c, 4)
    o += P(f"M{x-50*s},{base-520*s} L{x},{base-820*s} L{x+50*s},{base-520*s} Z", c, 4)
    o += "".join(f'<line x1="{x - 40*s + k*20*s:.0f}" y1="{base - 500*s:.0f}" x2="{x - 40*s + k*20*s:.0f}" y2="{base - 340*s:.0f}" stroke="#8a6a62" stroke-width="{4*s:.1f}"/>' for k in range(5))
    o += C(x, base - 200 * s, 40 * s, "#8a6a62", 3)
    return g(o, 0, 0, op=0.75)


def street(t, cobbles=True, crowd_bg=0, spire_x=980):
    o = vgrad("sky", [(0, "#7ab0d8"), (0.7, "#cfe2ea"), (1, "#f3e6cc")]) + clouds("#ffffff", 0.45, 150, 2, t)
    o += spire(spire_x, 470, 0.95) + glow(1300, 120, 220, "#fff4cc", 0.6)
    cols = ["#e8dcc0", "#e6c8a0", "#d8d0b8", "#f0e2c2", "#e0bfa0", "#ead8b0"]
    roofs = ["#8a3a2a", "#6a4a3a", "#9a4a32", "#7a3a30"]
    xs = [-200, 120, 380, 1240, 1500, 1760]
    for k, x in enumerate(xs):
        w = 250 if k < 3 else 240
        o += house(x, 720, w, 460 + 30 * (k % 2), cols[k], roof=roofs[k % 4], seed=k, shutters=["#3e5a4a", "#7a3a2a", "#3a4a6a"][k % 3])
    # far street opening with houses receding
    o += house(640, 640, 150, 300, "#e2d2b4", seed=2, roof="#7a4434") + house(1060, 640, 150, 290, "#dcc4a4", seed=3, roof="#8a4a36")
    o += P("M630,640 L1250,640 L1500,730 L380,730 Z", "#b8a688", 0)
    # laundry line + hanging sign
    o += P(f"M380,330 Q820,{390 + 6*math.sin(t*2):.0f} 1240,330", "none", 3, 'stroke="#3a3030"')
    for k in range(5):
        lx = 470 + k * 170; ly = 352 + 50 * math.sin(k / 4 * math.pi) * 0.4
        o += R(lx, ly, 60, 70 + 10 * (k % 2), ["#f0ece0", "#c8d8e8", "#e8c8b0"][k % 3], 4, 4, f'transform="rotate({3*math.sin(t*2+k):.1f} {lx+30} {ly})"')
    o += P("M1240,420 L1150,420", "none", 8, 'stroke="#2a2a2a"') + g(R(-45, 0, 90, 70, "#c8a040", 5, 6) + C(0, 35, 18, "#7a3a2a", 4), 1170, 430, rot=4 * math.sin(t * 1.5))
    o += vgrad("cob", [(0, "#a89878"), (1, "#7a6a54")], -200, 720, W + 400, 600)
    if cobbles:
        for j in range(9):
            y = 730 + j * (14 + j * 5)
            for k in range(40):
                cx_ = -200 + k * (60 + j * 8) + (j % 2) * 30
                o += E(cx_, y, 20 + j * 3, 6 + j * 1.6, "#9a8a6c" if (k + j) % 3 else "#8a7a60", 2.5)
    for k in range(crowd_bg):
        fx = 520 + k * 95 + 20 * math.sin(k * 3); s = 0.28 + 0.02 * (k % 3)
        o += g(dancer(t, k + 10, (NEIGH_W + NEIGH_M)[k % 6], woman=k % 2 == 0, ampl=0.8), fx, 760 + 8 * (k % 2), s)
    return o


def onlooker(t, x, y, s, cast, woman=False, k=0, face="scared", look=(0, 0)):
    ex = (skirt(shade(cast["top"], -0.1)) + coif()) if woman else ""
    return g(person(t, face=face, look=look, la=(20, 60), ra=(25, 70), blinkseed=k, extra_front=ex, **cast), x, y, s)


# ------------------------------------------------------------------ scenes
def troffea_wide(t):
    bg = street(t)
    bg += onlooker(t, 1210, 860, 0.5, NEIGH_M[0], False, 1, "scared", (-1, 0)) + onlooker(t, 700, 850, 0.46, NEIGH_W[1], True, 2, "worried", (1, 0))
    fg = g(dancer(t, 0, TROFFEA, face="worried"), 960, 960, 0.74)
    return bg, fg


def feet(t):
    """close on her worn shoes slapping the cobbles."""
    bg = street(t, cobbles=False) + vgrad("cob2", [(0, "#9a8a6c"), (1, "#6a5a48")], -200, 600, W + 400, 800)
    for j in range(6):
        for k in range(14):
            bg += E(400 + k * 110 + (j % 2) * 55, 640 + j * 90, 52, 26 + j * 3, "#9a8a6c" if (k + j) % 3 else "#8a7a60", 4)
    fg = ""
    for side, ph in ((-1, 0.0), (1, 0.5)):
        u = abs(math.sin((t * 2.2 + ph) * math.pi * 2))
        x = 960 + side * 110 + 20 * math.sin(t * 4); y = 940 - 120 * u
        fg += P(f"M{x-20},{y-260} L{x-26},{y-30} L{x+26},{y-30} L{x+20},{y-260} Z", "#f1c7a0", 6)
        fg += P(f"M{x-70},{y} Q{x-80},{y-50} {x-20},{y-60} L{x+40},{y-58} Q{x+90},{y-40} {x+90},{y} Z", "#3a2a1e", 7)
        fg += P(f"M{x-30},{y-40} L{x+20},{y-44}", "none", 5, 'stroke="#6a5040"')
        if u < 0.2: fg += f'<ellipse cx="{x:.0f}" cy="{y+10:.0f}" rx="{90 + 200*(0.2-u)}" ry="18" fill="url(#dust)"/>'
    hem = P(f"M560,{430 + 10*math.sin(t*9)} Q960,{490 + 30*math.sin(t*4.4)} 1360,{430 + 10*math.cos(t*9)} L1360,-200 L560,-200 Z", "#6a3e30", 8)
    fg += hem + P(f"M600,{450} Q960,{510 + 30*math.sin(t*4.4)} 1320,450", "none", 6, 'stroke="#4a2a20"')
    return bg, fg


def silent_street(t):
    """wide: town square, a musician asleep with his lute untouched; she dances alone."""
    bg = street(t)
    lute = E(0, 0, 60, 80, "#a8743a", 6) + C(0, -10, 18, "#3a2418", 4) + R(-10, -200, 20, 130, "#6a4424", 5) + R(-18, -230, 36, 34, "#4a2e1e", 5)
    bg += g(person(t, face="sleep", la=(10, 20), ra=(10, 30), sit=True, **NEIGH_M[2]), 1180, 880, 0.62) + g(lute, 1290, 850, 0.6, rot=-20)
    bg += "".join(T(1200 + 30 * k, 520 - 40 * k - 20 * ((t * 0.6 + k * 0.3) % 1), "z", 40 - 8 * k, "#3a3040", extra=f'opacity="{1 - ((t * 0.6 + k*0.3) % 1):.2f}"') for k in range(3))
    fg = g(dancer(t, 0, TROFFEA, face="worried"), 900, 940, 0.6)
    return bg, fg


def troffea_close(t, c=None):
    bg = street(t, crowd_bg=0)
    sweat = "".join(C(-80 + 160 * rnd(k, 3), -520 + ((t * 1.2 + rnd(k, 4)) % 1) * 140, 8, "#bfe0ff", 3) for k in range(5))
    fig = g(dancer(t, 0, TROFFEA, face="worried", tired=0.4, ampl=0.6, mouth=0.5), 0, 0)
    fg = g(fig + sweat, 960, 1310, 2.0)
    return bg, fg


def crowd_joins(t):
    bg = street(t)
    fg = ""
    spots = [(700, 860, 0.42, 1), (1230, 870, 0.44, 2), (860, 930, 0.52, 3), (1100, 950, 0.55, 4), (620, 1010, 0.62, 5), (1320, 1020, 0.62, 6)]
    for i, (x, y, s, k) in enumerate(spots):
        come = seg(t, 0.2 + 0.35 * i, 0.6 + 0.35 * i)     # each joins in turn
        cast = (NEIGH_W + NEIGH_M)[i % 6]
        if come > 0.5: fg += g(dancer(t, k, cast, woman=i % 2 == 0), x, y, s)
        else: fg += onlooker(t, x, y, s, cast, i % 2 == 0, k, "scared", (0.5, 0))
    fg += g(dancer(t, 0, TROFFEA), 960, 940, 0.66)
    return bg, fg


def chronicle(t):
    """a monk's chronicle: tally marks run to CCCC."""
    bg = R(-200, -200, W + 400, H + 400, "#4a3020", 0) + "".join(f'<line x1="-200" y1="{k*70}" x2="2200" y2="{k*70+30}" stroke="#3a2418" stroke-width="6"/>' for k in range(18))
    bg += glow(1300, 300, 400, "#ffc870", 0.5) + g(R(-20, -120, 40, 120, "#efe0c0", 4) + glow(0, -150, 40, "#ffd27a", 0.9) + P("M0,-150 Q10,-170 0,-190 Q-10,-170 0,-150 Z", "#ffb030", 3), 1320, 420)
    page = R(-300, -400, 600, 820, "#efe2c4", 6, 6) + R(-270, -370, 540, 760, "none", 3, 0, 'stroke="#a8401e"')
    page += T(0, -310, "Anno 1518", 44, "#7a1e14", family="DejaVu Serif") + T(0, -268, "Strassburg", 30, "#2a2218", weight=400, family="DejaVu Serif")
    page += "".join(f'<line x1="-230" y1="{-220 + k*34}" x2="{190 - (k*41)%120}" y2="{-220 + k*34}" stroke="#8a826c" stroke-width="5"/>' for k in range(4))
    n = int(clamp(seg(t, 0.1, 1.5)) * 40)
    for k in range(n):
        row, col = divmod(k, 10)
        x = -220 + col * 46 + (row % 2) * 6; y = -50 + row * 70
        page += f'<line x1="{x}" y1="{y}" x2="{x+4}" y2="{y+52}" stroke="#2a2218" stroke-width="7" stroke-linecap="round"/>'
    page += T(0, 300, "CCCC", 96, "#b02418", family="DejaVu Serif", extra=f'opacity="{seg(t, 1.5, 1.8):.2f}"')
    fg = g(page, 960, 560, 1.0, rot=-2)
    quill = P("M0,0 L-14,-60 Q-40,-240 60,-330 Q30,-200 14,-60 Z", "#f2ece0", 5) + P("M0,0 L-6,-120", "none", 3)
    qx = 960 - 220 + (n % 10) * 46 if n < 40 else 1120; qy = 560 - 50 + (n // 10) * 70 + 20
    fg += g(quill, qx + 6 * math.sin(t * 18), qy, 1.0, rot=20)
    return bg, fg


def doctor(t, c=None, close=False):
    """physician in his study: a flask of blood glowing hot."""
    bg = R(-200, -200, W + 400, H + 400, "#5a4434", 0) + R(-200, 760, W + 400, 600, "#3e2e22", 0)
    bg += R(560, 200, 260, 320, "#2a2018", 6) + "".join(R(580, 220 + k * 70, 220, 50, ["#7a2a2a", "#2a4a6a", "#6a5a2a", "#3a5a3a"][k], 4) for k in range(4))
    bg += R(1200, 220, 200, 260, "#c8e0f0", 6) + "".join(f'<line x1="{1200 + k*50}" y1="220" x2="{1200 + k*50}" y2="480" stroke="#4a3424" stroke-width="8"/>' for k in range(1, 4))
    bg += light_shafts(1300, 220, ang=25, n=3, t=t)
    bg += R(500, 760, 920, 40, "#6a4a30", 6)
    m = c.talk * 0.8 if c is not None else 0.3
    flask = E(0, 0, 46, 54, "#e8f0f0", 5, 'opacity="0.9"') + E(0, 10, 40, 38, "#b01a1a", 0) + R(-12, -100, 24, 60, "#e8f0f0", 5)
    flask += "".join(f'<ellipse cx="{8*math.sin(t*3+k)}" cy="{-120 - ((t*0.8 + k*0.33) % 1)*120:.0f}" rx="{14 + 20*((t*0.8+k*0.33)%1):.0f}" ry="{10+12*((t*0.8+k*0.33)%1):.0f}" fill="#e8e0d8" opacity="{0.7*(1-((t*0.8+k*0.33)%1)):.2f}"/>' for k in range(3))
    flask = g(glow(0, 0, 120, "#ff4a1a", 0.35 + 0.15 * math.sin(t * 5)) + flask, 0, 0)
    fig = person(t, face="neutral" if not close else "angry", look=(0.6, -0.2) if not close else (0, 0), la=(10, 30), ra=(120, -40), mouth=m,
                 extra_front=robe(DOCTOR["top"]), **DOCTOR)
    fg = g(fig, 900, 1210 if close else 1150, 2.05 if close else 1.6)
    if not close:
        fg += g(flask, 1180, 560 + 6 * math.sin(t * 2), 1.2)
    return bg, fg


def stage(t, jig=True, packed=False):
    """market square stage: piper, drummer, fiddler; dancers below."""
    bg = street(t, crowd_bg=6 if packed else 0)
    st = R(-420, -40, 840, 40, "#8a6440", 6) + R(-420, 0, 840, 120, "#6a4a30", 6) + "".join(f'<line x1="{-420 + k*105}" y1="0" x2="{-420 + k*105}" y2="120" stroke="#3e2a1a" stroke-width="6"/>' for k in range(9))
    st += P("M-440,-40 L-440,-420 M440,-40 L440,-420", "none", 14, 'stroke="#4a3020"') + P(f"M-460,-420 Q0,{-380 + 8*math.sin(t*2)} 460,-420 L460,-360 Q0,-320 -460,-360 Z", "#a8302a", 6)
    st += "".join(P(f"M{-460 + k*92},-360 l46,40 l46,-40", "#e8c060", 4) for k in range(10))
    beat = abs(math.sin(t * 6.28 * 1.6)) if jig else 0
    pipe = R(-8, -60, 16, 130, "#5a3a20", 4) + E(0, 70, 14, 10, "#3a2414", 3)
    drum = E(0, 0, 70, 24, "#e8dcc0", 5) + R(-70, 0, 140, 80, "#a8442e", 5) + E(0, 80, 70, 24, "#7a3020", 5)
    fid = E(0, 0, 40, 60, "#a8642a", 5) + R(-6, -150, 12, 110, "#3a2414", 4) + P(f"M{-90 + 60*math.sin(t*14) if jig else -60},-40 L{90 + 60*math.sin(t*14) if jig else 60},20", "none", 4)
    musicians = g(person(t, face="smile", look=(0, 0), la=(25, 130), ra=(25, 140), tilt=4 * beat, mouth=0, hand_items=g(pipe, 0, -320, 1.0, rot=-10), **PIPER), -220, -40, 0.62)
    musicians += g(person(t, face="smile", la=(60, 50), ra=(40 + 40 * beat, 60), tilt=-3 * beat, mouth=0.2, hand_items=g(drum, 0, -280, 1.0), **DRUMMER), 40, -40 - 6 * beat, 0.62)
    musicians += g(person(t, face="neutral", la=(140, -80), ra=(70 + 20 * math.sin(t * 14) if jig else 70, 60), tilt=6, mouth=0, hand_items=g(fid, -90, -280, 1, rot=-40), **FIDDLER), 280, -40, 0.62)
    bg += g(st + musicians, 960, 740, 0.9)
    fg = ""
    n = 9 if packed else 5
    for i in range(n):
        row = i % 3; s = (0.42, 0.52, 0.64)[row]; y = (900, 990, 1080)[row]
        x = 620 + ((i * 197) % 740)
        fg += g(dancer(t, i + 3, (NEIGH_W + NEIGH_M)[i % 6], woman=i % 2 == 0), x, y, s)
    if jig:
        for k in range(3):
            ph = (t * 0.7 + k * 0.3) % 1
            note = E(0, 0, 16, 12, "#2a2218", 0, 'transform="rotate(-20)"') + R(12, -56, 6, 56, "#2a2218", 0) + P("M15,-56 q24,10 18,34", "none", 6, 'stroke="#2a2218"')
            fg += g(note, 760 + 200 * k + 30 * math.sin(t * 3 + k), 520 - ph * 160, 1.2, op=1 - ph)
    return bg, fg


def herald(t, c=None):
    """councillor nails up the ban; a drum lies split."""
    bg = street(t)
    k = seg(t, 0.1, 0.5)
    notice = R(-150, -200, 300, 400, "#efe2c4", 6, 4) + T(0, -130, "EDICT", 46, "#7a1e14", family="DejaVu Serif")
    notice += T(0, -60, "No music.", 40, "#2a2218", family="DejaVu Serif") + T(0, -10, "No dancing.", 40, "#2a2218", family="DejaVu Serif")
    notice += "".join(f'<line x1="-110" y1="{40 + j*34}" x2="{110 - (j*29) % 70}" y2="{40 + j*34}" stroke="#8a826c" stroke-width="5"/>' for j in range(4))
    notice += C(0, -184, 10, "#3a3a3a", 3) + P("M-60,190 L-60,240 L-40,220 L-20,240 L-20,190 Z", "#b02418", 3)
    bg += g(notice, 1180, lerp(280, 470, k), 0.9, rot=lerp(-10, 2, k))
    m = c.talk * 0.8 if c is not None else 0.3
    ham = R(-12, -80, 24, 80, "#6a4a30", 4) + R(-36, -110, 72, 34, "#5a5a62", 5)
    fg = g(person(t, face="angry", look=(0.7, -0.2), la=(10, 30), ra=(150 - 50 * abs(math.sin(t * 9)) * (1 - k), -30), mouth=m,
                  extra_front=robe(COUNCIL["top"]), **COUNCIL), 860, 1300, 2.0)
    drum = E(0, 0, 70, 24, "#e8dcc0", 5) + R(-70, 0, 140, 80, "#a8442e", 5) + P("M-20,-10 L10,40 L-10,60", "none", 6)
    fg += g(drum, 640, 1120, 1.4, rot=-30)
    return bg, fg


def wagon(t):
    """open country road to Saverne; dancers twitching in a cart, a priest leading."""
    o = vgrad("csky", [(0, "#6aa4d4"), (0.7, "#d4e6ec"), (1, "#f0e6c8")]) + clouds("#ffffff", 0.45, 180, 4, t)
    o += P("M-200,600 Q300,440 800,560 Q1200,480 1600,560 Q1900,500 2200,580 L2200,1300 L-200,1300 Z", "#7a9a5a", 6)
    o += P("M-200,700 Q500,610 1100,680 Q1600,640 2200,700 L2200,1300 L-200,1300 Z", "#9aae64", 5)
    o += g(R(-30, -120, 60, 120, "#c8bca8", 5) + P("M-40,-120 L0,-170 L40,-120 Z", "#8a3a2a", 5) + P("M0,-200 L0,-170 M-12,-188 L12,-188", "none", 5), 1500, 540, 0.9)   # shrine on the hill
    o += P("M500,1300 Q900,900 1360,640 L1420,640 Q1060,920 820,1300 Z", "#c8b088", 0)
    bg = o
    x = 980 + 40 * math.sin(t * 0.5); y = 860
    cart = R(-220, -150, 440, 110, "#7a5434", 6) + "".join(f'<line x1="{-200 + k*80}" y1="-150" x2="{-200 + k*80}" y2="-40" stroke="#4a3020" stroke-width="6"/>' for k in range(6))
    spin = t * 4
    for wx in (-150, 150):
        cart += C(wx, -20, 60, "#5a3a22", 7) + C(wx, -20, 12, "#3a2414", 3) + "".join(f'<line x1="{wx}" y1="-20" x2="{wx + 56*math.cos(spin + k*0.785):.0f}" y2="{-20 + 56*math.sin(spin + k*0.785):.0f}" stroke="#3a2414" stroke-width="6"/>' for k in range(8))
    riders = g(dancer(t, 2, NEIGH_W[0], ampl=0.5), -100, -120, 0.55) + g(dancer(t, 5, NEIGH_M[1], woman=False, ampl=0.6), 90, -120, 0.55)
    horse = E(0, -190, 160, 80, "#6a4a32", 7) + P("M120,-230 Q190,-330 240,-310 L260,-260 Q200,-250 170,-190 Z", "#6a4a32", 7) + C(236, -296, 6, OL, 0)
    for k in range(4):
        a = math.sin(t * 5 + k * 1.6) * 20
        horse += P(f"M{-110 + k*70},-140 L{-110 + k*70 + a:.0f},-10", "none", 18, 'stroke="#5a3a24"')
    fg = g(riders + cart + g(horse, 420, 0, 0.9) + P("M220,-110 L380,-190", "none", 6), x, y, 0.85)
    fg += g(person(t, face="neutral", la=(10, 20), ra=(150, -20), walk=t * 1.2, extra_front=robe(PRIEST["top"]),
                   hand_items=g(R(-6, -160, 12, 160, "#c8a040", 4) + R(-40, -130, 80, 12, "#c8a040", 4), 140, -470), **PRIEST), x + 420, y + 140, 0.55)
    return bg, fg


def red_shoes(t):
    """priest's hands set a pair of red shoes on the altar, holy oil cross shining."""
    bg = R(-200, -200, W + 400, H + 400, "#3a2c34", 0) + light_shafts(1100, 0, ang=15, n=4, t=t, op=0.14)
    bg += R(500, 300, 920, 500, "#4a3a3e", 6) + P("M960,320 L960,600 M880,400 L1040,400", "none", 26, 'stroke="#c8a040"')
    bg += "".join(g(R(-14, -140, 28, 140, "#efe6d0", 4) + glow(0, -160, 50, "#ffd27a", 0.9) + P("M0,-160 Q12,-182 0,-204 Q-12,-182 0,-160 Z", "#ffb030", 3), x, 760) for x in (640, 1280))
    bg += R(420, 760, 1080, 60, "#efe6d0", 6) + R(420, 820, 1080, 500, "#6a2a2a", 6)
    k = seg(t, 0.0, 0.8)
    shoe = P("M-120,0 Q-130,-70 -50,-80 L40,-90 Q60,-130 110,-120 Q140,-90 130,0 Z", "#c01c1c", 7) + P("M-40,-80 Q30,-40 90,-110", "none", 6, 'stroke="#7a0e0e"')
    shoe += P("M-110,-20 L120,-20", "none", 4, 'stroke="#ff6a5a" stroke-opacity="0.6"')
    oil = glow(0, -60, 60, "#fff4b0", 0.7 * seg(t, 0.8, 1.4)) + P("M0,-100 L0,-30 M-30,-70 L30,-70", "none", 6, f'stroke="#fff4b0" opacity="{seg(t, 0.8, 1.4):.2f}"')
    fg = g(shoe + oil, lerp(790, 820, k), lerp(560, 740, k), 1.1) + g(shoe, lerp(1150, 1110, k), lerp(560, 750, k), 1.1, flip=True)
    for j in range(6):   # holy water sprinkled from above
        ph = (t * 1.1 + j * 0.17) % 1
        fg += E(860 + j * 50 + 20 * math.sin(j * 3), 300 + ph * 420, 7, 11, "#cfe8ff", 3, f'opacity="{(1 - ph) * seg(t, 0.3, 0.6):.2f}"')
    bg = R(-200, -200, W + 400, H + 400, "#3a2c34", 0) + g(bg, 0, -260); fg = g(fg, 0, -260, 1.0)
    return bg, fg


def spread_map(t):
    """why it matters: a town plan, one red dot spreading person to person like a cold; sources on screen."""
    bg = R(-200, -200, W + 400, H + 400, "#5a3e28", 0)
    m = R(-320, -470, 640, 900, "#e8dcbc", 6, 6) + T(0, -400, "Strassburg", 44, "#2a2218", family="DejaVu Serif")
    m += P("M-300,-200 Q-120,-260 40,-180 Q200,-120 300,-210", "none", 26, 'stroke="#9ab8c8"')     # the Ill river
    m += P("M-300,-200 Q-120,-260 40,-180 Q200,-120 300,-210", "none", 4, 'stroke="#6a8898"')
    for k in range(34):
        hx = -270 + rnd(k, 1) * 540; hy = -140 + rnd(k, 2) * 520
        m += R(hx, hy, 30 + 20 * rnd(k, 3), 22 + 14 * rnd(k, 4), "#c8a888", 3)
    m += g(R(-30, -60, 60, 60, "#c89a8a", 4) + P("M-20,-60 L0,-130 L20,-60 Z", "#c89a8a", 4), 40, -60, 0.8)
    pts = [(-40, 120)] + [(-270 + rnd(k, 7) * 540, -120 + rnd(k, 8) * 500) for k in range(40)]
    pts.sort(key=lambda p: (p[0] + 40) ** 2 + (p[1] - 120) ** 2)
    n = int(1 + seg(t, 0.1, 2.4) * 40)
    for k in range(n):
        x, y = pts[k]
        ring = ((t * 1.3 + k * 0.17) % 1)
        m += C(x, y, 12, "#c01c1c", 3) + C(x, y, 12 + 30 * ring, "none", 3, f'stroke="#c01c1c" opacity="{1 - ring:.2f}"')
        if k: px, py = pts[max(0, k - 3 + (k % 3))]; m += P(f"M{px:.0f},{py:.0f} L{x:.0f},{y:.0f}", "none", 3, 'stroke="#c01c1c" stroke-opacity="0.35" stroke-dasharray="8 8"')
    fg = g(m, 960, 540, 1.0, rot=1.5)
    so = seg(t, 0.4, 0.7)
    src = R(-290, -66, 580, 132, "#1a1418", 0, 14, f'opacity="{0.82*so:.2f}"')
    src += T(0, -24, "SOURCES", 28, "#ffcf6a", extra=f'opacity="{so:.2f}"')
    src += T(0, 14, "Wikipedia: Dancing plague of 1518", 24, "#ffffff", weight=400, extra=f'opacity="{so:.2f}"')
    src += T(0, 46, "Public Domain Review · J. Waller (2008)", 24, "#ffffff", weight=400, extra=f'opacity="{so:.2f}"')
    fg += g(src, 960, 300, 1.0)
    return bg, fg


# ------------------------------------------------------------------ shots (new shot ~2 s for 10 s, then ~3 s)
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: troffea_wide(t), cam=(1.45, 960, 600, 1.15, 960, 640)),          # figure half-visible on frame 1
    S(line=0, offset=1.7, draw=lambda t, T, c: feet(t), cam=(1.0, 960, 720, 1.12, 960, 740)),
    S(line=1, draw=lambda t, T, c: silent_street(t), cam=(1.0, 1060, 560, 1.08, 1020, 580)),
    S(line=1, offset=1.6, draw=lambda t, T, c: troffea_close(t, c), cam=(1.05, 960, 520, 1.18, 960, 500)),
    S(line=2, draw=lambda t, T, c: crowd_joins(t), cam=(1.0, 960, 620, 1.12, 960, 640)),
    S(line=3, draw=lambda t, T, c: chronicle(t), cam=(1.1, 960, 560, 1.3, 960, 600)),
    S(line=4, draw=lambda t, T, c: doctor(t, c), cam=(1.0, 1040, 560, 1.12, 1060, 540)),
    S(line=5, draw=lambda t, T, c: doctor(t, c, close=True), cam=(1.25, 920, 380, 1.4, 920, 360), flash=True),  # re-hook: hard cut close-up
    S(line=6, draw=lambda t, T, c: stage(t), cam=(1.0, 960, 600, 1.1, 960, 580)),
    S(line=7, draw=lambda t, T, c: stage(t, packed=True), cam=(1.15, 960, 640, 1.0, 960, 620)),
    S(line=8, draw=lambda t, T, c: herald(t, c), cam=(1.0, 1000, 520, 1.12, 1020, 500), shake=6),
    S(line=9, draw=lambda t, T, c: wagon(t), cam=(1.0, 1100, 640, 1.1, 1180, 620)),
    S(line=9, offset=1.8, draw=lambda t, T, c: red_shoes(t), cam=(1.0, 960, 640, 1.15, 960, 690)),
    S(line=10, draw=lambda t, T, c: spread_map(t), cam=(1.05, 960, 540, 1.15, 960, 520)),
    S(line=11, draw=lambda t, T, c: troffea_wide(t), cam=(1.15, 960, 640, 1.45, 960, 600)),       # ends where it began
]

BED = ("room", 0.10)
MUSIC_LEVEL = 0.16
SCARES = [5, 8]   # score drops out at the re-hook and the ban
SFX = [(0, "tap", 0.6, 0.0), (0, "bass", 0.5, 0.0), (0, "tap", 0.45, 0.45), (0, "tap", 0.5, 0.9), (0, "tap", 0.45, 1.35),
       (0, "tap", 0.6, 1.8), (0, "tap", 0.5, 2.2), (0, "tap", 0.6, 2.6),
       (2, "tap", 0.4, 0.0), (2, "tap", 0.4, 0.5), (2, "tap", 0.4, 1.0), (2, "tap", 0.4, 1.5),
       (3, "scrape", 0.25, 0.2), (5, "bass", 0.7, 0.0), (6, "jig", 0.55, 0.0, 4.9), (8, "knock", 0.9, 0.15), (8, "knock", 0.9, 0.5),
       (9, "creak", 0.35, 0.0, 1.8), (9, "chime", 0.35, 1.9), (11, "tap", 0.5, 0.2), (11, "tap", 0.5, 0.6), (11, "tap", 0.5, 1.0)]
