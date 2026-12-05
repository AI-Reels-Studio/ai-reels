from env import *

RED = ["new footprints", "a little closer", "they just ended", "No footprints going back", "front door", "doorstep", "bare feet",
       "About my size", "the other way", "walked out of my cabin", "been inside", "still jammed", "blue with cold", "in my sleep",
       "whoever was waiting", "two sets of fresh footprints"]
NORA = dict(top="#b03030", hair="#d9b44a", style="pony", legs="#2d3550", shoes="#5a3a2a")
SNOW = "#e6eef8"; SNOWSH = "#c4d2e6"


def snowfall(t, n=70, speed=1.0, seed=0, area=(-100, -100, W + 200, H + 200)):
    o = ""
    x0, y0, w, h = area
    for k in range(n):
        sx = x0 + ((k * 397 + seed * 91) % w) + osc(t, 0.3 + (k % 5) * 0.05, 18, k)
        sy = y0 + ((k * 211 + t * (60 + (k % 7) * 15) * speed) % h)
        o += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{2.5 + (k % 3)*1.5}" fill="#ffffff" opacity="0.85"/>'
    return o


def pine(x, y, s=1.0, col="#1b3a2e"):
    o = R(-12, -40, 24, 60, "#3a2a1c", 4)
    for k in range(3):
        w = 120 - k * 30; yy = -40 - k * 70
        o += P(f"M{-w},{yy} L0,{yy-130} L{w},{yy} Z", col, 5) + P(f"M{-w*0.8},{yy-6} Q0,{yy-30} {w*0.8},{yy-6}", "none", 8, f'stroke="{SNOW}"')
    return g(o, x, y, s)


def prints_path(pts, frac, size=1.0, col="#9fb2cc"):
    """footprints along polyline pts; frac 0..1 how many are visible (from start)"""
    # resample along path
    segs = []; tot = 0
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b); segs.append((a, b, d)); tot += d
    step = 46 * size; n = int(tot / step); o = ""
    for i in range(int(n * clamp(frac))):
        dist = i * step; acc = 0
        for a, b, d in segs:
            if acc + d >= dist:
                k = (dist - acc) / d; x = lerp(a[0], b[0], k); y = lerp(a[1], b[1], k)
                ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); break
            acc += d
        side = 1 if i % 2 else -1
        nx = -math.sin(math.radians(ang)) * 10 * size * side; ny = math.cos(math.radians(ang)) * 10 * size * side
        sc = size * (0.55 + 0.45 * clamp((y - 600) / 400))
        o += f'<g transform="translate({x+nx:.1f},{y+ny:.1f}) rotate({ang+90:.1f}) scale({sc:.3f})"><ellipse cx="0" cy="0" rx="9" ry="15" fill="{col}"/><circle cx="0" cy="-20" r="6" fill="{col}"/></g>'
    return o


TREES = [(80, 640, 1.2), (260, 600, 0.9), (420, 630, 1.1), (600, 590, 0.8), (760, 620, 1.0), (930, 600, 0.85), (1120, 610, 1.0)]
TO_WINDOW = [(520, 660), (600, 760), (760, 860), (980, 930), (1230, 900), (1370, 860)]
TO_DOOR = [(700, 660), (760, 760), (900, 860), (1150, 960), (1500, 980), (1640, 930)]


