from woods import *

RED = ["knocked on the trapdoor", "bolted from the inside", "a light", "Negative", "Closer every time", "went out", "the stairs",
       "Someone's climbing", "static", "underneath me", "three knocks", "let me in", "I can see your light", "went very quiet",
       "handprints", "all the way around", "looking in at me", "kept me busy", "I let him in"]
ELLIE = dict(top="#5a6a3a", hair="#6b3e22", style="bun", legs="#4a4a3a", shoes="#3a2a1a")
RANGER = dict(top="#6b5a3a", hair="#5a3a22", style="short", legs="#4a4a3a")
CAB = (720, 110, 480, 230)


def tower_ext(t, mode="day", climber=None, light=None, crawler=0.0, lit=False, leaving=None):
    o = forest(t, mode, 0, 3, path=False, leaves=False)
    o += dark(0.0)
    x0, y0, w, h = CAB
    legs = [(760, 1000), (1160, 1000)]
    o += P(f"M{x0+20},{y0+h} L640,1060 M{x0+w-20},{y0+h} L1280,1060 M{x0+140},{y0+h} L860,1060 M{x0+w-140},{y0+h} L1060,1060", "none", 18, 'stroke="#6a5038"')
    for k in range(5):
        y = y0 + h + 40 + k * 140
        o += f'<line x1="{lerp(740, 650, (y-y0-h)/700):.0f}" y1="{y}" x2="{lerp(1180, 1270, (y-y0-h)/700):.0f}" y2="{y+70}" stroke="#7a6048" stroke-width="12"/>'
        o += f'<line x1="{lerp(740, 650, (y-y0-h)/700):.0f}" y1="{y+70}" x2="{lerp(1180, 1270, (y-y0-h)/700):.0f}" y2="{y}" stroke="#5a4030" stroke-width="7"/>'
    # stairs: zig-zag flights
    for k in range(5):
        ya = 1040 - k * 140; yb = ya - 140
        xa, xb = (800, 1120) if k % 2 == 0 else (1120, 800)
        o += f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="#8a6a48" stroke-width="14"/>'
        for s in range(6):
            sx = lerp(xa, xb, s / 6); sy = lerp(ya, yb, s / 6)
            o += f'<line x1="{sx-14}" y1="{sy}" x2="{sx+14}" y2="{sy}" stroke="#5a4030" stroke-width="6"/>'
    # cab
    o += R(x0 - 30, y0 - 40, w + 60, 46, "#5a4a3a", SW) + P(f"M{x0-50},{y0-40} L{x0+w/2},{y0-120} L{x0+w+50},{y0-40} Z", "#4a3a2e")
    o += R(x0, y0, w, h, "#ffd27a" if lit else "#9fb8c8", SW)
    if lit: o += glow(x0 + w / 2, y0 + h / 2, 420, "#ffb35c", 0.4)
    for k in range(1, 4): o += f'<line x1="{x0 + k*w/4}" y1="{y0}" x2="{x0 + k*w/4}" y2="{y0+h}" stroke="#5a4a3a" stroke-width="10"/>'
    o += R(x0 - 20, y0 + h, w + 40, 40, "#5a4a3a", SW)
    if climber is not None:   # 0..1 progress up the stairs (or down)
        k = min(4, int(climber * 5)); f = climber * 5 - k
        ya = 1040 - k * 140; xa, xb = (800, 1120) if k % 2 == 0 else (1120, 800)
        cx = lerp(xa, xb, f); cy = lerp(ya, ya - 140, f)
        o += g(person(t, top="#0a0c0e", legs="#0a0c0e", shoes="#0a0c0e", skin="#0a0c0e", hair="#0a0c0e", walk=t * 1.6), cx, cy, 0.18)
    if crawler > 0:
        cr = P("M-40,0 Q-60,-80 -30,-150 L30,-150 Q60,-80 40,0 Z", "#1a1814") + E(0, -185, 34, 40, "#1a1814") + C(-12, -190, 5, "#e8f0ff", 0) + C(12, -190, 5, "#e8f0ff", 0)
        cr += limb([(-30, -130), (-110, -160), (-150, -120)], "#1a1814", 14) + limb([(30, -130), (110, -170), (150, -140)], "#1a1814", 14)
        cr += limb([(-20, 0), (-90, 40), (-130, 20)], "#1a1814", 14) + limb([(20, 0), (90, 30), (130, 50)], "#1a1814", 14)
        px = lerp(x0 + 60, x0 + w - 60, (math.sin(t * 0.5) + 1) / 2)
        o += g(cr, px, y0 + 190, 0.55, rot=-90 * 0 + 8 * math.sin(t), op=crawler)
    if light is not None:
        lx, ly = light
        o += glow(lx, ly, 120, "#fff6c8", 0.8) + C(lx, ly, 8, "#ffffff", 0)
    if mode == "night": o += dark(0.1)
    return o


