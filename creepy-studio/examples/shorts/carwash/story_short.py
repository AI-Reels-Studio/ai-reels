"""Midnight car wash Short (portrait). Visible world slice at z=1 is ~608 x 1080 around cx."""
from scenery import *

RED = ["handprint", "a hand", "Smiling", "never on the outside", "sat up", "Go again"]
HOOK = {"text": "WHOSE HAND IS THAT?", "red": ["HAND"], "seconds": 2.6}
LOOK = dict(base="night", amb=0.42)
DRIVER = dict(top="#2f5a46", hair="#3a2618", style="short", legs="#2a2a34", shoes="#4a4a4a")
BLUE, PINK, FOAM = "#4aa0ff", "#ff5ad0", "#c8d4ea"
WS = "M700,140 L1220,140 L1258,600 L662,600 Z"   # windscreen (inside view)


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


# ---------------------------------------------------------------- pieces
def hand(x, y, s=1.0, op=1.0, col="#8f8a86", smear=False):
    o = E(0, 0, 46, 54, col, 0)
    for k, (dx, ln, a) in enumerate([(-38, 70, -28), (-16, 92, -9), (8, 98, 4), (30, 86, 16), (52, 40, 60)]):
        o += f'<g transform="translate({dx},{-30 if k < 4 else 10}) rotate({a})"><rect x="-10" y="{-ln}" width="20" height="{ln}" rx="10" fill="{col}"/></g>'
    if not smear:
        o += E(0, 0, 46, 54, "none", 4, f'stroke="#55504c" opacity="0.6"')
    return g(o, x, y, s, op=op)


def pressed_face(x, y, s=1.0, op=1.0, grin=1.0):
    o = E(0, 0, 150, 175, "#c9c4bd", 0) + E(0, 10, 150, 175, "#000", 0, 'opacity="0.10"')
    o += E(-55, -35, 30, 22, "#16131a", 0) + E(55, -35, 30, 22, "#16131a", 0)
    o += C(-55, -33, 5, "#fff", 0) + C(55, -33, 5, "#fff", 0)
    w_ = 70 + 30 * grin
    o += P(f"M{-w_},40 Q0,{90 + 40*grin} {w_},40 Q0,{70 + 20*grin} {-w_},40 Z", "#1a0f12", 4)
    o += "".join(f'<line x1="{-w_+18+i*(2*w_-36)/7:.0f}" y1="{48+18*grin}" x2="{-w_+18+i*(2*w_-36)/7:.0f}" y2="{62+26*grin}" stroke="#e8e2d6" stroke-width="6"/>' for i in range(8))
    o += E(0, 5, 150, 175, "none", 5, 'stroke="#6a6460" opacity="0.5"')
    return g(o, x, y, s, op=op)


def foam(t, n=26, seed=0, y0=140, y1=600, x0=680, x1=1240, slide=1.0, op=0.7):
    o = ""
    for k in range(n):
        x = x0 + rnd(k, seed) * (x1 - x0); y = y0 + rnd(k + 50, seed) * (y1 - y0) + t * slide * (20 + 30 * rnd(k + 9, seed))
        r = 12 + 28 * rnd(k + 3, seed)
        o += E(x, y, r * 1.3, r, FOAM, 0, f'opacity="{op:.2f}"') + E(x - r * 0.3, y - r * 0.3, r * 0.4, r * 0.25, "#ffffff", 0, f'opacity="{op:.2f}"')
    return o


def brush(x, t, h0=140, h1=620, col="#3a62d8", w=110):
    o = R(x - w / 2, h0, w, h1 - h0, col, 0)
    for k in range(9):
        yy = h0 + ((k * 60 + t * 520) % (h1 - h0))
        o += f'<line x1="{x-w/2}" y1="{yy:.0f}" x2="{x+w/2}" y2="{yy+24:.0f}" stroke="#7aa8ff" stroke-width="10" opacity="0.6"/>'
    o += R(x - w / 2, h0, w * 0.25, h1 - h0, "#000", 0, extra='opacity="0.25"')
    return o


