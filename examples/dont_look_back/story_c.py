from env import *

RED = ["dryer number six", "nobody had put anything", "On its own", "tapping", "a hand", "Pale", "clicked open", "completely empty",
       "climbed out", "two thirteen", "was of me", "round glass door", "number six", "two small hands"]
LEO = dict(top="#3b6b4b", hair="#5a3a22", style="short", glasses=True, legs="#2d3550")
CLOTHES = ["#2a2f45", "#c94a4a", "#e8e0c0", "#4a7ac9", "#8a6a9a", "#3a3a3a"]


def hand_shape(op=1.0, spread=1.0):
    o = E(0, 30, 52, 60, "#e6e2da", 5)
    for k, (a, L) in enumerate([(-40, 70), (-14, 92), (8, 98), (30, 88), (62, 60)]):
        a = math.radians(a * spread)
        x2, y2 = 0 + math.sin(a) * L * 1.4, 10 - math.cos(a) * L * 1.2
        o += limb([(math.sin(a) * 40, 10 - math.cos(a) * 30), (x2, y2)], "#e6e2da", 18)
    return f'<g opacity="{op:.2f}">{o}</g>'


def drum(cx, cy, r, t, speed=1.0, clothes=True, hand=0.0, hands2=False, empty_glow=0.0, inner_dark="#14161c"):
    o = C(cx, cy, r, inner_dark, 0)
    ang = t * speed * 2.2
    if clothes:
        for k, col in enumerate(CLOTHES):
            a = ang + k * 1.05
            rr = r * (0.42 + 0.18 * math.sin(k * 2.1 + t * speed))
            x = cx + rr * math.cos(a); y = cy + rr * math.sin(a) + r * 0.18
            o += f'<g transform="rotate({math.degrees(a)*0.7:.1f} {x:.1f} {y:.1f})">' + E(x, y, r * 0.30, r * 0.17, col, 4) + '</g>'
    for k in range(3):
        a = ang + k * 2.094
        o += f'<line x1="{cx + r*0.72*math.cos(a):.1f}" y1="{cy + r*0.72*math.sin(a):.1f}" x2="{cx + r*0.98*math.cos(a):.1f}" y2="{cy + r*0.98*math.sin(a):.1f}" stroke="#3a3d45" stroke-width="{r*0.08:.1f}"/>'
    if empty_glow > 0: o += glow(cx, cy, r * 1.1, "#ffb060", 0.55 * empty_glow)
    if hand > 0: o += g(hand_shape(clamp(hand)), cx - r * 0.1, cy, r / 210)
    if hands2: o += g(hand_shape(1), cx - r * 0.35, cy + r * 0.05, r / 260, rot=-12) + g(hand_shape(1), cx + r * 0.35, cy + r * 0.05, r / 260, rot=12, flip=True)
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#bfe6ff" opacity="0.12"/>'
    o += f'<path d="M{cx-r*0.6:.1f},{cy-r*0.55:.1f} Q{cx-r*0.2:.1f},{cy-r*0.85:.1f} {cx+r*0.2:.1f},{cy-r*0.78:.1f}" stroke="#ffffff" stroke-width="{r*0.06:.1f}" fill="none" opacity="0.35" stroke-linecap="round"/>'
    return o


def dryer(x, y, t, num, w=300, speed=0.0, clothes=True, hand=0.0, hands2=False, light=None, door_open=0.0, empty_glow=0.0, shake=0.0, dark_=False):
    """front-loading dryer box, top-left at x,y"""
    dx = osc(t, 17, shake)
    o = R(x + dx, y, w, w * 1.05, "#d9dde2" if not dark_ else "#5a5e66", SW, 12)
    o += R(x + dx + 12, y + 12, w - 24, w * 0.16, "#b8bec6" if not dark_ else "#4a4e56", 4, 6)
    o += T(x + dx + 40, y + 12 + w * 0.12, str(num), w * 0.12, "#1c1c24", anchor="start")
    if light:
        col = {"red": "#ff3030", "green": "#30e070"}[light]
        o += C(x + dx + w - 50, y + 12 + w * 0.08, w * 0.035, col, 3) + glow(x + dx + w - 50, y + 12 + w * 0.08, w * 0.12, col, 0.6)
    cx, cy, r = x + dx + w / 2, y + w * 0.62, w * 0.34
    o += C(cx, cy, r + w * 0.05, "#9aa0a8" if not dark_ else "#3a3e46", SW)
    o += drum(cx, cy, r, t, speed, clothes, hand, hands2, empty_glow, "#0c0d12" if dark_ else "#14161c")
    if door_open > 0:
        sx = 1 - door_open * 0.85
        o += f'<g transform="translate({cx - r - w*0.05:.1f},0) scale({sx:.3f},1) translate({-(cx - r - w*0.05):.1f},0)">' + C(cx, cy, r + w * 0.05, "#9aa0a8", SW) + C(cx, cy, r, "#bfe6ff", 4, 'opacity="0.5"') + '</g>'
    return o


