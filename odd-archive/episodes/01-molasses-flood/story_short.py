"""Odd Archive #1: the Boston Molasses Flood, 15 Jan 1919 (portrait Short).
Visible world slice at z=1 is ~608 x 1080 around cx. Captions sit ~y 700 (world, z=1)."""
from scenery import *
from rig2 import shade

RED = ["molasses", "painted it brown", "machine-gun fire", "burst", "taller than a house", "train car", "like glue",
       "stuck", "Twenty-one", "smelled sweet"]
HOOK = {"text": "A WAVE OF WHAT?", "red": ["WHAT"], "seconds": 2.6}
# history look: daylight, slightly warm and faded like an old print
LOOK = dict(base="day", sat=0.86, hi=(1.0, 0.96, 0.86), sh=(0.05, 0.03, 0.02), vig=0.45, grain=0.03)
DOF = 2.2

WORKER = dict(top="#4a3a2e", legs="#2e2a28", hair="#2a1a12", style="short", cap="#6a6258", shoes="#2a2020")
WORKER2 = dict(top="#2f3a4a", legs="#2a2a30", hair="#5a3a20", style="curly", cap="#3e3a36", shoes="#241c1c")
WOMAN = dict(top="#6a2f3e", legs="#4a2430", hair="#3a2618", style="bun", shoes="#2a2020")
GIRL = dict(top="#3f6a6a", legs="#3a3a46", hair="#7a4a24", style="pony", shoes="#3a2a20")
PAINTER = dict(top="#d6ccb4", legs="#6a6a72", cap="#ece6d6", hair="#4a3018", shoes="#3a3030")
OLD = dict(top="#3a4a5a", legs="#2a2a30", hair="#d8d2c6", style="bald", glasses=True, shoes="#2a2020")

TANK_C, TANK_D, LEAK = "#6e4126", "#3e2214", "#2a1208"
M_DARK, M_MID, M_HI = "#2a1206", "#5e2c0c", "#c88432"

DEFS = ('<linearGradient id="molv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8621e"/><stop offset="0.25" stop-color="#6a330e"/>'
        '<stop offset="1" stop-color="#220e04"/></linearGradient>'
        '<linearGradient id="molf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a3e12"/><stop offset="1" stop-color="#2a1206"/></linearGradient>'
        '<radialGradient id="molb" cx="40%" cy="35%" r="60%"><stop offset="0" stop-color="#e0a050"/><stop offset="0.5" stop-color="#7a3a10"/>'
        '<stop offset="1" stop-color="#3a1806" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="scent" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f0c070" stop-opacity="0.75"/>'
        '<stop offset="1" stop-color="#f0c070" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="tankg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5432"/><stop offset="0.35" stop-color="#7a4a2a"/>'
        '<stop offset="0.8" stop-color="#4e2a18"/><stop offset="1" stop-color="#3a1e10"/></linearGradient>')


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


# ---------------------------------------------------------------- set pieces
def sky(summer=False):
    if summer:
        o = vgrad("sk2", [(0, "#7fb6e0"), (0.7, "#cfe4f0"), (1, "#f6ead0")])
        o += glow(1180, 120, 260, "#fff4c0", 0.9) + C(1180, 120, 46, "#fff8dc", 0)
    else:
        o = vgrad("sk1", [(0, "#9fbcd2"), (0.65, "#dfe2d8"), (1, "#f2e2c2")])
        o += glow(760, 150, 240, "#fff0c8", 0.7)
    o += clouds("#ffffff", 0.35, 180, 3)
    return o


def brick_block(x, y, w, h, col="#8a4636", seed=0, lean=0.0, cracks=0.0):
    o = R(x, y, w, h, col, 6)
    o += "".join(f'<line x1="{x+4}" y1="{y+k*18:.0f}" x2="{x+w-4}" y2="{y+k*18:.0f}" stroke="#000" stroke-opacity="0.10" stroke-width="2"/>' for k in range(1, int(h / 18)))
    o += R(x - 8, y - 16, w + 16, 22, shade(col, -0.25), 5)                       # cornice
    cols = max(2, int(w / 70)); rows = max(1, int((h - 60) / 90))
    for i in range(cols):
        for j in range(rows):
            wx = x + 18 + i * (w - 36) / cols; wy = y + 30 + j * 90
            lit = rnd(i * 7 + j, seed) > 0.75
            o += R(wx, wy, (w - 36) / cols - 18, 56, "#e8cf90" if lit else "#2a2c36", 4)
            o += f'<line x1="{wx + ((w-36)/cols-18)/2:.0f}" y1="{wy}" x2="{wx + ((w-36)/cols-18)/2:.0f}" y2="{wy+56}" stroke="#d9c9a8" stroke-width="3"/>'
            o += R(wx - 4, wy + 54, (w - 36) / cols - 10, 7, "#d9c9a8", 2)
    if cracks > 0:
        o += P(f"M{x+w*0.3},{y} L{x+w*0.4},{y+h*0.3} L{x+w*0.32},{y+h*0.55} L{x+w*0.45},{y+h*cracks}", "none", 5)
    if lean:
        o = f'<g transform="rotate({lean:.2f} {x + (w if lean > 0 else 0)} {y + h})">{o}</g>'
    return o