def tunnel(t, rinse=0.0):
    o = vgrad("tun", [(0, "#0a1f3c"), (0.6, "#123c70"), (1, "#0a1830")], 600, 100, 720, 560)
    o += R(600, 120, 720, 26, "#ff5ad0", 0, extra='opacity="0.8"')  # pink strip light
    o += brush(700, t) + brush(1220, t, col="#5a3ad8")
    o += R(640, 150, 640, 70, "#2a4ad8", 0) + "".join(f'<line x1="{650+k*80+(t*300)%80:.0f}" y1="150" x2="{630+k*80+(t*300)%80:.0f}" y2="220" stroke="#8ab0ff" stroke-width="10" opacity="0.5"/>' for k in range(9))
    if rinse > 0:
        o += "".join(f'<line x1="{640+k*22}" y1="{(k*97 + t*900) % 600 + 100:.0f}" x2="{640+k*22}" y2="{(k*97 + t*900) % 600 + 190:.0f}" stroke="#cfe6ff" stroke-width="5" opacity="{0.7*rinse:.2f}"/>' for k in range(30))
    return o


def interior_front(t, hand_k=0.0, face_k=0.0, foam_k=1.0, rinse=0.0, prints=0.0, driver_turn=0.0, mirror_eyes=0.0):
    """POV from the back seat looking forward through the windscreen."""
    o = R(-200, -200, W + 400, H + 400, "#0b0b10", 0)
    o += f'<clipPath id="wsc"><path d="{WS}"/></clipPath><g clip-path="url(#wsc)">' + tunnel(t, rinse)
    if foam_k > 0: o += foam(t, 34, 1, op=0.7 * foam_k)
    if hand_k > 0:
        hy = 300 + 60 * seg(hand_k, 0.3, 1.0)
        o += hand(980, hy, 1.0, op=clamp(hand_k * 3))
    if face_k > 0:
        o += pressed_face(870, 330 + 15 * osc(t, 0.4), 0.9, op=clamp(face_k * 2.5), grin=seg(face_k, 0.2, 0.8))
    if prints > 0:
        o += hand(980, 360, 1.0, op=0.45 * prints, col="#d8dde6", smear=True) + hand(1110, 420, 0.85, op=0.4 * prints, col="#d8dde6", smear=True)
        o += hand(800, 440, 0.8, op=0.35 * prints, col="#d8dde6", smear=True)
    o += '</g>'
    o += P(WS, "none", 10)
    o += P("M640,100 L720,100 L690,620 L610,640 Z", "#14141a", 6) + P("M1200,100 L1280,100 L1310,640 L1230,620 Z", "#14141a", 6)
    o += R(-200, -200, W + 400, 330, "#15151c", 0) + P("M600,130 L1320,130", "none", 8)
    # rear-view mirror (the clue lives here: a grey shape on the back seat)
    o += R(905, 150, 150, 54, "#1d2230", 5, 10)
    o += P("M925,200 Q940,170 975,168 Q1000,170 1006,200 Z", "#5a5668", 0)
    if mirror_eyes > 0:
        o += C(958, 182, 3, "#ffe9a0", 0, f'opacity="{mirror_eyes:.2f}"') + C(974, 182, 3, "#ffe9a0", 0, f'opacity="{mirror_eyes:.2f}"')
    o += R(975, 130, 10, 22, "#15151c", 0)
    # dashboard
    o += P("M560,600 L1360,600 L1360,760 L560,760 Z", "#1c1c24", 0) + P("M600,602 L1320,602", "none", 6, 'stroke="#4aa0ff" stroke-opacity="0.45"')
    # driver (right-hand drive): back of head + seat
    o += g(person(t, back=True, tilt=driver_turn * 18 + osc(t, 0.3, 1.5), **DRIVER), 1110, 1080, 0.92)
    o += R(990, 700, 240, 420, "#23232c", 6, 40) + R(1040, 640, 140, 70, "#2a2a34", 6, 18)
    o += R(690, 700, 230, 420, "#23232c", 6, 40) + R(735, 600, 140, 80, "#2a2a34", 6, 18)
    return o