def cab_in(t, ctx, mode="day", ellie=None, sit_on_door=False, knock=0.0, prints=0.0, ranger=None, door_light=0.0, view_light=None, radio_glow=0.0):
    sk = sky(mode)
    o = sk + R(-100, 430, W + 200, 600, "#1c2a22" if mode == "night" else "#3a5a3a", 0)
    for k in range(12):
        cx = k * 190 - 100
        o += C(cx, 470 + (k % 3) * 20, 110, "#132018" if mode == "night" else "#2f4a30", 0)
    if view_light is not None:
        o += glow(view_light[0], view_light[1], 90, "#fff6c8", 0.9) + C(view_light[0], view_light[1], 6, "#fff", 0)
    # window frames
    o += R(-100, 560, W + 200, 600, "#6a5038", 0) + R(-100, -100, W + 200, 90, "#5a4030", 0)
    for x in range(-100, W + 200, 400): o += R(x, -20, 30, 600, "#5a4030", SW)
    o += R(-100, 540, W + 200, 30, "#4a3428", SW)
    if prints > 0:
        for k in range(int(prints * 12)):
            hx = 60 + k * 165; hy = 200 + (k % 3) * 90
            hp = E(0, 0, 34, 40, "#5a3a20", 0) + "".join(E(-26 + i * 13, -48 - abs(i - 2) * 4, 7, 22, "#5a3a20", 0) for i in range(5))
            o += g(hp, hx, hy, 1.0, rot=(k * 23) % 30 - 15, op=0.85)
    o += f'<rect x="-100" y="-20" width="{W+200}" height="560" fill="#ffffff" opacity="0.05"/>'
    # floor + trapdoor
    o += P("M-100,1180 L2020,1180 L1700,760 L220,760 Z", "#7a5a40") + P("M760,1000 L1160,1000 L1120,860 L800,860 Z", "#5a3e28")
    jump = osc(t, 20, 6) if knock > 0 and (t * 1.2) % 1 < 0.25 else 0
    if door_light > 0: o += f'<path d="M760,1000 L1160,1000" stroke="#fff6c8" stroke-width="5" opacity="{door_light:.2f}"/>'
    o += R(930, 880 + jump, 60, 16, "#b0b0b0", 4)
    if knock > 0 and (t * 1.2) % 1 < 0.25:
        for k in range(3): o += f'<path d="M{860+k*100},{1020} l{-20+k*20},40" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
    # bed + radio + table
    o += R(60, 760, 460, 140, "#4a5a7a", SW, 16) + R(60, 720, 140, 70, "#eee", SW, 20)
    o += R(1500, 640, 340, 40, "#5a4030", SW) + R(1560, 560, 200, 90, "#3a3a3a", SW, 8) + C(1610, 605, 22, "#222", 4) + R(1660, 580, 80, 14, "#5ae07a" if radio_glow > 0 else "#2a4a2a", 0)
    if radio_glow > 0: o += glow(1700, 590, 160, "#5ae07a", 0.4 * radio_glow)
    if ellie: o += ellie
    if ranger: o += ranger
    if mode == "night": o += dark(0.25)
    return o


def ellie(t, x=960, y=1000, s=0.8, face="neutral", look=(0, 0), mouth=0.0, sit=False, radio=False, binocs=False, back=False):
    ra = (140, 145) if radio else ((150, 150) if binocs else (10, 10)); la = (150, 150) if binocs else (10, 10)
    extra = R(108, -625, 40, 70, "#333", 4, 6) if radio and not sit else ""
    if binocs: extra = R(-60, -620, 120, 50, "#222", 4, 10)
    return g(person(t, **ELLIE, face=face, look=look, mouth=mouth, sit=sit, la=la, ra=ra, back=back, extra_front=extra), x, y, s)