def laundro(t, ctx, six_speed=0.0, six_hand=0.0, six_light=None, six_open=0.0, six_glow=0.0, six_clothes=True, five_speed=1.0, shake=0.0, leo=None, chair_fall=0.0, lights_flicker=False):
    o = R(-100, -100, W + 200, 900, "#cfe0d6", 0)
    for i in range(-100, W + 100, 60): o += f'<line x1="{i}" y1="-100" x2="{i}" y2="800" stroke="#bccfc4" stroke-width="3"/>'
    for j in range(-100, 800, 60): o += f'<line x1="-100" y1="{j}" x2="{W+100}" y2="{j}" stroke="#bccfc4" stroke-width="3"/>'
    o += R(-100, 800, W + 200, 400, "#8a8f96", 0)
    for i in range(-100, W + 100, 120): o += f'<line x1="{i}" y1="800" x2="{i-80}" y2="1200" stroke="#7a7f86" stroke-width="4"/>'
    # fluorescent strips
    on = flick(t, 7, 0.08) if lights_flicker else 1
    for lx in (300, 960, 1620): o += R(lx - 160, -40, 320, 26, "#fffff0" if on else "#888", 4, 8)
    # dryers 3..8 top row
    for k, n in enumerate(range(3, 9)):
        x = 140 + k * 280
        kw = dict(clothes=False)
        if n == 5: kw = dict(speed=five_speed)
        if n == 6: kw = dict(speed=six_speed, hand=six_hand, light=six_light, door_open=six_open, empty_glow=six_glow, clothes=six_clothes, shake=shake)
        o += dryer(x, 160, t, n, 260, **kw)
    # TV
    o += R(1700, 90, 200, 130, "#111", SW, 8)
    hue = ["#ff6a9a", "#6ac8ff", "#ffd36a", "#8aff9a"][int(t / 1.6) % 4]
    o += R(1712, 102, 176, 106, hue, 0) + T(1800, 170, "SALE!", 40, "#ffffff")
    # chairs
    for k in range(4):
        cx = 400 + k * 230
        fall = chair_fall if k == 1 else 0
        o += f'<g transform="rotate({-80*fall:.1f} {cx-80} 1000)">' + R(cx - 90, 860, 180, 26, "#e0a020", SW, 8) + R(cx - 90, 760, 26, 110, "#e0a020", SW, 6) + R(cx - 80, 886, 14, 110, "#555", 4) + R(cx + 66, 886, 14, 110, "#555", 4) + '</g>'
    if leo: o += leo
    o += dark(0 if on else 0.35)
    return o


def leo(t, x, y=1010, s=0.95, **kw):
    return g(person(t, **LEO, **kw), x, y, s)


def dryer_close(t, ctx, speed=1.0, hand=0.0, light=None, door_open=0.0, glow_=0.0, clothes=True, shake=0.0, taps=False):
    o = R(-100, -100, W + 200, 1400, "#cfe0d6", 0)
    o += dryer(460, 0, t, 6, 1000, speed=speed, hand=hand, light=light, door_open=door_open, empty_glow=glow_, clothes=clothes, shake=shake)
    if taps:
        ph = (t * 1.5) % 1
        if ph < 0.35:
            for k in range(3):
                o += f'<path d="M{1400+k*30},{560+k*40} l60,-20" stroke="#100b14" stroke-width="8" stroke-linecap="round" opacity="{1-ph/0.35:.2f}"/>'
    return o