def blanket_fig(x, base, bh, col="#6a6478", sw=5):
    """draped blanket: a lump when bh is small, a head-and-shoulders shape as it rises."""
    top = base - bh; k = clamp((bh - 120) / 260)
    hr = lerp(70, 52, k); hx = x + lerp(10, 0, k); sh = top + lerp(60, 120, k); sw_ = lerp(110, 100, k)
    d = (f"M{x-sw_-15:.0f},{base} L{x-sw_:.0f},{sh+30:.0f} Q{x-sw_+5:.0f},{sh-10:.0f} {hx-hr:.0f},{sh-15:.0f} "
         f"Q{hx-hr-10:.0f},{top+hr*0.6:.0f} {hx:.0f},{top:.0f} Q{hx+hr+10:.0f},{top+hr*0.6:.0f} {hx+hr:.0f},{sh-15:.0f} "
         f"Q{x+sw_-5:.0f},{sh-10:.0f} {x+sw_:.0f},{sh+30:.0f} L{x+sw_+15:.0f},{base} Z")
    o = P(d, col, sw)
    o += P(f"M{x-sw_*0.6:.0f},{sh+20:.0f} Q{x-20:.0f},{(sh+base)/2:.0f} {x-sw_*0.4:.0f},{base-10} M{x+30:.0f},{sh+10:.0f} Q{x+60:.0f},{(sh+base)/2:.0f} {x+40:.0f},{base-10} M{hx-hr*0.5:.0f},{sh-5:.0f} Q{hx:.0f},{sh+15:.0f} {hx+hr*0.5:.0f},{sh-5:.0f}", "none", 4, 'stroke="#4a4458"')
    return o, (hx, top + hr * 0.95)


def car_rear(t, s=1.0):
    o = E(0, 0, 330, 34, "#000", 0, 'opacity="0.45"')
    o += R(-275, -78, 72, 78, "#111114", 5, 12) + R(203, -78, 72, 78, "#111114", 5, 12)
    o += P("M-225,-240 L-172,-385 Q-160,-400 -138,-400 L138,-400 Q160,-400 172,-385 L225,-240 Z", "#7a2e2e")
    o += P("M-188,-256 L-150,-370 L150,-370 L188,-256 Z", "#16202e", 5)
    # clue: the blanket shape on the back seat, left side
    o += blanket_fig(-70, -258, 80, sw=4)[0].replace('stroke-width="5"', 'stroke-width="4"')
    o += P("M-118,-300 Q-80,-315 -40,-300 M-125,-280 Q-80,-292 -20,-276", "none", 3, 'stroke="#4a4458"')
    o += C(95, -306, 34, "#3a2618", 4) + R(40, -268, 110, 14, "#0e0e14", 0)
    o += P("M-285,-60 L-285,-205 Q-280,-238 -244,-246 L244,-246 Q280,-238 285,-205 L285,-60 Q285,-28 252,-28 L-252,-28 Q-285,-28 -285,-60 Z", "#8a3434")
    o += P("M250,-246 Q280,-238 285,-205 L285,-60 Q285,-28 252,-28 L230,-28 L230,-246 Z", "#000", 0, 'opacity="0.25" stroke="none"')
    o += R(-272, -205, 76, 42, "#ff2a2a", 5, 8) + R(196, -205, 76, 42, "#ff2a2a", 5, 8)
    o += R(-64, -140, 128, 44, "#e8e6dc", 5, 6) + T(0, -108, "KPT 412", 30, "#222", weight=700)
    o += P("M-285,-90 L285,-90", "none", 6)
    return g(o, 0, 0, s)


def station(t, car_k=0.0, push=0.0):
    o = vgrad("nsky", [(0, "#060814"), (1, "#141a34")])
    o += "".join(f'<circle cx="{620 + (k*137)%700}" cy="{(k*89)%260}" r="1.8" fill="#cfd8ff" opacity="0.5"/>' for k in range(18))
    # building
    o += R(560, 260, 800, 560, "#23262e", 7) + R(560, 260, 800, 40, "#2d3039", 7)
    o += R(745, 420, 430, 400, "#0a1f3c", 7)
    o += f'<clipPath id="ent"><rect x="745" y="420" width="430" height="400"/></clipPath><g clip-path="url(#ent)" transform="translate(0,0)">'
    o += brush(800, t, 420, 820) + brush(1120, t, 420, 820, "#5a3ad8") + foam(t, 12, 4, 440, 800, 760, 1160, 0.4, 0.7) + '</g>'
    o += R(760, 330, 400, 70, "#14060f", 5, 10)
    o += T(960, 383, "CAR WASH", 56, PINK, weight=700) + T(960, 383, "CAR WASH", 56, "#ffd0f2", weight=700, extra='opacity="0.5"')
    o += R(585, 560, 110, 200, "#2f3340", 5, 8) + R(600, 585, 80, 60, "#7ac0ff", 4, 4) + T(640, 690, "$12", 26, "#ffd76a")
    o += vgrad("asph", [(0, "#1a1c22"), (1, "#0c0d10")], -200, 820, W + 400, 500)
    o += E(960, 860, 300, 18, "#4aa0ff", 0, 'opacity="0.15"')
    cy_ = lerp(1010, 905, ease(car_k)); s_ = lerp(0.82, 0.62, ease(car_k))
    o += g(car_rear(t), 960, cy_, s_)
    return o


