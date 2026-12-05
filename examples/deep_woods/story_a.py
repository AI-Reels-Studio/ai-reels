from woods import *

RED = ["somewhere they shouldn't", "blue paint marks", "was wet", "Fresh paint", "next one", "didn't show any trail", "new blue mark",
       "Dripping", "ten seconds ago", "Zipped shut", "photos", "Too close", "were of me", "a twig snapped", "fresh blue mark", "still wet"]
TOM = dict(top="#2f6b8a", hair="#3a2a1c", style="short", legs="#3a3a44", shoes="#5a3a2a")
RANGER = dict(top="#6b5a3a", hair="#5a3a22", style="short", legs="#4a4a3a")
FR = dict(top="#d98a3a", hair="#1a1a1a", style="long", legs="#2d3550")


def tom(t, x, y=1010, s=0.8, back=False, face="neutral", look=(0, 0), walk=None, la=(8, 10), ra=(8, 10), mouth=0.0, tilt=0.0):
    sw = osc(t, 1.4, 14) if walk is not None else 0
    if walk is not None and la == (8, 10): la, ra = (8 + sw, 10), (8 - sw, 10)
    p = person(t, **TOM, back=back, face=face, look=look, walk=walk, la=la, ra=ra, mouth=mouth, tilt=tilt,
               extra_front=backpack() if back else R(-70, -480, 16, 180, "#7a3a2a", 4) + R(54, -480, 16, 180, "#7a3a2a", 4))
    return g(p, x, y, s)


MX = {1: 300, 2: 560, 3: 780, 4: 1240, 5: 1480, 6: 1680}


def mtree(x, drip=0.0, col="#2f6fd6", w=120, y=380):
    return trunk(x, -200, 1180, w, mark=y, drip=drip, mark_col=col)


def trail(t, mode="day", marks=None, fog=0.0, thick=False, who="", seed=0, path=True, col="#2f6fd6"):
    o = forest(t, mode, fog, seed, thick=thick, path=path)
    for k, (h, d) in (marks or {}).items():
        o += mtree(MX[k], d, col, 120 if k == 4 else 90, 380 if k == 4 else 420)
    return o + who


def finger_close(t, ctx):
    o = forest(t, "day", 0, 3, path=False) + dark(0.25)
    o += trunk(1300, -200, 1300, 520, mark=None) + R(1180, 300, 190, 260, "#2f6fd6", 5, 4)
    o += f'<path d="M1270,560 L1270,{560 + 80*seg(t,0,2):.0f}" stroke="#2f6fd6" stroke-width="16" stroke-linecap="round"/>'
    hx = lerp(700, 640, seg(t, 0.5, 1.5))
    o += limb([(-100, 1100), (hx - 120, 700)], "#2f6b8a", 70) + E(hx, 640, 90, 70, SKIN, SW)
    o += limb([(hx + 60, 600), (hx + 190, 520)], SKIN, 34) + E(hx + 200, 514, 22, 20, "#2f6fd6", 0)
    return o


def map_close(t, ctx):
    o = R(-100, -100, W + 200, 1300, "#4a3424", 0)
    o += f'<g transform="rotate(-3 960 540)">' + R(300, 60, 1320, 900, "#efe6c8", SW, 6)
    for k in range(8): o += f'<path d="M{340+k*160},120 Q{420+k*160},{400+k*20} {360+k*160},900" stroke="#c8d8a8" stroke-width="40" fill="none" opacity="0.6"/>'
    o += E(1250, 720, 180, 90, "#8ac0e0", 4) + T(1250, 732, "LAKE", 40, "#3a6a8a")
    o += P("M500,820 Q700,500 950,420 Q1180,380 1300,600 Q1280,700 1250,720", "none", 10, 'stroke="#2f6fd6" stroke-dasharray="26 16"')
    o += T(560, 900, "RIDGEBACK TRAIL", 46, "#3a2a1a")
    pulse = 18 + 6 * osc(t, 1.5)
    o += C(820, 230, pulse, "#e83030", 4) + T(880, 245, "YOU?", 44, "#e83030", anchor="start")
    o += '</g>'
    return o


