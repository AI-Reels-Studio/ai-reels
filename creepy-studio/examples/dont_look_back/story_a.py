from env import *

RED = ["voice I'd never heard", "copy anything", "Is she asleep yet", "Not yet", "under the blue pot", "no key", "Lock your doors",
       "lights were off", "She's asleep now", "real voice", "Good bird", "muddy shoes", "facing the couch", "See you soon"]
ZOE = dict(top="#6a4c93", hair="#8a3324", style="long", legs="#2d3550")
DAV = dict(top="#8a6a4a", hair="#d0d0d0", style="bald", glasses=True, legs="#4a4a4a", shoes="#3a2a20")
PARROT_LINES = {5, 7, 9, 12, 24, 25, 33}


def ptalk(ctx):
    return ctx.talk if ctx.line in PARROT_LINES else 0.0


def room(t, ctx, lit=1.0, tvon=True, zoe_face="neutral", zoe_tilt=0.0, zoe_look=(0, 0), ptilt=0.0, pglow=False, man=0.0, mtilt=0.0, zoe_on=True, ztalk=0.0, phone=False):
    o = wall("#2f3d3a", "#2b3835") + floor(880, "#3a2e2a")
    o += window(110, 150, 360, 420, night_sky(110, 150, 360, 420), sway=osc(t, 0.25, 6))
    # hallway doorway on the right
    o += R(1660, 200, 230, 680, "#06070a", SW) + R(1640, 180, 270, 30, "#5a4a3a", 5)
    o += f'<clipPath id="hl"><rect x="1660" y="200" width="230" height="680"/></clipPath><g clip-path="url(#hl)">' + glow(1775, 560, 380, "#5a78c8", 0.55) + '</g>'
    if man > 0: o += f'<clipPath id="hall"><rect x="1660" y="200" width="230" height="680"/></clipPath><g clip-path="url(#hall)">' + shadow_man(t, 1775, 900, 0.9, man, mtilt) + '</g>'
    o += lamp(560, 470, lit)
    o += couch(640, 800, 600)
    if zoe_on:
        zo = person(t, **ZOE, sit=True, face=zoe_face, tilt=zoe_tilt, look=zoe_look, mouth=ztalk,
                    la=(10, 20), ra=(140, 145) if phone else (12, 30))
        if phone: zo += R(108, -545, 34, 62, "#222", 4, 6)
        o += g(zo, 940, 900, 0.92)
    o += cage(1420, 470, t, parrot(t, ptalk(ctx), ptilt, look=-1, eye_glow=pglow), 0.95)
    if tvon:
        f = 0.8 + 0.2 * flick(t, 5, 0.35)
        o += f'<rect x="-100" y="-100" width="2120" height="1280" fill="#6fa8ff" opacity="{0.06*f*(1.3-lit):.3f}"/>'
    o += dark((1 - lit) * 0.5)
    return o


def cage_close(t, ctx, dim=0.0, tilt_amt=0.0, glow_eye=False, flap=0.0):
    o = wall("#2f3d3a", "#2b3835") + floor(880, "#3a2e2a")
    o += glow(960, 380, 700, "#ffb35c", 0.25 * (1 - dim))
    tl = tilt_amt * (0.5 + 0.5 * math.sin(t * 0.9)) if tilt_amt else 0
    o += cage(960, 640, t, parrot(t, ptalk(ctx), tl, flap=flap, eye_glow=glow_eye), 1.55)
    return o + dark(dim)


def front_door(t, ctx, davies=True, dav_talk=0.0, keys=False, dav_x=None, zoe_x=620, zoe_talk=0.0, door_open=0.0, outside="dusk", cover_cage=False, zoe_on=True, zwalk=None):
    o = wall("#3b3a4a", "#36354a") + floor(880, "#4a3b33")
    sky = '<rect x="1180" y="160" width="360" height="720" fill="%s"/>' % ("#e98a5a" if outside == "dusk" else "#0d1633")
    o += sky + R(1180, 160, 360, 720, "none", SW)
    dw = 360 * (1 - door_open)
    o += R(1180, 160, dw, 720, "#6e4b34", SW, 4) + (C(1180 + dw - 40, 540, 16, "#d9b44a", 4) if dw > 60 else "")
    o += R(300, 560, 200, 26, "#5a4030", 5) + R(330, 470, 60, 90, "#3a6a8a", 4, 6)  # side table + vase
    if zoe_on:
        o += g(person(t, **ZOE, face="neutral", mouth=zoe_talk, look=(1, 0), walk=zwalk, la=(8, 10), ra=(40, 50) if keys and t > 2 else (8, 10)), zoe_x, 900, 0.95)
    if davies:
        dx = dav_x if dav_x is not None else 1000
        wave = osc(t, 1.4, 25) if ctx.line in (1,) and t > 4 else 0
        hand = (60, 40) if keys and t < 2.5 else ((150 + wave, 20) if ctx.line == 1 and t > 4 else (8, 10))
        d = person(t + 1, **DAV, face="worried" if ctx.line == 31 else "smile" if dav_talk == 0 else "neutral", mouth=dav_talk, look=(-1, 0), la=hand, ra=(10, 10), blinkseed=2)
        o += g(d, dx, 900, 0.95)
        if keys and t < 2.5: o += g('<circle cx="0" cy="0" r="16" fill="none" stroke="#d9b44a" stroke-width="6"/><rect x="10" y="-6" width="40" height="12" fill="#d9b44a" stroke="#100b14" stroke-width="3"/>', dx - 175, 590)
        o += R(dx + 70, 760, 120, 140, "#7a3a3a", SW, 10) + R(dx + 110, 730, 40, 34, "none", 6, 8)  # suitcase
    if cover_cage:
        o += cage(1600 if not davies else 760, 480, t, "", 0.9, cover=True)
    return o


