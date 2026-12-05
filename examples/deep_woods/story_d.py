from woods import *

RED = ["baby crying", "two days' walk", "Crying", "chest hurt", "the crying moved", "a pram", "Empty", "was warm", "started again",
       "our camp", "fire was out", "inside our tent", "stopped the second", "at all", "Around our own tent", "rocking back and forth", "To no one"]
NATE = dict(top="#3a5a8a", hair="#2a1a12", style="short", legs="#3a3a44", shoes="#5a3a2a")
MIA = dict(top="#d9a03a", hair="#1a1a1a", style="long", legs="#2d3550", shoes="#5a3a2a")


def nate(t, x, y=1000, s=0.8, **k):
    return g(person(t, **NATE, blinkseed=1, **k), x, y, s)


def mia(t, x, y=1000, s=0.8, **k):
    return g(person(t + 0.7, **MIA, blinkseed=2, **k), x, y, s)


def camp(t, ctx, fire=1.0, tent_open=0.0, tent_glow=0.0, people=True, mface="neutral", nface="neutral", mlook=(0, 0), nlook=(0, 0),
         grab=False, crying=0.0, shake=0.0, mode="night", mtalk=0.0, sitting=True):
    o = forest(t, mode, 0.0, 6, path=False, leaves=False, ground="#20281e")
    o += P("M-100,980 Q600,940 1100,1000 Q1500,1050 2020,990 L2020,1080 L-100,1080 Z", "#2a4a6a", 0)   # creek
    o += tent(1400, 880, 0.95, "#3f6b45", tent_open, tent_glow) if shake == 0 else g(tent(0, 0, 0.95, "#3f6b45", tent_open, tent_glow), 1400 + osc(t, 9, 3 * shake), 880)
    o += campfire(900, 900, t, fire)
    if people:
        o += nate(t, 620, 930, 0.7, sit=sitting, face=nface, look=nlook, la=(20, 40), ra=(20, 40))
        o += mia(t, 1100, 930, 0.7, sit=sitting, face=mface, look=mlook, mouth=mtalk, la=(70, 30) if grab else (20, 40))
    if crying > 0:
        for k in range(3):
            r = 60 + ((t * 70 + k * 40) % 120)
            o += f'<circle cx="1400" cy="760" r="{r:.0f}" fill="none" stroke="#e8e8f0" stroke-width="4" opacity="{crying*(1-(r-60)/120)*0.7:.2f}"/>'
    if mode == "night" and fire < 0.5: o += dark(0.25)
    return o


def torch_walk(t, ctx, dur, sweep=True, pram=0.0, blanket=0.0, people=True, turn=False, steam=False):
    o = forest(t, "night", 0.2, 9, path=False, leaves=False, thick=True, ground="#141a16")
    o += dark(0.45)
    a1 = -20 + (osc(t, 0.25, 25) if sweep else 0); a2 = -150 - (osc(t, 0.2, 20, 1) if sweep else 0)
    if turn: a1, a2 = 160, 200
    if people:
        o += torch_beam(760, 640, a1 if not turn else 200, 1300, 14, 0.28) + torch_beam(1160, 640, a2 + 180 if not turn else 200, 1300, 14, 0.28)
    if pram > 0:
        p = C(-110, 0, 46, "#222") + C(110, 0, 46, "#222") + C(-110, 0, 16, "#888", 4) + C(110, 0, 16, "#888", 4)
        p += P("M-170,-60 L170,-60 L150,-220 L-150,-220 Z", "#5a4a4a") + P("M-150,-220 Q-160,-360 0,-370 L20,-220 Z", "#3a2a2a")
        p += P("M170,-210 L260,-300 L300,-290", "none", 10, 'stroke="#555"')
        bl = P(f"M-130,-220 Q0,{-260 + 30*blanket} 140,-220 L140,-200 L-130,-200 Z", "#f2f2ee")
        if blanket > 0: bl = g(P("M-80,-30 Q0,-80 80,-30 L60,10 L-60,10 Z", "#f2f2ee"), 120 * blanket - 40, -260 + 30 * blanket)
        p += bl
        if steam:
            for k in range(4):
                ph = (t * 0.5 + k / 4) % 1
                p += C(-40 + k * 30, -240 - ph * 160, 16 + ph * 26, "#ffffff", 0, f'opacity="{0.25*(1-ph):.2f}"')
        o += g(p, 960, 900, 1.0, op=pram) + glow(960, 760, 400, "#fff6c8", 0.25 * pram)
    if people:
        o += nate(t, 760, 1000, 0.72, back=not turn, face="worried", walk=t * 1.0 if sweep else None, look=(0, 0), ra=(60, 20))
        o += mia(t, 1160, 1000, 0.72, back=not turn, face="worried", walk=t * 1.0 + 0.5 if sweep else None, la=(60, 20))
    return o


