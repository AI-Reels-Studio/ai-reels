"""Odd Archive #2: the Great Emu War, Western Australia, Nov-Dec 1932 (portrait Short).
Visible world slice at z=1 is ~608 x 1080 around cx. Captions sit ~y 700 (world, z=1)."""
from scenery import *
from rig2 import shade

RED = ["went to war", "lost", "Twenty thousand", "machine guns", "ten thousand bullets", "scattered", "jammed", "faster",
       "ten bullets", "pulled out", "like tanks"]
HOOK = {"text": "THE ARMY LOST?", "red": ["LOST"], "seconds": 2.6}
LOOK = dict(base="day", sat=0.9, hi=(1.0, 0.95, 0.84), sh=(0.05, 0.03, 0.02), vig=0.42, grain=0.03)
DOF = 2.2

KHAKI = "#8a7a4e"
MEREDITH = dict(top=KHAKI, legs="#6e6240", hair="#3a2a1a", style="short", shoes="#3a2a1e", hat="slouch", hat_col="#a8925e")
GUNNER = dict(top="#7e7048", legs="#62583a", hair="#6a4424", style="curly", shoes="#3a2a1e", hat="slouch", hat_col="#9a8656")
FARMER = dict(top="#5a4a3a", legs="#3a3a42", hair="#8a8070", style="short", shoes="#3a2a1e", hat="flatcap", hat_col="#6a6252")

DEFS = ('<radialGradient id="dust" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#d8b88a" stop-opacity="0.8"/>'
        '<stop offset="1" stop-color="#d8b88a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="smk" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#e8e4dc" stop-opacity="0.9"/>'
        '<stop offset="1" stop-color="#e8e4dc" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="emub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5646"/><stop offset="1" stop-color="#2e241c"/></linearGradient>')


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


