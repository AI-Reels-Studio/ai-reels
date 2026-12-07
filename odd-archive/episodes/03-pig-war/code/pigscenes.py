"""More set pieces for The Pig War (built on pigworld)."""
from pigworld import *


def nametag(text, sub="", x=150, y=150, k=1.0):
    if k <= 0: return ""
    w = max(420, len(text) * 34 + 80, len(sub) * 17 + 80)
    o = R(0, 0, w, 110 if sub else 80, "#efe4c8", 5, 6) + R(0, 0, 14, 110 if sub else 80, "#b02020", 0)
    o += T(40, 56, text, 44, "#2a1a10", "start", family=SERIF)
    if sub: o += T(40, 96, sub, 28, "#6a5032", "start", family=SERIF)
    return g(o, x - 40 * (1 - ease(k)), y, 1, op=ease(k))


def year_stamp(text, x=1560, y=200, k=1.0, rot=-8):
    if k <= 0: return ""
    s = 1 + 0.6 * (1 - ease(clamp(k * 3)))
    o = R(-200, -90, 400, 180, "none", 10, 14, 'stroke="#b02020"') + T(0, 52, text, 140, "#b02020", family=SERIF)
    return g(o, x, y, s, rot=rot, op=clamp(k * 3) * 0.92)


def title_card(t, k=1.0):
    o = R(-220, -220, 2360, 1520, "#e9dcb8", 0) + R(120, 80, 1680, 920, "none", 8, 6, 'stroke="#5a4228"')
    o += flag("us", 260, 220, 360, 216, t, 0) + flag("uk", 1300, 220, 360, 216, t, 0, 2)
    o += T(960, 380, "THE", 90, "#5a4228", family=SERIF)
    o += T(960, 560, "PIG WAR", 220, "#b02020", family=SERIF, extra='stroke="#2a1a10" stroke-width="5"')
    o += T(960, 660, "SAN JUAN ISLAND · 1859", 52, "#5a4228", family=SERIF)
    o += g(pig(t, chew=1.0, look=0.5), 960, 900, 0.55 + 0.03 * math.sin(t * 3))
    return o


def treaty(t, sign=0.0, shake=0.0, title="TREATY · 1846"):
    bg = office(t, "city", "#4a4a5a")
    fg = desk(820, "#5a3a22")
    fg += paper(960, 960, 440, 220, ("~",), title, 1, 0, tsize=36)
    us = dict(OFFICIAL, top="#22222a", whiskers="beard", hair="#6a4a30")
    uk = dict(OFFICIAL, top="#2a2e3a", whiskers="mutton", hair="#9a8a78")
    if shake <= 0:
        fg = man(t, us, 560, 1090, 1.1, la=(12, 30), ra=(60 + 10 * math.sin(t * 9) * sign, 80), look=(0.6, 0.6), face="smile", blinkseed=1) + fg
        fg = man(t, uk, 1360, 1090, 1.1, la=(12, 30), ra=(12, 30), look=(-0.6, 0.4), face="neutral", blinkseed=2, flip=True) + fg
        fg += g(P("M0,0 L-14,-30 Q60,-200 200,-260 Q130,-140 10,-20 Z", "#f4f0e6", 5), 840 + 40 * math.sin(t * 8) * sign, 960, 0.6)
    else:
        a = 70 + 10 * math.sin(t * 10)
        fg = man(t, us, 700, 1090, 1.1, la=(12, 30), ra=(a, 10), look=(0.8, 0), face="smile", blinkseed=1) + man(t, uk, 1220, 1090, 1.1, la=(12, 30), ra=(a, 10), look=(-0.8, 0), face="smile", blinkseed=2, flip=True) + fg
    return bg, fg


def commission(t, mood="argue"):
    bg = office(t, "harbour", "#5a4a3a")
    us = dict(OFFICIAL, top="#22222a", whiskers="beard", hair="#4a3424", hat=None)
    uk = dict(OFFICIAL, top="#2a2e3a", whiskers="mutton", hair="#8a7a6a", hat=None, style="bald")
    fg = ""
    if mood == "argue":
        p1 = 120 + 30 * math.sin(t * 5); p2 = 120 + 30 * math.sin(t * 5 + 2)
        fg += man(t, us, 520, 1080, 1.1, la=(12, 30), ra=(p1, 20), look=(0.8, 0), face="angry", mouth=0.4 * abs(math.sin(t * 7)), blinkseed=1)
        fg += man(t, uk, 1400, 1080, 1.1, la=(12, 30), ra=(p2, 20), look=(0.8, 0), face="angry", mouth=0.4 * abs(math.sin(t * 7 + 1)), blinkseed=2, flip=True)
    else:
        fg += man(t, us, 520, 1080, 1.1, la=(50, 120), ra=(50, 120), look=(-0.8, -0.2), face="angry", tilt=-8, blinkseed=1)
        fg += man(t, uk, 1400, 1080, 1.1, la=(50, 120), ra=(50, 120), look=(0.8, -0.2), face="angry", tilt=8, blinkseed=2, flip=True)
    fg += desk(860, "#5a3a22")
    fg += g(map_scene(t, haro=1, rosa=1, labels=0, frame=False), 960 - 300, 880 - 10, 0.32, rot=-3)
    fg += "".join(paper(300 + k * 110, 980, 200, 140, ("~",), "", 0.8, -10 + k * 8 + (6 * math.sin(t * 3 + k) if mood == "argue" else 0), tsize=20) for k in range(3))
    return bg, fg


def clock_wall(t, speed=1.0):
    o = R(-220, -220, 2360, 1520, "#5a4a3a", 0) + "".join(R(-220 + k * 160, -220, 6, 1520, "#4a3a2e", 0) for k in range(16))
    o += C(960, 460, 260, "#efe4c8", 10) + C(960, 460, 230, "none", 4)
    o += "".join(f'<line x1="{960+200*math.sin(k*math.pi/6):.0f}" y1="{460-200*math.cos(k*math.pi/6):.0f}" x2="{960+225*math.sin(k*math.pi/6):.0f}" y2="{460-225*math.cos(k*math.pi/6):.0f}" stroke="{OL}" stroke-width="8"/>' for k in range(12))
    a = t * 360 * speed; b = t * 30 * speed
    o += f'<line x1="960" y1="460" x2="{960+180*math.sin(math.radians(a)):.0f}" y2="{460-180*math.cos(math.radians(a)):.0f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
    o += f'<line x1="960" y1="460" x2="{960+120*math.sin(math.radians(b)):.0f}" y2="{460-120*math.cos(math.radians(b)):.0f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
    o += C(960, 460, 16, OL, 0)
    o += R(930, 720, 60, 260 + 0, "#4a3424", 5) + g(C(0, 260, 50, "#d8b048", 6), 960, 720, 1, rot=20 * math.sin(t * math.pi * speed))
    return o


def lookout(t):
    """from a hilltop, a man watches sailing ships slide through the strait below."""
    bg = sky("day", 11, t) + mountains(560, "#9aaec0", True, 8, 240) + sea(560, t) + island(1300, 2300, 620, 160, seed=9)
    for k in range(3):
        x = ((t * 40 + k * 700) % 2400) - 300
        bg += g(warship(t, 0, 0, 1, seed=k, smoke=0.5) if k == 1 else (P("M-160,-20 L160,-20 L130,20 L-130,20 Z", "#3a2a1e", 5) + P("M0,-20 L0,-260 L120,-40 Z", "#f4efe0", 5) + P("M-10,-30 L-10,-200 L-110,-40 Z", "#ece6d6", 5)), x, 690 + k * 50, 0.18 + k * 0.05)
    fg = P("M-220,1300 L-220,840 Q400,760 900,820 Q1300,880 1500,1300 Z", "#7a8a4a", 7) + tufts(840, 1000, "#5a6a3a", 4, 12, t)
    fg += man(t, SETTLER_M, 560, 1220, 1.15, back=True, la=(12, 30), ra=(120, 120))
    return bg, fg


def sheep_field(t, n=6, sx=0.0, close=False, who=None, glare=False):
    bg = bg_farm(t)
    fg = ""
    if close:
        fg += sheep(t, 760, 1040, 2.0, 0.6, 1) + sheep(t, 1380, 980, 1.5, 0.2, 2, flip=True)
    else:
        for k in range(n):
            fg += sheep(t, 200 + k * 280 + 30 * math.sin(t * 0.3 + k), 860 + (k % 3) * 70, 0.75 + (k % 3) * 0.08, 0.5, k, flip=k % 2 == 1)
    if glare:
        fg += man(t, SETTLER_M, 420, 1220, 1.2, la=(50, 120), ra=(50, 120), face="angry", look=(0.8, 0.2), blinkseed=1)
        fg += man(t, MINER2, 1500, 1220, 1.2, la=(50, 120), ra=(50, 120), face="angry", look=(-0.8, 0.2), blinkseed=2)
    if who:
        fg += man(t, who, 1520, 1130, 1.0, la=(12, 30), ra=(30, 40), face="smile", look=(-0.6, 0.3), blinkseed=3)
    return bg, fg