def clearing(t, frac1=0.0, frac2=0.0, frac3=0.0, frac4=0.0, morning=True, cabin_light=False, figure=0.0, walker=None, snow=True):
    sky = "#9fb4d8" if morning else "#0d1633"
    o = R(-100, -100, W + 200, 800, sky, 0)
    if not morning: o += night_sky(-100, -100, W + 200, 600)
    else: o += glow(300, 200, 700, "#ffe0c0", 0.4)
    o += P("M-100,560 Q500,420 1000,520 Q1500,600 2020,480 L2020,700 L-100,700 Z", "#8fa0bc", 0)
    for x, y, s in TREES: o += pine(x, y, s)
    if figure > 0:
        fig = person(t, top="#07090d", legs="#07090d", shoes="#07090d", skin="#07090d", hair="#07090d", style="long", la=(4, 4), ra=(4, 4), breathe=True)
        fig += C(-22, -567, 5, "#e8f0ff", 0) + C(22, -567, 5, "#e8f0ff", 0)
        o += g(fig, 690, 650, 0.62, op=figure)
    o += P(f"M-100,620 Q600,600 1000,640 Q1500,690 2020,640 L2020,1200 L-100,1200 Z", SNOW, 0)
    # cabin
    o += R(1300, 520, 520, 420, "#6b4a2e", SW)
    for k in range(8): o += f'<line x1="1300" y1="{560+k*50}" x2="1820" y2="{560+k*50}" stroke="#5a3d24" stroke-width="7"/>'
    o += P("M1260,540 L1560,330 L1860,540 Z", "#4a3a3a") + P("M1270,535 L1560,335 L1850,535 Q1560,380 1270,535 Z", SNOW)
    lit = "#ffd27a" if cabin_light else "#1a2236"
    o += R(1340, 640, 140, 130, lit, SW) + R(1600, 720, 110, 220, "#4a3020", SW) + R(1580, 930, 150, 24, "#7a5a3a", 5)
    if cabin_light: o += glow(1410, 700, 220, "#ffb35c", 0.45)
    o += prints_path(TO_WINDOW, frac1) + prints_path(TO_DOOR, frac2) + prints_path(TO_DOOR[::-1], frac3)
    if frac4 > 0: o += prints_path([(x + 70, y + 18) for x, y in TO_DOOR[::-1]], frac4)
    if walker is not None:
        wx, wy, wf = walker
        o += g(person(t, **NORA, face="sleep", walk=t * 0.9, la=(35, 10), ra=(35, 10), back=True), wx, wy, wf)
    if snow: o += snowfall(t)
    return o


def cabin_in(t, ctx, curtain=1.0, nora=None, fire=True, chair=0.0, night=False, outside=None, lights=1.0):
    o = R(-100, -100, W + 200, 1000, "#8a5a36", 0)
    for k in range(-100, 900, 60): o += f'<line x1="-100" y1="{k}" x2="{W+100}" y2="{k}" stroke="#6e4628" stroke-width="8"/>'
    o += R(-100, 880, W + 200, 400, "#5a3a24", 0)
    # window with view
    wx, wy, ww, wh = 520, 140, 620, 460
    view = outside if outside is not None else clearing(t, morning=not night, snow=True)
    o += f'<clipPath id="cw"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath><g clip-path="url(#cw)"><g transform="translate({wx},{wy}) scale(0.34) translate(300,200)">{view}</g></g>'
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#e8e0d0" stroke-width="18"/><line x1="{wx+ww/2}" y1="{wy}" x2="{wx+ww/2}" y2="{wy+wh}" stroke="#e8e0d0" stroke-width="12"/>'
    cw = ww / 2 * curtain + 30
    o += P(f"M{wx-40},{wy-30} L{wx-40+cw},{wy-30} L{wx-40+cw},{wy+wh+40} L{wx-40},{wy+wh+40} Z", "#7a2a2a")
    o += P(f"M{wx+ww+40},{wy-30} L{wx+ww+40-cw},{wy-30} L{wx+ww+40-cw},{wy+wh+40} L{wx+ww+40},{wy+wh+40} Z", "#7a2a2a")
    o += R(wx - 70, wy - 50, ww + 140, 22, "#3b2a22", 5, 8)
    # doorway to next room with fire glow
    o += R(1560, 200, 300, 690, "#2a1a12", SW)
    if fire:
        f = 0.6 + 0.4 * abs(noise(t * 3, 1))
        o += f'<clipPath id="fd"><rect x="1560" y="200" width="300" height="690"/></clipPath><g clip-path="url(#fd)">' + glow(1710, 760, 420, "#ff8a2a", 0.6 * f) + '</g>'
    # front door with chair (on the left)
    o += R(80, 230, 300, 650, "#6e4b34", SW, 4) + C(340, 560, 16, "#d9b44a", 4)
    if chair > 0:
        cx = lerp(-200, 270, chair)
        o += f'<g transform="rotate(-18 {cx} 880)">' + R(cx - 10, 560, 26, 320, "#4a3020", 5) + R(cx - 10, 720, 180, 26, "#4a3020", 5) + R(cx + 150, 740, 22, 140, "#4a3020", 5) + '</g>'
    if nora: o += nora
    o += dark((1 - lights) * 0.45)
    return o