def tank(x, top, w, h, burst=0.0, streaks=1.0, t=0, paint=1.0):
    """riveted molasses tank, centre x, top y. burst 0..1 splits the wall open."""
    o = ""
    if burst > 0:   # two halves tilt apart, plates fly
        a = 22 * ease(burst)
        L = (f'<g transform="rotate({-a:.1f} {x - w/2} {top + h})">' + R(x - w / 2, top, w / 2, h, "url(#tankg)", 7) +
             "".join(f'<line x1="{x-w/2}" y1="{top+k*h/7:.0f}" x2="{x}" y2="{top+k*h/7:.0f}" stroke="#2a160c" stroke-width="3" stroke-dasharray="2 12"/>' for k in range(1, 7)) + '</g>')
        Rr = (f'<g transform="rotate({a:.1f} {x + w/2} {top + h})">' + R(x, top, w / 2, h, "url(#tankg)", 7) +
              "".join(f'<line x1="{x}" y1="{top+k*h/7:.0f}" x2="{x+w/2}" y2="{top+k*h/7:.0f}" stroke="#2a160c" stroke-width="3" stroke-dasharray="2 12"/>' for k in range(1, 7)) + '</g>')
        o += L + Rr
        for k in range(6):   # flying plates
            px = x + (rnd(k, 3) - 0.5) * w * (0.4 + 1.6 * burst); py = top + h * 0.4 - 380 * burst * (0.5 + rnd(k, 5)) + 500 * burst * burst
            o += g(R(-36, -18, 72, 36, "#6a3e24", 5), px, py, 1, rot=burst * 300 * (rnd(k, 9) - 0.5))
        return o
    o += R(x - w / 2, top, w, h, "url(#tankg)", 7)
    o += P(f"M{x-w/2-6},{top} Q{x},{top-90} {x+w/2+6},{top} Z", "#5a3420", 7)          # conical roof
    o += R(x - 30, top - 70, 60, 26, "#4a2a18", 5)
    for k in range(1, 7):                                                              # rivet rows
        yy = top + k * h / 7
        o += f'<line x1="{x-w/2}" y1="{yy:.0f}" x2="{x+w/2}" y2="{yy:.0f}" stroke="#2a160c" stroke-width="3"/>'
        o += f'<line x1="{x-w/2}" y1="{yy-6:.0f}" x2="{x+w/2}" y2="{yy-6:.0f}" stroke="#2a160c" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round"/>'
    for k in range(4):                                                                 # vertical seams
        xx = x - w / 2 + (k + 1) * w / 5
        o += f'<line x1="{xx:.0f}" y1="{top}" x2="{xx:.0f}" y2="{top+h}" stroke="#2a160c" stroke-width="3" stroke-dasharray="3 13"/>'
    if streaks > 0:   # leak streaks (darker, glossy) from the seams, partly painted over
        for k in range(5):
            xx = x - w / 2 + (k + 0.6) * w / 5.2 + rnd(k, 2) * 20; y0 = top + h * (0.15 + 0.5 * rnd(k, 4)); L_ = h * (0.25 + 0.35 * rnd(k, 6))
            o += f'<path d="M{xx:.0f},{y0:.0f} q-4,{L_*0.5:.0f} 2,{L_:.0f} q6,10 0,16" stroke="{LEAK}" stroke-width="{7+5*rnd(k,8):.0f}" fill="none" stroke-linecap="round" opacity="{0.85*streaks*paint:.2f}"/>'
            o += f'<path d="M{xx+2:.0f},{y0+6:.0f} q-2,{L_*0.4:.0f} 2,{L_*0.8:.0f}" stroke="#c88a4a" stroke-width="2" fill="none" opacity="{0.6*streaks*paint:.2f}"/>'
    o += R(x - w / 2, top + h - 30, w, 30, "#3a2216", 6)                               # base ring
    return o