def sheriff_sheep(t, close=False, shock=False):
    bg = bg_farm(t)
    fg = ""
    if shock:
        fg += man(t, GRIFFIN, 960, 1220, 1.5, face="scared", mouth=0.6, look=(-0.6, 0), la=(150, 60), ra=(150, 60), blinkseed=2)
        return bg, fg
    walk = t * 0.9
    sx = (420 if not close else 700) + t * 40
    rope = ""
    for k in range(5 if not close else 3):
        x = sx - 220 - k * 200 + 10 * math.sin(t + k); y = 980 + (k % 2) * 40
        fg += sheep(t, x, y, 0.75 if not close else 1.0, -1, k, walk=walk + k * 0.3)
        rope += f"L{x+90:.0f},{y-130:.0f} "
    fg = f'<path d="M{sx+30:.0f},{860:.0f} {rope}" stroke="#c8b07a" stroke-width="7" fill="none"/>' + fg
    fg += man(t, SHERIFF, sx + 60, 1040 if not close else 1180, 0.8 if not close else 1.3, walk=walk, la=(20, 30), ra=(60, 40), face="smile", look=(0.7, 0), blinkseed=1)
    if not close: fg += man(t, GRIFFIN, 1620, 940, 0.55, face="scared", la=(150, 60), ra=(150, 60), look=(-0.8, 0), blinkseed=3)
    return bg, fg


def gold_river(t, close=False):
    bg = sky("day", 12, t) + mountains(520, "#8aa0b4", True, 12, 320) + conifers(620, 260, "#3e5a46", 6)
    bg += P("M-220,700 Q600,640 1000,700 T2140,690 L2140,900 Q1200,880 600,920 T-220,900 Z", "#6a9ab8", 5)
    for k in range(10):
        x = (k * 230 + t * 80) % 2400 - 200
        bg += f'<path d="M{x:.0f},{760 + (k%3)*40} q30,-8 60,0" stroke="#e8f2f4" stroke-width="4" fill="none" opacity="0.7"/>'
    bg += meadow(880, t, 7, "#8a9a5a", "#a8a878")
    fg = ""
    if close:
        tilt = 10 * math.sin(t * 2)
        pan = E(0, 0, 300, 70, "#4a4a50", 8) + E(0, -6, 260, 50, "#6a7a84", 0)
        for k in range(7):
            pan += C(-140 + k * 44 + 10 * math.sin(t * 2 + k), -10 + 6 * math.cos(k), 9, "#f0c840", 3) + glow(-140 + k * 44, -10, 26, "#fff0a0", 0.6 * (0.5 + 0.5 * math.sin(t * 6 + k)))
        fg += g(pan, 960, 820, 1.4, rot=tilt)
        fg += g(C(0, 0, 50, SKIN, 6), 520, 820 + 20 * math.sin(t * 2), 1) + g(C(0, 0, 50, SKIN, 6), 1400, 820 - 20 * math.sin(t * 2), 1)
    else:
        for i, kit in enumerate((MINER, MINER2, MINER)):
            fg += man(t, kit, 420 + i * 520, 1080 - (i % 2) * 40, 0.75, la=(60 + 10 * math.sin(t * 2 + i), 80), ra=(60 - 10 * math.sin(t * 2 + i), 80), look=(0, 0.8), face="smile", blinkseed=i)
            fg += g(E(0, 0, 90, 22, "#4a4a50", 5), 420 + i * 520, 860 - (i % 2) * 40 + 8 * math.sin(t * 2 + i), 0.75)
    return bg, fg


def miners_walk(t):
    bg = sky("day", 13, t) + mountains(540, "#9aaec0", True, 3, 220) + sea(560, t) + island(900, 2300, 640, 160, seed=12)
    bg += meadow(660, t, 8, "#9aa864", "#c8c080")
    fg = ""
    for i, kit in enumerate((MINER, MINER2, SETTLER_M)):
        x = -200 + i * -260 + t * 160
        pack = R(-60, -400, 120, 160, "#7a5a3a", 6, 14) + R(-80, -260, 160, 30, "#5a4a3a", 5, 10)
        fg += man(t, kit, x + 700, 1060 + i * 20, 0.8, walk=t * 1.1 + i * 0.3, la=(20, 30), ra=(-10, 20), look=(0.8, 0), face="smile", blinkseed=i, extra="")
        fg = g(pack, x + 700 - 30, 1060 + i * 20, 0.8) + fg
    return bg, fg


def settlement(t, laundry=False):
    bg = sky("day", 14, t) + mountains(520, "#9aaec0", True, 5, 200) + sea(540, t) + meadow(600, t, 6, "#9aa864", "#c8c080")
    bg += farmhouse(1700, 640, 0.35, t)
    bg += "".join(sheep(t, 1400 + k * 90, 660 + (k % 2) * 20, 0.22, 0.5, k) for k in range(5))
    bg += cabin(300, 700, 0.45, 1, t) + cabin(760, 730, 0.5, 1, t + 2) + cabin(1150, 690, 0.38, 1, t + 4)
    fg = ""
    if laundry:
        fg += P("M300,700 Q960,760 1620,700", "none", 4, 'stroke="#5a4a3a"') + R(290, 690, 16, 400, "#7a5a3a", 4) + R(1610, 690, 16, 400, "#7a5a3a", 4)
        for k, col in enumerate(("#e8e0d0", "#a83a3a", "#5a7aa8", "#e8e0d0")):
            x = 520 + k * 260; sw = 8 * math.sin(t * 2 + k)
            fg += g(R(-60, 0, 120, 150, col, 5, 6), x, 725 + 6 * math.sin(k), 1, rot=sw)
        fg += man(t, SETTLER_W, 1500, 1200, 1.1, la=(160, 30), ra=(150, 30), look=(-0.5, -0.8), face="smile", blinkseed=4)
    return bg, fg


def building(t, plant=False):
    bg = sky("day", 15, t) + mountains(520, "#9aaec0", True, 6, 200) + conifers(600, 220, "#3e5a46", 4) + meadow(640, t, 9, "#8aa860", "#b8b878")
    half = ""
    for k in range(4):
        half += R(-210, -40 - k * 38, 420, 40, "#8a6440" if k % 2 else "#7a5636", 5, 18)
    bg += g(half, 1350, 820, 0.9)
    fg = ""
    if not plant:
        sw = math.sin(t * 4)
        ax = g(R(-8, -200, 16, 220, "#8a6a42", 4) + P("M-8,-200 L-70,-230 L-60,-170 L-8,-180 Z", "#9aa0a8", 5), 0, 0, 1, rot=-40 + 80 * max(0, sw))
        fg += g(R(-200, -30, 400, 60, "#8a6440", 6, 28), 700, 1030, 1)
        fg += man(t, SETTLER_M, 560, 1100, 1.0, la=(150 - 60 * max(0, sw), 30), ra=(150 - 60 * max(0, sw), 30), look=(0.6, 0.6), face="neutral", blinkseed=1,
                  extra=g(ax.replace("translate(0.0,0.0)", ""), 0, -560, 1.2, rot=0))
        if sw > 0.8:
            fg += "".join(g(R(-10, -6, 20, 12, "#d8b888", 3), 760 + k * 30, 980 - 40 * k * (sw - 0.8) * 5, 1, rot=k * 40) for k in range(4))
    else:
        fg += potato_rows(860, t, 200, 1720, 3)
        fg += man(t, SETTLER_W, 700, 1120, 1.0, la=(80, 60), ra=(100, 60), look=(0.3, 0.9), face="smile", tilt=8, blinkseed=2)
        fg += man(t, SETTLER_M, 1300, 1140, 1.0, la=(20, 30), ra=(100 + 20 * math.sin(t * 3), 40), look=(-0.3, 0.9), face="smile", blinkseed=3)
    return bg, fg


def proud_flag(t):
    bg = bg_homestead(t)
    k = seg(t, 0.2, 1.2)
    fg = potato_rows(900, t, 200, 1720, 2)
    fg += R(1140, 940 - 360 * k, 10, 360 * k, "#d8d0c0", 3) + (flag("us", 1148, 940 - 360 * k, 150, 90, t) if k > 0.05 else "")
    fg += man(t, SETTLER_M, 760, 1160, 1.1, la=(50, 120), ra=(50, 120), face="smile", look=(0.8, -0.3), blinkseed=1)
    return bg, fg