# ---------------------------------------------------------------- emu
def emu(t, run=None, peck=0.0, look=0.0, seed=0, chew=0.0):
    """side-view emu facing LEFT, feet at origin, ~560 tall. run = gait phase (None = standing). peck 0..1 lowers the head."""
    o = E(0, 6, 120, 16, "#000", 0, 'opacity="0.28"')
    bob = -abs(math.sin((run or 0) * math.pi * 2)) * 18 if run is not None else 2 * osc(t, 0.5, 1, seed)
    # legs (behind leg darker)
    for side, ph in ((1, 0.5), (-1, 0.0)):
        if run is not None:
            a = math.sin((run + ph) * math.pi * 2)
            hip = (10 * side, -200 + bob); knee = (hip[0] + 30 + 40 * a, -110 + bob * 0.5); foot = (knee[0] - 30 + 60 * a, -10 + 18 * max(0, math.cos((run + ph) * math.pi * 2)))
        else:
            hip = (10 * side, -200 + bob); knee = (hip[0] + 34, -110); foot = (hip[0] + 4, -4)
        col = "#8a8478" if side < 0 else "#6a645a"
        o += limb([hip, knee, foot], col, 18)
        fx, fy = foot
        for dx in (-34, -16, 6):
            o += P(f"M{fx},{fy} L{fx+dx},{fy+8}", "none", 9, f'stroke="{col}"')
        o += "".join(f'<line x1="{lerp(knee[0], foot[0], k/5):.0f}" y1="{lerp(knee[1], foot[1], k/5):.0f}" x2="{lerp(knee[0], foot[0], k/5)+10:.0f}" y2="{lerp(knee[1], foot[1], k/5)+3:.0f}" stroke="#4a463e" stroke-width="3"/>' for k in range(1, 5))
    # neck + head
    nx0, ny0 = -100, -300 + bob
    hd = peck
    hx = lerp(-150, -190, hd) + (-20 if run is not None else 0); hy = lerp(-560, -250, hd) + bob + (40 if run is not None else 0)
    cx_ = (nx0 + hx) / 2 - 30; cy_ = (ny0 + hy) / 2
    neck = f"M{nx0},{ny0} Q{cx_:.0f},{cy_:.0f} {hx:.0f},{hy:.0f}"
    o += f'<path d="{neck}" stroke="{OL}" stroke-width="46" fill="none" stroke-linecap="round"/>'
    o += f'<path d="{neck}" stroke="#7a8898" stroke-width="34" fill="none" stroke-linecap="round"/>'
    o += f'<path d="{neck}" stroke="#4a5868" stroke-width="10" fill="none" stroke-linecap="round" transform="translate(8,4)" opacity="0.6"/>'
    for k in range(7):   # sparse dark feathers on the neck
        px = lerp(nx0, hx, k / 7) + 4 * math.sin(k * 2); py = lerp(ny0, hy, k / 7)
        o += f'<path d="M{px:.0f},{py:.0f} l14,8" stroke="#2e2a2a" stroke-width="4"/>'
    head = E(0, 0, 40, 32, "#5a5a62") + P("M-30,-26 Q0,-48 30,-24 Q10,-18 -30,-26 Z", "#2a2420", 0)
    head += P(f"M-36,4 L{-92},{10 + 4 * chew} L-36,{18 + 8 * chew} Z", "#3a3230", 5) + P("M-36,10 L-88,12", "none", 3)
    head += C(-6, -4, 13, "#c86a22", 4) + C(-8 + look * 4, -4, 6, "#100b0a", 0) + C(-4, -8, 2.5, "#fff", 0)
    head += P("M-22,-14 Q-6,-22 10,-14", "none", 4)   # heavy brow = grumpy look
    head += "".join(f'<path d="M{10 + k*8},{-26 + k*3} l10,-10" stroke="#2a2420" stroke-width="4"/>' for k in range(4))
    o += g(head, hx, hy, 1.0, rot=lerp(0, -30, hd))
    # body: shaggy drooping feather mass
    bx, by = 20, -270 + bob
    body = f"M{bx-150},{by+10} Q{bx-150},{by-110} {bx-10},{by-110} Q{bx+150},{by-110} {bx+170},{by+30} Q{bx+160},{by+110} {bx+40},{by+105} Q{bx-130},{by+110} {bx-150},{by+10} Z"
    o += P(body, "url(#emub)", 7)
    for k in range(38):
        fx = bx - 140 + rnd(k, seed) * 300; fy = by - 95 + rnd(k + 9, seed) * 180
        L_ = 30 + 40 * rnd(k + 3, seed); sw = math.sin(t * 3 + k) * 4 if run is None else math.sin(run * 6 + k) * 8
        col = "#2a201a" if k % 3 else "#8a7460"
        o += f'<path d="M{fx:.0f},{fy:.0f} q{6+sw:.0f},{L_*0.5:.0f} {12+sw:.0f},{L_:.0f}" stroke="{col}" stroke-width="{4 + k%3}" fill="none" stroke-linecap="round" opacity="0.8"/>'
    o += "".join(f'<path d="M{bx-120+k*30},{by+90} q4,{24+10*rnd(k,seed+4):.0f} {10+4*math.sin(t*4+k):.0f},{40+12*rnd(k,seed+5):.0f}" stroke="#2a201a" stroke-width="6" fill="none" stroke-linecap="round"/>' for k in range(10))
    o += P(f"M{bx-100},{by-80} Q{bx},{by-104} {bx+100},{by-80}", "none", 8, 'stroke="#9a8470" stroke-opacity="0.5"')   # rim light
    return g(o, 0, 0)


