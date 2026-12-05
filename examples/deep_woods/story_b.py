from woods import *

RED = ["stood up on its back legs", "one rule", "don't look at it", "staring at the tree", "At us", "Like a person", "Look at your boots",
       "Scratching", "Something was climbing", "only comes up if you look", "breathing", "scratch marks", "one foot below", "Every single one",
       "three a.m.", "Long after", "Looking at me"]
JAKE = dict(top="#e8681a", hair="#5a3a22", style="short", cap="#e8681a", legs="#4a4a3a", shoes="#3a2a1a")
DAD = dict(top="#e8681a", hair="#6a6a6a", style="bald", cap="#4a5a3a", legs="#4a4a3a", shoes="#3a2a1a")
PX, PY = 560, 430     # platform


def kid(t, face="neutral", look=(1, 0.3), la=(15, 40), ra=(15, 40), mouth=0.0, tilt=0.0, rifle=False):
    p = person(t, **JAKE, sit=True, face=face, look=look, la=la, ra=ra, mouth=mouth, tilt=tilt, blinkseed=1)
    if rifle: p += f'<path d="M-30,-250 L260,-330" stroke="#3a2a1a" stroke-width="16" stroke-linecap="round"/><path d="M120,-290 L260,-330" stroke="#555" stroke-width="10"/>'
    return p


def dad(t, face="neutral", look=(1, 0.3), la=(15, 40), ra=(15, 40), mouth=0.0, tilt=0.0):
    return person(t, **DAD, sit=True, face=face, look=look, la=la, ra=ra, mouth=mouth, tilt=tilt, blinkseed=3, extra_front=beard(dy=130))


def stand_wide(t, mode="dawn", fog=1.0, deer_x=None, deer_stand=0.0, deer_tilt=0.0, deer_walk=None, scratches=0.0, climber=0.0,
               kface="neutral", dface="neutral", klook=(1, 0.3), dlook=(1, 0.3), rifle=False, dad_hand=False, kmouth=0.0, dmouth=0.0, people=True, glow_=False):
    o = forest(t, mode, fog, 4, path=False, leaves=mode != "dawn")
    if deer_x is not None:
        o += g(deer(t, deer_stand, deer_tilt, glow_eyes=glow_, walk=deer_walk, look=-1), deer_x, 1000, 0.95, flip=True)
    o += trunk(PX, -200, 1100, 210, scratches=scratches)
    for k in range(6): o += R(PX - 50, 560 + k * 80, 100, 14, "#6a5038", 4)       # ladder rungs
    if climber > 0:
        cy = lerp(1300, PY + 520, climber)
        o += g(P("M-60,0 L-50,-300 L50,-300 L60,0 Z", "#5a5650") + E(0, -340, 50, 60, "#5a5650") + C(-18, -345, 8, "#ffde59", 0) + C(18, -345, 8, "#ffde59", 0)
               + '<path d="M-20,-390 L-50,-470 M20,-390 L50,-470 M-38,-440 L-70,-450 M38,-440 L70,-450" stroke="#c8b898" stroke-width="10"/>'
               + limb([(-50, -270), (-110, -330)], "#5a5650", 22) + limb([(50, -270), (110, -330)], "#5a5650", 22), PX + 70, cy, 0.9)
    o += R(PX - 170, PY, 380, 34, "#6a5038", SW, 4) + P(f"M{PX-160},{PY+34} L{PX-40},{PY+170} M{PX+200},{PY+34} L{PX+80},{PY+170}", "none", 12, 'stroke="#5a4030"')
    if people:
        o += g(kid(t, kface, klook, mouth=kmouth, rifle=rifle, ra=(70, 10) if rifle else (15, 40)), PX - 60, PY + 5, 0.5)
        o += g(dad(t, dface, dlook, mouth=dmouth, la=(70, 40) if dad_hand else (15, 40)), PX + 110, PY + 5, 0.5)
    return o


def close_face(t, who="kid", face="neutral", look=(1, 0), mouth=0.0, mode="dawn", tilt=0.0):
    o = forest(t, mode, 0.8, 6, path=False, leaves=False) + dark(0.1)
    p = kid(t, face, look, mouth=mouth, tilt=tilt) if who == "kid" else dad(t, face, look, mouth=mouth, tilt=tilt)
    return o + g(p, 960, 1650, 2.2)