def driver_close(t, face="worried", look=(0, -0.2), mouth=0.0, rise=0.0, foam_k=1.0, tilt=0.0, ctx=None):
    """front view through the windscreen: driver big, back seat behind him (blanket = clue / reveal)."""
    o = R(-200, -200, W + 400, H + 400, "#101016", 0)
    o += P("M660,120 L1260,120 L1280,430 L640,430 Z", "#0a1f3c", 8)  # rear window: tunnel glow
    o += brush(700, t, 120, 430) + brush(1230, t, 120, 430, "#5a3ad8")
    o += P("M600,430 L1320,430 L1340,1100 L580,1100 Z", "#2a2630", 0)      # back seat
    # the blanket on the back seat (left, behind his shoulder)
    bh = 140 + 260 * ease(rise)
    bf, (ex, ey) = blanket_fig(745, 660, bh)
    o += bf
    if rise > 0.5:
        e = clamp((rise - 0.5) * 3)
        o += C(ex - 20, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"') + C(ex + 20, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"')
        o += g(hand(0, 0, 1), 880, 610, 0.5, rot=70, op=clamp((rise - 0.7) * 4))
    m = ctx.talk * 0.8 if ctx is not None and mouth < 0 else max(mouth, 0)
    o += g(person(t, face=face, look=look, mouth=m, la=(15, 70), ra=(15, 70), tilt=tilt, **DRIVER), 1010, 1560, 1.85)
    o += R(990 - 330, 640, 300, 460, "#1e1e26", 5, 30)  # passenger headrest edge, foreground left
    o += E(1010, 1180, 360, 80, "none", 26, f'stroke="#111116"')  # steering wheel
    if foam_k > 0: o += foam(t, 16, 7, 80, 1000, 560, 1360, 1.0, 0.75 * foam_k)
    return o


def mirror_close(t, rise=0.0):
    o = R(-200, -200, W + 400, H + 400, "#121218", 0) + R(-200, 700, W + 400, 600, "#0a1f3c", 0)
    o += R(942, 160, 36, 120, "#18181e", 5)
    o += R(640, 260, 640, 260, "#1a1a20", 8, 40)
    o += f'<clipPath id="mir"><rect x="664" y="282" width="592" height="216" rx="30"/></clipPath><g clip-path="url(#mir)">'
    o += R(600, 260, 720, 260, "#1d2230", 0) + R(700, 290, 520, 80, "#0a1f3c", 0)
    bf, (ex, ey) = blanket_fig(860, 500, 120 + 150 * ease(rise), sw=4)
    o += bf
    e = clamp(rise * 2)
    o += C(ex - 18, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"') + C(ex + 18, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"')
    o += P("M1080,500 Q1084,420 1120,410 Q1160,416 1166,500 Z", "#3a2618", 4)  # his own head in the mirror, right
    o += '</g>' + R(664, 282, 592, 216, "none", 6, 30) + R(670, 288, 120, 18, "#ffffff", 0, 6, 'opacity="0.10"')
    return o


# ---------------------------------------------------------------- shots
def L_ws(k=1.0):
    return lambda t, T, c: [(960, 320, 430, BLUE, 1.0 * k), (960, 140, 260, PINK, 0.45), (1110, 560, 200, BLUE, 0.35)]


SHOTS = [
    # 0 hook: the hand on the windscreen, straight away
    dict(line=0, draw=lambda t, T, c: interior_front(t, hand_k=0.7 + t * 0.1), lights=L_ws(), cam=(1.35, 960, 380, 1.5, 970, 360)),
    # 1 petrol station at midnight, car rolls in (clue in the rear window)
    dict(line=1, draw=lambda t, T, c: station(t, car_k=t / 6), lights=lambda t, T, c: [(960, 600, 380, BLUE, 1.0), (960, 360, 220, PINK, 0.8), (960, 820, 300, "#ff3a3a", 0.25)], cam=(1.0, 960, 560, 1.05, 960, 600)),
    dict(line=2, draw=lambda t, T, c: station(t, car_k=(t + 2.8) / 6), lights=lambda t, T, c: [(960, 600, 380, BLUE, 1.0), (960, 360, 220, PINK, 0.8)], cam=(1.25, 960, 700, 1.7, 935, 690)),
    # 3 inside: gate down, blue lights, foam (over the shoulder)
    dict(line=3, draw=lambda t, T, c: interior_front(t), lights=L_ws(), cam=(1.0, 960, 540, 1.08, 960, 520)),
    # 4-5 the hand
    dict(line=4, draw=lambda t, T, c: interior_front(t, hand_k=clamp(t / 1.2)), lights=L_ws(), cam=(1.2, 960, 420, 1.35, 975, 380)),
    dict(line=5, draw=lambda t, T, c: interior_front(t, hand_k=clamp(0.6 + t / 3)), lights=L_ws(), cam=(1.7, 980, 380, 2.0, 980, 410)),
    # 6 horn: his face, foam over the glass
    dict(line=6, draw=lambda t, T, c: driver_close(t, "scared", (0.4, -0.3), 0.3 + 0.2 * abs(osc(t, 2))), lights=lambda t, T, c: [(1010, 300, 520, BLUE, 1.1), (700, 200, 250, PINK, 0.4)], cam=(1.0, 990, 540, 1.1, 1000, 500)),
    # 7 the face (scare)
    dict(line=7, draw=lambda t, T, c: interior_front(t, hand_k=1, face_k=clamp(t / 1.0)), lights=L_ws(1.1), cam=(1.25, 900, 380, 1.45, 890, 360), flash=True, look=dict(base="dread", amb=0.45)),
    # 8 rinse
    dict(line=8, draw=lambda t, T, c: interior_front(t, foam_k=clamp(1 - t / 1.5), rinse=1, prints=clamp(t / 1.5), face_k=clamp(1 - t / 0.6)), lights=L_ws(), cam=(1.0, 960, 500, 1.1, 960, 450)),
    # 9 only the prints remain
    dict(line=9, draw=lambda t, T, c: interior_front(t, foam_k=0, rinse=0.4, prints=1), lights=L_ws(), cam=(1.3, 980, 400, 1.7, 975, 390)),
    # 10 realisation: he looks up at the mirror
    dict(line=10, draw=lambda t, T, c: driver_close(t, "worried", (lerp(0, -0.6, seg(t, 0.3, 1.2)), lerp(0, -0.8, seg(t, 0.3, 1.2))), 0, 0.15, 0.0, -seg(t, 0.3, 1.2) * 4),
         lights=lambda t, T, c: [(1010, 300, 520, BLUE, 1.0), (760, 520, 200, "#9aa0c0", 0.25)], cam=(1.1, 1000, 480, 1.3, 980, 450), look=dict(base="night", amb=0.36)),
    # 11 the mirror
    dict(line=11, draw=lambda t, T, c: mirror_close(t, seg(t, 0.2, 2.8)), lights=lambda t, T, c: [(960, 390, 380, BLUE, 0.9), (850, 420, 120, "#ffd98a", 0.5 * seg(t, 1.0, 2.5))], cam=(1.2, 960, 400, 1.6, 900, 400)),
    # 12 reveal: it's right behind him
    dict(line=12, draw=lambda t, T, c: driver_close(t, "scared", (-0.8, -0.2), 0.2, 1.0, 0.0, 6), lights=lambda t, T, c: [(1010, 320, 480, BLUE, 0.8), (735, 330, 180, "#ffe0a0", 0.7)],
         cam=(1.2, 880, 470, 1.35, 860, 450), flash=True, look=dict(base="dread", amb=0.38)),
]

BED = ("hum", 0.22)
SFX = [(0, "whir", 0.35, 0, 3.2), (1, "engine", 0.35, 0, 4), (3, "whoosh", 0.5), (3, "whir", 0.45, 0.3, 9), (4, "tap", 0.8, 0.9), (5, "heartbeat", 0.45, 0, 3.5),
       (7, "bass", 0.9, 0), (8, "drip", 0.5), (9, "whir", 0.25, 0, 3), (11, "heartbeat", 0.5, 0, 3), (12, "bass", 1.0, 0)]