def back_step(t, ctx, lift=0.0):
    o = night_sky(0, 0, W, 600, moon=True) + R(-100, 150, W + 200, 800, "#3a3f4f", 0)
    for i in range(14): o += f'<line x1="-100" y1="{180+i*55}" x2="{W+100}" y2="{180+i*55}" stroke="#33384a" stroke-width="5"/>'
    o += R(560, 140, 420, 720, "#5b3d2e", SW, 4) + C(930, 520, 16, "#b89a46")
    o += R(380, 860, 900, 60, "#6a6d76", 6) + R(330, 920, 1000, 200, "#575a62", 6)
    o += R(1060, 830, 110, 30, "#8a8d96", 0, 4)    # clean dry square
    py = 860 - lift * 700
    pot = P(f"M1040,{py-150} L1190,{py-150} L1170,{py} L1060,{py} Z", "#2f63c9") + R(1025, py - 175, 180, 34, "#3a74e0", SW, 6)
    pot += P(f"M1080,{py-175} Q1100,{py-260} 1115,{py-175} M1120,{py-175} Q1150,{py-250} 1160,{py-175}", "none", 10, 'stroke="#3d8a4a"')
    o += pot
    if lift > 0.02:
        o += limb([(1115, -60), (1115, py - 230)], "#6a4c93", 34) + E(1115, py - 200, 34, 26, SKIN, 5)
    o += glow(1115, 840, 200, "#bcd3ff", 0.25 * lift)
    return o


def split_call(t, ctx):
    zl = ctx.talk if ctx.line in (17, 19) else 0
    dl = ctx.talk if ctx.line in (18, 20) else 0
    left = wall("#4a5a6a", "#455565") + floor(880, "#5a5048") + R(80, 300, 400, 300, "#d8dde2", SW) + R(120, 340, 140, 220, "#9fb0c0", 4)
    left += g(person(t, **ZOE, face="worried", mouth=zl, ra=(140, 145), look=(1, 0)) + R(108, -625, 34, 62, "#222", 4, 6), 520, 980, 1.05)
    right = wall("#4a3a2a", "#45352a") + floor(880, "#3a2a22") + glow(1700, 450, 500, "#ffb35c", 0.45) + R(1580, 500, 160, 30, "#5a4030", 5)
    right += g(person(t + 2, **DAV, face="worried" if ctx.line == 20 else "neutral", mouth=dl, ra=(140, 145), look=(-1, 0), blinkseed=4) + R(108, -625, 34, 62, "#222", 4, 6), 1400, 980, 1.05)
    o = f'<clipPath id="cl"><rect x="-100" y="-100" width="1055" height="1300"/></clipPath><clipPath id="cr"><rect x="965" y="-100" width="1100" height="1300"/></clipPath>'
    o += f'<g clip-path="url(#cl)">{left}</g><g clip-path="url(#cr)">{right}</g>'
    o += '<rect x="952" y="-100" width="16" height="1300" fill="#000"/>'
    return o


def lock_walk(t, ctx, T):
    # Zoe walks to the front door and locks it, then the bolt slides
    x = lerp(300, 1050, seg(t, 0.2, 3.2))
    walking = t < 3.2
    o = front_door(t, ctx, davies=False, zoe_on=False, outside="night")
    o += R(1500, 400, 50, 24, "#b0b0b0", 4)
    bolt = lerp(1500, 1440, seg(t, 3.6, 4.0))
    o += R(bolt, 405, 60, 14, "#d0d0d0", 3)
    o += g(person(t, **ZOE, back=False, face="worried", walk=(t * 1.6) if walking else None, look=(1, 0),
                  ra=(70, 40) if t > 3.3 else (8 + osc(t, 1.6, 12) if walking else 8, 10), la=(8 - osc(t, 1.6, 12) if walking else 8, 10)), x, 900, 0.95)
    return o