def boots(t, ctx):
    o = R(-100, -100, W + 200, 1300, "#2a2622", 0) + R(-100, 600, W + 200, 600, "#6a5038", 0)
    for k in range(5): o += f'<line x1="-100" y1="{640+k*90}" x2="2020" y2="{640+k*90}" stroke="#4a3828" stroke-width="8"/>'
    for x in (760, 1160):
        o += P(f"M{x-110},700 L{x-90},380 L{x+60},380 L{x+70},640 Q{x+200},650 {x+210},760 L{x-110},760 Z", "#4a3020")
        o += R(x - 120, 750, 340, 40, "#2a1a10", 5, 10)
    o += f'<rect x="-100" y="-100" width="2120" height="1300" fill="#ffffff" opacity="{0.05*(1+math.sin(t*1.3)):.3f}"/>'
    return o


def hands(t, ctx):
    o = R(-100, -100, W + 200, 1300, "#3a3028", 0) + glow(960, 540, 700, "#ffd8a0", 0.15)
    sq = 1 + 0.03 * osc(t, 1.4)
    o += limb([(-100, 900), (820, 600)], "#e8681a", 120) + limb([(2020, 300), (1100, 520)], "#e8681a", 120)
    o += g(E(0, 0, 160, 120, SKIN, SW) + "".join(R(-150 + k * 70, -40, 60, 150, SKIN, 6, 30) for k in range(4)), 1000, 560, sq)
    o += g(E(0, 0, 150, 110, "#e0b48a", SW), 880, 620, 1.0)
    return o


def trail_cam_screen(t, ctx, idx=0, last=False, stamp=None):
    o = R(-100, -100, W + 200, 1300, "#15161a", 0) + R(260, 40, 1400, 900, "#222", 12, 20)
    inner = R(300, 80, 1320, 820, "#3a3a38", 0)
    if not last:
        inner += forest(t, "night", 0, 4, path=False, leaves=False).replace("#0b1226", "#3a3a38").replace("#18223e", "#4a4a46")
        inner += trunk(1100, -200, 1200, 240, scratches=1.0)
        inner += g(deer(t, 1.0, 20, glow_eyes=True), 860, 1000, 0.8, flip=True)
        inner += '<rect x="-100" y="-100" width="2120" height="1300" fill="#000" opacity="0.15"/>'
    else:
        inner += R(300, 80, 1320, 820, "#2a2a28", 0) + g(deer_front_face(t, 1.0), 960, 540, 1.15)
    for k in range(0, 820, 6):
        inner += f'<line x1="300" y1="{80+k}" x2="1620" y2="{80+k}" stroke="#ffffff" stroke-width="1" opacity="{0.04 + 0.04*((k*7+int(t*30))%3)}"/>'
    o += f'<clipPath id="tc"><rect x="300" y="80" width="1320" height="820"/></clipPath><g clip-path="url(#tc)"><g filter="none">{inner}</g></g>'
    o += f'<rect x="300" y="80" width="1320" height="820" fill="#9a9a90" opacity="0.15"/>'
    if stamp is None:
        mins = 6 * 60 + int(t * 37) % (21 * 60)
        h, m = divmod(mins, 60); ap = "AM" if h < 12 or h >= 24 else "PM"; hh = h % 12 or 12
        stamp = f"11/14  {hh:02d}:{m:02d} {ap}"
    o += T(1580, 870, stamp, 44, "#ffffff", anchor="end", family="DejaVu Sans Mono") + T(340, 870, "CAM 1", 44, "#ffffff", anchor="start", family="DejaVu Sans Mono")
    return o


def kitchen(t, ctx, who="dad", screen_on=True, face="worried"):
    o = wall("#3a3a4a", "#36364a") + floor(860, "#4a3a2a") + R(-100, 760, W + 200, 40, "#6a5038", SW)
    o += R(160, 200, 360, 260, "#0d1633", SW) + R(1500, 300, 300, 420, "#ddd", SW)
    o += R(860, 560, 360, 220, "#222", SW, 10) + R(880, 580, 320, 180, "#9ab0a0" if screen_on else "#111", 0)
    if screen_on: o += glow(1040, 640, 500, "#c8e0d0", 0.35)
    p = DAD if who == "dad" else JAKE
    extra = beard(dy=130) if who == "dad" else ""
    o += g(person(t, **{**p, "cap": None}, sit=True, face=face, look=(0, 1), la=(40, 80), ra=(40, 80), extra_front=extra), 1040, 1060, 1.0)
    return o