def radio_close(t, ctx, static=0.0, glow_=1.0):
    o = R(-100, -100, W + 200, 1300, "#2a2622", 0)
    o += R(560, 260, 800, 520, "#3a3a3a", SW, 30) + C(780, 520, 160, "#222", SW) + R(1000, 360, 280, 80, "#5ae07a" if glow_ > 0 else "#1a2a1a", 5, 6)
    for k in range(7): o += f'<line x1="640" y1="{400+k*40}" x2="920" y2="{400+k*40}" stroke="#444" stroke-width="8"/>'
    if static > 0:
        for k in range(30):
            sx = 1000 + (k * 97 + int(t * 50) * 13) % 280; sy = 470 + (k * 53 + int(t * 50) * 7) % 260
            o += f'<rect x="{sx}" y="{sy}" width="8" height="3" fill="#cfcfcf" opacity="{static*0.8:.2f}"/>'
        for k in range(3):
            r = 180 + ((t * 120 + k * 60) % 180)
            o += f'<circle cx="780" cy="520" r="{r:.0f}" fill="none" stroke="#9fc7ff" stroke-width="5" opacity="{static*(1-(r-180)/180):.2f}"/>'
    o += R(1080, 560, 120, 120, "#555", 5, 10) + glow(1140, 400, 260, "#5ae07a", 0.25 * glow_)
    return o


def trapdoor_close(t, ctx, knock=0.0, light=0.0, sitting=False):
    o = R(-100, -100, W + 200, 1300, "#6a4e36", 0)
    for k in range(-100, 1300, 110): o += f'<line x1="-100" y1="{k}" x2="2020" y2="{k}" stroke="#5a3e28" stroke-width="7"/>'
    j = osc(t, 22, 5) if knock > 0 and (t * 1.2) % 1 < 0.25 else 0
    o += R(460, 160 + j, 1000, 720, "#5a3e28", SW, 6)
    for k in range(1, 6): o += f'<line x1="{460+k*167}" y1="{160+j}" x2="{460+k*167}" y2="{880+j}" stroke="#4a3220" stroke-width="7"/>'
    if light > 0:
        o += f'<rect x="460" y="{872+j}" width="1000" height="10" fill="#fff6c8" opacity="{light:.2f}"/>' + glow(960, 900, 500, "#fff6c8", 0.25 * light)
    o += R(860, 480 + j, 200, 50, "#a0a0a0", SW, 6) + R(1050, 440 + j, 90, 130, "#888", SW, 6)
    if knock > 0 and (t * 1.2) % 1 < 0.25:
        o += T(960, 140, "KNOCK", 90, "#ffffff", extra='stroke="#000" stroke-width="6" paint-order="stroke"')
    if sitting:
        o += g(person(t, **ELLIE, sit=True, face="scared", look=(0, 1), la=(20, 30), ra=(20, 30)), 960, 1250, 1.3)
    return o


def logbook(t, ctx, final=False):
    o = R(-100, -100, W + 200, 1300, "#3a2a1e", 0) + '<g transform="rotate(-2 960 540)">' + R(320, 40, 1280, 1000, "#efe4c4", SW, 8)
    o += f'<line x1="960" y1="40" x2="960" y2="1040" stroke="#c8b890" stroke-width="6"/>'
    lines = ["July 3 - clear, no smoke", "July 4 - light in trees, midnight", "July 5 - light closer.", "July 6 - a man on the stairs.", "He is very polite.", "July 7 -"]
    for k, ln in enumerate(lines):
        o += T(380, 160 + k * 110, ln, 50, "#2a2a6a", anchor="start", family="Dancing Script")
    if final:
        reveal = clamp(t / 2.0)
        o += f'<g opacity="{reveal:.2f}">' + T(1020, 520, "I let him in.", 96, "#6a1a1a", anchor="start", family="Dancing Script") + '</g>'
    for k in range(9): o += f'<line x1="1000" y1="{180+k*100}" x2="1560" y2="{180+k*100}" stroke="#d8c8a0" stroke-width="3"/>'
    return o + '</g>'