def redoubt(t, ships=5, men=3, guns=3, dig=False, close=False, scope=False):
    """the American earthwork on the hill above the bay: earth wall, cannons, soldiers peering over."""
    bg = sky("day", 16, t) + mountains(520, "#9aaec0", True, 7, 220) + sea(520, t)
    for k in range(ships):
        bg += warship(t, 900 + k * 240, 600 + (k % 2) * 30 + k * 10, 0.2 + 0.02 * k, flip=True, seed=k, ports_open=1, guns_out=1)
    bg += island(-200, 700, 560, 80, seed=5)
    fg = ""
    for k in range(men):
        x = 380 + k * 420
        fg += man(t, SOLDIER if k % 2 else SOLDIER2, x, 1060, 0.95, la=(150, 50), ra=(140, 60), look=(0.6, -0.4), face="worried" if k == 1 else "neutral", blinkseed=k,
                  tilt=3 * math.sin(t + k))
    for k in range(int(math.ceil(guns))):
        kk = clamp(guns - k)
        fg += g(cannon(0, 0, 1.0, 0, 0, False, t), 300 + k * 330, 815 - 200 * (1 - ease(kk)), 0.85, op=ease(kk))
    if scope:
        fg += man(t, SOLDIER2, 960, 1080, 1.0, la=(12, 30), ra=(110, 140), look=(0.8, -0.2), blinkseed=9,
                  extra=g(R(0, -16, 220, 32, "#b89040", 5, 10) + R(200, -22, 40, 44, "#2a2a2e", 5, 6), 120, -470, 1, rot=-12))
    fg += P("M-220,1300 L-220,830 Q300,790 960,800 Q1600,790 2140,830 L2140,1300 Z", "#8a6a3a", 8)
    fg += "".join(f'<path d="M{-200+k*130},{840+ (k%3)*20} q40,-10 80,0" stroke="#6a4a2a" stroke-width="6" fill="none"/>' for k in range(18))
    if dig:
        for k in range(3):
            ph = (t * 1.2 + k * 0.33) % 1
            x = 400 + k * 560
            fg = man(t, SOLDIER2 if k % 2 else SOLDIER, x, 1100, 0.9, la=(60 + 50 * math.sin(ph * 6.28), 60), ra=(60 + 50 * math.sin(ph * 6.28), 60), look=(0, 0.8), blinkseed=k,
                     extra=g(R(-8, -260, 16, 260, "#8a6a42", 3) + P("M-30,0 L30,0 L24,50 L-24,50 Z", "#7a7a80", 4), 70, -300 + 60 * math.sin(ph * 6.28), 1, rot=30)) + fg
            fg += C(x + 160, 820 - 120 * math.sin(ph * math.pi), 16, "#6a4a2a", 3) if ph < 0.5 else ""
    return bg, fg


def haul(t):
    """soldiers haul a heavy naval gun up the slope on ropes."""
    bg = sky("day", 17, t) + mountains(560, "#9aaec0", True, 2, 200) + sea(560, t) + R(-220, 560, 2400, 30, "#5a8aa0", 0)
    bg += P("M-220,1300 L-220,700 L2140,420 L2140,1300 Z", "#9aa864", 7)
    k = (t * 30) % 120
    fg = ""
    for i in range(4):
        x = 1100 + i * 190; y = 700 - (x - 1100) * 0.15 - 20
        fg += man(t, SOLDIER if i % 2 else SOLDIER2, x, y + 160, 0.8, walk=t * 0.7 + i * 0.25, tilt=-14, la=(120, 30), ra=(100, 30), look=(0.6, 0), face="worried", blinkseed=i)
    fg += P(f"M700,{770} L1800,{560}", "none", 8, 'stroke="#c8b07a"')
    cx_ = 640 + t * 22
    fg += cannon(cx_, 900 - t * 3.3, 1.2, -9, 0, False, t)
    return bg, fg


def eyes(t, kit, flip=False):
    """extreme close-up on a face: just the eyes, narrowing."""
    bg = sky("day", 18, t) + sea(540, t)
    fg = man(t, kit, 960, 2700, 4.6, face="angry", look=(0.9 if not flip else -0.9, 0), blinkseed=7)
    return bg, fg


def pig_portrait(t):
    bg = office(t, "harbour", "#5a4a3a")
    fr = R(-260, -320, 520, 600, "#b8903a", 12) + R(-220, -280, 440, 520, "#e8dcc0", 6)
    fr += g(pig(t, chew=0.0, look=0.8), 0, 160, 0.95)
    fr += P("M150,-300 L250,-300 L210,-220 Z", "#141414", 0) + P("M180,-300 L240,-250", "none", 0)
    fg = g(fr, 960, 500, 1.0)
    fg += P("M760,190 L700,300 L760,280 L780,340 Z M1160,190 L1220,300 L1160,280 L1140,340 Z", "#141414", 4)  # black ribbons
    fg += R(820, 170, 280, 40, "#141414", 4, 8)
    return bg, fg


# ================================================================ part 2: the pig
def stake(t):
    bg = bg_homestead(t)
    sw = max(0, math.sin(t * 5))
    post = R(-20, -260, 40, 260, "#b89a6a", 5) + paper(0, -300, 300, 160, ("L. CUTLAR",), "CLAIM", 1, -3, tsize=40)
    fg = g(post, 1250, 1060 - 50 * clamp(t / 3), 1)
    mal = g(R(-8, -180, 16, 180, "#8a6a42", 4) + R(-50, -230, 100, 60, "#7a5a3a", 5, 8), 0, 0, 1)
    fg += man(t, CUTLAR, 900, 1180, 1.1, la=(12, 30), ra=(120 - 70 * sw, 40), look=(0.8, 0), face="smile", blinkseed=1)
    fg += g(mal, 1060, 560 + 40 * sw, 1.1, rot=-60 + 70 * sw)
    return bg, fg


def vista(t, kit=CUTLAR):
    bg = sky("day", 21, t) + mountains(560, "#9aaec0", True, 11, 260) + sea(560, t) + island(1100, 2300, 620, 120, seed=21)
    bg += P("M-220,700 Q700,640 1300,720 L1300,1300 L-220,1300 Z", "#9ab468", 6)
    fg = P("M-220,1300 L-220,900 Q600,840 1100,900 Q1500,960 2140,1000 L2140,1300 Z", "#7a9a52", 7) + tufts(900, 1080, "#5a7a3a", 2, 14, t)
    fg += man(t, kit, 760, 1240, 1.2, back=True, la=(50, 120), ra=(50, 120), tilt=4 * math.sin(t))
    return bg, fg


def hoeing(t):
    bg = bg_homestead(t)
    sw = math.sin(t * 3)
    fg = potato_rows(880, t, 100, 1820, 3)
    hoe = g(R(-8, -340, 16, 380, "#8a6a42", 4) + P("M-8,30 L-80,40 L-76,60 L-8,54 Z", "#8a9098", 5), 0, 0, 1, rot=-25 + 15 * sw)
    fg += man(t, CUTLAR, 900, 1160, 1.0, la=(70 + 15 * sw, 40), ra=(80 + 15 * sw, 40), look=(-0.3, 0.9), face="smile", tilt=6, blinkseed=1)
    fg += g(hoe, 780, 720 + 20 * sw, 1)
    return bg, fg


def pigs_roam(t):
    bg = bg_farm(t)
    fg = ""
    for k in range(3):
        x = -200 + t * 120 + k * 380; y = 920 + (k % 2) * 80
        fg += g(pig(t + k, walk=t * 1.4 + k * 0.3, look=0.3, col=("#3e3438", "#c89a8a", "#5a4a42")[k]), x, y, 0.75 + 0.1 * (k % 2))
    return bg, fg


def pig_fence(t):
    bg = bg_homestead(t)
    k = clamp(t / 2.6)
    fg = potato_rows(920, t, 900, 1820, 2)
    fg += g(pig(t, walk=t * 1.2 if k < 1 else None, root=0.6 * seg(t, 0, 1.2), chew=0, look=1.0), 300 + 500 * k, 1010, 1.15)
    fg += fence(-220, 640, 1040, 1.0)
    return bg, fg


def chase(t):
    bg = bg_homestead(t)
    fg = potato_rows(900, t, 200, 1720, 2, dug=(900, 0.8))
    px = 1900 - (t * 520) % 2600; cx = px + 520
    fg += g(pig(t, walk=t * 3, look=-1), px, 1040, 0.9, flip=True)
    fg += man(t, CUTLAR, cx, 1120, 1.0, walk=t * 2.4, face="angry", mouth=0.6, la=(170, 20), ra=(40 + 40 * math.sin(t * 12), 40), look=(-0.8, 0), blinkseed=1, flip=True)
    return bg, fg


def annoyed(t):
    bg = bg_homestead(t)
    fg = potato_rows(900, t, 200, 1720, 2, dug=(960, 1.0))
    fg += man(t, CUTLAR, 960, 1180, 1.25, face="angry", la=(40, 120), ra=(40, 120), look=(0, 0.6), tilt=-4 + 4 * math.sin(t * 2), blinkseed=2)
    return bg, fg


def dawn_cabin(t):
    bg = sky("dusk", 22, t) + mountains(560, "#8a7a98", True, 5, 220) + conifers(620, 220, "#3a4250", 2)
    bg += ground(640, "#7a8a5a", "#9a9a70", "dw")
    fg = cabin(960, 900, 1.25, 1, t) + fence(-220, 600, 930, 0.8)
    fg += year_stamp("JUNE 15, 1859", 1500, 240, clamp((t - 0.4) / 1.0), -6).replace('font-size="140"', 'font-size="70"')
    return bg, fg


def rooting(t):
    bg = bg_homestead(t)
    fg = potato_rows(860, t, 200, 1720, 3, dug=(1150, 0.7))
    fg += g(pig(t, root=0.6 + 0.4 * math.sin(t * 6), chew=1.0), 900, 1030, 1.4)
    for k in range(6):
        ph = (t * 1.6 + k / 6) % 1
        fg += C(1120 + 80 * ph * (1 if k % 2 else -0.4), 940 - 200 * math.sin(ph * math.pi), 10 + 4 * (k % 3), "#5a3a20", 3)
    fg += potato(1320 + 30 * math.sin(t * 2), 1030, 1.3, rot=t * 40)
    return bg, fg