def run_back(t, ctx, dur):
    o = forest(t, "night", 0, 12, path=False, leaves=False, thick=True, ground="#141a16") + dark(0.4)
    x = lerp(-100, 2000, seg(t, 0, dur))
    o += torch_beam(x + 40, 620, 10 + osc(t, 3, 20), 900, 12, 0.25)
    o += mia(t, x - 260, 1010, 0.72, face="scared", walk=t * 2.4, la=(40 + osc(t, 2.4, 30), 40), ra=(40 - osc(t, 2.4, 30), 40))
    o += nate(t, x, 1010, 0.72, face="scared", walk=t * 2.4 + 0.3, la=(40 - osc(t, 2.4, 30), 40), ra=(70, 20))
    for k in range(3):
        bx = ((k * 700 - t * 1400) % 2600) - 300
        o += P(f"M{bx},{-100} Q{bx+80},{300} {bx+20},{700}", "none", 26, 'stroke="#0a0c0a"') + "".join(E(bx + 40 + j * 20, 100 + j * 120, 50, 20, "#0f1a14", 0) for j in range(5))
    return o


def back_to_back(t, ctx):
    o = forest(t, "dawn", 0.6, 6, path=False, leaves=False) + R(-100, 860, W + 200, 300, "#3a4a3a", 0)
    o += tent(1450, 880, 0.9, "#3f6b45") + campfire(500, 900, t, 0.0)
    o += nate(t, 880, 960, 0.85, sit=True, face="worried", look=(-1, 0), la=(60, 10)) + mia(t, 1040, 960, 0.85, sit=True, face="worried", look=(1, 0), ra=(60, 10))
    return o


def gps(t, ctx, dur, draw=1.0, home=False):
    o = R(-100, -100, W + 200, 1300, "#16181c", 0)
    if home: o += wall("#3a3a4a", "#36364a") + floor(860, "#4a3a2a") + dark(0.3)
    px, py, pw, ph = 610, -20, 700, 1140
    o += R(px, py, pw, ph, "#15151b", 10, 70)
    o += f'<clipPath id="gp"><rect x="{px+30}" y="{py+60}" width="{pw-60}" height="{ph-120}" rx="30"/></clipPath><g clip-path="url(#gp)">'
    o += R(px, py, pw, ph, "#cfe0c0", 0)
    for k in range(10): o += f'<path d="M{px},{py+100+k*110} Q{px+300},{py+60+k*110} {px+pw},{py+130+k*110}" stroke="#b8d0a8" stroke-width="18" fill="none"/>'
    o += P(f"M{px},{py+700} Q{px+300},{py+640} {px+pw},{py+720}", "none", 24, 'stroke="#7ab0d8"')
    cx, cy = px + pw / 2, py + 560
    o += g(P("M-30,0 L0,-40 L30,0 Z", "#3f6b45", 4), cx, cy + 20)
    n = 220; pts = []
    for i in range(int(n * clamp(draw))):
        a = i * 0.32; r = 70 + 18 * math.sin(i * 0.11) + 10 * math.sin(i * 0.53)
        pts.append((cx + r * math.cos(a), cy + r * 0.85 * math.sin(a)))
    if len(pts) > 1:
        o += '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" stroke="#e83030" stroke-width="6" fill="none" opacity="0.85"/>'
    o += '</g>' + T(px + pw / 2, py + 140, "Track: 4h 02m", 44, "#ffffff")
    return o


def spare_room(t, ctx, open_=0.6):
    o = wall("#23253a", "#202236") + floor(880, "#2a2222")
    o += R(1100, 220, 380, 660, "#0c0c10", SW)
    o += f'<clipPath id="sr"><rect x="1100" y="220" width="380" height="660"/></clipPath><g clip-path="url(#sr)">'
    o += R(1100, 220, 380, 660, "#2a2a40", 0) + glow(1290, 400, 400, "#9fb8ff", 0.35)
    rock = 10 * math.sin(t * 1.6)
    chair = P("M-90,0 Q0,40 90,0", "none", 12, 'stroke="#3a2a1e"') + R(-70, -300, 140, 230, "#3a2a1e", 5, 10) + R(-80, -90, 160, 30, "#3a2a1e", 5)
    sil = person(t, top="#14141c", legs="#14141c", shoes="#14141c", skin="#14141c", hair="#14141c", style="long", sit=True, la=(30, 120), ra=(30, 120))
    o += g(chair + g(sil, 0, -20, 0.75), 1290, 860, 0.9, rot=rock)
    o += '</g>'
    dw = 380 * (1 - open_)
    o += R(1100, 220, dw, 660, "#5a4030", SW, 4) + C(1100 + dw - 30, 560, 12, "#c9a640", 3)
    for k in range(3):
        ph = (t * 0.4 + k / 3) % 1
        nx = 1300 + osc(t, 0.5, 40, k) + ph * 120; ny = 360 - ph * 260
        o += f'<g opacity="{1-ph:.2f}">' + C(nx, ny, 12, "#e8e8f0", 0) + f'<line x1="{nx+11}" y1="{ny}" x2="{nx+11}" y2="{ny-46}" stroke="#e8e8f0" stroke-width="5"/>' + '</g>'
    o += nate(t, 600, 1000, 0.85, face="worried", look=(1, 0))
    return o