def truck_walk(t, ctx, T):
    o = forest(t, "day", 0, 8, path=True)
    o += R(1300, 760, 520, 160, "#4a5a7a", SW, 20) + R(1320, 660, 220, 110, "#4a5a7a", SW, 20) + C(1400, 920, 50, "#151515") + C(1720, 920, 50, "#151515")
    x = lerp(300, 1150, seg(t, 0, T))
    o += g(person(t, **JAKE, walk=t * 1.2, face="worried", look=(1, 0)), x, 1000, 0.7) + g(person(t + 1, **DAD, walk=t * 1.2, face="worried", extra_front=beard(), look=(1, 0)), x - 160, 1000, 0.72)
    return o


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_stand=seg(t, 1.5, 4.5), deer_tilt=12 * seg(t, 4.5, 5.5), kface="scared", dface="scared"), cam=(1.0, 960, 540, 1.15, 1100, 480)),
    S(line=1, draw=lambda t, T, c: stand_wide(t, "day", 0.0, people=True, klook=(1, 0)), cam=(1.0, 960, 540, 1.6, 620, 300)),
    S(line=2, draw=lambda t, T, c: close_face(t, "dad", "neutral", (-1, 0), c.talk * 0.6, "day"), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=3, draw=lambda t, T, c: close_face(t, "kid", "smile", (1, 0), 0, "day"), cam=(1.0, 960, 540, 1.05, 960, 540)),
    S(line=4, draw=lambda t, T, c: stand_wide(t, "night", 1.0, klook=(0, 1)), cam=(1.0, 960, 540, 1.1, 700, 420)),
    S(line=5, draw=lambda t, T, c: stand_wide(t, "dawn", 1.0, deer_x=lerp(2100, 1350, seg(t, 0, 4)), deer_walk=t * 0.8 if t < 4 else None, klook=(1, 0.5)), cam=(1.1, 1300, 600, 1.2, 1300, 600)),
    S(line=6, draw=lambda t, T, c: stand_wide(t, deer_x=1350, rifle=t > 0.6, dad_hand=t > 2.2, dmouth=c.talk if t > 2.2 else 0, dlook=(-1, 0)), cam=(1.6, 620, 360, 1.8, 620, 340)),
    S(line=7, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_tilt=-10, people=True, klook=(1, 0.5)), cam=(1.6, 1300, 560, 1.9, 1310, 520)),
    S(line=8, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_tilt=-14, klook=(1, 0.5)), cam=(1.4, 960, 500, 1.4, 960, 500), flash=True),
    S(line=9, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_stand=seg(t, 0.3, T), kface="scared", dface="scared"), cam=(1.2, 1250, 560, 1.4, 1300, 520)),
    S(line=10, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_stand=0.6 + 0.4 * seg(t, 0, 1.5), kface="scared", dface="scared"), cam=(1.4, 1300, 520, 1.6, 1320, 440), flash=True),
    S(line=11, draw=lambda t, T, c: stand_wide(t, deer_x=1350, deer_stand=1, deer_tilt=18 * seg(t, 2, 4), kface="scared", dface="scared"), cam=(1.9, 1360, 420, 2.2, 1360, 380)),
    S(line=12, draw=lambda t, T, c: close_face(t, "dad", "scared", (0, 1), c.talk, "dawn"), cam=(1.1, 960, 520, 1.25, 960, 480)),
    S(line=13, draw=lambda t, T, c: boots(t, c), cam=(1.0, 960, 540, 1.1, 960, 600)),
    S(line=15, draw=lambda t, T, c: stand_wide(t, deer_x=None, scratches=seg(t, 0, T) * 0.5, climber=seg(t, 0, T) * 0.3, kface="scared", dface="scared", klook=(0, 1), dlook=(0, 1)), cam=(1.4, 620, 760, 1.6, 620, 820)),
    S(line=16, draw=lambda t, T, c: stand_wide(t, deer_x=None, scratches=0.5 + seg(t, 0, T) * 0.2, climber=0.3 + seg(t, 0, T) * 0.3, kface="scared", dface="scared", klook=(0, 1), dlook=(0, 1)), cam=(1.1, 700, 600, 1.3, 640, 640)),
    S(line=17, draw=lambda t, T, c: hands(t, c), cam=(1.0, 960, 540, 1.1, 960, 560)),
    S(line=18, draw=lambda t, T, c: stand_wide(t, deer_x=None, scratches=0.7 + seg(t, 0, T) * 0.25, climber=0.6 + seg(t, 0, T) * 0.4, kface="sleep", dface="sleep", klook=(0, 1)), cam=(1.6, 620, 560, 1.9, 620, 520)),
    S(line=19, draw=lambda t, T, c: close_face(t, "kid", "sleep", (0, 0), 0, "dawn", tilt=-6), cam=(1.4, 960, 300, 1.6, 960, 280)),
    S(line=20, draw=lambda t, T, c: stand_wide(t, scratches=0.95, climber=1.0 if t < 0.5 else 0.0, kface="sleep", dface="sleep"), cam=(1.0, 960, 540, 1.0, 960, 540), flash=True),
    S(line=21, draw=lambda t, T, c: stand_wide(t, "day", 0.0, scratches=0.95, kface="worried", dface="worried", klook=(1, 0.5)), cam=(1.0, 960, 540, 1.08, 900, 520)),
    S(line=22, draw=lambda t, T, c: truck_walk(t, c, T), cam=(1.0, 960, 540, 1.05, 1100, 540)),
    S(line=23, draw=lambda t, T, c: stand_wide(t, "day", 0.0, scratches=0.95, people=False), cam=(1.2, 620, 900, 1.4, 600, 600)),
    S(line=24, draw=lambda t, T, c: stand_wide(t, "day", 0.0, scratches=0.95, people=False), cam=(1.6, 600, 700, 2.0, 590, 560), flash=True),
    S(line=25, draw=lambda t, T, c: kitchen(t, c, "dad"), cam=(1.0, 960, 540, 1.1, 1040, 520)),
    S(line=26, draw=lambda t, T, c: kitchen(t, c, "dad", screen_on=t < 3.0, face="scared" if t < 3 else "worried"), cam=(1.3, 1040, 480, 1.4, 1040, 460)),
    S(line=27, draw=lambda t, T, c: kitchen(t, c, "kid", face="neutral"), cam=(1.0, 960, 540, 1.1, 1040, 560)),
    S(line=28, draw=lambda t, T, c: trail_cam_screen(t, c, stamp="11/14  06:00 AM"), cam=(1.0, 960, 480, 1.2, 900, 520)),
    S(line=29, draw=lambda t, T, c: trail_cam_screen(t, c), cam=(1.1, 960, 480, 1.25, 1300, 800)),
    S(line=30, draw=lambda t, T, c: trail_cam_screen(t, c, stamp="11/15  03:00 AM"), cam=(1.25, 1300, 800, 1.4, 1300, 820)),
    S(line=31, draw=lambda t, T, c: trail_cam_screen(t, c, stamp="11/15  03:01 AM") if t < 2.5 else trail_cam_screen(t, c, last=True, stamp="11/15  03:01 AM"), cam=(1.0, 960, 480, 1.1, 960, 480)),
    S(line=32, draw=lambda t, T, c: trail_cam_screen(t, c, last=True, stamp="11/15  03:01 AM"), cam=(1.1, 960, 480, 1.4, 960, 460), flash=True),
    S(line=33, draw=lambda t, T, c: trail_cam_screen(t, c, last=True, stamp="11/15  03:01 AM"), cam=(1.4, 960, 460, 2.2, 960, 470)),
]
BED = ("wind", 0.15)
SFX = [(0, "bass", 0.6, 1.5), (4, "creak", 0.3), (6, "click", 0.6, 0.6), (8, "bass", 0.6), (9, "heartbeat", 0.35, 0, 7), (10, "bass", 0.8),
       (12, "heartbeat", 0.4, 0, 4), (15, "scrape", 0.55, 0), (15, "scrape", 0.55, 1.3), (16, "scrape", 0.6, 0.2), (16, "scrape", 0.6, 1.4),
       (18, "scrape", 0.7, 0.4), (18, "heartbeat", 0.5, 0, 6), (20, "bass", 0.6), (24, "bass", 0.6), (26, "click", 0.5, 3.0), (28, "click", 0.4),
       (29, "click", 0.3, 0.5), (29, "click", 0.3, 1.0), (29, "click", 0.3, 1.5), (31, "static", 0.4, 2.5), (31, "bass", 0.9, 2.5), (33, "bass", 0.8)]