def drum_pov(t, ctx, glow_=1.0, steam=True):
    o = R(-100, -100, W + 200, 1400, "#0c0d12", 0)
    o += C(960, 540, 700, "#2a2d35", 0)
    for k in range(40):
        a = k * 2 * math.pi / 40
        o += C(960 + 560 * math.cos(a), 540 + 560 * math.sin(a), 14, "#14161c", 0)
    for k in range(3):
        a = k * 2.094 + 0.5
        o += P(f"M{960+700*math.cos(a-0.12):.0f},{540+700*math.sin(a-0.12):.0f} L{960+430*math.cos(a):.0f},{540+430*math.sin(a):.0f} L{960+700*math.cos(a+0.12):.0f},{540+700*math.sin(a+0.12):.0f} Z", "#3a3d45")
    o += C(960, 540, 300, "#1a1c22", 0) + glow(960, 540, 900, "#ffa040", 0.35 * glow_)
    if steam:
        for k in range(6):
            ph = (t * 0.3 + k / 6) % 1
            o += C(700 + k * 100, 700 - ph * 500, 40 + ph * 80, "#ffffff", 0, f'opacity="{0.12*(1-ph):.3f}"')
    return o


def bedroom(t, ctx, face="worried", phone_glow=1.0):
    o = wall("#2b2f4a", "#272b44") + floor(880, "#3a2e2e")
    o += R(200, 660, 900, 240, "#5a6a9a", SW, 20) + R(200, 560, 160, 120, "#e8e8f0", SW, 30)
    o += lamp(1350, 470, 0.4)
    o += g(person(t, **LEO, sit=True, face=face, ra=(130, 150), la=(25, 120)) + R(70, -500, 44, 74, "#222", 4, 8), 700, 900, 0.95)
    o += glow(760, 430, 260, "#9fd0ff", 0.4 * phone_glow)
    return o


def phone_screen(t, ctx, mode="grid", zoom=0.0):
    o = R(-100, -100, W + 200, 1400, "#0e0f14", 0)
    px, py, pw, ph = 610, -20, 700, 1140
    o += R(px, py, pw, ph, "#15151b", 10, 70) + R(px + 30, py + 60, pw - 60, ph - 120, "#000", 0, 30)
    if mode == "grid":
        cols = ["#5a7a9a", "#9a6a5a", "#6a9a6a", "#8a8aaa", "#aa9a6a", "#6a6a8a", "#9a5a7a", "#5a9a9a"]
        for k in range(12):
            gx = px + 50 + (k % 3) * 205; gy = py + 160 + (k // 3) * 205
            o += R(gx, gy, 195, 195, cols[k % 8] if k else "#2a3a30", 0)
            if k == 0:
                o += C(gx + 97, gy + 97, 80, "#1a1c22", 4) + C(gx + 97, gy + 97, 70, "#cfe0d6", 0) + g(person(t, **LEO, sit=True), gx + 97, gy + 150, 0.13)
                o += C(gx + 97, gy + 97, 70, "none", 10, 'stroke="#3a3d45"')
                o += f'<rect x="{gx}" y="{gy}" width="195" height="195" fill="none" stroke="#ff3030" stroke-width="{6 + 4*osc(t,1.5):.1f}"/>'
        o += T(px + pw / 2, py + 130, "Recents", 44)
    else:
        o += photo(t, px + 30, py + 260, pw - 60, pw - 60)
        o += T(px + pw / 2, py + 200, "Today  2:13 AM", 40, "#ff5a5a")
    return o


def photo(t, x, y, w, h):
    o = f'<clipPath id="ph{int(x)}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#ph{int(x)})">'
    o += R(x, y, w, h, "#cfe0d6", 0) + R(x, y + h * 0.75, w, h * 0.25, "#8a8f96", 0)
    o += R(x + w * 0.2, y + h * 0.62, w * 0.6, h * 0.05, "#e0a020", 4) + g(person(t, **LEO, sit=True, face="neutral", la=(30, 120), ra=(30, 120)), x + w * 0.5, y + h * 0.93, w / 1100)
    o += R(x + w * 0.36, y + h * 0.56, w * 0.28, h * 0.08, "#f6f3e6", 3)
    o += f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w*0.62}" fill="none" stroke="#0c0d12" stroke-width="{w*0.4:.0f}"/>'
    o += f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w*0.42}" fill="none" stroke="#9aa0a8" stroke-width="{w*0.05:.0f}"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfe6ff" opacity="0.10"/></g>'
    return o