def feet_close(t, ctx):
    o = R(-100, -100, W + 200, 1400, "#5a3a24", 0)
    for k in range(-100, 1300, 120): o += f'<line x1="-100" y1="{k}" x2="{W+100}" y2="{k+40}" stroke="#4a2e1c" stroke-width="8"/>'
    o += E(960, 820, 520, 140, "#7a9ab8", 0, 'opacity="0.35"')
    for sx, fl in ((-1, True), (1, False)):
        x = 960 + sx * 170
        foot = E(0, 0, 105, 230, "#a8c0e0", SW) + "".join(C(-60 + k * 30, -225 + abs(k - 1.5) * 8, 22 - k * 2.5, "#a8c0e0", 5) for k in range(5))
        foot += P("M-60,120 Q0,150 60,120", "none", 4, 'stroke="#7a8eb0"')
        o += g(foot, x, 520, 1.0, flip=fl)
        for k in range(2):
            ph = (t * 0.8 + k * 0.5 + (0.3 if fl else 0)) % 1
            o += E(x + (k * 50 - 25), 700 + ph * 260, 9, 14, "#cfe6ff", 0, f'opacity="{1-ph:.2f}"')
    o += R(-100, -100, W + 200, 300, "#b03030", 0) + P("M-100,200 L2020,200", "none", 8)
    return o


def bed_wet(t, ctx):
    o = cabin_in(t, ctx, curtain=0.0, fire=False)
    o += R(300, 640, 1000, 260, "#6a7a9a", SW, 20) + R(300, 560, 200, 110, "#eee", SW, 30)
    for k, (x, y, r) in enumerate([(600, 720, 90), (850, 760, 120), (1100, 700, 80)]):
        o += E(x, y, r, r * 0.45, "#3a4a6a", 0, 'opacity="0.7"')
        ph = (t * 0.7 + k * 0.33) % 1
        o += E(x, 900 + ph * 180, 8, 13, "#9fc7ff", 0, f'opacity="{1-ph:.2f}"')
    return o


def car_mirror(t, ctx, two=True, figs=0.0):
    o = R(-100, -100, W + 200, 1400, "#2a2a30", 0)
    o += P("M-100,780 Q960,640 2020,780 L2020,1300 L-100,1300 Z", "#1c1c22")       # dashboard
    o += R(-100, -100, W + 200, 200, "#1c1c22", 0)
    # windshield view: snowy road going down
    o += f'<clipPath id="ws"><path d="M-100,100 L2020,100 L2020,780 Q960,640 -100,780 Z"/></clipPath><g clip-path="url(#ws)">'
    o += R(-100, 100, W + 200, 700, "#9fb4d8", 0) + P("M-100,560 L2020,560 L2020,900 L-100,900 Z", SNOW, 0)
    o += P("M760,560 L1160,560 L1700,900 L220,900 Z", "#4a4e58", 0)
    for x in (100, 300, 1600, 1800): o += pine(x, 600, 0.8)
    o += snowfall(t, 50, 2.5) + '</g>'
    # mirror
    mx, my, mw, mh = 660, 110, 600, 220
    inner = clearing(t, frac3=1.0 if two else 0.0, frac4=1.0 if two else 0.0, morning=True, snow=False, figure=figs)
    o += f'<clipPath id="mr"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="40"/></clipPath><g clip-path="url(#mr)">'
    o += f'<g transform="translate({mx+mw},{my}) scale(-0.42,0.42) translate(-80,-380)">{inner}</g></g>'
    o += f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="40" fill="none" stroke="#111" stroke-width="22"/>' + R(950, 60, 20, 60, "#111", 0)
    o += f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="40" fill="#bfe6ff" opacity="0.08"/>'
    # steering wheel + hands
    o += C(560, 1050, 260, "none", 30) + C(560, 1050, 260, "none", 18, 'stroke="#2a2a2a"')
    o += C(360, 900, 34, SKIN) + C(760, 900, 34, SKIN)
    return o


