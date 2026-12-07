"""Midnight car wash Short (portrait). Visible world slice at z=1 is ~608 x 1080 around cx."""
from scenery import *

RED = ["face", "Smiling", "grey hand", "handprints", "on the inside", "sat up", "Look at the windscreen"]
HOOK = {"text": "MIDNIGHT CAR WASH", "red": ["MIDNIGHT"], "seconds": 2.2}
LOOK = dict(base="night", amb=0.52)
DRIVER = dict(top="#2f5a46", hair="#3a2618", style="short", legs="#2a2a34", shoes="#4a4a4a")
BLUE, PINK, FOAM = "#4aa0ff", "#ff5ad0", "#c8d4ea"
WS = "M700,140 L1220,140 L1258,600 L662,600 Z"   # windscreen (inside view)


def rnd(k, s=0): return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1


# ---------------------------------------------------------------- pieces
def hand(x, y, s=1.0, op=1.0, col="#9a958f", smear=False):
    """thin grey hand flattened on glass: long fingers, knuckle creases, pale pressure patches."""
    if smear:
        o = E(0, 0, 44, 52, col, 0)
        for k, (dx, ln, a_) in enumerate([(-36, 84, -22), (-14, 108, -7), (8, 114, 4), (30, 100, 15), (52, 46, 62)]):
            o += f'<g transform="translate({dx},{-30 if k < 4 else 10}) rotate({a_})"><rect x="-9" y="{-ln}" width="18" height="{ln}" rx="9" fill="{col}"/></g>'
        return g(o, x, y, s, op=op)
    o = ""
    fingers = [(-36, 88, -22), (-14, 112, -7), (8, 118, 4), (30, 104, 15), (54, 52, 62)]
    for k, (dx, ln, a_) in enumerate(fingers):
        o += f'<g transform="translate({dx},{-30 if k < 4 else 8}) rotate({a_})">'
        o += f'<rect x="-11" y="{-ln}" width="22" height="{ln+10}" rx="11" fill="{col}" stroke="{OL}" stroke-width="4"/>'
        o += f'<rect x="-7" y="{-ln+4}" width="14" height="16" rx="7" fill="#d9d4cc" opacity="0.6"/>'  # pressed fingertip
        o += f'<path d="M-7,{-ln*0.45:.0f} q7,4 14,0 M-7,{-ln*0.7:.0f} q7,3 14,0" stroke="#5a5550" stroke-width="2.5" fill="none"/>'
        o += f'<rect x="-6" y="{-ln-2}" width="12" height="8" rx="4" fill="#4a4440" opacity="0.7"/></g>'  # dirty nail
    o += P("M-50,-30 Q-56,30 -20,58 Q20,70 44,40 Q62,0 56,-34 Q0,-50 -50,-30 Z", col, 4)
    o += E(-2, 4, 30, 26, "#d9d4cc", 0, 'opacity="0.55"')
    o += P("M-30,20 Q0,34 30,14 M-24,-8 Q4,4 32,-12", "none", 2.5, 'stroke="#5a5550"')
    o += P("M44,40 Q60,0 56,-34", "none", 10, 'stroke="#000" stroke-opacity="0.15"')
    return g(o, x, y, s, op=op)