def grab_rifle(t):
    bg = office(t, "harbour", "#7a5636")
    k = seg(t, 0.1, 0.9)
    fg = man(t, CUTLAR, 960, 1210, 1.6, face="angry", look=(0.6, -0.3 + 0.6 * k), la=(lerp(12, 70, k), 60), ra=(lerp(150, 60, k), lerp(20, 80, k)), blinkseed=3)
    fg += rifle(lerp(1100, 700, k), lerp(360, 720, k), lerp(0, -10, k), 1.4)
    return bg, fg


def aim(t, fire=0.0):
    bg = bg_homestead(t)
    bg += potato_rows(880, t, 200, 1720, 3, dug=(1300, 0.6)) + g(pig(t, root=0.7, chew=1.0), 1250, 1000, 0.9)
    fg = man(t, CUTLAR, 420, 1500, 2.0, back=True, la=(80, 100), ra=(90, 40))
    fg += rifle(440, 700, -6, 1.7, flash=fire)
    return bg, fg


def bang(t):
    bg = bg_homestead(t)
    fg = potato_rows(880, t, 200, 1720, 3)
    k = clamp(t / 0.3)
    fg += g(dead_pig(t), 960, 1030, 1.2) if t > 0.25 else g(pig(t, root=0.6, chew=1), 960, 1030, 1.2)
    for b in range(5):   # birds burst up from the trees
        fg += g(P("M-30,0 Q-15,-20 0,0 Q15,-20 30,0", "none", 6), 300 + b * 300 + t * 200, 400 - t * 220 - b * 30, 1)
    fg += "".join(C(300 + k2 * 40, 700 - t * 50, 30 + t * 30, "#e8e4dc", 0, f'opacity="{clamp(0.5 - t*0.2):.2f}"') for k2 in range(5))
    return bg, fg


def regret(t):
    bg = bg_homestead(t)
    fg = potato_rows(880, t, 200, 1720, 3)
    hat = seg(t, 0.3, 1.2)
    fg += man(t, CUTLAR, 600, 1180, 1.3, face="worried", look=(0.8, 0.8), la=(12, 30), ra=(lerp(12, 150, hat), lerp(30, 150, hat)), tilt=8, blinkseed=4,
              **({"hat": None} if hat > 0.5 else {}))
    fg += g(dead_pig(t), 1300, 1060, 1.0)
    return bg, fg


def walk_to_farm(t):
    bg = bg_farm(t)
    fg = man(t, CUTLAR, 200 + t * 150, 1080, 0.85, walk=t * 1.1, la=(12, 30), ra=(-10, 20), look=(0.8, 0), face="worried", blinkseed=1)
    fg += "".join(sheep(t, 900 + k * 260, 960 + (k % 2) * 60, 0.6, 0.5, k) for k in range(3))
    return bg, fg


def griffin_close(t, tag=None, k=1.0, face="neutral"):
    bg = bg_farm(t)
    fg = man(t, GRIFFIN, 1200, 1210, 1.5, face=face, look=(-0.6, 0), la=(12, 30), ra=(150 * ease(k) if tag else 12, 60 if tag else 30), blinkseed=2)
    if tag: fg += price_tag(1440, 300, tag, 1.1 * ease(k), rot=-8 + 4 * math.sin(t * 3))
    return bg, fg


def cutlar_offer(t, k=1.0):
    bg = bg_farm(t)
    fg = man(t, CUTLAR, 700, 1210, 1.5, face="smile", look=(0.6, 0), la=(12, 30), ra=(60, 80), blinkseed=1)
    fg += coins(860, 640, 3, 1.0) + price_tag(980, 330, "$10", ease(k), rot=6)
    return bg, fg


def refuse(t):
    bg = bg_farm(t)
    fg = man(t, CUTLAR, 960, 1210, 1.5, face="angry", look=(0, 0), la=(50, 120), ra=(50, 120), tilt=10 * math.sin(t * 7) * clamp(1.4 - t), blinkseed=1)
    return bg, fg


def warrant(t):
    bg = bg_farm(t)
    k = seg(t, 0.1, 0.6)
    fg = man(t, OFFICIAL, 1000, 1210, 1.5, face="angry", look=(-0.6, 0), la=(12, 30), ra=(lerp(12, 120, k), 30), mouth=0.4 * abs(math.sin(t * 6)), blinkseed=3)
    fg += paper(620, 520, 380, 480, ("~", "~"), "WARRANT", ease(k), -8, tsize=48, seal=True)
    return bg, fg


def outraged(t):
    bg = bg_homestead(t)
    fg = ""
    for i, kit in enumerate((SETTLER_M, SETTLER_W, MINER, MINER2)):
        fg += man(t, kit, 380 + i * 400, 1140 + (i % 2) * 30, 0.95, face="angry", mouth=0.5 * abs(math.sin(t * 6 + i)), la=(12, 30), ra=(140 + 25 * math.sin(t * 5 + i), 30), look=(0.3 * (i - 1.5), 0), blinkseed=i)
    return bg, fg


def court(t):
    bg = office(t, "harbour", "#4a3a3a")
    bg += flag("uk", 300, 180, 300, 180, t, 0) if False else g(union_jack(300, 180), 260, 160, 1)
    sw = max(0, math.sin(t * 5))
    fg = man(t, JUDGE, 960, 1060, 1.2, face="angry", look=(0, 0.2), la=(12, 30), ra=(110 - 40 * sw, 40), blinkseed=2)
    fg += R(-220, 780, 2360, 520, "#5a3422", 7) + R(-220, 780, 2360, 30, "#7a4a30", 0)
    fg += g(R(-14, -10, 28, 140, "#7a4a2a", 4) + R(-60, -40, 120, 60, "#6a3a22", 5, 10), 1150, 700 + 60 * sw, 1, rot=-20)
    return bg, fg


def defiant(t):
    bg = bg_homestead(t)
    fg = man(t, CUTLAR, 960, 1210, 1.5, face="angry", look=(0, 0), la=(12, 30), ra=(150, 20), mouth=0.4 * abs(math.sin(t * 5)), blinkseed=1)
    fg += R(1160, 140, 12, 560, "#d8d0c0", 4) + flag("us", 1170, 150, 280, 168, t)
    return bg, fg


def armed(t):
    bg = bg_homestead(t)
    fg = ""
    for i, kit in enumerate((MINER, CUTLAR, SETTLER_M, MINER2)):
        x = 360 + i * 400
        fg += man(t, kit, x, 1150 + (i % 2) * 20, 1.0, face="angry", la=(60, 70), ra=(40, 80), look=(0.2, 0), blinkseed=i)
        fg += rifle(x - 110, 700, -60, 0.9)
    return bg, fg


def quiet_pig(t):
    bg = sky("dusk", 23, t) + mountains(560, "#8a7a98", True, 5, 220) + conifers(620, 220, "#3a4250", 2) + ground(660, "#6a7a4a", "#8a8a60", "qp")
    fg = potato_rows(880, t, 200, 1720, 3) + g(dead_pig(t), 960, 1030, 1.1)
    fg += g(P("M-30,0 Q-15,-20 0,0 Q15,-20 30,0", "none", 5), 600 + t * 60, 380 - 10 * math.sin(t * 3), 1)
    return bg, fg


def horizon(t):
    k = clamp(t / 3)
    bg = sky("dusk", 24, t) + mountains(560, "#7a6a88", True, 9, 200) + sea(580, t, "#8a7a98", "#3a3a5a")
    fg = island(-200, 900, 650, 120, seed=3)
    for i in range(5):
        fg += warship(t, 1100 + i * 200, 600 + i * 6, 0.12, flip=True, seed=i, smoke=0.8).replace("<g ", f'<g opacity="{clamp(k*1.5 - i*0.15):.2f}" ', 1)
    return bg, fg


# ================================================================ part 3: Pickett lands
def harney_office(t, slam=False):
    bg = office(t, "harbour", "#4a4a5a")
    bg += g(map_scene(t, haro=1, rosa=1, labels=0, frame=False), 120, 120, 0.3)
    sw = max(0, math.sin(t * 6)) if slam else 0
    fg = man(t, HARNEY, 960, 1140, 1.3, face="angry" if slam else "neutral", look=(0.4 if not slam else 0, 0.1), la=(12, 30),
             ra=((60 + 40 * sw, 60) if slam else (12, 30)), mouth=0.4 * abs(math.sin(t * 6)) if slam else 0, blinkseed=2)
    fg += desk(880, "#5a3a22") + paper(700, 930, 260, 120, ("~",), "", 1, -6, tsize=20)
    if slam and sw > 0.9: fg += "".join(paper(1200 + k * 60, 880 - 60 * k, 140, 90, (), "", 1, k * 30, tsize=10) for k in range(2))
    return bg, fg


def march(t):
    bg = sky("day", 31, t) + mountains(540, "#9aaec0", True, 13, 220) + conifers(620, 200, "#3e5a46", 7) + ground(640, "#8a7a5a", "#a89a70", "rd")
    fg = ""
    for i in range(7):
        x = -300 + i * 300 + (t * 140) % 300
        kit = SOLDIER if i % 2 else SOLDIER2
        fg += man(t, kit, x, 1020 + (i % 2) * 18, 0.7, walk=t * 1.3 + i * 0.13, la=(20 * math.sin(t * 8 + i), 20), ra=(160, 10), look=(0.8, 0), blinkseed=i,
                  extra=R(70, -900, 10, 560, "#4a3a2a", 3) + R(73, -940, 4, 60, "#c8c8cc", 2))
    fg += R(1460 + (t * 140) % 300 - 300, 380, 10, 640, "#d8d0c0", 3) + flag("us", 1470 + (t * 140) % 300 - 300, 390, 180, 108, t)
    return bg, fg