def nora_room(t, face="neutral", look=(0, 0), tilt=0.0, x=1260, ra=(8, 10), la=(8, 10), walk=None, sit=False):
    return g(person(t, **NORA, face=face, look=look, tilt=tilt, ra=ra, la=la, walk=walk, sit=sit), x, 1020, 1.0)


def typing(t):
    return (g(person(t, **NORA, sit=True, face="neutral", look=(0, 1), la=(35 + osc(t, 4, 6), 70), ra=(35 + osc(t, 4.4, 6, 1), 70)), 960, 1000, 0.95)
            + R(780, 760, 360, 30, "#7a5a3a", SW) + R(870, 690, 180, 80, "#2a2a30", 5, 6) + glow(960, 700, 220, "#9fd0ff", 0.35))


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: clearing(t, frac1=seg(t, 0.2, T * 0.9), morning=False, cabin_light=True), cam=(1.0, 960, 540, 1.12, 1200, 620)),
    S(line=1, draw=lambda t, T, c: cabin_in(t, c, curtain=0.0, nora=typing(t), outside=clearing(t, morning=False, cabin_light=False)), cam=(1.0, 960, 540, 1.06, 960, 560)),
    S(line=2, draw=lambda t, T, c: cabin_in(t, c, curtain=1 - seg(t, 0.3, 1.8), nora=nora_room(t, "neutral", (-1, -0.3), x=1240, ra=(8, 10), la=(80, 40)), outside=clearing(t, frac1=1.0)), cam=(1.0, 960, 540, 1.15, 860, 420)),
    S(line=3, draw=lambda t, T, c: clearing(t, frac1=1.0), cam=(1.4, 560, 600, 1.4, 1250, 760)),
    S(line=4, draw=lambda t, T, c: clearing(t, frac1=1.0), cam=(1.3, 1250, 780, 1.9, 1350, 820)),
    S(line=5, draw=lambda t, T, c: cabin_in(t, c, curtain=0.0, nora=nora_room(t, "worried", (-1, 0)), outside=clearing(t, frac1=1.0)), cam=(1.1, 1100, 520, 1.15, 1150, 520)),
    S(line=6, draw=lambda t, T, c: cabin_in(t, c, curtain=1.0, night=True, lights=0.3, nora=R(700, 760, 700, 160, "#6a7a9a", SW, 20) + g(person(t, **NORA, sit=True, face="worried", look=(1, 0)), 1050, 960, 0.9)), cam=(1.1, 1300, 560, 1.25, 1450, 540)),
    S(line=7, draw=lambda t, T, c: clearing(t, frac2=seg(t, 0.2, T * 0.95)), cam=(1.1, 800, 620, 1.2, 1100, 700)),
    S(line=8, draw=lambda t, T, c: clearing(t, frac2=1.0), cam=(1.2, 1100, 760, 1.5, 1600, 820)),
    S(line=9, draw=lambda t, T, c: clearing(t, frac2=1.0), cam=(1.8, 1600, 860, 2.1, 1640, 900)),
    S(line=11, draw=lambda t, T, c: R(-100, -100, W + 200, 1400, SNOW, 0) + "".join(g(E(0, 0, 60, 120, "#9fb2cc", 0) + "".join(C(-38 + k * 19, -128 + abs(k - 2) * 6, 13 - k * 1.5, "#9fb2cc", 0) for k in range(5)), x, y, 1.0, rot=r, flip=f) for x, y, r, f in [(700, 760, -10, False), (900, 520, -6, True), (1100, 800, -12, False)]) + snowfall(t), cam=(1.0, 960, 540, 1.1, 960, 600)),
    S(line=12, draw=lambda t, T, c: cabin_in(t, c, curtain=1.0, chair=seg(t, 1.5, 3.0), nora=nora_room(t, "worried", (-1, 0), x=lerp(1200, 520, seg(t, 0, 1.5)), walk=t * 1.4 if t < 1.5 else None, la=(60, 30) if t > 1.5 else (8, 10))), cam=(1.0, 900, 540, 1.05, 700, 540)),
    S(line=13, draw=lambda t, T, c: cabin_in(t, c, curtain=1 - seg(t, 1.6, 3.2), nora=nora_room(t, "worried", (-1, -0.3), x=1240, la=(80, 40)), outside=clearing(t, frac3=1.0)), cam=(1.1, 960, 480, 1.2, 860, 440)),
    S(line=14, draw=lambda t, T, c: clearing(t, frac3=seg(t, 0.2, T * 0.9)), cam=(1.4, 1600, 820, 1.3, 900, 680)),
    S(line=15, draw=lambda t, T, c: clearing(t, frac3=1.0), cam=(1.3, 900, 680, 1.6, 700, 620)),
    S(line=16, draw=lambda t, T, c: cabin_in(t, c, curtain=0.0, nora=nora_room(t, "scared", (-1, 0)), outside=clearing(t, frac3=1.0)), cam=(1.3, 1260, 440, 1.5, 1260, 400), flash=True),
    S(line=18, draw=lambda t, T, c: cabin_in(t, c, curtain=0.0, chair=1.0, nora=nora_room(t, "scared", (-1, 0.3), x=1300)), cam=(1.0, 960, 540, 1.4, 300, 640)),
    S(line=19, draw=lambda t, T, c: cabin_in(t, c, curtain=0.0, chair=1.0, nora=nora_room(t, "worried", (0, lerp(0, 1, seg(t, 0.3, 1.0))), tilt=0, x=1100)), cam=(1.3, 1100, 520, 1.5, 1100, 460)),
    S(line=20, draw=lambda t, T, c: feet_close(t, c), cam=(1.0, 960, 560, 1.15, 960, 600), flash=True),
    S(line=21, draw=lambda t, T, c: bed_wet(t, c), cam=(1.0, 900, 640, 1.15, 850, 700)),
    S(line=22, draw=lambda t, T, c: clearing(t, morning=False, cabin_light=False, walker=(lerp(1560, 760, seg(t, 0, T)), lerp(990, 690, seg(t, 0, T)), lerp(0.55, 0.3, seg(t, 0, T)))), cam=(1.0, 1100, 640, 1.2, 900, 600)),
    S(line=23, draw=lambda t, T, c: clearing(t, morning=False, figure=seg(t, 0.5, 2.5), walker=(lerp(820, 720, seg(t, 0, T)), lerp(720, 680, seg(t, 0, T)), 0.3)), cam=(1.4, 760, 520, 2.0, 700, 480)),
    S(line=24, draw=lambda t, T, c: car_mirror(t, c, two=False), cam=(1.0, 960, 540, 1.05, 960, 520)),
    S(line=26, draw=lambda t, T, c: car_mirror(t, c, two=False), cam=(1.1, 960, 300, 1.6, 960, 230)),
    S(line=27, draw=lambda t, T, c: car_mirror(t, c, two=True, figs=seg(t, 3.0, 4.5)), cam=(1.6, 960, 230, 2.6, 960, 220), flash=True),
]

BED = ("wind", 0.25)
SFX = [(0, "bass", 0.45), (2, "whoosh", 0.3, 0.4), (6, "fire", 0.45, 0, 8), (8, "bass", 0.5), (12, "scrape", 0.55, 1.6), (13, "whoosh", 0.3, 1.6),
       (16, "bass", 0.7), (20, "bass", 0.8), (20, "drip", 0.4, 0, 4), (22, "heartbeat", 0.35, 0, 9), (23, "bass", 0.7), (24, "engine", 0.45, 0, 5),
       (27, "bass", 0.9)]