def pressed_face(x, y, s=1.0, op=1.0, grin=1.0):
    """pale face squashed against the glass: flattened pressure areas, sunken eyes, too-wide grin, wet hair."""
    o = ""
    for k in range(9):  # wet hair strands around the face
        a_ = math.pi * (0.95 + 1.1 * k / 8)
        o += f'<path d="M{170*math.cos(a_):.0f},{190*math.sin(a_):.0f} q{30*math.cos(a_)+osc(k,1,10):.0f},{60:.0f} {10*math.cos(a_):.0f},{150:.0f}" stroke="#1a1418" stroke-width="22" fill="none" stroke-linecap="round"/>'
    o += P("M-150,-40 Q-160,-170 -20,-190 Q150,-195 160,-60 Q175,90 90,170 Q0,215 -90,170 Q-170,100 -150,-40 Z", "#c7c2bb", 6)
    o += P("M-150,-40 Q-160,-170 -20,-190 Q150,-195 160,-60 Q175,90 90,170 Q0,215 -90,170 Q-170,100 -150,-40 Z", "#000", 0, 'opacity="0" stroke="none"')
    o += E(-10, -120, 95, 40, "#c9c4bc", 0, 'opacity="0.6"')     # forehead pressed flat
    o += E(-95, 40, 38, 30, "#bdb8b0", 0, 'opacity="0.5"') + E(95, 40, 38, 30, "#bdb8b0", 0, 'opacity="0.5"')  # cheeks
    o += P("M120,-120 Q170,0 110,150", "none", 26, 'stroke="#000" stroke-opacity="0.12"')
    for sx in (-1, 1):  # sunken sockets + pinprick pupils
        o += E(sx * 55, -30, 40, 30, "#3a3238", 0, 'opacity="0.55"') + E(sx * 55, -28, 26, 20, "#0e0a0e", 3)
        o += C(sx * 55 + 4, -28, 4.5, "#fffbe8", 0)
        o += P(f"M{sx*90},-52 Q{sx*55},-70 {sx*22},-58", "none", 4, 'stroke="#7a726c"')
    o += E(0, 32, 22, 14, "#e9e5de", 3)  # flattened nose
    w_ = 86 + 30 * grin
    o += P(f"M{-w_},74 Q0,{150 + 50*grin} {w_},74 Q0,{96 + 10*grin} {-w_},74 Z", "#1a080c", 5)
    o += P(f"M{-w_+10},80 Q0,{100 + 18*grin} {w_-10},80", "none", 9, 'stroke="#d6a6a0"')  # gums
    o += "".join(f'<rect x="{-w_+22+i*(2*w_-44)/9:.0f}" y="{80+4*grin:.0f}" width="{(2*w_-44)/9-4:.0f}" height="{10+5*grin:.0f}" rx="3" fill="#ece4cf" stroke="#3a2a2a" stroke-width="2"/>' for i in range(9))
    o += P(f"M{-w_-14},66 q-10,14 -2,30 M{w_+14},66 q10,14 2,30", "none", 4, 'stroke="#7a726c"')  # grin creases
    return g(o, x, y, s, op=op)


DEFS = ('<radialGradient id="fm" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#ffffff" stop-opacity="0.95"/>'
        '<stop offset="0.65" stop-color="#dfe8ff" stop-opacity="0.85"/><stop offset="1" stop-color="#9fb6ff" stop-opacity="0"/></radialGradient>')


def foam(t, n=26, seed=0, y0=140, y1=600, x0=680, x1=1240, slide=1.0, op=0.7):
    """soft soap clusters sliding down the glass (gradient blobs, not hard circles)."""
    o = ""
    for k in range(n):
        x = x0 + rnd(k, seed) * (x1 - x0); y = y0 + rnd(k + 50, seed) * (y1 - y0) + t * slide * (20 + 30 * rnd(k + 9, seed))
        r = 16 + 34 * rnd(k + 3, seed)
        for j in range(3):
            dx = (rnd(k * 3 + j, seed + 1) - 0.5) * r * 1.4; dy = (rnd(k * 3 + j + 7, seed + 1) - 0.5) * r * 0.8
            o += f'<ellipse cx="{x+dx:.0f}" cy="{y+dy:.0f}" rx="{r*(0.8+0.3*j):.0f}" ry="{r*(0.6+0.2*j):.0f}" fill="url(#fm)" opacity="{op:.2f}"/>'
        o += f'<path d="M{x-r*0.4:.0f},{y+r*0.5:.0f} q{r*0.1:.0f},{r*1.2:.0f} 0,{r*1.6:.0f}" stroke="#cfe0ff" stroke-width="4" opacity="{op*0.5:.2f}" fill="none"/>'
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
    bg = R(-200, -200, W + 400, H + 400, "#0b0b10", 0) + f'<clipPath id="wsb"><path d="{WS}"/></clipPath><g clip-path="url(#wsb)">' + tunnel(t, rinse) + '</g>'
    o = f'<clipPath id="wsc"><path d="{WS}"/></clipPath><g clip-path="url(#wsc)">'
    if foam_k > 0: o += foam(t, 34, 1, op=0.7 * foam_k)
    if hand_k > 0:
        hy = 300 + 60 * seg(hand_k, 0.3, 1.0)
        o += hand(980, hy, 1.0, op=clamp(hand_k * 3))
    if face_k > 0:
        o += pressed_face(870, 285 + 12 * osc(t, 0.4), 0.9, op=clamp(face_k * 2.5), grin=seg(face_k, 0.2, 0.8))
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
    o += g(person(t, back=True, tilt=driver_turn * 18 + osc(t, 0.3, 1.5), **DRIVER), 1110, 975, 0.92)
    o += R(990, 720, 240, 420, "#23232c", 6, 40) + R(1045, 668, 130, 62, "#2a2a34", 6, 18)
    o += R(690, 700, 230, 420, "#23232c", 6, 40) + R(735, 600, 140, 80, "#2a2a34", 6, 18)
    return bg, o