def street(t, ctx, walk_x=None, window_mode=False, hands=False):
    o = night_sky(-100, -100, W + 200, 700, moon=False) + R(-100, 820, W + 200, 400, "#2a2c33", 0)
    o += R(100, 160, 1720, 660, "#3a3e4a", SW)
    o += glow(960, 120, 300, "#5aff9a", 0.3) + R(700, 70, 520, 100, "#111", SW, 12) + T(960, 140, "24 HR LAUNDRY", 54, "#6aff9a")
    o += R(220, 260, 1480, 480, "#cfe0d6" if not window_mode else "#14161c", SW)
    for k, n in enumerate(range(3, 9)):
        x = 260 + k * 240
        if window_mode:
            six = n == 6
            o += dryer(x, 320, t, n, 210, speed=1.6 if six else 0, clothes=six, hands2=six and hands, dark_=True, light="red" if six else None)
        else:
            o += dryer(x, 320, t, n, 210)
    o += f'<rect x="220" y="260" width="1480" height="480" fill="#9fc7ff" opacity="0.08"/>'
    if window_mode: o += glow(260 + 3 * 240 + 105, 470, 300, "#ffffff", 0.18)
    if walk_x is not None:
        o += g(person(t, **LEO, walk=t * 1.5, look=(1, 0), la=(8 + osc(t, 1.5, 10), 10), ra=(45, 30)) + E(150, -360, 70, 55, "#4a7ac9", 5), walk_x, 1060, 0.9)
    return o


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: dryer_close(t, c, speed=1.4, hand=1.0 if 2.6 < t < 2.9 else 0.0), cam=(1.0, 960, 540, 1.2, 960, 600)),
    S(line=1, draw=lambda t, T, c: street(t, c, walk_x=lerp(-100, 900, seg(t, 0, T))), cam=(1.0, 960, 540, 1.05, 960, 540)),
    S(line=2, draw=lambda t, T, c: laundro(t, c, five_speed=0), cam=(1.0, 960, 540, 1.06, 1300, 480)),
    S(line=3, draw=lambda t, T, c: laundro(t, c, five_speed=0 if t < 2.5 else 1.0, leo=leo(t, 790, ra=(lerp(10, 80, seg(t, 0.3, 1.0)), 10), back=True)), cam=(1.1, 800, 520, 1.15, 800, 520)),
    S(line=3, offset=3.6, draw=lambda t, T, c: laundro(t, c, leo=leo(t, 630, 1000, sit=True, face="neutral", look=(0, 1), la=(30, 120), ra=(30, 120)) + R(580, 640, 110, 70, "#f6f3e6", 4)), cam=(1.0, 960, 540, 1.05, 900, 560)),
    S(line=4, draw=lambda t, T, c: laundro(t, c, six_speed=seg(t, 0.5, 2.5) * 1.4, six_light="red", leo=leo(t, 630, 1000, sit=True, face="worried", look=(1, -1))), cam=(1.4, 860, 380, 1.5, 860, 380)),
    S(line=5, draw=lambda t, T, c: laundro(t, c, six_speed=1.4, six_light="red", leo=leo(t, 630, 1000, sit=True, face="neutral", look=(0, 1), la=(30, 120), ra=(30, 120)) + R(580, 640, 110, 70, "#f6f3e6", 4)), cam=(1.1, 700, 600, 1.2, 650, 640)),
    S(line=6, draw=lambda t, T, c: dryer_close(t, c, speed=1.4, light="red", taps=True, shake=3), cam=(1.0, 960, 540, 1.1, 960, 560), flash=True),
    S(line=7, draw=lambda t, T, c: laundro(t, c, six_speed=1.4, six_light="red", shake=3 if (t * 1.5) % 1 < 0.35 else 0, leo=leo(t, 630, 1000, sit=True, face="scared", look=(1, -1))), cam=(1.2, 760, 520, 1.3, 800, 480)),
    S(line=8, draw=lambda t, T, c: laundro(t, c, six_speed=1.4, six_light="red", leo=leo(t, 960, 1060, 1.1, back=True)), cam=(1.4, 960, 450, 1.7, 960, 400)),
    S(line=9, draw=lambda t, T, c: dryer_close(t, c, speed=lerp(1.4, 0.3, seg(t, 0.5, 2.0)), light="red", hand=seg(t, 1.6, 2.2)), cam=(1.2, 960, 620, 1.45, 940, 650)),
    S(line=10, draw=lambda t, T, c: dryer_close(t, c, speed=0.3, light="red", hand=1.0), cam=(1.6, 930, 650, 1.8, 930, 650)),
    S(line=11, draw=lambda t, T, c: laundro(t, c, six_speed=1.4, six_light="red", chair_fall=seg(t, 0.4, 0.9), leo=leo(t, lerp(960, 760, seg(t, 0.1, 0.8)), 1060, 1.1, face="scared", look=(1, -1), la=(40, 20), ra=(40, 20))), cam=(1.0, 960, 540, 1.05, 900, 540), flash=True),
    S(line=12, draw=lambda t, T, c: dryer_close(t, c, speed=1.2, light="red"), cam=(1.0, 960, 540, 1.1, 960, 560)),
    S(line=13, draw=lambda t, T, c: dryer_close(t, c, speed=lerp(1.2, 0, seg(t, 0, 1.5)), light="red" if t < 2.2 else "green"), cam=(1.3, 1300, 300, 1.5, 1300, 260)),
    S(line=14, draw=lambda t, T, c: dryer_close(t, c, speed=0, light="green", door_open=seg(t, 0.4, 1.0), clothes=False), cam=(1.0, 960, 540, 1.08, 960, 560), flash=True),
    S(line=15, draw=lambda t, T, c: laundro(t, c, six_light="green", six_open=1.0, six_clothes=False, leo=leo(t, 960, 1060, 1.1, face="worried", look=(1, -1))), cam=(1.3, 960, 450, 1.45, 960, 420)),
    S(line=16, draw=lambda t, T, c: drum_pov(t, c, seg(t, 0.5, 2.5)), cam=(1.0, 960, 540, 1.15, 960, 540)),
    S(line=18, draw=lambda t, T, c: drum_pov(t, c, 1.0), cam=(1.15, 960, 540, 1.35, 960, 540)),
    S(line=19, draw=lambda t, T, c: street(t, c, walk_x=lerp(900, 2200, seg(t, 0, T))), cam=(1.0, 960, 540, 1.05, 1100, 540)),
    S(line=20, draw=lambda t, T, c: bedroom(t, c, "neutral"), cam=(1.0, 960, 540, 1.1, 800, 520)),
    S(line=21, draw=lambda t, T, c: phone_screen(t, c, "grid"), cam=(1.0, 960, 540, 1.15, 860, 480)),
    S(line=22, draw=lambda t, T, c: phone_screen(t, c, "photo"), cam=(1.0, 960, 540, 1.1, 960, 560), flash=True),
    S(line=23, draw=lambda t, T, c: R(-100, -100, W + 200, 1400, "#000", 0) + photo(t, 210, -200, 1500, 1500), cam=(1.0, 960, 540, 1.15, 960, 600)),
    S(line=24, draw=lambda t, T, c: R(-100, -100, W + 200, 1400, "#000", 0) + photo(t, 210, -200, 1500, 1500), cam=(1.15, 960, 600, 0.98, 960, 540)),
    S(line=25, draw=lambda t, T, c: bedroom(t, c, "scared"), cam=(1.1, 800, 500, 1.2, 760, 460)),
    S(line=26, draw=lambda t, T, c: phone_screen(t, c, "grid") , cam=(1.0, 960, 540, 1.05, 960, 540)),
    S(line=27, draw=lambda t, T, c: street(t, c, window_mode=True), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=28, draw=lambda t, T, c: street(t, c, window_mode=True, hands=True), cam=(1.3, 1085, 480, 2.0, 1085, 430), flash=True),
]

BED = ("hum", 0.45)
SFX = [(0, "spin", 0.45, 0, 7), (0, "bass", 0.4), (4, "spin", 0.4, 0.4, 9), (6, "tap", 0.7, 0, 8), (9, "bass", 0.8, 1.6), (11, "crash", 0.6, 0.4),
       (13, "ding", 0.35, 2.1), (14, "click", 0.8, 0.4), (14, "creak", 0.4, 0.5), (16, "heartbeat", 0.4, 0, 7), (22, "bass", 0.7), (24, "bass", 0.6),
       (28, "spin", 0.5, 0, 6), (28, "tap", 0.4, 0.5, 4), (28, "bass", 0.9)]
