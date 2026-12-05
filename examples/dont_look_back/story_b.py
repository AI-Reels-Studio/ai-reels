from env import *

RED = ["three oh three", "Two coffees, black", "one for her", "always cold", "nineteen ninety-four", "don't look in the back seat",
       "back window", "dripping wet", "I looked", "full of water", "smiling at me", "room for one more", "Three coffees"]
SAM = dict(top="#c9302c", hair="#2a1a12", style="short", cap="#c9302c", legs="#2d2d35")
RITA = dict(top="#c9302c", hair="#cfcfcf", style="bun", glasses=True, legs="#2d2d35", shoes="#222")
PALE = "#d8dccc"
HEADSET = (f'<path d="M-70,-585 Q0,-690 70,-585" fill="none" stroke="#222" stroke-width="9"/>' + C(-70, -580, 18, "#333", 5) +
           '<path d="M-70,-570 Q-60,-520 -20,-515" fill="none" stroke="#222" stroke-width="6"/>' + C(-18, -515, 7, "#222", 0))


def sam(t, face="neutral", mouth=0.0, look=(1, 0), la=(8, 10), ra=(8, 10), walk=None, back=False):
    return person(t, **SAM, face=face, mouth=mouth, look=look, la=la, ra=ra, walk=walk, back=back, extra_front="" if back else HEADSET)


def clock(x, y, t, txt="3:03", s=1.0):
    colon = ":" if (t % 1) < 0.6 else " "
    o = R(-170, -70, 340, 140, "#111", SW, 14) + T(0, 38, txt.replace(":", colon), 104, "#ff3b3b", family="DejaVu Sans Mono")
    return g(o, x, y, s)


def driver_head(t, talk=0.0, smile=False):
    o = person(t + 3, top="#3a3a40", skin=PALE, hair="#0d0d0d", style="short", face="smile" if smile and talk < 0.1 else "neutral",
               mouth=talk, look=(-1, 0), blinkseed=5)
    return o


def girl_head(t):
    o = P("M-75,-640 Q-90,-480 -70,-420 L70,-420 Q90,-480 75,-640 Z", "#0a0a0d")
    o += C(0, -575, 64, "#cfd8d0") + P("M-66,-575 Q-66,-650 0,-650 Q66,-650 66,-575 Q40,-610 0,-608 Q-40,-610 -66,-575 Z", "#0a0a0d")
    o += E(-22, -570, 12, 15, "#000", 0) + E(22, -570, 12, 15, "#000", 0)
    o += P("M-26,-535 Q0,-505 26,-535", "none", 5)
    return o