def mia_home(t, ctx):
    o = wall("#4a4a5a", "#44445a") + floor(860, "#5a4a3a") + R(-100, 760, W + 200, 40, "#6a5038", SW)
    o += R(1300, 200, 380, 280, "#bcd6e8", SW) + R(820, 640, 140, 120, "#f2f2f2", SW, 10)
    o += mia(t, 960, 1060, 1.0, sit=True, face="worried", look=(0, 0.6), la=(45, 70), ra=(45, 70))
    o += P("M-60,-500 Q-40,-470 -60,-440", "none", 4)
    return o


S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=seg(t, 0.5, 2.0), people=False), cam=(1.0, 960, 600, 1.3, 960, 700)),
    S(line=1, draw=lambda t, T, c: forest(t, "day", 0, 2) + g(person(t, **MIA, back=True, walk=t * 1.1, extra_front=backpack("#4a6a8a")), lerp(1100, 1000, seg(t, 0, T)), lerp(1060, 900, seg(t, 0, T)), lerp(0.85, 0.6, seg(t, 0, T))) + g(person(t, **NATE, back=True, walk=t * 1.1 + 0.4, extra_front=backpack()), lerp(800, 900, seg(t, 0, T)), lerp(1080, 920, seg(t, 0, T)), lerp(0.9, 0.62, seg(t, 0, T))), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=2, draw=lambda t, T, c: camp(t, c, mode="dusk", fire=1.0), cam=(1.0, 960, 540, 1.1, 960, 580)),
    S(line=3, draw=lambda t, T, c: camp(t, c, fire=1.0, grab=t > 0.4, mface="worried", mlook=(-1, 0), mtalk=c.talk, nlook=(1, 0)), cam=(1.3, 860, 640, 1.45, 860, 640)),
    S(line=4, draw=lambda t, T, c: forest(t, "night", 0.3, 9, path=False, leaves=False, thick=True) + dark(0.35) + "".join(f'<circle cx="1500" cy="560" r="{40+((t*60+k*35)%110):.0f}" fill="none" stroke="#e8e8f0" stroke-width="4" opacity="{0.6*(1-((t*60+k*35)%110)/110):.2f}"/>' for k in range(3)), cam=(1.0, 960, 540, 1.35, 1450, 560)),
    S(line=5, draw=lambda t, T, c: camp(t, c, fire=1.0, mface="worried", nface="worried", mlook=(-1, -0.3), nlook=(1, -0.3)), cam=(1.4, 860, 620, 1.5, 860, 600)),
    S(line=6, draw=lambda t, T, c: camp(t, c, fire=1.0, mface="worried", mtalk=c.talk, mlook=(-1, 0), nlook=(1, 0)), cam=(1.6, 1100, 560, 1.7, 1100, 540)),
    S(line=7, draw=lambda t, T, c: torch_walk(t, c, T), cam=(1.0, 960, 540, 1.08, 960, 520)),
    S(line=8, draw=lambda t, T, c: torch_walk(t, c, T) + "".join(f'<circle cx="{lerp(1300, 1800, seg(t,0,T)):.0f}" cy="560" r="{40+((t*60+k*35)%110):.0f}" fill="none" stroke="#e8e8f0" stroke-width="4" opacity="{0.6*(1-((t*60+k*35)%110)/110):.2f}"/>' for k in range(3)), cam=(1.1, 960, 520, 1.15, 1300, 500)),
    S(line=9, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False), cam=(1.15, 960, 520, 1.15, 960, 520)),
    S(line=10, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=seg(t, 0.2, 1.5)), cam=(1.0, 960, 560, 1.25, 960, 700), flash=True),
    S(line=11, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=1, people=False), cam=(1.5, 960, 760, 1.7, 960, 760)),
    S(line=12, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=1, blanket=seg(t, 1.2, 2.2), people=False) + mia(t, lerp(1300, 1160, seg(t, 0, 1.0)), 1010, 0.72, face="worried", ra=(80, 20), walk=t * 2 if t < 1 else None), cam=(1.3, 1050, 720, 1.4, 1000, 740)),
    S(line=13, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=1, blanket=1, people=False), cam=(1.8, 960, 700, 2.0, 960, 700), flash=True),
    S(line=14, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=1, blanket=1, people=False, steam=True), cam=(1.9, 960, 680, 2.2, 960, 660)),
    S(line=15, draw=lambda t, T, c: torch_walk(t, c, T, sweep=False, pram=1, blanket=1, turn=t > 1.0) + "".join(f'<circle cx="960" cy="1100" r="{60+((t*60+k*35)%110):.0f}" fill="none" stroke="#e8e8f0" stroke-width="4" opacity="{0.6*(1-((t*60+k*35)%110)/110):.2f}"/>' for k in range(3)), cam=(1.1, 960, 600, 1.2, 960, 640)),
    S(line=16, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False, crying=1.0), cam=(1.0, 960, 540, 1.25, 1400, 700)),
    S(line=17, draw=lambda t, T, c: run_back(t, c, T), cam=(1.0, 960, 540, 1.0, 960, 540)),
    S(line=18, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False), cam=(1.0, 960, 560, 1.15, 1200, 640)),
    S(line=19, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False, crying=1.0, shake=1.0) + nate(t, 900, 1060, 0.75, face="scared", look=(1, 0)) + mia(t, 700, 1060, 0.75, face="scared", look=(1, 0)), cam=(1.2, 1250, 700, 1.4, 1350, 700), flash=True),
    S(line=20, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False, crying=1.0 if t < 2 else 0, tent_open=seg(t, 2.0, 3.0)) + nate(t, 1150, 1060, 0.8, back=True, ra=(70, 20)), cam=(1.4, 1300, 720, 1.6, 1380, 760)),
    S(line=21, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False, tent_open=1.0, tent_glow=0.4), cam=(1.8, 1400, 780, 2.2, 1400, 800)),
    S(line=22, draw=lambda t, T, c: camp(t, c, fire=0.0, people=False, tent_open=1.0) + nate(t, 1150, 1060, 0.8, face="scared", look=(1, 0)), cam=(1.2, 1250, 680, 1.25, 1250, 680)),
    S(line=23, draw=lambda t, T, c: back_to_back(t, c), cam=(1.0, 960, 540, 1.15, 960, 620)),
    S(line=24, draw=lambda t, T, c: gps(t, c, T, draw=0.0, home=True), cam=(1.0, 960, 540, 1.05, 960, 520)),
    S(line=25, draw=lambda t, T, c: gps(t, c, T, draw=seg(t, 0.2, T), home=True), cam=(1.0, 960, 540, 1.2, 960, 560)),
    S(line=26, draw=lambda t, T, c: gps(t, c, T, draw=1.0, home=True), cam=(1.2, 960, 560, 1.4, 960, 560)),
    S(line=27, draw=lambda t, T, c: gps(t, c, T, draw=1.0, home=True), cam=(1.4, 960, 560, 2.0, 960, 540), flash=True),
    S(line=28, draw=lambda t, T, c: mia_home(t, c), cam=(1.0, 960, 540, 1.15, 960, 500)),
    S(line=29, draw=lambda t, T, c: spare_room(t, c, open_=seg(t, 0.5, 2.5) * 0.6), cam=(1.0, 960, 540, 1.2, 1200, 520)),
    S(line=30, draw=lambda t, T, c: spare_room(t, c, open_=0.6), cam=(1.3, 1260, 520, 1.8, 1290, 560)),
]
BED = ("wind", 0.16)
SFX = [(0, "bass", 0.5, 0.5), (2, "fire", 0.4, 0, 12), (3, "heartbeat", 0.25, 0.5, 5), (8, "whoosh", 0.25), (10, "bass", 0.7), (13, "bass", 0.8),
       (14, "heartbeat", 0.4, 0, 5), (15, "bass", 0.6), (17, "whoosh", 0.45), (17, "crash", 0.3, 1.2), (18, "bass", 0.5), (19, "heartbeat", 0.45, 0, 6),
       (20, "scrape", 0.45, 2.0), (22, "bass", 0.8), (25, "click", 0.4), (27, "bass", 0.7), (29, "creak", 0.45, 0.6), (30, "creak", 0.35, 0.5), (30, "creak", 0.35, 2.4), (30, "bass", 0.8)]