def blanket_fig(x, base, bh, col="#6a6478", sw=5):
    """draped blanket: a lump when bh is small, a head-and-shoulders shape as it rises."""
    top = base - bh; k = clamp((bh - 120) / 260)
    hr = lerp(70, 52, k); hx = x + lerp(10, 0, k); sh = top + lerp(60, 120, k); sw_ = lerp(110, 100, k)
    d = (f"M{x-sw_-15:.0f},{base} L{x-sw_:.0f},{sh+30:.0f} Q{x-sw_+5:.0f},{sh-10:.0f} {hx-hr:.0f},{sh-15:.0f} "
         f"Q{hx-hr-10:.0f},{top+hr*0.6:.0f} {hx:.0f},{top:.0f} Q{hx+hr+10:.0f},{top+hr*0.6:.0f} {hx+hr:.0f},{sh-15:.0f} "
         f"Q{x+sw_-5:.0f},{sh-10:.0f} {x+sw_:.0f},{sh+30:.0f} L{x+sw_+15:.0f},{base} Z")
    cid = f"bk{int(x)}{int(base)}"
    o = f'<clipPath id="{cid}"><path d="{d}"/></clipPath>' + P(d, col, 0)
    o += f'<g clip-path="url(#{cid})" opacity="0.55">'
    o += "".join(f'<rect x="{x-200+k*46}" y="{top-20}" width="12" height="{bh+60}" fill="#3e3a52"/>' for k in range(10))
    o += "".join(f'<rect x="{x-200}" y="{top+k*46}" width="420" height="12" fill="#8a4a52"/>' for k in range(int(bh / 46) + 2))
    o += f'<path d="{d}" fill="none" stroke="#000" stroke-opacity="0.35" stroke-width="40" transform="translate(-22,0)"/></g>'
    o += P(d, "none", sw)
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
    return o, g(car_rear(t), 960, cy_, s_)