def car(t, x, y, s=1.0, wheel_spin=0.0, back_down=0.0, driver=True, dtalk=0.0, dsmile=False, girl=False, water=False, lights=True, old=True):
    col = "#3f6b45" if old else "#4a5a7a"
    o = ""
    if lights:
        o += f'<path d="M440,-150 L1100,-260 L1100,-20 Z" fill="#fff4c0" opacity="0.18"/>'
    o += P("M-460,-70 Q-470,-200 -420,-210 L-300,-215 Q-250,-360 -150,-365 L160,-365 Q240,-360 290,-215 L420,-205 Q470,-195 465,-70 Z", col)
    # windows (content clipped)
    bw = (-270, -345, 230, 125); fw = (-10, -345, 230, 125)
    def win(rect, inner, wid):
        x0, y0, w0, h0 = rect
        return (f'<clipPath id="{wid}"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" rx="14"/></clipPath>'
                f'<rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" rx="14" fill="#0b0f1a"/><g clip-path="url(#{wid})">{inner}</g>'
                f'<rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" rx="14" fill="none" stroke="{OL}" stroke-width="{SW}"/>')
    fin = g(driver_head(t, dtalk, dsmile), 105, 40, 0.56) if driver else ""
    fin += '<rect x="-10" y="-345" width="230" height="125" fill="#9fc7ff" opacity="0.12"/>'
    bin_ = ""
    if girl: bin_ += g(girl_head(t), -155, 40, 0.56)
    if water:
        wy = -345 + 8 + osc(t, 0.6, 4)
        bin_ += f'<rect x="-270" y="{wy:.1f}" width="230" height="140" fill="#1f5a7a" opacity="0.6"/>'
        for k in range(5):
            by = -230 - ((t * 40 + k * 23) % 110)
            bin_ += C(-240 + k * 45, by, 5, "none", 2, 'stroke="#bfe6ff"')
    gh = 125 * (1 - back_down)
    bin_ += f'<rect x="-270" y="{-345 + (125-gh):.1f}" width="230" height="{gh:.1f}" fill="#9fc7ff" opacity="0.18"/>'
    o += win(bw, bin_, f"bw{int(x)}") + win(fw, fin, f"fw{int(x)}")
    o += f'<line x1="-25" y1="-345" x2="-25" y2="-80" stroke="{OL}" stroke-width="6"/><line x1="-25" y1="-210" x2="-25" y2="-80" stroke="{OL}" stroke-width="5"/>'
    o += R(-20, -170, 50, 12, "#c8c8c8", 3, 4) + R(-300, -170, 50, 12, "#c8c8c8", 3, 4)
    o += R(-480, -100, 960, 30, "#c8c8c8", 5, 10)                   # chrome bumper strip
    o += C(440, -150, 30, "#fff6c8" if lights else "#aaa", 5) + R(-470, -170, 22, 40, "#c0262a", 4, 4)
    for wx in (-280, 280):
        o += C(wx, -60, 72, "#151515") + C(wx, -60, 34, "#9a9a9a", 5)
        for k in range(4):
            a = wheel_spin + k * math.pi / 2
            o += f'<line x1="{wx}" y1="-60" x2="{wx + 30*math.cos(a):.1f}" y2="{-60 + 30*math.sin(a):.1f}" stroke="#555" stroke-width="5"/>'
    return g(o, x, y, s)


def outside(t, car_x=None, car_spin=0.0, sign=True, boarded=False, crackle=0.0, day=False, modern_car_x=None):
    sky = "#e9a070" if day else "#0d1633"
    o = R(-100, -100, W + 200, 900, sky, 0)
    if not day: o += night_sky(-100, -100, W + 200, 700)
    o += R(-100, 760, W + 200, 400, "#24272e", 0) + '<line x1="-100" y1="900" x2="2020" y2="900" stroke="#c9b35a" stroke-width="10" stroke-dasharray="80 60"/>'
    # restaurant
    o += R(100, 260, 900, 500, "#7a3b2e", SW) + R(80, 230, 940, 50, "#5a2a22", SW)
    for i in range(8): o += f'<line x1="100" y1="{300+i*55}" x2="1000" y2="{300+i*55}" stroke="#6a3226" stroke-width="4"/>'
    if boarded:
        o += R(720, 420, 240, 200, "#8a6a42", SW) + P("M720,440 L960,600 M720,600 L960,440", "none", 12, 'stroke="#6a4a2a"')
        o += R(160, 400, 300, 220, "#8a6a42", SW)
    else:
        o += glow(840, 520, 300, "#ffd27a", 0.5) + R(720, 420, 240, 200, "#ffd27a", SW) + R(160, 400, 300, 220, "#ffd27a", SW)
        if sign: o += glow(550, 180, 260, "#ff4a4a", 0.35) + R(340, 130, 420, 90, "#1a1a1a", SW, 12) + T(550, 192, "BURGERS 24/7", 54, "#ff5050")
    # speaker post + menu board
    o += R(1180, 560, 20, 200, "#333", 5) + R(1140, 480, 100, 110, "#2a2a2a", SW, 12)
    for k in range(4): o += f'<line x1="1155" y1="{500+k*20}" x2="1225" y2="{500+k*20}" stroke="#555" stroke-width="5"/>'
    if crackle > 0:
        for k in range(3):
            r = 40 + ((t * 90 + k * 40) % 120)
            o += f'<circle cx="1190" cy="535" r="{r:.0f}" fill="none" stroke="#ff5a5a" stroke-width="5" opacity="{crackle*(1-(r-40)/120):.2f}"/>'
    o += R(1300, 420, 320, 340, "#1b1b1b", SW, 10) + ("" if boarded else glow(1460, 590, 260, "#fff1c0", 0.25) + R(1320, 440, 280, 260, "#e8d9a0", 4))
    if not boarded:
        for k in range(5): o += R(1340, 460 + k * 46, 180, 20, "#b8a670", 0, 4) + R(1540, 460 + k * 46, 40, 20, "#b8a670", 0, 4)
    if car_x is not None: o += car(t, car_x, 905, 0.75, car_spin)
    if modern_car_x is not None: o += car(t, modern_car_x, 960, 0.8, -modern_car_x / 70, driver=False, old=False)
    if day: o += tint("#ff9a5a", 0.12)
    return o