def run_out(t, ctx, T):
    x = lerp(150, 1500, seg(t, 0.1, min(T * 0.8, 4.0)))
    o = front_door(t, ctx, davies=False, zoe_on=False, outside="night", door_open=1.0)
    o += g(person(t, **ZOE, face="scared", walk=t * 3.0, la=(30 + osc(t, 3, 30), 40), ra=(30 - osc(t, 3, 30), 40)), x, 900, 0.95, op=clamp((1450 - x) / 120 + 0.0) if x > 1330 else 1)
    return o


def police(t, ctx, T):
    o = night_sky(0, 0, W, H)
    o += P("M560,330 L960,90 L1360,330 Z", "#20222e") + R(600, 320, 720, 640, "#2c3040", SW)
    for i in range(11): o += f'<line x1="600" y1="{350+i*55}" x2="1320" y2="{350+i*55}" stroke="#262938" stroke-width="5"/>'
    o += R(680, 390, 190, 190, "#ffd27a", SW) + R(1050, 390, 190, 190, "#0b0f1d", SW) + R(900, 700, 140, 260, "#3a2a24", SW)
    o += R(-100, 960, W + 200, 200, "#141c18", 0)
    ph = (t * 2.2) % 1
    o += glow(200, 900, 900, "#ff2a2a", 0.55 if ph < 0.5 else 0.15) + glow(1720, 900, 900, "#2a6aff", 0.6 if ph >= 0.5 else 0.15)
    return o