def pickett_close(t, face="neutral", arms=False, sword=0.0):
    bg = bg_island_hill(t)
    bg += "".join(warship(t, 1300 + k * 300, 600, 0.14, flip=True, seed=k) for k in range(2))
    ra = (lerp(12, 170, ease(sword)), 10) if sword else ((50, 120) if arms else (12, 30))
    la = (50, 120) if arms else (12, 30)
    ex = ""
    if sword: ex = g(R(-6, -320, 12, 320, "#d8dce0", 4) + R(-30, -10, 60, 14, "#d8b048", 4), 0, 0, 1)
    fg = man(t, PICKETT, 960, 1210, 1.55, face=face, look=(0.2, 0), la=la, ra=ra, blinkseed=3)
    if sword: fg += g(ex, 960 + 280 * math.sin(math.radians(ra[0])) * 0.0 + 230, 330 - 60 * ease(sword), 1.1, rot=10)
    return bg, fg


def pickett_men(t):
    bg = bg_island_hill(t)
    bg += "".join(warship(t, 1200 + k * 260, 600 + k * 8, 0.16, flip=True, seed=k, ports_open=1, guns_out=1) for k in range(3))
    fg = ""
    for i in range(5):
        x = 260 + i * 220 + (i > 1) * 500
        if i == 2: continue
        fg += man(t, SOLDIER if i % 2 else SOLDIER2, x, 1060, 0.85, la=(60, 70), ra=(40, 80), look=(0.6, 0), face="angry", blinkseed=i)
        fg += rifle(x - 90, 660, -55, 0.75)
    fg += man(t, PICKETT, 960, 1160, 1.1, face="angry", look=(0.8, 0), la=(12, 30), ra=(140 + 10 * math.sin(t * 4), 10), mouth=0.4 * abs(math.sin(t * 6)), blinkseed=7)
    return bg, fg


def douglas_office(t, k=0.0, point=False):
    bg = office(t, "harbour", "#6a4a3a")
    if point:
        fg = man(t, DOUGLAS, 820, 1180, 1.45, face="angry", look=(0.9, -0.2), la=(12, 30), ra=(110, 0), mouth=0.5 * abs(math.sin(t * 6)), blinkseed=1)
        return bg, fg + desk(900)
    fg = man(t, DOUGLAS, 820, 1180, 1.45, face="angry" if k > 0.5 else "worried", look=(0, 0.6), la=(70, 80), ra=(70, 80), tilt=-4 * k, blinkseed=1)
    sq = 1 - 0.7 * seg(k, 0.6, 1.0)
    fg += paper(820, 830, 300 * sq, 300 * sq, ("~", "~"), "SAN JUAN", 1, 3 + 20 * seg(k, 0.6, 1.0), tsize=40)
    fg += tint("#c03020", 0.10 * k)
    fg += desk(900)
    return bg, fg


def marines_ready(t):
    bg = sky("day", 32, t) + mountains(560, "#9aaec0", True, 14, 200) + sea(560, t) + island(-200, 1100, 640, 160, seed=4)
    fg = R(-220, 860, 2360, 400, "#8a6a42", 6) + "".join(f'<line x1="{-220+k*120}" y1="860" x2="{-220+k*120}" y2="1300" stroke="#6a4e30" stroke-width="4"/>' for k in range(22))
    for i in range(6):
        x = 220 + i * 300
        fg += man(t, MARINE if i % 2 else MARINE2, x, 1080 + (i % 2) * 20, 0.8, la=(20, 30), ra=(160, 10), look=(-0.6, 0), face="neutral", blinkseed=i,
                  extra=R(70, -900, 10, 560, "#4a3a2a", 3) + R(73, -960, 4, 70, "#c8c8cc", 2))
    return bg, fg


def officers_warn(t):
    bg = sky("day", 33, t) + mountains(560, "#9aaec0", True, 15, 200) + sea(560, t) + island(-200, 1100, 640, 160, seed=4)
    fg = R(-220, 860, 2360, 400, "#8a6a42", 6) + R(-220, 700, 2360, 24, "#5a4030", 6) + "".join(R(-200 + k * 90, 720, 14, 150, "#5a4030", 4) for k in range(26))
    off = dict(HORNBY, hair="#3a2618", whiskers="tache", hat="bicorne")
    fg += man(t, off, 480, 1140, 1.15, face="worried", look=(0.8, 0), la=(12, 30), ra=(100 + 20 * math.sin(t * 4), 40), mouth=0.4 * abs(math.sin(t * 7)), blinkseed=1)
    fg += man(t, dict(off, hair="#6a4a2a", whiskers="beard"), 1450, 1140, 1.15, face="worried", look=(-0.8, 0), la=(12, 30), ra=(12, 30), blinkseed=2, flip=True)
    fg += man(t, HORNBY, 960, 1180, 1.3, face="worried", look=(-0.5, 0.2), la=(50, 120), ra=(50, 120), blinkseed=3)
    return bg, fg


# ================================================================ part 4: five warships
def tally(t, rows, side="us"):
    """parchment tally board: big numbers count up, with little icons."""
    o = R(-220, -220, 2360, 1520, "#3a2a1e", 0) + R(160, 80, 1600, 920, "#e9dcb8", 8, 6)
    o += flag(side, 230, 140, 220, 132, t)
    for i, (num, label, icon) in enumerate(rows):
        k = ease(clamp(t / 1.6 - i * 0.35))
        y = 330 + i * (560 / max(1, len(rows) - 1) if len(rows) > 2 else 300) + (50 if len(rows) == 2 else 0)
        val = int(round(num * k))
        o += T(620, y + 50, f"{val:,}" + ("+" if label.endswith("MEN") and side == "uk" and k >= 1 else ""), 150 if len(rows) > 2 else 190, "#b02020", "end", family=SERIF, extra=f'opacity="{clamp(k*3):.2f}"')
        o += T(680, y + 40, label, 80, "#3a2a1a", "start", family=SERIF, extra=f'opacity="{clamp(k*3):.2f}"')
        n = min(14, int(14 * k))
        for j in range(n):
            if icon == "gun": o += g(cannon(0, 0, 1, 0, 0, False, t), 1180 + j * 40, y + 30, 0.17)
            elif icon == "ship" and j < 5: o += g(warship(t, 0, 0, 1, seed=j, smoke=0), 1220 + j * 110, y + 30, 0.09)
            elif icon == "man": o += g(person(t, **(SOLDIER if side == "us" else MARINE), blinkseed=j), 1180 + j * 36, y + 50, 0.14)
    return o


def eye_split(t):
    a = man(t, SOLDIER2, 480, 2500, 4.0, face="angry", look=(0.9, 0), blinkseed=7)
    b = man(t, MARINE2, 1440, 2500, 4.0, face="angry", look=(-0.9, 0), blinkseed=8)
    bg1 = sky("day", 34, t)
    o = f'<clipPath id="lh"><rect x="-220" y="-220" width="1176" height="1520"/></clipPath><clipPath id="rh"><rect x="964" y="-220" width="1200" height="1520"/></clipPath>'
    o += f'<g clip-path="url(#lh)">{R(-220,-220,1200,1520,"#9ab0c0",0)}{a}</g><g clip-path="url(#rh)">{R(960,-220,1200,1520,"#a8b8c4",0)}{b}</g>'
    o += R(952, -220, 16, 1520, OL, 0)
    return o


def nervous(t):
    bg = bg_island_hill(t) + "".join(warship(t, 1200 + k * 260, 620, 0.16, flip=True, seed=k, ports_open=1, guns_out=1) for k in range(3))
    fg = man(t, SOLDIER, 760, 1300, 1.8, face="worried", look=(0.9, 0), la=(60, 70), ra=(50, 80), tilt=2 * math.sin(t * 9), blinkseed=5)
    fg += rifle(700, 830, -8, 1.6)
    ph = (t * 0.8) % 1
    fg += E(700, 330 + 160 * ph, 9, 14, "#bfe4f4", 3, f'opacity="{1-ph:.2f}"')
    return bg, fg


def sailor_watch(t):
    bg = sky("day", 35, t) + mountains(560, "#9aaec0", True, 16, 200) + sea(560, t) + island(-200, 1300, 660, 240, seed=6)
    bg += P("M200,480 Q420,440 640,480 L640,500 L200,500 Z", "#8a7a4a", 4) + "".join(tent(240 + k * 60, 470, 0.2) for k in range(6)) + flag("us", 430, 330, 60, 36, t, 150)
    fg = R(-220, 700, 2360, 24, "#5a4030", 6) + "".join(R(-200 + k * 90, 720, 14, 150, "#5a4030", 4) for k in range(26)) + R(-220, 860, 2360, 400, "#8a6a42", 6)
    fg += man(t, SAILOR, 1300, 1160, 1.2, la=(12, 30), ra=(110, 140), look=(-0.8, -0.2), flip=True, blinkseed=3,
              extra=g(R(0, -16, 220, 32, "#b89040", 5, 10) + R(200, -22, 40, 44, "#2a2a2e", 5, 6), 120, -470, 1, rot=-12))
    return bg, fg