def counter_view(t, ctx, car_x=None, back_down=0.0, hand=0.0, girl=False, water=False, sam_arm=0.0, sam_face="neutral", sam_look=(1, 0),
                 dtalk=0.0, dsmile=False, coffee2=True, coins=False):
    """inside, looking out through the drive-thru window at a car parked alongside"""
    o = R(-100, -100, W + 200, 1300, "#c9b28a", 0) + R(-100, 760, W + 200, 400, "#8a7a6a", 0)
    o += R(480, 120, 1300, 600, "#0d1633", SW)
    win = night_sky(480, 120, 1300, 600, moon=False) + R(480, 600, 1300, 120, "#24272e", 0)
    if car_x is not None:
        win += car(t, car_x, 760, 1.05, -car_x / 80, back_down=back_down, girl=girl, water=water, dtalk=dtalk, dsmile=dsmile)
    if hand > 0:
        hx = lerp(car_x - 160 if car_x else 900, 420, hand)
        win += limb([(car_x - 150, 420), (hx, lerp(420, 470, hand))], "#cfd8d0", 26) if car_x else ""
        win += P(f"M{hx-30},{lerp(420,470,hand)-20} l-40,-6 M{hx-30},{lerp(420,470,hand)} l-46,0 M{hx-30},{lerp(420,470,hand)+20} l-40,6", "none", 9, 'stroke="#cfd8d0"')
        for k in range(3):
            dy = (t * 160 + k * 50) % 160
            win += E(hx - 10 + k * 20, lerp(420, 470, hand) + 30 + dy, 4, 7, "#9fd0ff", 0, f'opacity="{1-dy/160:.2f}"')
    o += f'<clipPath id="dw"><rect x="480" y="120" width="1300" height="600"/></clipPath><g clip-path="url(#dw)">{win}</g>'
    o += f'<rect x="480" y="120" width="1300" height="600" fill="none" stroke="#d8d8d8" stroke-width="22"/><rect x="480" y="120" width="1300" height="600" fill="none" stroke="{OL}" stroke-width="{SW}"/>'
    o += R(380, 700, 1500, 70, "#b8b8b8", SW)    # counter
    o += R(-60, 420, 300, 340, "#9aa0a6", SW, 8) + R(-40, 450, 260, 90, "#3a3a3a", 4)   # fryer
    for k in range(6):
        by = 520 - ((t * 60 + k * 17) % 60)
        o += C(-10 + k * 40, by, 6, "#f2c14e", 2)
    arm_r = (lerp(10, 80, sam_arm), lerp(10, 5, sam_arm))
    cup = ""
    if sam_arm > 0.5 and coffee2:
        hx, hy = arm_pts(70, -478, arm_r[0], arm_r[1], 1)[2]
        cup = R(hx - 18, hy - 50, 36, 50, "#f2f2f2", 5, 6) + R(hx - 20, hy - 58, 40, 10, "#333", 3, 3)
    if coins:
        cup += "".join(C(110 + k * 22, -370 - (k % 2) * 10, 11, "#d9c27a", 3) for k in range(4))
    o += g(sam(t, sam_face, ctx.talk if ctx.line in () else 0, sam_look, ra=arm_r) + cup, 250, 1060, 1.0)
    return o