def emu_face(t, look=(0, 0), stare=1.0, chew=0.0):
    """big 3/4 emu head close-up, staring at the camera."""
    o = P("M-90,600 Q-110,300 -60,120 L60,120 Q110,300 90,600 Z", "#7a8898", 8)
    o += P("M30,140 Q80,320 70,600", "none", 26, 'stroke="#4a5868" stroke-opacity="0.5"')
    o += "".join(f'<path d="M{-70 + rnd(k,3)*140:.0f},{160 + rnd(k,4)*400:.0f} l18,10" stroke="#2e2a2a" stroke-width="6"/>' for k in range(16))
    o += E(0, 0, 175, 150, "#5c5c66", 8)
    o += P("M-150,-80 Q0,-190 150,-80 Q60,-110 -150,-80 Z", "#2a2420", 0)
    o += "".join(f'<path d="M{-120 + k*24},{-120 - 20*math.sin(k)} q{6*math.sin(t*2+k):.0f},-40 {14:.0f},-70" stroke="#2a2420" stroke-width="12" stroke-linecap="round" fill="none"/>' for k in range(11))
    for sx in (-1, 1):
        ex = sx * 78
        o += E(ex, -10, 52, 50, "#3a3a42", 0, 'opacity="0.6"')
        o += C(ex, -12, 42, "#d07424", 7) + C(ex + look[0] * 8, -12 + look[1] * 8, 20 * (0.8 + 0.2 * stare), "#0a0606", 0) + C(ex + 10, -24, 7, "#fff", 0)
        o += P(f"M{ex-50},{-50} Q{ex},{-78} {ex+50},{-46}", "none", 10)    # heavy brow
    o += P(f"M-56,50 Q0,{40} 56,50 L0,{150 + 10 * chew} Z", "#3a3230", 7) + P(f"M-50,64 Q0,{80 + 20*chew} 50,64", "none", 5)
    o += E(-16, 66, 6, 4, "#100b0a", 0) + E(16, 66, 6, 4, "#100b0a", 0)
    return o


# ---------------------------------------------------------------- props
def lewis_gun(t, fire=0.0, jam=0.0):
    """Lewis gun side view on its bipod, muzzle LEFT; pan magazine on top, fat finned cooling shroud."""
    o = R(-420, -34, 330, 60, "#2e3032", 6, 22)                  # cooling shroud
    o += "".join(f'<line x1="{-410 + k*22}" y1="-30" x2="{-410 + k*22}" y2="22" stroke="#1a1c1e" stroke-width="4"/>' for k in range(15))
    o += R(-470, -14, 60, 22, "#1a1c1e", 5, 6)                   # muzzle
    o += R(-100, -40, 260, 64, "#3a3c40", 6, 10)                 # receiver
    o += E(0, -60, 110, 22, "#2a2c30", 6) + E(0, -66, 110, 22, "#3e4246", 6) + C(0, -68, 16, "#1a1c1e", 4)   # pan magazine
    o += P("M160,-30 L330,-10 L340,60 L150,30 Z", "#6a4a2e", 6)  # wooden stock
    o += P("M60,24 L80,90 L110,90 L100,24 Z", "#3a3c40", 5)     # grip
    o += P("M-380,20 L-440,170 M-380,20 L-320,170", "none", 10, 'stroke="#2a2c30"')   # bipod
    if fire > 0:
        o += glow(-500, -3, 90, "#ffd060", 0.9 * fire) + P("M-470,-3 L-560,-40 L-530,-3 L-570,30 Z", "#ffe08a", 0, f'opacity="{fire:.2f}"')
    if jam > 0:
        for k in range(4):
            ph = (t * 0.6 + k * 0.25) % 1
            o += f'<ellipse cx="{-60 + 30*math.sin(k)+ph*40:.0f}" cy="{-90 - ph*220:.0f}" rx="{30 + 60*ph:.0f}" ry="{24 + 40*ph:.0f}" fill="url(#smk)" opacity="{jam*(1-ph):.2f}"/>'
    return o


def truck(t, bounce=0.0, spin=0.0):
    b = bounce * abs(math.sin(t * 9))
    o = E(0, 8, 300, 22, "#000", 0, 'opacity="0.3"')
    body = R(-300, -150, 330, 90, "#5a5040", 6, 6) + R(-300, -170, 330, 24, "#4a4234", 5, 4)      # tray
    body += P("M30,-60 L30,-250 Q40,-270 70,-270 L170,-270 Q200,-260 210,-200 L280,-170 Q300,-160 300,-110 L300,-60 Z", "#3e5a4a", 6)   # cab + bonnet
    body += P("M60,-245 L150,-245 L175,-180 L60,-180 Z", "#b8d0d8", 5)
    body += P("M-320,-60 Q-260,-120 -200,-60 M140,-60 Q200,-130 260,-60", "none", 14, 'stroke="#2a2a2a"')   # fenders
    body += C(300, -120, 14, "#ffe8a0", 4)
    o += g(body, 0, -b)
    for wx in (-260, 200):
        o += C(wx, -40, 46, "#1e1e1e", 6) + C(wx, -40, 20, "#8a8a82", 4)
        o += "".join(f'<line x1="{wx}" y1="-40" x2="{wx + 40*math.cos(spin + k*1.05):.0f}" y2="{-40 + 40*math.sin(spin + k*1.05):.0f}" stroke="#6a6a62" stroke-width="4"/>' for k in range(6))
    return o