def el_rail(y, x0=300, x1=1700, tip=0.0, t=0, train_x=None, posts=True):
    """Atlantic Avenue elevated railway: steel truss on posts, a streetcar on top (tip in degrees)."""
    o = ""
    if posts:
        for k in range(int((x1 - x0) / 260) + 1):
            px = x0 + k * 260
            o += R(px - 12, y + 40, 24, 700, "#3a3e44", 5) + P(f"M{px-60},{y+40} L{px},{y+120} L{px+60},{y+40}", "none", 6, 'stroke="#3a3e44"')
    o += R(x0, y, x1 - x0, 46, "#4a5058", 6)
    o += "".join(f'<path d="M{x0+k*40},{y+4} L{x0+k*40+20},{y+42} L{x0+k*40+40},{y+4}" stroke="#2a2e34" stroke-width="4" fill="none"/>' for k in range(int((x1 - x0) / 40)))
    o += R(x0, y - 8, x1 - x0, 10, "#2a2e34", 0)
    if train_x is not None:
        car = R(-170, -120, 340, 112, "#7a2a22", 6, 14) + R(-180, -132, 360, 20, "#4a1a16", 5, 8)
        car += "".join(R(-150 + k * 62, -100, 44, 44, "#f0dca0" if k % 2 else "#2a2c36", 4, 4) for k in range(5))
        car += T(0, -24, "BOSTON ELEVATED", 22, "#f0dca0") + C(-110, -4, 20, "#222", 5) + C(110, -4, 20, "#222", 5)
        o += g(car, train_x, y - 8, 1, rot=tip)
    return o


def cobbles(top, bot=1300, x0=-200, x1=2120, wet=0.0):
    o = vgrad("cob", [(0, "#8a8274"), (1, "#5a544a")], x0, top, x1 - x0, bot - top)
    rows = 14
    for j in range(rows):
        k = j / rows; yy = top + (bot - top) * k * k; hh = 6 + 26 * k; ww = 18 + 60 * k
        for i in range(int((x1 - x0) / ww) + 1):
            xx = x0 + i * ww + (j % 2) * ww / 2
            o += E(xx, yy, ww * 0.42, hh * 0.38, "#9a9284" if (i + j) % 3 else "#7a7264", 0, 'opacity="0.8"')
    if wet: o += R(x0, top, x1 - x0, bot - top, "#3a1a08", 0, extra=f'opacity="{wet:.2f}"')
    return o


def _smooth(pts):
    """Catmull-Rom through pts -> cubic bezier path commands (no initial M)."""
    d = ""
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {p2[0]:.0f},{p2[1]:.0f}"
    return d