def driver_close(t, face="worried", look=(0, -0.2), mouth=0.0, rise=0.0, foam_k=1.0, tilt=0.0, ctx=None):
    """front view through the windscreen: driver big, back seat behind him (blanket = clue / reveal)."""
    o = R(-200, -200, W + 400, H + 400, "#101016", 0)
    o += P("M660,120 L1260,120 L1280,430 L640,430 Z", "#0a1f3c", 8)  # rear window: tunnel glow
    o += brush(700, t, 120, 430) + brush(1230, t, 120, 430, "#5a3ad8")
    o += P("M600,430 L1320,430 L1340,1100 L580,1100 Z", "#2a2630", 0)      # back seat
    bg = o; o = ""
    # the blanket on the back seat (left, behind his shoulder)
    bh = 140 + 260 * ease(rise)
    bf, (ex, ey) = blanket_fig(745, 660, bh)
    o += bf
    if rise > 0.5:
        e = clamp((rise - 0.5) * 3)
        o += C(ex - 20, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"') + C(ex + 20, ey, 6, "#ffe9a0", 0, f'opacity="{e:.2f}"')
        o += g(hand(0, 0, 1), 880, 610, 0.5, rot=70, op=clamp((rise - 0.7) * 4))
    m = ctx.talk * 0.8 if ctx is not None and mouth < 0 else max(mouth, 0)
    o += g(person(t, face=face, look=look, mouth=m, la=(15, 70), ra=(15, 70), tilt=tilt, **DRIVER), 1010, 1215, 1.85)
    o += R(990 - 330, 640, 300, 460, "#1e1e26", 5, 30)  # passenger headrest edge, foreground left
    o += E(1010, 1180, 360, 80, "none", 26, f'stroke="#111116"')  # steering wheel
    if foam_k > 0: o += foam(t, 16, 7, 80, 1000, 560, 1360, 1.0, 0.75 * foam_k)
    return bg, o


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
    # 0 cold open on the scariest image (payoff first), then his face inside 3 s
    dict(line=0, draw=lambda t, T, c: interior_front(t, hand_k=1, face_k=1), lights=L_ws(0.8), cam=(1.5, 885, 390, 1.6, 880, 385), look=dict(base="dread", amb=0.55)),
    dict(line=0, offset=1.7, draw=lambda t, T, c: driver_close(t, "scared", (0.3, -0.3), 0.35), lights=lambda t, T, c: [(1010, 300, 520, BLUE, 1.2), (700, 200, 250, PINK, 0.4)], cam=(1.25, 1005, 470, 1.35, 1005, 450)),
    # 1 setup + hidden clue (blanket in the rear window)
    dict(line=1, draw=lambda t, T, c: station(t, car_k=0.3 + t / 5), lights=lambda t, T, c: [(960, 600, 380, BLUE, 1.1), (960, 360, 220, PINK, 0.8)], cam=(1.05, 960, 620, 1.75, 935, 690)),
    # 2 inside, over the shoulder
    dict(line=2, draw=lambda t, T, c: interior_front(t), lights=L_ws(), cam=(1.0, 960, 540, 1.12, 960, 500)),
    # 3 the hand (two beats)
    dict(line=3, draw=lambda t, T, c: interior_front(t, hand_k=clamp(t / 0.8)), lights=L_ws(), cam=(1.25, 960, 420, 1.4, 975, 380)),
    dict(line=3, offset=1.5, draw=lambda t, T, c: interior_front(t, hand_k=clamp(0.7 + t / 2)), lights=L_ws(), cam=(1.8, 980, 380, 2.0, 980, 410)),
    # 4 horn
    dict(line=4, draw=lambda t, T, c: driver_close(t, "scared", (0.4, -0.3), 0.3 + 0.25 * abs(osc(t, 2.2)), 0, 1.0, osc(t, 6, 2)), lights=lambda t, T, c: [(1010, 300, 520, BLUE, 1.2), (700, 200, 250, PINK, 0.4)], cam=(1.1, 990, 500, 1.2, 1000, 480)),
    # 5 the face (scare)
    dict(line=5, draw=lambda t, T, c: interior_front(t, hand_k=1, face_k=clamp(t / 0.7)), lights=L_ws(0.8), cam=(1.3, 895, 400, 1.5, 885, 390), flash=True, look=dict(base="dread", amb=0.5)),
    # 6 rinse
    dict(line=6, draw=lambda t, T, c: interior_front(t, foam_k=clamp(1 - t / 1.2), rinse=1, prints=clamp(t / 1.2), face_k=clamp(1 - t / 0.5)), lights=L_ws(), cam=(1.0, 960, 500, 1.1, 960, 450)),
    # 7 only the prints remain
    dict(line=7, draw=lambda t, T, c: interior_front(t, foam_k=0, rinse=0.4, prints=1), lights=L_ws(), cam=(1.3, 980, 400, 1.75, 975, 390)),
    # 8 realisation
    dict(line=8, draw=lambda t, T, c: driver_close(t, "worried", (lerp(0, -0.6, seg(t, 0.2, 1.0)), lerp(0, -0.8, seg(t, 0.2, 1.0))), 0, 0.15, 0.0, -seg(t, 0.2, 1.0) * 4),
         lights=lambda t, T, c: [(1010, 300, 520, BLUE, 1.1), (760, 520, 200, "#9aa0c0", 0.3)], cam=(1.15, 1000, 470, 1.35, 980, 450)),
    # 9 the mirror
    dict(line=9, draw=lambda t, T, c: mirror_close(t, seg(t, 0.1, 2.0)), lights=lambda t, T, c: [(960, 390, 380, BLUE, 1.0), (850, 420, 120, "#ffd98a", 0.6 * seg(t, 0.6, 1.8))], cam=(1.3, 960, 400, 1.7, 900, 400)),
    # 10 reveal, then the loop back to the face
    dict(line=10, draw=lambda t, T, c: driver_close(t, "scared", (-0.8, -0.2), 0.2, 1.0, 0.0, 6), lights=lambda t, T, c: [(1010, 320, 480, BLUE, 0.9), (735, 330, 180, "#ffe0a0", 0.8)],
         cam=(1.2, 880, 470, 1.4, 860, 450), flash=True, look=dict(base="dread", amb=0.45)),
]

BED = ("hum", 0.22)
SFX = [(0, "bass", 0.7, 0), (0, "whir", 0.35, 0, 3), (1, "engine", 0.3, 0, 3), (2, "whoosh", 0.45), (2, "whir", 0.4, 0, 8), (3, "tap", 0.8, 0.5),
       (4, "heartbeat", 0.45, 0, 2.5), (5, "bass", 0.9, 0), (6, "drip", 0.5), (9, "heartbeat", 0.5, 0, 2.3), (10, "bass", 1.0, 0)]