S = lambda **k: k
CIRC = lambda t, r0, r1, T: (960 + lerp(r0, r1, seg(t, 0, T)) * math.cos(t * 0.5), 820 + lerp(r0, r1, seg(t, 0, T)) * 0.25 * math.sin(t * 0.5))
SHOTS = [
    S(line=0, draw=lambda t, T, c: trapdoor_close(t, c, knock=1.0, light=0.6), cam=(1.0, 960, 540, 1.15, 960, 520)),
    S(line=1, draw=lambda t, T, c: tower_ext(t, "day"), cam=(1.0, 960, 540, 1.4, 960, 260)),
    S(line=1, offset=4.5, draw=lambda t, T, c: cab_in(t, c, ellie=ellie(t, 960, 1000, 0.85, binocs=True)), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=2, draw=lambda t, T, c: cab_in(t, c, ellie=ellie(t, 1300, 1000, 0.85, radio=True, mouth=c.talk * 0.5, look=(1, 0)), radio_glow=1), cam=(1.2, 1350, 560, 1.3, 1400, 540)),
    S(line=3, draw=lambda t, T, c: tower_ext(t, "day"), cam=(1.3, 960, 800, 1.3, 960, 300)),
    S(line=4, draw=lambda t, T, c: tower_ext(t, "dusk", lit=True), cam=(1.0, 960, 540, 1.1, 960, 480)),
    S(line=5, draw=lambda t, T, c: cab_in(t, c, "night", ellie=ellie(t, 960, 1000, 0.85, back=True), view_light=(lerp(300, 700, seg(t, 0, T)), 440)), cam=(1.0, 960, 540, 1.1, 700, 520)),
    S(line=6, draw=lambda t, T, c: cab_in(t, c, "night", view_light=(lerp(700, 1100, seg(t, 0, T)), 445 + osc(t, 0.6, 10))), cam=(1.8, 900, 420, 2.2, 1000, 440)),
    S(line=7, draw=lambda t, T, c: cab_in(t, c, "night", ellie=ellie(t, 1300, 1000, 0.85, radio=True, mouth=c.talk, look=(1, 0)), radio_glow=1), cam=(1.3, 1320, 520, 1.4, 1320, 500)),
    S(line=8, draw=lambda t, T, c: radio_close(t, c, static=0.5), cam=(1.0, 960, 540, 1.15, 900, 520)),
    S(line=9, draw=lambda t, T, c: tower_ext(t, "night", lit=True, light=CIRC(t, 700, 250, T)), cam=(1.0, 960, 560, 1.1, 960, 600)),
    S(line=10, draw=lambda t, T, c: tower_ext(t, "night", lit=True, light=CIRC(t, 250, 250, T) if t < 0.6 else None), cam=(1.1, 960, 600, 1.1, 960, 600)),
    S(line=11, draw=lambda t, T, c: cab_in(t, c, "night", ellie=ellie(t, 960, 1000, 0.85, face="scared", look=(0, 1))), cam=(1.2, 960, 560, 1.4, 960, 600)),
    S(line=12, draw=lambda t, T, c: tower_ext(t, "night", lit=True, climber=seg(t, 0, T) * 0.95), cam=(1.4, 960, 800, 1.6, 960, 400)),
    S(line=13, draw=lambda t, T, c: cab_in(t, c, "night", ellie=ellie(t, 1300, 1000, 0.85, face="scared", radio=True, mouth=c.talk, look=(1, 0)), radio_glow=1), cam=(1.4, 1320, 470, 1.5, 1320, 460)),
    S(line=14, draw=lambda t, T, c: radio_close(t, c, static=1.0), cam=(1.0, 960, 540, 1.1, 1100, 480)),
    S(line=15, draw=lambda t, T, c: cab_in(t, c, "night", ellie=ellie(t, 640, 1000, 0.85, face="scared", look=(1, 1)), door_light=0.8), cam=(1.2, 900, 800, 1.4, 960, 860)),
    S(line=16, draw=lambda t, T, c: trapdoor_close(t, c, knock=1.0, light=0.8), cam=(1.0, 960, 540, 1.1, 960, 540), flash=True),
    S(line=17, draw=lambda t, T, c: trapdoor_close(t, c, light=0.9), cam=(1.1, 960, 700, 1.3, 960, 820)),
    S(line=18, draw=lambda t, T, c: trapdoor_close(t, c, light=0.9, sitting=True), cam=(1.0, 960, 540, 1.1, 960, 600)),
    S(line=19, draw=lambda t, T, c: trapdoor_close(t, c, light=0.9, sitting=True), cam=(1.3, 960, 330, 1.45, 960, 300)),
    S(line=20, draw=lambda t, T, c: trapdoor_close(t, c, knock=1.0 if t < 2.5 else 0, light=0.9 if t < 3.5 else 0, sitting=True) if t < 4.0 else tower_ext(t, "night", lit=True, climber=lerp(0.95, 0.0, seg(t, 4.0, T))), cam=(1.0, 960, 540, 1.05, 960, 560)),
    S(line=21, draw=lambda t, T, c: cab_in(t, c, "dawn", ellie=ellie(t, 1300, 1000, 0.85, face="worried", radio=True, mouth=c.talk * 0.5, look=(1, 0)), radio_glow=1), cam=(1.0, 960, 540, 1.1, 1200, 520)),
    S(line=22, draw=lambda t, T, c: tower_ext(t, "day") + g(person(t, **RANGER, walk=t * 1.2, extra_front=ranger_hat(), look=(1, 0)), lerp(300, 760, seg(t, 0, T)), 1060, 0.3), cam=(1.0, 960, 560, 1.15, 760, 760)),
    S(line=23, draw=lambda t, T, c: cab_in(t, c, ranger=g(person(t, **RANGER, face="worried", walk=t * 0.8, extra_front=ranger_hat(), look=(-1, -0.3)), lerp(1500, 500, seg(t, 0, T)), 1000, 0.85), ellie=ellie(t, 1500, 1000, 0.8, face="neutral", look=(-1, 0))), cam=(1.0, 960, 540, 1.05, 900, 540)),
    S(line=24, draw=lambda t, T, c: cab_in(t, c, ranger=g(person(t, **RANGER, face="worried", mouth=c.talk, extra_front=ranger_hat(), look=(1, 0)), 600, 1000, 0.85), ellie=ellie(t, 1300, 1000, 0.85, look=(-1, 0))), cam=(1.2, 950, 520, 1.25, 950, 520)),
    S(line=25, draw=lambda t, T, c: cab_in(t, c, ranger=g(person(t, **RANGER, face="worried", extra_front=ranger_hat(), look=(1, 0)), 600, 1000, 0.85), ellie=ellie(t, 1300, 1000, 0.85, mouth=c.talk, look=(-1, 0))), cam=(1.2, 1000, 520, 1.25, 1000, 520)),
    S(line=26, draw=lambda t, T, c: cab_in(t, c, ranger=g(person(t, **RANGER, face="worried", extra_front=ranger_hat(), ra=(150, 20), look=(-1, -1)), 600, 1000, 0.85), ellie=ellie(t, 1300, 1000, 0.85, look=(-1, -1))), cam=(1.0, 960, 540, 1.2, 500, 380)),
    S(line=27, draw=lambda t, T, c: cab_in(t, c, prints=seg(t, 0.3, 2.0)), cam=(1.6, 360, 300, 1.8, 400, 280), flash=True),
    S(line=28, draw=lambda t, T, c: cab_in(t, c, prints=1.0), cam=(1.4, 300, 300, 1.4, 1600, 300)),
    S(line=29, draw=lambda t, T, c: tower_ext(t, "night", lit=True, crawler=seg(t, 0.2, 1.5)), cam=(1.6, 960, 260, 2.0, 960, 240)),
    S(line=30, draw=lambda t, T, c: tower_ext(t, "night", lit=True, crawler=1.0, climber=0.93), cam=(1.4, 960, 400, 1.2, 960, 520)),
    S(line=31, draw=lambda t, T, c: logbook(t, c), cam=(1.0, 960, 540, 1.1, 800, 520)),
    S(line=32, draw=lambda t, T, c: logbook(t, c), cam=(1.1, 800, 520, 1.3, 700, 500)),
    S(line=33, draw=lambda t, T, c: logbook(t, c, final=True), cam=(1.2, 1200, 500, 1.6, 1250, 500), flash=True),
]
BED = ("wind", 0.2)
SFX = [(0, "knock", 0.8, 0.2), (0, "knock", 0.7, 1.0), (0, "knock", 0.8, 1.8), (2, "static", 0.3, 0), (7, "static", 0.3), (8, "crackle", 0.4, 0, 3),
       (10, "bass", 0.5, 0.5), (11, "creak", 0.4, 0.4), (12, "creak", 0.4, 0.2), (12, "creak", 0.35, 2.0), (12, "creak", 0.4, 3.8), (14, "crackle", 0.55, 0, 2.5),
       (15, "heartbeat", 0.4, 0, 5), (16, "knock", 0.9, 0.0), (16, "knock", 0.9, 0.8), (16, "knock", 0.9, 1.6), (20, "knock", 0.8, 0.0), (20, "knock", 0.8, 0.9),
       (20, "creak", 0.35, 4.2), (21, "static", 0.3), (27, "bass", 0.8), (29, "bass", 0.6), (33, "bass", 0.9)]