def ganges(t):
    bg = sky("day", 36, t) + mountains(560, "#9aaec0", True, 17, 220) + sea(560, t) + island(-200, 900, 640, 140, seed=8)
    fg = warship(t, 2300 - t * 220, 880, 1.15, flip=True, name="HMS GANGES", seed=4)
    return bg, fg


def quote_card(t, text_lines, who):
    o = R(-220, -220, 2360, 1520, "#3a2a1e", 0) + R(220, 140, 1480, 800, "#e9dcb8", 8, 6)
    o += T(330, 360, "“", 260, "#b02020", family=SERIF)
    for i, ln in enumerate(text_lines):
        k = clamp(t * 1.8 - i * 0.5)
        o += T(960, 380 + i * 110, ln, 76, "#2a1a10", family=SERIF, extra=f'opacity="{k:.2f}"')
    o += T(1600, 380 + len(text_lines) * 110 + 50, who, 46, "#6a5032", "end", family=SERIF, extra=f'opacity="{clamp(t*1.8 - len(text_lines)*0.5):.2f}"')
    return o


def buchanan(t, mode="calm"):
    bg = office(t, "city", "#5a5a4a")
    if mode == "calm":
        fg = man(t, BUCHANAN, 960, 1150, 1.4, face="smile", look=(0.3, 0.4), la=(12, 30), ra=(60 + 10 * math.sin(t * 1.5), 100), blinkseed=1)
        fg += desk(880) + g(R(-40, -60, 80, 70, "#f4f0e6", 5, 8) + P("M40,-40 q30,0 30,20 q0,20 -30,20", "none", 6), 1180, 930, 1)
        fg += "".join(C(1180 + 10 * math.sin(t + k), 840 - k * 40 - (t * 30) % 40, 12, "#ffffff", 0, 'opacity="0.4"') for k in range(3))
    elif mode == "read":
        fg = man(t, BUCHANAN, 960, 1150, 1.4, face="worried", look=(0, 0.6), la=(70, 80), ra=(70, 80), blinkseed=1) + desk(880)
        fg += paper(960, 790, 360, 300, ("~", "~"), "SAN JUAN", 1, 2, tsize=40)
    else:
        k = seg(t, 0, 0.25)
        fg = man(t, BUCHANAN, 960, 1150 - 20 * k, 1.4, face="scared", mouth=0.7, look=(0, -0.2), la=(150 * k, 60), ra=(150 * k, 60), blinkseed=1) + desk(880)
        fg += g(R(-40, -60, 80, 70, "#f4f0e6", 5, 8), 1180 + 60 * k, 930 - 30 * k, 1, rot=80 * k)
        if k > 0.5: fg += E(1300, 900, 120 * k, 14, "#8a5a30", 0, 'opacity="0.7"')
    return bg, fg