def rita_scene(t, ctx, cup_down=0.0, rtalk=0.0, sam_smile=False, rface="neutral"):
    o = R(-100, -100, W + 200, 1300, "#d9c49a", 0) + R(-100, 820, W + 200, 400, "#9a8a76", 0)
    o += R(200, 160, 600, 360, "#a9d4f0", SW) + glow(500, 340, 500, "#fff4d0", 0.4)
    o += R(-100, 700, W + 200, 60, "#b8b8b8", SW)
    o += g(person(t, **RITA, face=rface, mouth=rtalk, look=(-1, 0), ra=(lerp(55, 15, cup_down), lerp(70, 20, cup_down)), blinkseed=3), 1250, 1040, 1.0)
    cy = lerp(540, 690, cup_down)
    o += R(1305, cy - 60, 48, 62, "#f2f2f2", 5, 6) + R(1302, cy - 70, 54, 12, "#333", 3, 3)
    if t % 3 < 2 and cup_down < 0.5:
        o += P(f"M1320,{cy-80} q-12,-25 0,-50 M1340,{cy-80} q12,-25 0,-50", "none", 4, 'stroke="#ffffff" opacity="0.6"')
    o += g(sam(t, "smile" if sam_smile else "neutral", 0, (1, 0)), 700, 1040, 1.0)
    return o


def speaker_close(t, ctx, crackle=0.5, red=False):
    o = night_sky(-100, -100, W + 200, 1300, moon=False) + R(-100, 820, W + 200, 400, "#24272e", 0)
    o += R(930, 520, 60, 500, "#333", 6)
    shake = osc(t, 23, 2 * crackle)
    box = R(-220, -260, 440, 520, "#2a2a2a", SW, 30)
    for k in range(9): box += f'<line x1="-170" y1="{-200+k*48}" x2="170" y2="{-200+k*48}" stroke="#555" stroke-width="10" stroke-linecap="round"/>'
    o += g(box, 960 + shake, 360)
    for k in range(4):
        r = 260 + ((t * 160 + k * 70) % 280)
        o += f'<circle cx="960" cy="360" r="{r:.0f}" fill="none" stroke="{"#ff4040" if red else "#9fc7ff"}" stroke-width="6" opacity="{crackle*(1-(r-260)/280):.2f}"/>'
    if red: o += glow(960, 360, 600, "#ff2020", 0.3 + 0.1 * flick(t, 2))
    return o


def back_window_close(t, ctx, reveal=1.0, dtalk=0.0):
    o = R(-100, -100, W + 200, 1300, "#0d1633", 0)
    o += car(t, 1180, 1500, 2.6, 0, back_down=1.0, girl=True, water=True, dtalk=dtalk, dsmile=True)
    o += dark(0.25 * (1 - reveal))
    return o


def sam_close(t, ctx, face="neutral", look=(1, 0), beep=False):
    o = R(-100, -100, W + 200, 1300, "#c9b28a", 0) + R(1000, 120, 900, 600, "#0d1633", SW)
    o += g(sam(t, face, 0, look, la=(10, 10), ra=(150, 140) if beep and t < 1.2 else (10, 10)), 700, 1500, 1.7)
    if beep:
        for k in range(3):
            r = 30 + ((t * 120 + k * 35) % 110)
            o += f'<circle cx="{700-70*1.7}" cy="{1500-580*1.7}" r="{r:.0f}" fill="none" stroke="#5ae07a" stroke-width="5" opacity="{1-(r-30)/110:.2f}"/>'
    return o


def coins_close(t, ctx):
    o = R(-100, -100, W + 200, 1300, "#2a2a30", 0) + glow(960, 500, 700, "#9fd0ff", 0.25)
    o += E(960, 700, 330, 170, SKIN, SW) + P("M700,640 Q640,560 690,520 M780,560 Q760,470 810,450", "none", 30, 'stroke="#f1c7a0"')
    for k, (cx, cy) in enumerate([(880, 660), (980, 690), (1060, 650), (940, 740)]):
        fall = seg(t, 0.2 + k * 0.25, 0.5 + k * 0.25)
        o += E(cx, lerp(-60, cy, fall), 46, 30, "#d9c27a", 5)
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        o += C(900 + k * 30, 640 - ph * 200, 14 + ph * 20, "#e8f6ff", 0, f'opacity="{0.4*(1-ph):.2f}"')
    return o