def dust(x, y, t, n=5, s=1.0, seed=0, op=1.0):
    o = ""
    for k in range(n):
        ph = (t * 0.8 + rnd(k, seed)) % 1
        o += f'<ellipse cx="{x + (ph * 160 + rnd(k, seed+1)*60) * s:.0f}" cy="{y - ph * 60 * s:.0f}" rx="{(40 + 90*ph)*s:.0f}" ry="{(26 + 50*ph)*s:.0f}" fill="url(#dust)" opacity="{op*(1-ph):.2f}"/>'
    return o


def gum(x, base, h, col="#3e5a3a", trunk="#c8c0b0"):
    o = P(f"M{x-8},{base} Q{x-4},{base-h*0.5} {x-18},{base-h*0.8} M{x+6},{base} Q{x+10},{base-h*0.5} {x+22},{base-h*0.85}", "none", 10, f'stroke="{trunk}"')
    for k in range(5):
        o += E(x + (k - 2) * h * 0.13, base - h * (0.78 + 0.12 * math.sin(k * 2)), h * 0.16, h * 0.09, col, 4)
    return o


def outback(t, wheat=True, horizon=560, fence=None, gums=True):
    o = vgrad("osky", [(0, "#5ea2d8"), (0.7, "#bfe0f0"), (1, "#f3e6c8")]) + glow(1180, 130, 230, "#fff6cc", 0.8) + C(1180, 130, 42, "#fffbe8", 0)
    o += clouds("#ffffff", 0.4, 170, 5, t)
    o += vgrad("dirt", [(0, "#c48a5a"), (1, "#9a5a34")], -200, horizon, W + 400, 900)
    if gums:
        for k, x in enumerate([420, 640, 880, 1160, 1420, 1600]):
            o += gum(x, horizon + 8, 170 + 40 * (k % 2), "#4a6a44")
    if wheat:
        o += vgrad("wht", [(0, "#e8c870"), (1, "#c89a40")], -200, horizon + 30, W + 400, 900)
        for j in range(5):
            yy = horizon + 40 + j * 46
            o += "".join(f'<path d="M{-200 + k*34 + (j%2)*17},{yy} q{3+3*math.sin(t*2+k+j):.0f},-18 {6:.0f},-30" stroke="#a87a2a" stroke-width="3" fill="none"/>' for k in range(70))
    if fence:
        y, broken = fence
        for k in range(12):
            px = 400 + k * 110
            if broken and k in (5, 6): continue
            o += R(px - 7, y - 90, 14, 92, "#8a6a4a", 4)
        o += P(f"M400,{y-70} L940,{y-70} M1170,{y-70} L1610,{y-70}", "none", 4, 'stroke="#4a4a4a"')
        o += P(f"M400,{y-40} L940,{y-40} M1170,{y-40} L1610,{y-40}", "none", 4, 'stroke="#4a4a4a"')
        if broken: o += P(f"M940,{y-70} Q980,{y-10} 1000,{y-2} M1170,{y-40} Q1120,{y} 1100,{y+4}", "none", 4, 'stroke="#4a4a4a"')
    return o


def wheat_fg(t, y=1080, n=30, h=200, x0=600, x1=1320, seed=0):
    o = ""
    for k in range(n):
        x = x0 + rnd(k, seed) * (x1 - x0); hh = h * (0.7 + 0.5 * rnd(k, seed + 1)); sw = 10 * math.sin(t * 1.5 + k)
        o += f'<path d="M{x:.0f},{y + 40} Q{x+sw/2:.0f},{y - hh/2:.0f} {x+sw:.0f},{y - hh:.0f}" stroke="#b08a34" stroke-width="7" fill="none"/>'
        o += E(x + sw, y - hh - 18, 9, 24, "#e2b860", 4)
    return o