def calendar(t):
    o = R(-220, -220, 2360, 1520, "#4a3a2e", 0)
    months = ["JULY", "AUGUST", "SEPTEMBER"]
    k = t / 1.4; i = min(int(k), 2); f = k - i
    o += R(660, 160, 600, 700, "#f4f0e6", 8, 10) + R(660, 160, 600, 140, "#b02020", 8, 10) + T(960, 260, "1859", 80, "#fff", family=SERIF)
    o += T(960, 520, months[i], 110, "#2a1a10", family=SERIF)
    o += "".join(C(760 + (j % 7) * 66, 640 + (j // 7) * 50, 12, "#c8bca8", 0) for j in range(28))
    if i < 2 and f > 0.6:
        ff = (f - 0.6) / 0.4
        o += g(R(-300, 0, 600, 560, "#f4f0e6", 6, 6) + T(0, 220, months[i], 110, "#2a1a10", family=SERIF), 960 + 300 * ff, 300 - 400 * ff * ff, 1, rot=40 * ff, op=1 - ff)
    return o


def scott_portrait(t):
    bg = office(t, "city", "#4a4a5a")
    fg = man(t, SCOTT, 960, 1220, 1.75, face="neutral", look=(0.2, 0), la=(12, 30), ra=(20, 40), blinkseed=3)
    return bg, fg


def steamer(t):
    bg = sky("day", 37, t) + sea(620, t)
    fg = warship(t, 600 + t * 120, 900, 0.9, ens="us", seed=2, smoke=1.2)
    return bg, fg


def scott_arrives(t):
    bg = sky("day", 38, t) + mountains(520, "#9aaec0", True, 18, 200) + sea(540, t) + island(-200, 900, 600, 120, seed=11)
    bg += warship(t, 1300, 640, 0.3, flip=True, ens="us", seed=6)
    bg += beach(720)
    fg = man(t, SCOTT, 500 + t * 120, 1100, 1.0, walk=t * 0.9, la=(12, 30), ra=(-10, 20), look=(0.8, 0), face="neutral", blinkseed=1)
    fg += man(t, SOLDIER, 1500, 1080, 0.85, la=(12, 30), ra=(150, 140), look=(-0.8, 0), face="neutral", blinkseed=2, flip=True)
    return bg, fg


# ================================================================ part 5: twelve years
def deal(t, shake=0.0):
    bg = office(t, "harbour", "#5a4a3a")
    a = 70 + 10 * math.sin(t * 10) * shake
    fg = man(t, SCOTT, 640, 1090, 1.15, la=(12, 30), ra=(a if shake else 12, 10 if shake else 30), look=(0.8, 0), face="smile", blinkseed=1)
    fg += man(t, DOUGLAS, 1280, 1090, 1.1, la=(12, 30), ra=(a if shake else 12, 10 if shake else 30), look=(-0.8, 0), face="smile", blinkseed=2, flip=True)
    fg += desk(860) + paper(960, 960, 440, 200, ("~",), "AGREEMENT", 1, 2, tsize=36)
    return bg, fg


def sail_away(t, marines=False, dusk=False):
    bg = sky("dusk" if dusk else "day", 41, t) + mountains(560, "#9aaec0" if not dusk else "#8a7a98", True, 19, 200) + sea(560, t)
    bg += island(-200, 800, 640, 160, seed=13)
    fg = ""
    for k in range(1 if marines else 3):
        fg += warship(t, 1100 + k * 300 + t * 90, 760 + k * 40, 0.34 + 0.05 * k, seed=k)
    if marines:
        fg += rowboat(t, 600 + t * 110, 900, 1.0, [MARINE, MARINE2, MARINE])
        fg += man(t, SOLDIER, 220, 1160, 0.9, la=(12, 30), ra=(160 + 15 * math.sin(t * 6), 20), look=(0.8, -0.2), face="smile", blinkseed=3)
    return bg, fg


def hundred_card(t):
    o = R(-220, -220, 2360, 1520, "#3a2a1e", 0) + R(160, 80, 1600, 920, "#e9dcb8", 8, 6) + R(952, 120, 16, 840, "#8a7050", 0)
    for i, (side, kit) in enumerate((("us", SOLDIER), ("uk", MARINE))):
        x = 560 + i * 800; k = ease(clamp(t / 1.2 - i * 0.3))
        o += flag(side, x - 160, 160, 320, 192, t, 0, i)
        o += T(x, 560, "~100", 150, "#b02020", family=SERIF, extra=f'opacity="{k:.2f}"') + T(x, 650, "MEN", 70, "#3a2a1a", family=SERIF, extra=f'opacity="{k:.2f}"')
        o += "".join(g(person(t, **kit, blinkseed=j), x - 250 + j * 100, 920, 0.2, op=k) for j in range(6))
    return o


def harney_sad(t):
    bg = office(t, "harbour", "#4a4a5a")
    k = seg(t, 1.8, 3.6)
    if t < 1.8:
        fg = man(t, HARNEY, 960, 1140, 1.3, face="worried", look=(0, 0.6), la=(70, 80), ra=(70, 80), blinkseed=2) + desk(880)
        fg += paper(960, 800, 320, 300, ("~", "~"), "REPRIMAND", 1, 2, tsize=34, seal=True)
    else:
        fg = man(t, HARNEY, 960 + 900 * k, 1120, 1.2, walk=t * 1.0, face="worried", look=(0.8, 0.3), la=(12, 30), ra=(-5, 10), blinkseed=2)
        fg += g(R(-70, -60, 140, 110, "#5a3a22", 6, 12) + R(-30, -84, 60, 30, "none", 6, 10), 960 + 900 * k + 120, 700, 1.0)
    return bg, fg


def wood_building(x, y, s, col="#e8e0cc", roof="#6a4a3a", w=400, h=220, t=0):
    o = R(-w / 2, -h, w, h, col, 6) + "".join(f'<line x1="{-w/2}" y1="{-h + k*20}" x2="{w/2}" y2="{-h+k*20}" stroke="#000" stroke-opacity="0.08" stroke-width="3"/>' for k in range(1, int(h / 20)))
    o += P(f"M{-w/2-30},{-h} L0,{-h-140} L{w/2+30},{-h} Z", roof, 7)
    o += R(-30, -130, 60, 130, "#4a3424", 5) + R(-w / 2 + 40, -h + 50, 70, 70, "#3a4a5a", 5) + R(w / 2 - 110, -h + 50, 70, 70, "#3a4a5a", 5)
    return g(o, x, y, s)


def blockhouse(x, y, s):
    o = "".join(R(-120, -40 - k * 36, 240, 38, "#e8e0cc" if k % 2 else "#dcd4c0", 5, 6) for k in range(4))
    up = "".join(R(-130, -40 - k * 36, 260, 38, "#e8e0cc" if k % 2 else "#dcd4c0", 5, 6) for k in range(4))
    o += g(up, 0, -150, 1, rot=0) + P("M-170,-330 L0,-440 L170,-330 Z", "#6a5a4a", 7)
    o += "".join(R(-90 + k * 60, -260, 18, 30, "#2a2830", 3) for k in range(4))
    return g(o, x, y, s)


def american_camp(t):
    bg = sky("day", 42, t) + sea(540, t) + mountains(540, "#9aaec0", True, 20, 160)
    bg += meadow(600, t, 10, "#b8b070", "#d0c890")
    bg += wood_building(500, 780, 0.7, t=t) + wood_building(900, 800, 0.6, "#d8ccb0", t=t) + wood_building(1300, 770, 0.55, t=t)
    fg = R(1580, 300, 14, 560, "#e0d8c8", 4) + flag("us", 1594, 310, 200, 120, t)
    fg += man(t, SOLDIER, 1100 + 120 * math.sin(t * 0.4), 1060, 0.6, walk=t, la=(12, 30), ra=(160, 10), look=(0.6, 0), blinkseed=1, extra=R(70, -900, 10, 560, "#4a3a2a", 3))
    return bg, fg


def english_camp(t, garden=False, drill=True):
    bg = sky("day", 43, t) + conifers(560, 300, "#3e5a46", 9) + R(-220, 600, 2400, 60, "#6a9ab8", 0)
    bg += meadow(640, t, 11, "#8aa860", "#a8b878")
    bg += wood_building(420, 820, 0.7, t=t) + wood_building(1520, 820, 0.7, t=t) + blockhouse(960, 800, 0.8)
    fg = R(1200, 140, 14, 720, "#e0d8c8", 4) + flag("uk", 1214, 150, 220, 132, t)
    if garden:
        for k in range(30):
            x = 160 + (k % 15) * 110; y = 960 + (k // 15) * 90
            fg += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-40}" stroke="#3a6a2a" stroke-width="6"/>' + C(x, y - 50 + 3 * math.sin(t * 2 + k), 18, ("#e84a5a", "#f0c040", "#e88ad0", "#ffffff")[k % 4], 4)
    elif drill:
        for i in range(5):
            fg += man(t, MARINE if i % 2 else MARINE2, 500 + i * 220, 1040, 0.55, walk=t * 1.2 if (t % 4) < 2 else None, la=(12, 30), ra=(160, 10), look=(0.6, 0), blinkseed=i,
                      extra=R(70, -900, 10, 560, "#4a3a2a", 3))
    return bg, fg


def gardener(t):
    bg, fg0 = english_camp(t, garden=True)
    tilt = seg(t, 0.5, 1.0) * 30
    can = g(R(-60, -50, 120, 90, "#8a9098", 6, 10) + P("M60,-30 L150,-90 L160,-76 L70,-14 Z", "#8a9098", 5), 0, 0, 1, rot=tilt)
    fg = fg0 + man(t, MARINE, 700, 1180, 1.0, la=(12, 30), ra=(70, 40), look=(0.6, 0.6), face="smile", blinkseed=4) + g(can, 860, 820, 1)
    if tilt > 10: fg += "".join(C(1010 + 20 * k, 760 + ((t * 300 + k * 37) % 160), 5, "#9ad0f0", 0) for k in range(6))
    return bg, fg


def years(t):
    o = R(-220, -220, 2360, 1520, "#4a3a2e", 0)
    y = 1860 + min(12, int(t * 7.5))
    o += R(660, 160, 600, 700, "#f4f0e6", 8, 10) + R(660, 160, 600, 140, "#b02020", 8, 10) + T(960, 250, "SAN JUAN", 60, "#fff", family=SERIF)
    o += T(960, 640, str(y), 220, "#2a1a10", family=SERIF)
    return o


def handshake(t):
    bg = english_camp(t, drill=False)[0]
    a = 70 + 10 * math.sin(t * 10)
    fg = man(t, SOLDIER2, 700, 1200, 1.3, la=(12, 30), ra=(a, 10), look=(0.8, 0), face="smile", blinkseed=1)
    fg += man(t, MARINE2, 1220, 1200, 1.3, la=(12, 30), ra=(a, 10), look=(-0.8, 0), face="smile", blinkseed=2, flip=True)
    return bg, fg


def toast(t):
    bg = office(t, "harbour", "#5a3a2a", lamp=True)
    clink = seg(t, 0.4, 0.8) - seg(t, 1.0, 1.4)
    glass = R(-24, -50, 48, 60, "#e8d8a0", 4, 6) + R(-20, -20, 40, 26, "#c88a30", 0)
    cig = R(0, -6, 80, 12, "#f0ece0", 3) + C(80, 0, 7, "#e05030", 0)
    us_off = dict(PICKETT, hat=None); uk_off = dict(MARINE2, hat=None, top="#a8262a")
    fg = man(t, us_off, 620, 1150, 1.3, la=(12, 30), ra=(90 + 30 * clink, 60), look=(0.8, -0.2), face="smile", blinkseed=1)
    fg += man(t, uk_off, 1300, 1150, 1.3, la=(12, 30), ra=(90 + 30 * clink, 60), look=(-0.8, -0.2), face="smile", blinkseed=2, flip=True)
    fg += g(glass, 860 + 60 * clink, 560 - 30 * clink, 1.2) + g(glass, 1060 - 60 * clink, 560 - 30 * clink, 1.2)
    fg += g(cig, 1200, 640, 1.0) + "".join(C(1290 + 20 * math.sin(t + k), 600 - k * 50 - (t * 40) % 50, 14 + k * 6, "#e8e4dc", 0, f'opacity="{0.35 - k*0.05:.2f}"') for k in range(5))
    fg += desk(900)
    return bg, fg


def race(t):
    bg = sky("day", 44, t) + conifers(560, 260, "#3e5a46", 10) + meadow(620, t, 12, "#9ab468", "#b8c080")
    bg += "".join(man(t, (SOLDIER, MARINE, SETTLER_W, MARINE2, SOLDIER2)[k % 5], 120 + k * 160, 760, 0.35, la=(160, 30), ra=(160 + 15 * math.sin(t * 8 + k), 30), face="smile", look=(0, 0), blinkseed=k) for k in range(12))
    fg = R(1660, 700, 14, 400, "#e0d8c8", 4) + R(1660, 700, 14, 400, "#e0d8c8", 4) + P("M1666,820 L2000,820", "none", 4, 'stroke="#f4f0e6"')
    fg += man(t, SOLDIER, 400 + t * 260, 1100, 0.8, walk=t * 3, la=(60 + 50 * math.sin(t * 19), 60), ra=(60 - 50 * math.sin(t * 19), 60), face="smile", look=(0.8, 0), blinkseed=1)
    fg += man(t, MARINE, 300 + t * 275, 1160, 0.82, walk=t * 3 + 0.5, la=(60 - 50 * math.sin(t * 19), 60), ra=(60 + 50 * math.sin(t * 19), 60), face="smile", look=(0.8, 0), blinkseed=2)
    return bg, fg


def picnic(t):
    bg = sky("day", 45, t) + sea(560, t) + mountains(560, "#9aaec0", True, 21, 180) + meadow(640, t, 13, "#9ab468", "#b8c080")
    fg = P("M400,1000 L1500,1000 L1640,1180 L260,1180 Z", "#e8e0d0", 6) + "".join(f'<line x1="{400+k*110 - (k*14)}" y1="1000" x2="{260 + k*138}" y2="1180" stroke="#c84040" stroke-width="10"/>' for k in range(11))
    fg += man(t, SOLDIER2, 640, 1060, 0.95, sit=True, la=(80, 60), ra=(20, 30), face="smile", mouth=0.3 * abs(math.sin(t * 5)), look=(0.6, 0), blinkseed=1)
    fg += man(t, MARINE, 1280, 1060, 0.95, sit=True, la=(20, 30), ra=(80 + 20 * math.sin(t * 3), 60), face="smile", look=(-0.6, 0), blinkseed=2, flip=True)
    fg += R(900, 980, 120, 70, "#a87a4a", 5, 10) + "".join(E(820 + k * 90, 1100, 34, 18, "#d8a04a", 4) for k in range(4))
    return bg, fg


def civil_war(t):
    bg = sky("dusk", 46, t) + tint("#6a2020", 0.25) + ground(660, "#4a4030", "#6a5a40", "cw")
    fg = ""
    for i in range(8):
        x = 100 + i * 230 + 30 * math.sin(t * 0.7 + i)
        fg += g(person(t, top="#2a2a30", legs="#2a2a30", hat="kepi", hat_col="#2a2a30", walk=t * 1.0 + i * 0.2, blinkseed=i, la=(20, 20), ra=(160, 10)), x, 930 + (i % 2) * 40, 0.55, op=0.95)
    fg += "".join(C(200 + k * 260 + 40 * math.sin(t + k), 640 - (t * 20 + k * 30) % 140, 90 + k % 3 * 30, "#c8b8a8", 0, 'opacity="0.35"') for k in range(7))
    fg = fg.replace('fill="#f1c7a0"', 'fill="#2a2a30"')
    return bg, fg


def pickett_leaves(t):
    bg = sky("dusk", 47, t) + mountains(560, "#8a7a98", True, 22, 200) + sea(580, t, "#c8a090", "#4a4a6a") + island(-200, 1100, 660, 180, seed=14)
    fg = rowboat(t, 900 + t * 80, 900, 1.6, [dict(PICKETT, face="worried"), SOLDIER])
    return bg, fg


def gettysburg(t):
    bg = sky("dusk", 48, t) + P("M-220,560 Q600,500 1100,540 T2140,520 L2140,700 L-220,700 Z", "#4a4038", 0)
    bg += "".join(C(400 + k * 300, 540, 60 + 20 * math.sin(t + k), "#d8c8b8", 0, 'opacity="0.4"') for k in range(5))
    bg += ground(640, "#6a5a3a", "#8a7a50", "gb")
    fg = ""
    for row in range(1):
        for i in range(8):
            x = -100 + i * 280 + row * 100 + t * 40
            fg += g(person(t, top="#3a3a3a", legs="#3a3a3a", hat="kepi", hat_col="#3a3a3a", back=True, walk=t * 0.9 + i * 0.1, blinkseed=i, la=(12, 20), ra=(150, 20)), x, 1000 + row * 120 - 200 * 0, 0.5 + row * 0.15, op=0.9)
    fg = fg.replace('fill="#f1c7a0"', 'fill="#2a2a2a"')
    fg += "".join(C(100 + k * 320 + 30 * math.sin(t * 0.5 + k), 860 - (t * 15) % 60, 140, "#bdb0a0", 0, 'opacity="0.3"') for k in range(4))
    return bg, fg


def fishing(t):
    bg = sky("dusk", 49, t) + mountains(560, "#8a7a98", True, 23, 200) + sea(560, t, "#e8b090", "#5a6a8a")
    bg += glow(960, 560, 300, "#ffd080", 0.6)
    fg = R(-220, 900, 1500, 40, "#6a4a32", 6) + "".join(R(-200 + k * 160, 940, 18, 300, "#5a3a22", 4) for k in range(9))
    bob = 6 * math.sin(t * 2)
    fg += man(t, SOLDIER, 500, 910, 0.9, sit=True, la=(12, 30), ra=(70, 40), face="smile", look=(0.8, 0.2), blinkseed=1)
    fg += man(t, MARINE, 820, 910, 0.9, sit=True, la=(12, 30), ra=(70, 40), face="smile", look=(0.8, 0.2), blinkseed=2)
    for x in (560, 880):
        fg += P(f"M{x+60},700 L{x+320},520", "none", 6, 'stroke="#6a4a2a"') + f'<path d="M{x+320},520 Q{x+380},700 {x+400},{1020+bob:.0f}" stroke="#f4f0e6" stroke-width="2" fill="none"/>' + C(x + 400, 1020 + bob, 10, "#e04040", 3)
    return bg, fg


def geneva(t):
    bg = office(t, "lake", "#5a4a5a")
    fg = ""
    for i, kit in enumerate((JUDGE2, JUDGE, dict(JUDGE2, hair="#d8d2c6", whiskers="beard"))):
        fg += man(t, kit, 520 + i * 440, 1110, 1.05, la=(60, 80), ra=(60, 80), face="neutral", look=(0, 0.6 if (int(t * 1.5) + i) % 2 else 0), blinkseed=i)
    fg += desk(850, "#4a2e1e") + "".join(paper(520 + i * 440, 920, 240, 140, ("~",), "", 1, -4 + i * 4, tsize=20) for i in range(3))
    fg += "".join(paper(1700 + k * 8, 960 - k * 18, 200, 120, (), "", 1, 0, tsize=10) for k in range(8))
    return bg, fg


def award_stamp(t):
    o = R(-220, -220, 2360, 1520, "#4a2e1e", 0)
    o += paper(960, 560, 900, 820, ("The boundary shall run", "through the Haro Channel.", "~", "~"), "AWARD", 1, -1, tsize=74)
    k = seg(t, 0.6, 0.9)
    stp = R(-150, 220, 300, 120, "#7a5a3a", 6, 10) + R(-40, 0, 80, 220, "#6a4a2a", 6, 14)
    if t < 0.9:
        o += g(stp, 1180, 560 - 400 * (1 - k), 1)
    else:
        o += g(R(-170, -60, 340, 120, "none", 10, 14, 'stroke="#b02020"') + T(0, 30, "21 OCT 1872", 56, "#b02020", family=SERIF), 1180, 820, 1, rot=-8, op=0.9)
        o += g(stp, 1180, 160 - 200 * seg(t, 0.95, 1.4), 1)
    return o


def stump(t, close=False):
    bg = english_camp(t, drill=False)[0].replace(flag("uk", 1214, 150, 220, 132, t), "")
    bg = bg.replace('<rect x="1200.0" y="140.0" width="14.0" height="720.0"', '<rect x="1200.0" y="840.0" width="14.0" height="20.0"')
    fg = R(1170, 820, 76, 70, "#d8d0c0", 5) + E(1208, 822, 38, 12, "#c8b890", 4) + "".join(R(1080 + k * 50, 880 + (k % 2) * 10, 24, 10, "#e8dcc0", 3) for k in range(5))
    if close:
        fg += man(t, SOLDIER, 700, 1200, 1.3, face="worried", look=(0.8, 0.8), la=(60, 100), ra=(160, 140), tilt=10, blinkseed=1)
        fg += man(t, SOLDIER2, 1600, 1200, 1.3, face="scared", look=(-0.8, 0.8), la=(50, 120), ra=(50, 120), blinkseed=2)
    else:
        for i, kit in enumerate((SOLDIER2, SOLDIER, SOLDIER2)):
            fg += man(t, kit, 200 + i * 160 + t * 120, 1060 + i * 10, 0.75, walk=t * 1.1 + i * 0.3, la=(70, 80) if i == 0 else (12, 30), ra=(70, 80) if i == 0 else (12, 30), look=(0.8, 0), face="neutral", blinkseed=i)
        fg += g(R(-70, -40, 140, 70, "#f4f0e6", 5) + R(-70, -40, 60, 40, "#24306a", 0), 290 + t * 120, 760, 0.75)
    return bg, fg


def tourists(t, hill=False):
    bg = english_camp(t, garden=True)[0] if not hill else (sky("day", 50, t) + sea(560, t) + mountains(560, "#9aaec0", True, 24, 200))
    if hill:
        bg += P("M-220,1300 L-220,760 Q700,640 1500,700 Q1900,740 2140,780 L2140,1300 Z", "#b8b070", 7) + tufts(760, 1000, "#8a8a50", 5, 20, t)
        bg += R(1300, 560, 10, 160, "#e0d8c8", 3) + flag("us", 1310, 560, 90, 54, t)
    fg = english_camp(t, garden=True)[1] if not hill else ""
    fg += man(t, TOURIST, 700 + 40 * t, 1180, 1.1, walk=t * 0.8, la=(12, 30), ra=(110, 140), face="smile", look=(0.6, -0.2), blinkseed=1,
              extra=R(110, -560, 60, 100, "#2a2a30", 4, 8))
    fg += man(t, TOURIST2, 1350, 1200, 1.1, la=(160, 20), ra=(12, 30), face="smile", look=(-0.6, 0), blinkseed=2)
    return bg, fg


def grave(t, close=False):
    bg = sky("dusk", 51, t) + mountains(560, "#8a7a98", True, 25, 220) + conifers(620, 220, "#3a4250", 3) + ground(660, "#6a7a4a", "#8a8a60", "gv")
    bg += cabin(1500, 760, 0.6, 1, t)
    fg = potato_rows(880, t, 100, 1820, 3)
    s = 1.6 if close else 1.0
    mk = R(-70, -220, 140, 220, "#d8c8a8", 6, 50) + T(0, -110, "PIG", 44, "#3a2a1a", family=SERIF) + T(0, -60, "1859", 30, "#3a2a1a", family=SERIF)
    mk += "".join(C(-50 + k * 50, -6, 16, ("#e84a5a", "#f0c040", "#ffffff")[k], 4) for k in range(3))
    fg += g(mk, 960, 900 if not close else 860, s * 1.3)
    fg += g(P("M-24,0 Q-12,-20 0,0 Q12,-20 24,0", "#f0c040", 4), 1100 + 80 * math.sin(t * 0.8), 700 + 30 * math.sin(t * 2.3), 1)
    return bg, fg


def landing_marines(t):
    bg = sky("day", 52, t) + conifers(560, 300, "#3e5a46", 9) + sea(600, t) + beach(820)
    bg += warship(t, 1500, 680, 0.3, flip=True, seed=2)
    fg = rowboat(t, -200 + t * 220, 900, 1.0, [MARINE, MARINE2, MARINE, MARINE2])
    for i in range(2):
        wk = clamp(t / 3 - 0.3 - i * 0.15)
        if wk > 0: fg += man(t, MARINE if i else MARINE2, 900 + i * 260 + 200 * wk, 1060, 0.7, walk=t * 1.1 + i, la=(20, 30), ra=(150, 20), look=(0.8, 0), blinkseed=i)
    return bg, fg