def clearing(t, open_=0.0, empty=False, ring=False, figure=0.0):
    o = forest(t, "dusk", 0.3, 5, path=False, leaves=False, thick=True)
    o += E(960, 900, 620, 140, "#6a7a3a", 0)
    if ring:
        o += E(960, 900, 300, 70, "#8a9a4a", 0) + E(960, 900, 240, 50, "#6a7a3a", 0)
    if not empty:
        o += tent(960, 920, 0.9, "#5a7a4a", open_)
    if figure > 0:
        o += g(person(t, top="#0a0c0e", legs="#0a0c0e", shoes="#0a0c0e", skin="#0a0c0e", hair="#0a0c0e", style="short") + C(-22, -567, 5, "#e8e8e8", 0), 1580, 1000, 0.75, op=figure)
        o += trunk(1680, -200, 1100, 160)
    return o


def tent_inside(t, ctx, newest=False):
    o = R(-100, -100, W + 200, 1300, "#2a3424", 0)
    o += P("M-100,1180 L960,-100 L2020,1180 Z", "#4a5a3a") + glow(960, 400, 800, "#ffe0a0", 0.25)
    cols = ["#cfc6a8", "#bfb69a", "#d8d0b8"]
    for k in range(18):
        x = 560 + (k % 6) * 140 - (k // 6) * 30; y = 300 + (k // 6) * 170
        rot = (k * 37) % 14 - 7
        pic = R(-55, -70, 110, 140, cols[k % 3], 4) + R(-45, -60, 90, 90, "#5a6a4a", 0)
        pic += P("M-30,30 L-30,-20 M-20,30 L-20,-20", "none", 6, 'stroke="#2a2a2a"') + C(-25, -32, 10, "#3a3a3a", 0)
        if newest and k in (4, 5, 11):
            pic = R(-55, -70, 110, 140, "#f6f6f2", 4) + R(-45, -60, 90, 90, "#7a8a6a", 0) + g(person(t, **TOM, sit=k == 11, face="sleep" if k == 5 else "neutral"), 0, 30, 0.14)
            pic += f'<rect x="-58" y="-73" width="116" height="146" fill="none" stroke="#ff3030" stroke-width="{4+3*osc(t,1.5):.1f}"/>'
        o += g(pic, x, y, 1.0, rot=rot) + C(x, y - 72, 6, "#d63a3a", 2)
    o += R(300, 900, 1320, 200, "#3a5a8a", SW, 30) + R(1500, 800, 120, 140, "#9aa0a8", SW, 10) + R(1500, 800, 120, 40, "#2f6fd6", 0)
    return o


def photo_close(t, ctx, which="sleep"):
    o = R(-100, -100, W + 200, 1300, "#2a3424", 0)
    o += f'<g transform="rotate(-2 960 540)">' + R(470, 40, 980, 1000, "#f6f6f2", SW) + f'<clipPath id="pc"><rect x="520" y="90" width="880" height="780"/></clipPath><g clip-path="url(#pc)">'
    inner = forest(t, "night" if which == "sleep" else "day", 0, 2, path=False, leaves=False)
    if which == "sleep":
        inner += tent(960, 900, 1.0, "#3f6b45", 1.0, 1.0) + g(person(t, **TOM, sit=True, face="sleep", tilt=15), 960, 920, 0.5)
    else:
        inner += tom(t, 960, 1060, 0.9, face="worried", look=(0, 1), ra=(70, 90))
    inner += trunk(560, -200, 1300, 260) + '<rect x="520" y="90" width="880" height="780" fill="#a8b898" opacity="0.18"/>'
    o += f'<g transform="translate(520,90) scale(0.4583) ">{inner}</g></g>'
    o += T(960, 960, "6:42 AM" if which != "sleep" else "1:13 AM", 56, "#3a3a3a", family="DejaVu Sans Mono") + '</g>'
    return o


def carpark(t, ctx):
    o = forest(t, "day", 0, 7, path=False) + R(-100, 820, W + 200, 400, "#5a5a5e", 0)
    o += R(1200, 640, 520, 200, "#2f5a3a", SW, 30) + C(1300, 840, 46, "#151515") + C(1620, 840, 46, "#151515") + R(1260, 560, 360, 100, "#2f5a3a", SW, 30)
    o += T(1460, 750, "PARK RANGER", 36, "#ffffff")
    o += g(person(t, **RANGER, face="worried", look=(-1, 0), mouth=0, extra_front=ranger_hat()), 1060, 1000, 0.8)
    o += tom(t, 700, 1000, 0.8, face="worried", look=(1, 0), mouth=ctx.talk * 0.6)
    return o


def ring_marks(t, ctx):
    marks = {i: (520 + (i * 37) % 140, 0.6 + 0.4 * math.sin(t + i)) for i in range(12)}
    o = forest(t, "dusk", 0.2, 5, path=False, leaves=False, thick=True, marks=marks)
    o += E(960, 900, 620, 140, "#6a7a3a", 0) + E(960, 900, 300, 70, "#8a9a4a", 0) + E(960, 900, 240, 50, "#6a7a3a", 0)
    return o


def painting_orange(t, ctx):
    o = forest(t, "day", 0, 9, marks={4: (500, 0)})
    o += R(1190, 470, 100, 50, "#ff8a1a", 3) if t > 1.5 else ""
    o += g(person(t, **RANGER, back=True, ra=(130 + osc(t, 2, 15), 40), extra_front=ranger_hat()), 1180, 1000, 0.8)
    return o


def friend_phone(t, ctx, final=False):
    o = R(-100, -100, W + 200, 1300, "#101114", 0)
    px, py, pw, ph = 560, -20, 800, 1140
    o += R(px, py, pw, ph, "#15151b", 10, 70)
    inner = forest(t, "day", 0, 11) + mtree(300, 0, "#ff8a1a", 90, 420) + mtree(780, 0, "#ff8a1a", 90, 420) + mtree(1680, 0, "#ff8a1a", 90, 420)
    inner += mtree(1240, 0.5 + 0.5 * osc(t, 0.5) if final else 0, "#2f6fd6" if final else "#ff8a1a", 120, 380)
    o += f'<clipPath id="fp"><rect x="{px+30}" y="{py+60}" width="{pw-60}" height="{ph-120}" rx="30"/></clipPath><g clip-path="url(#fp)"><g transform="translate({px+30 - 760},{py+60}) scale(1.0)">{inner}</g></g>'
    return o


S = lambda **k: k
MK = lambda drip: {3: (520, drip), 4: (500, 0), 1: (480, 0)}
SHOTS = [
    S(line=0, draw=lambda t, T, c: trail(t, "day", {4: (520, seg(t, 0.3, 3))}, who=tom(t, 900, 1010, 0.75, back=True)), cam=(1.0, 960, 540, 1.8, 1240, 420)),
    S(line=1, draw=lambda t, T, c: trail(t, "day", {1: (500, 0), 4: (480, 0), 5: (520, 0)}, who=tom(t, lerp(400, 1100, seg(t, 0, T)), 1010, 0.75, walk=t * 1.1, look=(1, 0))), cam=(1.05, 700, 560, 1.05, 1150, 560)),
    S(line=2, draw=lambda t, T, c: trail(t, "day", {3: (480, 0)}, who=tom(t, 960, lerp(1080, 900, seg(t, 0, T)), lerp(0.85, 0.5, seg(t, 0, T)), back=True, walk=t * 1.1)), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=3, draw=lambda t, T, c: trail(t, "day", {1: (500, 0), 2: (520, 0), 4: (480, 0), 6: (500, 0)}, who=tom(t, 960, 1010, 0.75, back=True, walk=t * 1.1), seed=1), cam=(1.1, 700, 460, 1.1, 1300, 460)),
    S(line=4, draw=lambda t, T, c: trail(t, "dawn", {4: (520, 0)}, fog=0.4, who=tom(t, 1080, 1010, 0.8, face="neutral", look=(1, -0.4))), cam=(1.1, 1100, 500, 1.25, 1180, 470)),
    S(line=5, draw=lambda t, T, c: trail(t, "dawn", {4: (520, 0.6)}, fog=0.4, who=tom(t, 1080, 1010, 0.8, face="worried", look=(1, -0.4))), cam=(1.4, 1240, 440, 2.0, 1245, 400)),
    S(line=6, draw=lambda t, T, c: finger_close(t, c), cam=(1.0, 960, 540, 1.15, 900, 560)),
    S(line=7, draw=lambda t, T, c: trail(t, "dawn", {4: (520, 0.6)}, fog=0.3, who=tom(t, lerp(1080, 1500, seg(t, 0.8, T)), 1010, 0.8, walk=t * 1.1 if t > 0.8 else None, look=(1, 0))), cam=(1.05, 1100, 540, 1.05, 1250, 540)),
    S(line=8, draw=lambda t, T, c: trail(t, "dawn", {1: (500, 0.7), 2: (520, 0.8), 4: (480, 0.6), 6: (500, 0.9)}, fog=0.3, seed=2), cam=(1.5, 500, 420, 1.5, 1450, 420)),
    S(line=9, draw=lambda t, T, c: trail(t, "dusk", {3: (500, 0.7)}, thick=True, path=False, who=tom(t, 960, lerp(1060, 960, seg(t, 0, T)), 0.75, back=True, walk=t * 0.9, la=(60, 40), ra=(60, 40))), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=10, draw=lambda t, T, c: trail(t, "dusk", thick=True, path=False, who=tom(t, 960, 1010, 0.85, face="worried", look=(0, 1), la=(55, 70), ra=(55, 70)) + R(860, 560, 200, 130, "#efe6c8", 4)), cam=(1.2, 960, 480, 1.35, 960, 460)),
    S(line=11, draw=lambda t, T, c: map_close(t, c), cam=(1.0, 960, 540, 1.25, 860, 360)),
    S(line=12, draw=lambda t, T, c: trail(t, "dusk", {4: (520, seg(t, 2.6, 4.5))}, thick=True, path=False, who=tom(t, 900, 1010, 0.8, back=t < 1.6, face="scared", look=(1, -0.3))), cam=(1.0, 960, 540, 1.15, 1100, 480)),
    S(line=13, draw=lambda t, T, c: trail(t, "dusk", {4: (520, 0.5 + seg(t, 0, 1.5) * 0.5)}, thick=True, path=False), cam=(2.2, 1240, 400, 2.6, 1240, 420), flash=True),
    S(line=14, draw=lambda t, T, c: trail(t, "dusk", {4: (520, 1.0)}, thick=True, path=False, who=tom(t, 900, 1010, 0.8, face="scared", look=(1, -0.3))), cam=(1.3, 1000, 420, 1.45, 1000, 400)),
    S(line=15, draw=lambda t, T, c: trail(t, "dusk", fog=0.3, thick=True, path=False, who=tom(t, 960, 1010, 0.8, face="worried", look=(lerp(-1, 1, (math.sin(t * 0.8) + 1) / 2), 0))), cam=(1.1, 960, 500, 1.2, 960, 480)),
    S(line=16, draw=lambda t, T, c: trail(t, "dusk", {2: (520, 1.0), 5: (500, 1.0)}, fog=0.4, thick=True, path=False, who=tom(t, 960, lerp(1060, 920, seg(t, 0, T)), lerp(0.85, 0.55, seg(t, 0, T)), back=True, walk=t * 0.9)), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=17, draw=lambda t, T, c: clearing(t) + tom(t, 400, 1060, 0.8, back=True), cam=(1.0, 960, 540, 1.1, 900, 560)),
    S(line=18, draw=lambda t, T, c: clearing(t), cam=(1.2, 960, 640, 1.45, 960, 700)),
    S(line=19, draw=lambda t, T, c: clearing(t) + tom(t, 600, 1060, 0.8, face="worried", look=(1, 0), mouth=c.talk if c.line == 19 else 0), cam=(1.1, 760, 600, 1.15, 800, 600)),
    S(line=20, draw=lambda t, T, c: clearing(t, open_=seg(t, 0.3, 1.5)), cam=(1.5, 960, 700, 1.9, 960, 760), flash=True),
    S(line=21, draw=lambda t, T, c: tent_inside(t, c), cam=(1.0, 960, 540, 1.15, 960, 480)),
    S(line=22, draw=lambda t, T, c: tent_inside(t, c), cam=(1.6, 700, 420, 1.6, 1200, 520)),
    S(line=24, draw=lambda t, T, c: tent_inside(t, c, newest=True), cam=(1.3, 1100, 400, 1.6, 1150, 360), flash=True),
    S(line=25, draw=lambda t, T, c: photo_close(t, c, "sleep"), cam=(1.0, 960, 540, 1.1, 960, 500)),
    S(line=25, offset=2.6, draw=lambda t, T, c: photo_close(t, c, "finger"), cam=(1.0, 960, 540, 1.12, 960, 480)),
    S(line=26, draw=lambda t, T, c: clearing(t, open_=1.0, figure=seg(t, 0.2, 1.2)) + tom(t, 700, 1060, 0.8, face="scared", look=(1, 0)), cam=(1.1, 1100, 560, 1.4, 1500, 520), flash=True),
    S(line=27, draw=lambda t, T, c: trail(t, "day", {1: (500, 0), 4: (480, 0)}, who=tom(t, lerp(1700, 200, seg(t, 0, T)), 1010, 0.8, face="scared", walk=t * 2.4, la=(40 + osc(t, 2.4, 30), 40), ra=(40 - osc(t, 2.4, 30), 40))), cam=(1.0, 960, 540, 1.05, 800, 540)),
    S(line=28, draw=lambda t, T, c: carpark(t, c), cam=(1.0, 960, 540, 1.08, 900, 520)),
    S(line=29, draw=lambda t, T, c: ring_marks(t, c), cam=(1.0, 960, 540, 1.15, 960, 600)),
    S(line=30, draw=lambda t, T, c: painting_orange(t, c), cam=(1.1, 1150, 520, 1.25, 1220, 480)),
    S(line=31, draw=lambda t, T, c: friend_phone(t, c), cam=(1.0, 960, 540, 1.05, 960, 540)),
    S(line=33, draw=lambda t, T, c: friend_phone(t, c, final=True), cam=(1.0, 960, 540, 1.6, 1040, 450)),
    S(line=34, draw=lambda t, T, c: friend_phone(t, c, final=True), cam=(1.8, 1040, 420, 2.4, 1040, 430), flash=True),
]
BED = ("wind", 0.18)
SFX = [(0, "bass", 0.45), (5, "drip", 0.4, 0.3, 3), (8, "drip", 0.35, 0, 4), (12, "bass", 0.6, 2.6), (13, "drip", 0.5, 0, 3), (15, "tap", 0.35, 1.5, 5),
       (19, "whoosh", 0.25), (20, "scrape", 0.5, 0.3), (21, "bass", 0.5), (24, "bass", 0.8), (24, "heartbeat", 0.4, 0, 9), (26, "crash", 0.45, 0, 0.6),
       (26, "bass", 0.7), (27, "whoosh", 0.4), (33, "bass", 0.6), (34, "drip", 0.5, 0, 3), (34, "bass", 0.9)]