def mol_wave(t, base, h, x0=500, x1=1420, seed=0, gloss=1.0, drops=1.0):
    """a towering, rolling wave of molasses seen head-on: smooth heavy crest curling toward us, glossy streaks, drips, flying blobs."""
    n = 9; pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = base - h * (0.96 + 0.04 * math.sin(i * 1.3 + seed)) + 12 * noise(t * 1.2 + i * 0.6, seed)
        pts.append((x, y))
    crest = _smooth(pts)
    o = f'<path d="M{x0},{base+500} L{pts[0][0]:.0f},{pts[0][1]:.0f}{crest} L{x1},{base+500} Z" fill="url(#molv)" stroke="{OL}" stroke-width="7"/>'
    # the curl: a thick rolling tube along the crest, lit on top, shadowed underneath
    lip = [(x, y + 40) for x, y in pts]
    o += f'<path d="M{lip[0][0]:.0f},{lip[0][1]:.0f}{_smooth(lip)}" stroke="#1c0a03" stroke-width="46" fill="none" opacity="0.55"/>'
    hi_ = [(x, y + 12) for x, y in pts]
    o += f'<path d="M{hi_[0][0]:.0f},{hi_[0][1]:.0f}{_smooth(hi_)}" stroke="#c07a30" stroke-width="22" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M{hi_[0][0]:.0f},{hi_[0][1]-4:.0f}{_smooth([(x, y - 4) for x, y in hi_])}" stroke="#f6cf8a" stroke-width="6" fill="none" opacity="{0.8*gloss:.2f}"/>'
    # glossy streaks sliding down the face
    for k in range(14):
        sx = x0 + 40 + rnd(k, seed + 1) * (x1 - x0 - 80); L_ = 70 + 140 * rnd(k, seed + 2)
        sy = base - h * 0.75 + ((t * (70 + 50 * rnd(k, seed + 3)) + rnd(k, seed + 4) * h) % (h * 0.85))
        o += f'<path d="M{sx:.0f},{sy:.0f} q10,{L_*0.5:.0f} 0,{L_:.0f}" stroke="#f2c27a" stroke-width="{5+6*rnd(k,seed+5):.0f}" fill="none" stroke-linecap="round" opacity="{0.38*gloss:.2f}"/>'
    # soft darker bands (depth inside the wave)
    for k in range(3):
        yy = base - h * (0.45 - 0.15 * k) + 10 * osc(t, 0.4, 1, k)
        o += f'<path d="M{x0},{yy:.0f} Q{(x0+x1)/2:.0f},{yy+40:.0f} {x1},{yy:.0f}" stroke="#1a0802" stroke-width="30" fill="none" opacity="0.18"/>'
    # blobs thrown off the crest
    if drops > 0:
        for k in range(16):
            ph = (t * 0.9 + rnd(k, seed + 6)) % 1.0
            bx = x0 + rnd(k, seed + 7) * (x1 - x0); by = base - h - 20 - 150 * math.sin(ph * math.pi) + 60 * ph
            r = 12 + 22 * rnd(k, seed + 8)
            o += f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{r:.0f}" ry="{r*1.15:.0f}" fill="url(#molb)" opacity="{drops*(1-ph*0.5):.2f}"/>'
    # thick drips hanging off the curl
    for k in range(9):
        i = int(rnd(k, seed + 9) * n); f = rnd(k, seed + 10)
        x = lerp(pts[i][0], pts[i + 1][0], f); y = lerp(pts[i][1], pts[i + 1][1], f) + 50
        L_ = 30 + 50 * (0.5 + 0.5 * math.sin(t * 2 + k))
        o += f'<path d="M{x-12:.0f},{y:.0f} q0,{L_:.0f} 12,{L_:.0f} q12,0 12,{-L_:.0f} Z" fill="#6a330e" stroke="#1c0a03" stroke-width="3"/>'
    return o


def mol_floor(top, t=0, x0=-200, x1=2120, gloss=1.0, matte=0.0):
    o = R(x0, top, x1 - x0, 1400, "url(#molf)", 0)
    o += f'<path d="M{x0},{top} L{x1},{top}" stroke="{OL}" stroke-width="7"/>'
    for k in range(10):
        xx = x0 + 300 + rnd(k, 11) * (x1 - x0 - 600); yy = top + 30 + rnd(k, 12) * 300
        ww = 60 + 120 * rnd(k, 13)
        o += f'<path d="M{xx-ww:.0f},{yy:.0f} q{ww:.0f},{-14} {2*ww:.0f},0" stroke="#e0a860" stroke-width="5" fill="none" opacity="{0.45*gloss*(1-matte):.2f}"/>'
    if matte > 0:  # thickened: dull skin, wrinkles
        for k in range(16):
            xx = x0 + 200 + rnd(k, 21) * (x1 - x0 - 400); yy = top + 20 + rnd(k, 22) * 360
            o += f'<path d="M{xx-50:.0f},{yy:.0f} q25,-10 50,0 t50,0" stroke="#1a0802" stroke-width="4" fill="none" opacity="{0.5*matte:.2f}"/>'
    return o


def runner(t, x, y, s, look=(0, 0), seed=0, face="scared", kit=WORKER, fast=2.4):
    w = t * fast + seed * 0.37
    sw = 40 * math.sin(w * math.pi * 2)
    return g(person(t, face=face, look=look, walk=w, la=(30 + sw, 60), ra=(30 - sw, 60), mouth=0.5, blinkseed=seed, **kit), x, y, s)


# ---------------------------------------------------------------- scenes
def street(t, wave=0.0, burst=0.0, people="walk", wave_base=760, wave_h=0, crush=0.0, train_tip=0.0, train_x=1180):
    """Commercial Street, North End: tank behind the elevated railway, brick blocks either side."""
    bg = sky()
    bg += R(-200, 560, W + 400, 60, "#6a8aa0", 0)                                  # harbour strip
    bg += tank(960, 230, 380, 360, burst=burst, t=t)
    bg += el_rail(440, tip=train_tip, t=t, train_x=train_x)
    bg += brick_block(520, 300, 250, 340, "#8a4636", 1)
    bg += brick_block(1150, 330, 260, 310, "#7a4a3a", 2, lean=-14 * ease(crush), cracks=crush)
    bg += cobbles(620)
    fg = ""
    if people == "walk":
        fg += g(person(t, walk=t * 0.9, la=(10, 20), ra=(10, 20), look=(0.6, -0.2), face="smile", **WOMAN), 780 + t * 22, 1000, 0.42, flip=True)
        fg += g(person(t, walk=t * 0.8 + 0.4, la=(8, 20), ra=(14, 30), look=(-0.5, 0), face="smile", blinkseed=2, **WORKER), 1150 - t * 18, 1040, 0.46)
        fg += g(person(t, la=(8, 20), ra=(100, 80), look=(0, -1), face="smile", blinkseed=3, **GIRL), 1010, 930, 0.3)
    if burst > 0 and wave == 0:   # the molasses heaves out of the split tank and over the El
        fg += mol_wave(t, 760, 120 + 420 * ease(burst), 960 - 140 - 520 * ease(burst), 960 + 140 + 520 * ease(burst), seed=2)
    if wave > 0:
        fg += mol_wave(t, wave_base, wave_h, 440, 1480, seed=5)
    if people == "run":
        for k, (x, y, s, kit) in enumerate([(790, 1060, 0.92, WORKER), (1130, 1070, 0.92, WOMAN), (960, 1110, 1.05, WORKER2)]):
            fg += runner(t, x + 12 * osc(t, 0.7, 1, k), y, s, (0, 0.2), k, kit=kit)
    return bg, fg


def tank_low(t, tilt=0.0, painter=0.0, pail=True):
    """low angle on the leaking tank wall. painter 0..1 paints brown over the fresh streak."""
    bg = sky() + R(-200, 820, W + 400, 600, "#6a6256", 0)
    o = R(600, -200, 720, 1050, "url(#tankg)", 7)
    for k in range(8):
        yy = -120 + k * 130
        o += f'<line x1="600" y1="{yy}" x2="1320" y2="{yy}" stroke="#2a160c" stroke-width="4"/>'
        o += f'<line x1="600" y1="{yy-10}" x2="1320" y2="{yy-10}" stroke="#2a160c" stroke-width="9" stroke-dasharray="4 22" stroke-linecap="round"/>'
    o += '<line x1="960" y1="-200" x2="960" y2="850" stroke="#2a160c" stroke-width="5"/>'
    o += '<line x1="972" y1="-200" x2="972" y2="850" stroke="#2a160c" stroke-width="9" stroke-dasharray="4 22" stroke-linecap="round"/>'
    # old painted-over streaks (slightly glossier patches)
    for k in range(4):
        xx = 700 + k * 170 + rnd(k, 31) * 30
        o += f'<path d="M{xx},{100+k*60} q-6,180 4,340" stroke="#5a321c" stroke-width="26" fill="none" stroke-linecap="round" opacity="0.8"/>'
    # the live leak at the seam: dark glossy streak, drip forming and falling
    o += f'<path d="M966,120 q-8,330 4,690" stroke="{LEAK}" stroke-width="30" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M962,270 q-6,220 2,500" stroke="#d09048" stroke-width="4" fill="none" opacity="0.7"/>'
    if painter > 0:  # fresh brown paint swath spreading over the leak (glossy while wet)
        py = 140 + 260 * ease(painter)
        o += R(905, 110, 120, py - 110, "#9a5a30", 0, 22) + R(905, py - 30, 120, 30, "#9a5a30", 0, 0) + R(912, 170, 18, py - 180, "#b07a50", 0, 9, 'opacity="0.5"')
    bg += o
    fg = ""
    ph = (t * 0.55) % 1.0
    dy = 810 + (ph - 0.55) / 0.45 * 260 if ph > 0.55 else 810
    fg += f'<ellipse cx="970" cy="{dy:.0f}" rx="{9 + 5*min(ph,0.55)/0.55:.0f}" ry="{13 + 9*min(ph,0.55)/0.55:.0f}" fill="#4a2208" stroke="{OL}" stroke-width="3"/>'
    if pail:   # a neighbour catching the free molasses
        fg += g(person(t, face="smile", look=(-0.4, -1), la=(20, 30), ra=(60, 70), blinkseed=1, **WOMAN), 1110, 1250, 0.95)
        fg += R(905, 1060, 120, 110, "#9aa0a8", 6, 6) + E(965, 1062, 60, 14, "#2a1206", 5) + P("M905,1080 Q965,990 1025,1080", "none", 5)
    if painter > 0 or painter < 0:
        lx = 860
        fg += P(f"M{lx-60},1200 L{lx-20},180 M{lx+60},1200 L{lx+20},180", "none", 14, 'stroke="#7a5a3a"')
        fg += "".join(f'<line x1="{lx-58+k*1.6:.0f}" y1="{1150-k*100}" x2="{lx+58-k*1.6:.0f}" y2="{1150-k*100}" stroke="#7a5a3a" stroke-width="10"/>' for k in range(10))
        ang = 158 + 10 * math.sin(t * 5)
        ex = 76 + 82 * math.sin(math.radians(ang)); ey = -339 + 82 * math.cos(math.radians(ang))
        hx = ex + 78 * math.sin(math.radians(ang + 30)); hy = ey + 78 * math.cos(math.radians(ang + 30)) + 6
        bx, by = 880 + hx * 0.75, 640 + hy * 0.75 + 70 * ease(abs(painter))
        fg += g(person(t, back=True, la=(20, 20), ra=(ang, 30), tilt=-6, **PAINTER), 880, 640 + 70 * ease(abs(painter)), 0.75)
        fg += g(R(-10, -70, 20, 60, "#b08a5a", 4, 4) + R(-26, -10, 52, 34, "#d8d0c0", 5, 4) + R(-22, 20, 44, 26, "#5a3420", 4, 6), bx, by, 1, rot=-20)
    return bg, fg


def worker_close(t, face="neutral", look=(0, 0), tilt=0.0, mouth=0.0, shake=0.0):
    bg = sky() + tank(1000, 200, 520, 520, t=t) + el_rail(470, t=t, posts=True) + cobbles(700)
    j = shake * noise(t * 30, 4) * 6
    fg = g(person(t, face=face, look=look, tilt=tilt, mouth=mouth, la=(12, 40), ra=(12, 40), **WORKER), 960 + j, 1290, 2.1)
    return bg, fg


def rivets(t, k=1.0):
    """extreme close-up: rivets shoot out of the seam one after another, molasses spurts through."""
    o = R(-200, -200, W + 400, H + 400, "#6e4126", 0)
    o += R(-200, 380, W + 400, 30, "#2a160c", 0) + R(-200, 640, W + 400, 30, "#2a160c", 0)
    o += P("M940,-200 L940,1300", "none", 10, 'stroke="#2a160c"')
    bg = o
    fg = ""
    rv = [(960, 120 + i * 110) for i in range(9)]
    for i, (x, y) in enumerate(rv):
        tp = i * 0.13 + 0.15          # pop time
        if t < tp:
            fg += C(x, y, 22, "#5a3420", 5) + C(x - 6, y - 6, 7, "#b88a62", 0)
        else:
            d = (t - tp) * 1400
            fg += C(x, y, 18, "#140802", 4)
            fg += g(C(0, 0, 22, "#5a3420", 5) + R(-6, 0, 12, 40, "#4a2a18", 4), x + d * (0.8 if i % 2 else -0.8), y - d * 0.35 + 600 * (t - tp) ** 2, 1, rot=d)
            jl = min(1, (t - tp) * 3) * (120 + 40 * rnd(i, 3))
            sgn = 1 if i % 2 else -1
            fg += f'<path d="M{x},{y} q{sgn*jl*0.5:.0f},{-20} {sgn*jl:.0f},{30}" stroke="#6a300c" stroke-width="20" fill="none" stroke-linecap="round"/>'
            fg += f'<path d="M{x},{y} q{sgn*jl*0.5:.0f},{-20} {sgn*jl:.0f},{30}" stroke="#d89040" stroke-width="5" fill="none" opacity="0.6"/>'
            fg += glow(x, y, 50, "#fff0c0", 0.5 * clamp(1 - (t - tp) * 4))
    crack = clamp((t - 0.3) / 1.0)
    if crack > 0:
        fg += P(f"M960,{120} L944,{120 + 900 * crack:.0f}", "none", 12, 'stroke="#140802"')
    return bg, fg


def train_shot(t, tip=0.0, surge=1.0):
    bg = sky() + brick_block(560, 200, 300, 600, "#8a4636", 4) + brick_block(1100, 260, 300, 540, "#7a4a3a", 5)
    fg = el_rail(520, 300, 1700, tip=tip, t=t, train_x=960 + 30 * ease(tip / 25))
    fg += mol_wave(t, 1080, 380 + 60 * surge, 400, 1520, seed=8)
    for k in range(5):   # splash against the posts
        x = 700 + k * 130; r = 50 + 30 * osc(t, 1.5, 1, k)
        fg += f'<ellipse cx="{x}" cy="{620 - 40*abs(osc(t,1.2,1,k)):.0f}" rx="{r:.0f}" ry="{r*1.4:.0f}" fill="url(#molb)"/>'
    return bg, fg


def crush_shot(t, k=0.0):
    bg = sky() + cobbles(760)
    fg = brick_block(780, 220, 380, 560, "#8a4636", 6, lean=-18 * ease(k), cracks=0.4 + 0.6 * k)
    for i in range(10):  # falling bricks
        ph = clamp(k * 1.6 - i * 0.08)
        if ph > 0:
            fg += g(R(-18, -9, 36, 18, "#9a4a36", 4), 820 + rnd(i, 4) * 300, 300 + rnd(i, 5) * 200 + 900 * ph * ph, 1, rot=ph * 400 * (rnd(i, 6) - 0.5))
    fg += mol_wave(t, 1120, 420 + 140 * ease(k), 480, 1440, seed=3)
    return bg, fg


def boot_shot(t, k=0.0):
    """molasses cooling: gloss fades to a dull wrinkled skin; a man knee-deep pulls one leg up on sticky strands, then sinks back."""
    bg = sky() + brick_block(520, 120, 380, 560, "#8a4636", 7) + brick_block(1040, 160, 380, 520, "#7a4a3a", 8) + el_rail(400, t=t)
    pull = seg(t, 0.2, 1.2) - seg(t, 1.6, 2.6)
    fg = g(person(t, face="worried" if k < 0.5 else "scared", look=(0, 0.8), la=(60 + 20 * pull, 40), ra=(70 - 20 * pull, 50), tilt=4 * pull, mouth=0.3 * k, **WORKER), 960, 1090 - 40 * pull, 1.05)
    top = 860
    fg += mol_floor(top, t, gloss=1 - k, matte=k)
    for i in range(7):   # strands stretching up to his trouser leg as he pulls
        sx = 900 + i * 18; hgt = 30 + 80 * pull
        fg += f'<path d="M{sx},{top+4} Q{sx + 4*math.sin(i):.0f},{top - hgt/2:.0f} {sx + 2},{top - hgt:.0f}" stroke="#4a2008" stroke-width="{8 - i % 3 * 2}" fill="none" opacity="{0.4 + 0.6*k:.2f}"/>'
    fg += E(960, top + 6, 150, 18, "#3a1806", 4)
    return bg, fg


def stuck_shot(t, struggle=1.0):
    """a man waist-deep in thickened molasses reaching for a rope; a rescuer in the foreground (over the shoulder)."""
    bg = sky() + brick_block(560, 160, 360, 500, "#8a4636", 9) + brick_block(1060, 200, 320, 460, "#7a4a3a", 10)
    bg += el_rail(380, t=t)
    fg = ""
    reach = 140 + 20 * math.sin(t * 2.2) * struggle
    fg += g(person(t, face="scared", look=(0.3, -0.4), la=(reach, 20), ra=(120 - 10 * math.sin(t * 2.6), 30), tilt=6 * math.sin(t * 1.3) * struggle, mouth=0.5, **WORKER2), 1000, 1010, 0.95)
    fg += mol_floor(820, t, gloss=0.2, matte=1.0)
    fg += E(1000, 830, 170, 26, "#4a2008", 5)   # bulge around his waist
    fg += P("M760,1300 Q860,820 1050,560", "none", 12, 'stroke="#c8b07a"')             # rope
    fg += g(person(t, back=True, la=(130, 20), ra=(100, 40), tilt=-4, **WORKER), 720, 1480, 1.6)
    return bg, fg


def aftermath(t):
    bg = sky() + brick_block(520, 220, 300, 420, "#7a4038", 11) + brick_block(1120, 260, 300, 380, "#6a4036", 12, lean=-8, cracks=0.7)
    bg += el_rail(420, t=t)
    fg = mol_floor(660, t, gloss=0.25, matte=0.8)
    fg += g(R(-160, -16, 320, 32, "#5a4030", 5), 820, 760, 1, rot=-12) + g(R(-120, -14, 240, 28, "#4a3426", 5), 1150, 840, 1, rot=18)
    fg += g(R(-60, -50, 120, 100, "#7a6a5a", 5, 6), 1180, 720, 1, rot=24)   # a crate
    cap = P("M-70,0 Q-64,-60 0,-62 Q64,-60 70,0 Z", "#6a6258", 6) + P("M-70,-2 L110,-2 Q96,16 40,12 L-70,8 Z", "#5a5248", 6)
    fg += g(cap, 960, 900 + 3 * osc(t, 0.3), 1.1, rot=-6)
    return bg, fg


def summer_stoop(t, c=None):
    bg = sky(summer=True) + brick_block(560, 120, 800, 640, "#9a5040", 13)
    bg += R(860, 520, 200, 240, "#3a2a22", 6) + cobbles(760)
    fg = R(780, 760, 360, 40, "#9a9284", 5) + R(760, 800, 400, 40, "#8a8274", 5)
    fg += g(person(t, sit=True, face="smile", look=(0.5, -0.2), la=(20, 60), ra=(20, 60), mouth=0, **OLD), 960, 800, 0.95)
    fg += scent(t, 5, 700, 1220, 1050, 500, 0.7)
    for k in range(5):   # heat shimmer
        yy = 880 + k * 40
        fg += f'<path d="M640,{yy} q60,{-10 + 6*math.sin(t*4+k)} 120,0 t120,0 t120,0 t120,0 t120,0" stroke="#fff6d0" stroke-width="4" fill="none" opacity="0.25"/>'
    return bg, fg


def scent(t, n=7, x0=700, x1=1220, y0=1080, y1=200, op=1.0):
    o = ""
    for k in range(n):
        ph = (t * 0.25 + rnd(k, 41)) % 1.0
        x = x0 + rnd(k, 42) * (x1 - x0); y = lerp(y0, y1, ph)
        d = f"M{x:.0f},{y+160:.0f} q40,-40 0,-80 t0,-80"
        o += f'<path d="{d}" stroke="#e8a850" stroke-width="16" fill="none" stroke-linecap="round" opacity="{op*0.85*math.sin(ph*math.pi):.2f}" transform="translate({30*math.sin(t+k):.0f},0)"/>'
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="60" ry="40" fill="url(#scent)" opacity="{op*0.7*math.sin(ph*math.pi):.2f}"/>'
    return o


def sniff_close(t, c=None):
    bg = sky(summer=True) + brick_block(500, 100, 900, 800, "#9a5040", 14)
    k = seg(t, 0.4, 1.4)
    fg = g(person(t, face="sleep" if k > 0.5 else "smile", look=(0, -0.3), tilt=-6 * k, la=(12, 40), ra=(12, 40), **OLD), 960, 1280, 2.05)
    fg += scent(t + 2, 8, 680, 1240, 1200, 300)
    return bg, fg


# ---------------------------------------------------------------- shots
S = lambda **k: k
SHOTS = [
    # 0 hook: the wave is already on top of the street
    S(line=0, draw=lambda t, T, c: street(t, wave=1, people="run", wave_base=lerp(980, 1040, t / T), wave_h=lerp(840, 960, t / T)), cam=(1.05, 960, 560, 1.22, 960, 600)),
    # 1 calm, warm winter day on Commercial Street (tank behind the El)
    S(line=1, draw=lambda t, T, c: street(t), cam=(1.0, 960, 540, 1.08, 960, 520)),
    # 2 the leaking tank and the neighbour with a pail (clue: brown patches on the wall)
    S(line=2, draw=lambda t, T, c: tank_low(t), cam=(1.0, 990, 760, 1.15, 980, 420)),
    # 3 painted brown to hide the leaks
    S(line=3, draw=lambda t, T, c: tank_low(t, painter=clamp(t / (T * 0.9)), pail=False), cam=(1.2, 930, 400, 1.35, 940, 430)),
    # 4 a worker hears the rivets go
    S(line=4, draw=lambda t, T, c: worker_close(t, "worried" if t < 1.4 else "scared", (lerp(0, 0.2, seg(t, 0.6, 1.6)), lerp(0, -0.9, seg(t, 0.6, 1.6))), -6 * seg(t, 0.6, 1.6), 0.3 * seg(t, 1.4, 1.8), seg(t, 1.0, 1.5)),
      cam=(1.15, 960, 470, 1.3, 960, 450)),
    S(line=4, offset=2.5, draw=lambda t, T, c: rivets(t), cam=(1.3, 960, 520, 1.45, 960, 500), shake=8),
    # 5 the tank bursts
    S(line=5, draw=lambda t, T, c: street(t, burst=clamp(t / 2.2), people="none"), cam=(1.1, 960, 420, 1.0, 960, 500), flash=True),
    # 6 the wave rolls toward the street
    S(line=6, draw=lambda t, T, c: street(t, burst=1, wave=1, people="run", wave_base=lerp(800, 1000, t / T), wave_h=lerp(420, 860, t / T)), cam=(1.0, 960, 540, 1.15, 960, 520)),
    # 7 buildings crushed, then the streetcar knocked off the El
    S(line=7, draw=lambda t, T, c: crush_shot(t, clamp(t / 1.6)), cam=(1.0, 960, 520, 1.1, 960, 540)),
    S(line=7, offset=1.7, draw=lambda t, T, c: train_shot(t, tip=24 * seg(t, 0.1, 1.0)), cam=(1.2, 960, 460, 1.35, 990, 470), flash=True),
    # 8 the cold thickens it like glue
    S(line=8, draw=lambda t, T, c: boot_shot(t, clamp(t / 2.2)), cam=(1.1, 960, 560, 1.25, 960, 560)),
    # 9 people stuck where they fell
    S(line=9, draw=lambda t, T, c: stuck_shot(t), cam=(1.05, 940, 560, 1.2, 960, 520)),
    # 10 twenty-one died (quiet aftermath: a cap on the surface)
    S(line=10, draw=lambda t, T, c: aftermath(t), cam=(1.0, 960, 600, 1.2, 960, 720), look=dict(base="dusk", sat=0.55, amb=0.6, vig=0.6)),
    # 11 decades later: hot summer, an old local on his stoop
    S(line=11, draw=lambda t, T, c: summer_stoop(t, c), cam=(1.0, 960, 560, 1.12, 960, 540), look=dict(base="day", sat=1.0, hi=(1.0, 0.95, 0.82))),
    # 12 the street still smells sweet
    S(line=12, draw=lambda t, T, c: sniff_close(t, c), cam=(1.1, 960, 480, 1.3, 960, 460), look=dict(base="day", sat=1.0, hi=(1.0, 0.95, 0.82))),
]

BED = ("wind", 0.12)
MUSIC_LEVEL = 0.22
SFX = [(0, "whoosh", 0.6, 0), (0, "bubbles", 0.4, 0.3, 3.5), (2, "drip", 0.5, 1.0), (3, "drip", 0.4, 0.6),
       (4, "knock", 0.5, 2.45), (4, "knock", 0.55, 2.6), (4, "knock", 0.6, 2.75), (4, "knock", 0.65, 2.9), (4, "knock", 0.7, 3.05), (4, "knock", 0.75, 3.2),
       (5, "bass", 0.9, 0), (5, "crash", 0.6, 0.1), (6, "whoosh", 0.55, 0.2), (6, "bubbles", 0.45, 0.6, 3),
       (7, "crash", 0.6, 0.6), (7, "bass", 0.8, 1.75), (7, "scrape", 0.5, 2.0), (8, "bubbles", 0.3, 0, 2.5), (9, "creak", 0.3, 0.4)]