def hallway_floor(t, ctx, T):
    o = R(-100, -100, W + 200, 700, "#2b2a35", 0) + floor(600, "#4a3b33")
    o += R(200, 60, 40, 520, "#3a2a22", 5) + C(220, 80, 30, "#3a2a22", 5) + C(140, 140, 22, "#3a2a22", 0) + C(300, 140, 22, "#3a2a22", 0)
    o += P("M120,150 Q100,300 130,440 L190,440 L200,160 Z", "#5a4a3a")  # coat
    for sx in (840, 1020):
        o += P(f"M{sx},820 Q{sx},700 {sx+60},690 L{sx+120},690 Q{sx+150},700 {sx+150},760 L{sx+150},830 Z", "#3a2a1c") + E(sx + 80, 840, 90, 18, "#2a1c12", 5)
        o += f'<circle cx="{sx+40}" cy="860" r="14" fill="#5a4030" opacity="0.8"/><circle cx="{sx+130}" cy="870" r="10" fill="#5a4030" opacity="0.8"/>'
    o += g('<circle cx="0" cy="0" r="20" fill="none" stroke="#d9b44a" stroke-width="7"/><rect x="12" y="-7" width="54" height="14" fill="#d9b44a" stroke="#100b14" stroke-width="3"/>', 640, 900, 1.2, rot=-20)
    o += glow(1000, 820, 500, "#fff7c8", 0.18)
    return o


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: cage_close(t, c, dim=0.35, tilt_amt=18), cam=(1.0, 960, 500, 1.25, 960, 420)),
    S(line=1, draw=lambda t, T, c: front_door(t, c, keys=True), cam=(1.0, 960, 540, 1.06, 900, 520)),
    S(line=2, draw=lambda t, T, c: cage_close(t, c, flap=max(0, osc(t, 2.5, 1)) if t > 2 else 0), cam=(1.15, 960, 420, 1.3, 960, 380)),
    S(line=3, draw=lambda t, T, c: cage_close(t, c, tilt_amt=15), cam=(1.3, 1000, 380, 1.3, 960, 380)),
    S(line=4, draw=lambda t, T, c: front_door(t, c, dav_talk=c.talk, dav_x=980), cam=(1.25, 960, 480, 1.3, 980, 460)),
    S(line=5, draw=lambda t, T, c: room(t, c, lit=1.0, zoe_face="smile"), cam=(1.0, 960, 540, 1.08, 1100, 520)),
    S(line=6, draw=lambda t, T, c: room(t, c, lit=0.6, zoe_face="sleep", zoe_tilt=12), cam=(1.1, 900, 560, 1.2, 950, 600)),
    S(line=7, draw=lambda t, T, c: cage_close(t, c, dim=0.4, tilt_amt=22), cam=(1.2, 960, 420, 1.55, 975, 330)),
    S(line=8, draw=lambda t, T, c: room(t, c, lit=0.6, zoe_face="scared", zoe_look=(1, -0.3), ptilt=25 * seg(t, 0.8, 1.6)), cam=(1.05, 1100, 520, 1.12, 1150, 520)),
    S(line=9, draw=lambda t, T, c: cage_close(t, c, dim=0.45, tilt_amt=-20), cam=(1.45, 975, 340, 1.65, 990, 300), flash=True),
    S(line=10, draw=lambda t, T, c: room(t, c, lit=0.6, zoe_face="worried", zoe_look=(-1, 0)), cam=(1.1, 800, 560, 1.1, 1000, 560)),
    S(line=11, draw=lambda t, T, c: cage_close(t, c, dim=0.4), cam=(1.0, 960, 500, 1.15, 960, 450)),
    S(line=12, draw=lambda t, T, c: cage_close(t, c, dim=0.45, tilt_amt=12, glow_eye=True), cam=(1.4, 975, 340, 1.6, 990, 300)),
    S(line=13, draw=lambda t, T, c: back_step(t, c, lift=0), cam=(1.0, 960, 540, 1.1, 1000, 600)),
    S(line=14, draw=lambda t, T, c: back_step(t, c, lift=seg(t, 0.3, 1.6)), cam=(1.15, 1100, 640, 1.35, 1110, 760)),
    S(line=16, draw=lambda t, T, c: split_call(t, c), cam=(1.0, 960, 540, 1.04, 960, 540)),
    S(line=21, draw=lambda t, T, c: lock_walk(t, c, T), cam=(1.0, 960, 540, 1.05, 1100, 520)),
    S(line=21, offset=4.6, draw=lambda t, T, c: room(t, c, lit=1.0, zoe_face="worried", phone=True, tvon=False), cam=(1.05, 900, 560, 1.1, 950, 580)),
    S(line=22, draw=lambda t, T, c: room(t, c, lit=0.0, tvon=False, zoe_face="sleep" if t < 0.9 else "scared", zoe_look=(1, 0)), cam=(1.3, 940, 520, 1.4, 940, 520)),
    S(line=23, draw=lambda t, T, c: room(t, c, lit=0.0, tvon=False, zoe_face="scared", zoe_look=(1, 0)), cam=(1.0, 960, 540, 1.0, 960, 540)),
    S(line=24, draw=lambda t, T, c: cage_close(t, c, dim=0.6, tilt_amt=25, glow_eye=True), cam=(1.3, 975, 380, 1.7, 990, 300)),
    S(line=26, draw=lambda t, T, c: room(t, c, lit=0.0, tvon=False, zoe_face="sleep", zoe_look=(1, 0)), cam=(1.6, 945, 380, 1.8, 945, 380)),
    S(line=27, draw=lambda t, T, c: room(t, c, lit=0.0, tvon=False, zoe_face="sleep", man=seg(t, 0.3, 3.0), mtilt=12 * seg(t, 3.5, 4.5)), cam=(1.3, 1500, 520, 1.6, 1700, 480)),
    S(line=28, draw=lambda t, T, c: room(t, c, lit=0.0, tvon=False, zoe_face="sleep", man=1.0, mtilt=14), cam=(2.0, 1760, 420, 2.2, 1770, 400), flash=True),
    S(line=29, draw=lambda t, T, c: run_out(t, c, T), cam=(1.0, 960, 540, 1.05, 1100, 540)),
    S(line=30, draw=lambda t, T, c: police(t, c, T), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=30, offset=3.4, draw=lambda t, T, c: hallway_floor(t, c, T), cam=(1.0, 960, 540, 1.3, 1000, 760)),
    S(line=31, draw=lambda t, T, c: front_door(t, c, zoe_on=False, dav_x=1000, cover_cage=True, outside="dusk"), cam=(1.0, 960, 540, 1.08, 880, 540)),
    S(line=32, draw=lambda t, T, c: front_door(t, c, zoe_on=False, dav_x=1000, cover_cage=True, dav_talk=c.talk * 0.5), cam=(1.25, 980, 470, 1.35, 990, 450)),
    S(line=33, draw=lambda t, T, c: cage_close(t, c, dim=0.35, tilt_amt=20, glow_eye=True), cam=(1.3, 975, 380, 1.8, 990, 290), flash=True),
]

BED = ("room", 0.13)
SFX = [(0, "bass", 0.5), (2, "squawk", 0.35, 1.2), (3, "ding", 0.3, 0.6), (3, "chime", 0.3, 1.8), (3, "squawk", 0.3, 3.5), (7, "heartbeat", 0.3, 0, 6),
       (8, "squawk", 0.25, 0.3), (12, "bass", 0.5), (14, "scrape", 0.4, 0.4), (15, "bass", 0.6), (16, "ring", 0.35, -0.3, 4.5), (21, "click", 0.7, 3.8),
       (23, "click", 0.5), (24, "heartbeat", 0.45, 0, 10), (27, "creak", 0.55, 0.5), (28, "bass", 0.9), (29, "whoosh", 0.5), (30, "siren", 0.35),
       (33, "bass", 0.8), (33, "squawk", 0.3, 1.2)]