# ---------------------------------------------------------------- scenes
def stampede(t):
    bg = outback(t, horizon=520)
    fg = ""
    for k in range(9):   # emus pelting across the wheat, back rows smaller
        row = k % 3; s = (0.4, 0.55, 0.72)[row]; y = (660, 750, 860)[row]
        x = 1450 - ((t * (200 + 40 * row) + k * 230) % 1000)
        fg += dust(x + 60 * s, y, t, 3, s * 1.4, k, 0.7) + g(emu(t, run=t * 2.4 + k * 0.3, seed=k), x, y, s)
    fg += g(person(t, back=True, la=(60, 40), ra=(50, 40), tilt=3 * osc(t, 8), **GUNNER), 1190, 1330, 1.05)
    fg += g(lewis_gun(t, fire=1.0 if (t * 8) % 1 < 0.4 else 0.0), 1010, 1000, 0.8)
    fg += wheat_fg(t, 1100, 12, 120, 600, 900, 2)
    return bg, fg


def field_eating(t):
    bg = outback(t, fence=(650, True))
    fg = ""
    for k, (x, y, s, fl) in enumerate([(720, 760, 0.42, False), (1220, 740, 0.38, True), (980, 830, 0.55, True), (800, 980, 0.72, False), (1180, 1010, 0.8, True)]):
        fg += g(emu(t, peck=0.6 + 0.4 * abs(math.sin(t * 1.6 + k)), seed=k, chew=abs(math.sin(t * 6 + k))), x, y, s, flip=fl)
    fg += wheat_fg(t, 1100, 22, 130, 600, 1320, 4)
    return bg, fg


def farmer_close(t, c=None):
    bg = outback(t, fence=(640, True)) + g(emu(t, peck=0.7 + 0.3 * abs(math.sin(t * 2)), seed=3), 1150, 760, 0.45, flip=True) + g(emu(t, peck=0.5, seed=4), 760, 740, 0.4)
    medal = C(-40, -300, 14, "#d8b040", 4) + R(-50, -340, 20, 26, "#a0302a", 3)
    m = c.talk * 0.8 if c is not None else 0.3
    fg = g(person(t, face="angry", look=(0.5, 0), la=(12, 40), ra=(95, 10 + 10 * math.sin(t * 3)), mouth=m, extra_front=medal, **FARMER), 960, 1290, 2.05)
    return bg, fg


def army_arrives(t, c=None, close=False):
    bg = outback(t, wheat=False, horizon=600) + g(truck(t), 1220, 820, 0.8, flip=True)
    fg = ""
    crate = R(-90, -80, 180, 80, "#7a6040", 6, 4) + T(0, -30, "10,000 RDS", 26, "#2a2018")
    fg += g(crate, 1120, 1000, 1.0) + g(crate, 1140, 920, 0.9)
    fg += g(person(t, face="smile", look=(0.3, 0), la=(15, 40), ra=(30, 70), mouth=(c.talk * 0.7 if c else 0), **MEREDITH), 900, 1050, 0.75)
    fg += g(person(t, face="neutral", look=(-0.4, 0), la=(70, 60), ra=(20, 40), blinkseed=3, **GUNNER), 700, 1000, 0.62)
    fg += g(lewis_gun(t), 720, 760, 0.45, rot=-60)
    return bg, fg


def scatter(t):
    bg = outback(t, horizon=520)
    fg = ""
    dirs = [(-1, -0.3), (1, -0.2), (-1, 0.4), (1, 0.5), (-1, 0.0), (1, 0.1), (-1, 0.7)]
    for k, (dx, dy) in enumerate(dirs):
        d = (t * 110 + 30)
        x = 960 + dx * (d + 40 * k) * (0.6 + 0.4 * rnd(k, 2)); y = 720 + dy * (d + 40 * k) * 0.5 + k * 30
        s = 0.35 + 0.05 * k
        fg += dust(x + 40 * s * dx, y, t, 3, s * 1.2, k, 0.7) + g(emu(t, run=t * 2.6 + k * 0.4, seed=k), x, y, s, flip=dx > 0)
    fg += wheat_fg(t, 1090, 18, 140, 600, 1320, 6)
    return bg, fg