def drive_by(t, ctx, T):
    o = outside(t, car_x=None)
    for k, sp in enumerate((1.4, 0.9)):
        x = -600 + ((t + k * 3.5) * 900 * sp) % 3200
        o += car(t, x, 960, 0.6, -x / 40, driver=False, old=False, lights=True)
    return o


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: outside(t, car_x=lerp(-500, 1180, seg(t, 0, 4.5)), car_spin=-lerp(-500, 1180, seg(t, 0, 4.5)) / 60) + clock(1680, 140, t, s=0.8), cam=(1.0, 960, 540, 1.08, 1100, 560)),
    S(line=1, draw=lambda t, T, c: counter_view(t, c, sam_look=(1, 0)), cam=(1.0, 960, 540, 1.06, 700, 600)),
    S(line=2, draw=lambda t, T, c: drive_by(t, c, T), cam=(1.0, 960, 540, 1.0, 960, 540)),
    S(line=3, draw=lambda t, T, c: R(-100, -100, W + 200, 1300, "#111", 0) + clock(960, 500, t, s=2.6), cam=(1.0, 960, 540, 1.15, 960, 520)),
    S(line=4, draw=lambda t, T, c: R(-100, -100, W + 200, 1300, "#0d1633", 0) + R(-100, 800, W + 200, 400, "#24272e", 0) + car(t, lerp(1500, 900, seg(t, 0, 5)), 980, 1.4, -lerp(1500, 900, seg(t, 0, 5)) / 60, driver=True), cam=(1.1, 1100, 560, 1.25, 1350, 520)),
    S(line=5, draw=lambda t, T, c: sam_close(t, c, "neutral", (1, -0.3), beep=True), cam=(1.0, 900, 540, 1.1, 800, 480)),
    S(line=6, draw=lambda t, T, c: speaker_close(t, c, 0.8), cam=(1.0, 960, 420, 1.15, 960, 380)),
    S(line=7, draw=lambda t, T, c: counter_view(t, c, car_x=1200, sam_look=(1, 0)), cam=(1.15, 1250, 420, 1.35, 1270, 380)),
    S(line=8, draw=lambda t, T, c: coins_close(t, c), cam=(1.0, 960, 560, 1.12, 960, 640)),
    S(line=9, draw=lambda t, T, c: rita_scene(t, c), cam=(1.0, 960, 540, 1.05, 1000, 540)),
    S(line=10, draw=lambda t, T, c: rita_scene(t, c, cup_down=seg(t, 1.0, 2.0), rface="worried"), cam=(1.15, 1200, 520, 1.3, 1260, 470)),
    S(line=11, draw=lambda t, T, c: rita_scene(t, c, cup_down=1, rtalk=c.talk, rface="worried"), cam=(1.35, 1250, 420, 1.45, 1250, 400)),
    S(line=12, draw=lambda t, T, c: rita_scene(t, c, cup_down=1, sam_smile=True, rface="worried"), cam=(1.1, 960, 520, 1.12, 960, 520)),
    S(line=13, draw=lambda t, T, c: rita_scene(t, c, cup_down=1, rtalk=c.talk, rface="worried"), cam=(1.5, 1250, 400, 1.7, 1250, 380)),
    S(line=14, draw=lambda t, T, c: sam_close(t, c, "worried", (1, -0.3), beep=True) + clock(1500, 300, t, s=1.0), cam=(1.0, 960, 540, 1.1, 1000, 500)),
    S(line=15, draw=lambda t, T, c: speaker_close(t, c, 1.0), cam=(1.1, 960, 380, 1.3, 960, 360)),
    S(line=16, draw=lambda t, T, c: counter_view(t, c, car_x=lerp(2600, 1200, seg(t, 0, 3.0)), coins=t > 3.4), cam=(1.0, 960, 540, 1.1, 1100, 480)),
    S(line=17, draw=lambda t, T, c: counter_view(t, c, car_x=1200, sam_arm=seg(t, 0.2, 1.2) if t < 2.4 else 1 - seg(t, 2.4, 3.2), coffee2=t < 2.0), cam=(1.1, 900, 500, 1.15, 900, 500)),
    S(line=18, draw=lambda t, T, c: counter_view(t, c, car_x=1200, sam_arm=seg(t, 0.2, 1.0), sam_face="worried"), cam=(1.15, 900, 480, 1.3, 800, 470)),
    S(line=19, draw=lambda t, T, c: counter_view(t, c, car_x=1200, sam_arm=1, back_down=seg(t, 1.0, 3.5), sam_face="worried"), cam=(1.3, 1000, 400, 1.6, 900, 380)),
    S(line=20, draw=lambda t, T, c: counter_view(t, c, car_x=1200, sam_arm=1 if t < 3.0 else 1 - seg(t, 3.0, 3.6), back_down=1, hand=seg(t, 0.4, 2.6) if t < 3.0 else 1 - seg(t, 3.0, 4.5), sam_face="scared", coffee2=t < 3.0), cam=(1.4, 820, 420, 1.55, 760, 450)),
    S(line=21, draw=lambda t, T, c: sam_close(t, c, "scared", (lerp(1, -1, seg(t, 0.8, 1.6)), 0)), cam=(1.2, 700, 400, 1.4, 700, 360)),
    S(line=22, draw=lambda t, T, c: back_window_close(t, c, seg(t, 0, 1.5)), cam=(1.0, 860, 560, 1.15, 820, 560), flash=True),
    S(line=23, draw=lambda t, T, c: counter_view(t, c, car_x=1200, back_down=1, girl=True, water=True, dtalk=c.talk, dsmile=True, sam_face="scared"), cam=(1.7, 1310, 380, 1.8, 1310, 360)),
    S(line=24, draw=lambda t, T, c: back_window_close(t, c, 1.0, dtalk=c.talk), cam=(1.3, 1380, 520, 1.6, 1380, 520)),
    S(line=25, draw=lambda t, T, c: outside(t, day=True, sign=False) + g(sam(t, "worried", 0, (-1, 0), walk=t * 1.5, la=(8 + osc(t, 1.5, 12), 10), ra=(8 - osc(t, 1.5, 12), 10)), lerp(900, 300, seg(t, 0, T)), 1000, 0.8), cam=(1.0, 960, 540, 1.05, 800, 540)),
    S(line=26, draw=lambda t, T, c: outside(t, boarded=True, day=True, modern_car_x=lerp(-500, 2400, seg(t, 0, T))), cam=(1.0, 960, 540, 1.06, 900, 540)),
    S(line=27, draw=lambda t, T, c: outside(t, boarded=True, day=True, crackle=1.0), cam=(1.3, 1190, 540, 1.6, 1190, 520)),
    S(line=29, draw=lambda t, T, c: speaker_close(t, c, 1.0, red=True), cam=(1.1, 960, 380, 1.5, 960, 360), flash=True),
]

BED = ("hum", 0.5)
SFX = [(0, "engine", 0.55, 0, 6), (5, "beep", 0.5, 0.3), (6, "crackle", 0.35, 0, 3), (8, "coins", 0.5, 0.5), (10, "click", 0.4, 1.2), (14, "beep", 0.5, 0.3),
       (15, "crackle", 0.45, 0, 3), (16, "engine", 0.45, 0, 4), (16, "coins", 0.4, 3.4), (19, "whir", 0.5, 1.0), (20, "drip", 0.4, 0.4, 4), (21, "heartbeat", 0.35, 0, 6),
       (22, "bass", 0.9), (22, "bubbles", 0.35, 0, 6), (24, "bass", 0.7), (26, "engine", 0.35, 0, 5), (27, "crackle", 0.5, 0, 5), (29, "crackle", 0.6, 0, 3), (29, "bass", 0.9)]