def jam_close(t):
    bg = outback(t, horizon=560) + g(emu(t, run=t * 2.2, seed=1), 1150 - t * 120, 720, 0.35) + g(emu(t, run=t * 2.4 + 0.5, seed=2), 820 - t * 90, 700, 0.3)
    k = seg(t, 0.4, 0.6)
    fg = g(person(t, face="angry" if k > 0.5 else "neutral", look=(-0.6, 0.2), la=(60, 40), ra=(50, 50), tilt=-4 * k, mouth=0.4 * k, **GUNNER), 1080, 1320, 1.7)
    fg += g(lewis_gun(t, fire=(1 - k) * (1.0 if (t * 8) % 1 < 0.5 else 0), jam=k), 1010, 900, 1.0)
    return bg, fg


def chase(t):
    off = (t * 520) % 400
    bg = outback(t, wheat=False, horizon=620)
    bg += "".join(f'<rect x="{-200 + k*400 - off:.0f}" y="900" width="160" height="10" fill="#7a4a2a" opacity="0.4"/>' for k in range(7))
    fg = g(truck(t, bounce=10, spin=-t * 12), 1230 - t * 10, 940, 0.7, flip=True)
    fg += dust(1360, 930, t, 6, 1.4, 3, 0.9)
    for k, (x, s) in enumerate([(880, 0.5), (1010, 0.55), (780, 0.45)]):
        xx = x - t * 25 * (k + 1)
        fg += g(emu(t, run=t * 3.2 + k * 0.3, seed=k + 5), xx, 920 + k * 12, s) + dust(xx + 50, 915, t, 3, 0.8, k, 0.6)
    fg += g(person(t, face="angry", look=(-1, 0), la=(70, 40), ra=(80, 40), **GUNNER), 1240, 860, 0.32)
    return bg, fg


def report(t, c=None):
    bg = R(-200, -200, W + 400, H + 400, "#5a3e28", 0) + "".join(f'<line x1="-200" y1="{k*60}" x2="2200" y2="{k*60 + 20}" stroke="#4a3220" stroke-width="6"/>' for k in range(20))
    paper = R(-260, -380, 520, 760, "#efe6cc", 5, 4)
    paper += T(0, -310, "REPORT", 44, "#2a2218", family="DejaVu Serif") + T(0, -270, "Operations against emus, 1932", 22, "#3a3228", weight=400, family="DejaVu Serif")
    paper += "".join(f'<line x1="-210" y1="{-220 + k*30}" x2="{150 - (k*37)%120}" y2="{-220 + k*30}" stroke="#8a826c" stroke-width="5"/>' for k in range(5))
    paper += T(-210, -30, "Rounds fired:", 34, "#2a2218", "start", family="DejaVu Serif") + T(210, -30, "9,860", 38, "#2a2218", "end", family="DejaVu Serif")
    paper += T(-210, 30, "Confirmed kills:", 34, "#2a2218", "start", family="DejaVu Serif") + T(210, 30, "986", 38, "#2a2218", "end", family="DejaVu Serif")
    u = seg(t, 1.2, 2.2)
    paper += P(f"M-10,70 L{-10 + 230*u:.0f},70", "none", 6, 'stroke="#c0302a"')
    paper += "".join(f'<line x1="-210" y1="{140 + k*30}" x2="{180 - (k*53)%140}" y2="{140 + k*30}" stroke="#8a826c" stroke-width="5"/>' for k in range(5))
    fg = g(paper, 960, 560, 1.0, rot=-3)
    pen = R(-12, -200, 24, 200, "#2a2a30", 5, 8) + P("M-12,0 L0,40 L12,0 Z", "#c8b060", 4)
    fg += g(pen, 950 + 230 * u, 620 - 10 * math.sin(t * 8), 1, rot=30)
    return bg, fg


def eating_close(t):
    bg = outback(t, horizon=520)
    fg = g(emu(t, peck=0.45 + 0.08 * math.sin(t * 5), chew=abs(math.sin(t * 8)), seed=7), 1160, 1220, 1.5)
    fg += wheat_fg(t, 1100, 26, 260, 600, 1320, 8)
    return bg, fg


def pull_out(t):
    bg = outback(t, wheat=True, horizon=560)
    bg += g(truck(t, bounce=4, spin=t * 8), 960 + t * 160, 660, 0.4)
    bg += dust(800 + t * 160, 650, t, 4, 0.7, 2, 0.7)
    fg = g(emu(t, look=1, seed=8), 820, 1100, 0.95, flip=True) + g(emu(t, look=1, seed=9), 1130, 1060, 0.8, flip=True)
    return bg, fg


def meredith_close(t, c=None):
    bg = outback(t, wheat=False, horizon=640) + g(truck(t), 1180, 820, 0.7, flip=True)
    m = c.talk * 0.8 if c is not None else 0.3
    fg = g(person(t, face="worried", look=(0.2, -0.1), la=(12, 40), ra=(70, 70), mouth=m, **MEREDITH), 960, 1300, 2.05)
    return bg, fg


def emu_stare(t):
    bg = outback(t, horizon=700)
    fg = g(emu_face(t, look=(0, 0.2), stare=1 - 0.2 * seg(t, 0.3, 0.6)), 960, 470, 1.15)
    return bg, fg


# ---------------------------------------------------------------- shots
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: stampede(t), cam=(1.0, 960, 560, 1.12, 960, 580)),
    S(line=1, draw=lambda t, T, c: field_eating(t), cam=(1.0, 960, 560, 1.06, 960, 600)),
    S(line=1, offset=2.5, draw=lambda t, T, c: eating_close(t), cam=(1.1, 1000, 620, 1.25, 990, 600)),
    S(line=2, draw=lambda t, T, c: farmer_close(t, c), cam=(1.05, 960, 520, 1.18, 960, 500)),
    S(line=3, draw=lambda t, T, c: army_arrives(t, c), cam=(1.0, 960, 600, 1.1, 940, 620)),
    S(line=3, offset=2.6, draw=lambda t, T, c: army_arrives(t, c), cam=(2.0, 900, 690, 2.2, 900, 690)),
    S(line=4, draw=lambda t, T, c: scatter(t), cam=(1.1, 960, 640, 1.0, 960, 620)),
    S(line=5, draw=lambda t, T, c: jam_close(t), cam=(1.0, 990, 600, 1.15, 1000, 580), shake=6),
    S(line=6, draw=lambda t, T, c: chase(t), cam=(1.0, 980, 720, 1.1, 960, 740)),
    S(line=7, draw=lambda t, T, c: report(t, c), cam=(1.1, 960, 560, 1.3, 985, 560)),
    S(line=8, draw=lambda t, T, c: eating_close(t), cam=(1.2, 990, 540, 1.35, 980, 520)),
    S(line=9, draw=lambda t, T, c: pull_out(t), cam=(1.0, 960, 600, 1.08, 1000, 600)),
    S(line=10, draw=lambda t, T, c: meredith_close(t, c), cam=(1.1, 960, 480, 1.25, 960, 460)),
    S(line=11, draw=lambda t, T, c: emu_stare(t), cam=(1.1, 960, 520, 1.5, 960, 470), flash=True),
]

BED = ("wind", 0.14)
MUSIC_LEVEL = 0.2
SFX = [(0, "tap", 0.5, 0.2), (0, "tap", 0.5, 0.35), (0, "tap", 0.5, 0.5), (0, "tap", 0.5, 0.65), (0, "tap", 0.5, 0.8), (0, "tap", 0.5, 0.95),
       (4, "whoosh", 0.4, 0.2), (5, "tap", 0.5, 0.0), (5, "tap", 0.5, 0.15), (5, "tap", 0.5, 0.3), (5, "click", 0.8, 1.3), (5, "click", 0.7, 1.7),
       (6, "engine", 0.5, 0, 3.2), (7, "scrape", 0.25, 1.2), (9, "engine", 0.25, 0, 1.6), (11, "bass", 0.8, 0)]
