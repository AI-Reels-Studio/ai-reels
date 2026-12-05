from anim import *


def wall(col="#2a2d48", stripe="#262942", top=0, bottom=880):
    o = f'<rect x="-100" y="{top}" width="{W+200}" height="{bottom-top}" fill="{col}"/>'
    for i in range(-100, W + 100, 96):
        o += f'<rect x="{i}" y="{top}" width="36" height="{bottom-top}" fill="{stripe}"/>'
    for k in range(9):  # faint wear / texture blotches
        o += f'<ellipse cx="{(k*331)%W}" cy="{top+(k*197)%max(1,bottom-top)}" rx="{120+k*20}" ry="{60+k*9}" fill="#000" opacity="0.05"/>'
    o += (f'<linearGradient id="wsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.45"/>'
          f'<stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></linearGradient>'
          f'<rect x="-100" y="{top}" width="{W+200}" height="{bottom-top}" fill="url(#wsh)"/>')
    return o


def floor(top=880, col="#3a2a2a", line="#2c1f20"):
    o = f'<rect x="-100" y="{top}" width="{W+200}" height="{H-top+200}" fill="{col}"/>'
    for i in range(7):  # perspective boards: gaps widen toward the viewer
        y = top + 18 + (i ** 1.5) * 26
        o += f'<line x1="-100" y1="{y:.0f}" x2="{W+100}" y2="{y:.0f}" stroke="{line}" stroke-width="{3+i*0.8:.1f}"/>'
    for k in range(14):
        x = (k * 263) % W; y = top + 20 + (k * 89) % 160
        o += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+40}" stroke="{line}" stroke-width="3" opacity="0.6"/>'
    o += (f'<linearGradient id="fsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.35"/>'
          f'<stop offset="0.35" stop-color="#000" stop-opacity="0"/></linearGradient><rect x="-100" y="{top}" width="{W+200}" height="{H-top+200}" fill="url(#fsh)"/>')
    return o + R(-110, top - 26, W + 220, 30, "#4a3b3d", 6)


def couch(x, y, w=620, col="#4b3b6b", seat="#5a4a7c"):
    o = R(x, y - 170, w, 190, col, SW, 30) + R(x + 30, y - 10, w - 60, 90, seat, SW, 20)
    o += R(x - 40, y - 80, 90, 180, col, SW, 30) + R(x + w - 50, y - 80, 90, 180, col, SW, 30)
    return o


def lamp(x, y, on=1.0):
    o = glow(x, y - 30, 380, "#ffb35c", 0.55 * on) if on > 0 else ""
    o += R(x - 8, y, 16, 300, "#3b2a22", 5) + P(f"M{x-70},{y+20} L{x-45},{y-80} L{x+45},{y-80} L{x+70},{y+20} Z", "#f2b25e" if on > 0.5 else "#6b5a40")
    return o + R(x - 50, y + 295, 100, 20, "#3b2a22", 5, 6)


def night_sky(x, y, w, h, moon=True):
    o = R(x, y, w, h, "#0d1633", 0)
    for i in range(16):
        o += f'<circle cx="{x + (i*137) % w}" cy="{y + (i*89) % (h*0.5)}" r="2.5" fill="#cfd8ff" opacity="0.7"/>'
    if moon:
        o += glow(x + w * 0.75, y + h * 0.2, w * 0.25, "#bcd3ff", 0.5) + C(x + w * 0.75, y + h * 0.2, min(w, h) * 0.07, "#e9efff", 4)
    return o


def window(x, y, w, h, inside, curtains=True, sway=0.0):
    o = f'<clipPath id="wc{int(x)}{int(y)}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#wc{int(x)}{int(y)})">{inside}</g>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#e8e0d0" stroke-width="20"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="{SW}"/>'
    o += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#e8e0d0" stroke-width="12"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#e8e0d0" stroke-width="12"/>'
    o += R(x - 26, y + h + 6, w + 52, 24, "#e8e0d0", 6)
    if curtains:
        s = sway
        o += P(f"M{x-70},{y-40} L{x+50},{y-40} Q{x+15+s},{y+h*0.5} {x+40+s*1.6},{y+h+50} L{x-70},{y+h+50} Z", "#6b2433")
        o += P(f"M{x+w+70},{y-40} L{x+w-50},{y-40} Q{x+w-15+s},{y+h*0.5} {x+w-40+s*1.6},{y+h+50} L{x+w+70},{y+h+50} Z", "#6b2433")
        o += R(x - 100, y - 58, w + 200, 22, "#3b2a22", 6, 10)
    return o


def tv(x, y, w=300, h=190, t=0, on=True, col="#6fa8ff"):
    o = R(x - 20, y + h, w + 40, 26, "#2a2020", SW) + R(x, y, w, h, "#111", SW, 8)
    if on:
        f = 0.75 + 0.25 * flick(t, 3, 0.4)
        o += f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="{col}" opacity="{f:.2f}"/>'
        o += glow(x + w / 2, y + h / 2, w * 1.4, col, 0.25 * f)
    return o


# ------------------------------------------------------------------ parrot
def parrot(t, talk=0.0, tilt=0.0, flap=0.0, bob=True, look=0.0, eye_glow=False):
    """grey parrot ~260 tall; origin = feet on perch"""
    by = -osc(t, 1.1, 4) if bob else 0
    o = P(f"M-20,-30 L-10,40 L0,70 L10,40 L20,-30 Z", "#c0262a")  # red tail
    o += E(0, -110 + by, 62, 95, "#8d9399")                               # body
    # wing
    wa = -flap * 50
    o += f'<g transform="rotate({wa:.1f} -40 {-160+by:.1f})">' + P(f"M-40,{-160+by} Q-90,{-90+by} -50,{-20+by} Q-20,{-80+by} -40,{-160+by} Z", "#767c83") + '</g>'
    o += P("M-30,0 l-6,14 M30,0 l6,14", "none", 8, 'stroke="#3a3a3a"')
    # head
    hx, hy = 0, -205 + by
    head = C(hx, hy, 55, "#9aa0a6")
    head += E(hx + 14, hy + 4, 30, 34, "#f2f2f2", 4)                     # white face patch
    ex = hx + 16 + look * 6
    head += C(ex, hy - 4, 11, "#111", 0) + C(ex + 3, hy - 8, 3.5, "#fff", 0)
    if eye_glow: head += C(ex + 1, hy - 4, 4, "#ffde59", 0)
    jaw = 6 + 16 * clamp(talk)
    head += P(f"M{hx+38},{hy-4} Q{hx+80},{hy+2} {hx+60},{hy+38} Q{hx+52},{hy+18} {hx+36},{hy+16} Z", "#222")   # upper beak
    head += f'<g transform="rotate({jaw:.1f} {hx+40} {hy+18})">' + P(f"M{hx+38},{hy+18} Q{hx+58},{hy+24} {hx+54},{hy+40} Q{hx+44},{hy+34} {hx+36},{hy+28} Z", "#333") + '</g>'
    o += f'<g transform="rotate({tilt:.1f} 0 {-150+by:.1f})">{head}</g>'
    return o


def cage(x, y, t, inner="", s=1.0, cover=False):
    """bird cage on a stand; inner drawn at perch (local 0,0 -> perch centre)"""
    o = R(x - 12, y, 24, 420, "#3a3030", 5) + E(x, y + 420, 110, 18, "#3a3030", 5)
    w, h = 300 * s, 420 * s
    top = y - h
    o += E(x, y, w / 2 + 12, 22, "#b8954a", 5)
    o += g(inner, x - 10 * s, y - 70 * s, 0.9 * s)
    o += R(x - w / 2 + 30, y - 70 * s, w - 60, 10, "#7a5a3a", 4)
    for i in range(11):
        bx = x - w / 2 + i * w / 10
        o += f'<path d="M{bx:.1f},{y} L{bx:.1f},{top+90*s:.1f} Q{x:.1f},{top-40*s:.1f} {x:.1f},{top-10*s:.1f}" stroke="#c9a55a" stroke-width="5" fill="none"/>'
    o += P(f"M{x-w/2},{top+90*s} Q{x},{top-90*s} {x+w/2},{top+90*s}", "none", 8, 'stroke="#b8954a"') + C(x, top - 20 * s, 16, "#b8954a", 4)
    if cover:
        o += P(f"M{x-w/2-30},{y+20} L{x-w/2-20},{top+80*s} Q{x},{top-110*s} {x+w/2+20},{top+80*s} L{x+w/2+30},{y+20} Z", "#4a2a3a")
    return o


def shadow_man(t, x, y, s=1.0, emerge=1.0, tilt=0.0):
    """tall silhouette in a doorway; emerge 0..1 fades it in; eyes glint"""
    o = P("M-70,0 L-60,-560 Q-90,-640 -70,-700 L70,-700 Q90,-640 60,-560 L70,0 Z", "#050507", 0)
    o += f'<g transform="rotate({tilt:.1f} 0 -700)">' + E(0, -770, 55, 72, "#050507", 0)
    o += E(-20, -780, 9, 4, "#e8e8e8", 0, f'opacity="{0.4+0.6*emerge:.2f}"') + E(20, -780, 9, 4, "#e8e8e8", 0, f'opacity="{0.4+0.6*emerge:.2f}"') + '</g>'
    return g(o, x, y, s, op=clamp(emerge))


def phone_ui(x, y, w, h, title, sub="", col="#1f8a4c", t=0):
    o = R(x, y, w, h, "#15151b", 9, 50) + R(x + 24, y + 50, w - 48, h - 100, "#1c2230", 0, 24)
    o += T(x + w / 2, y + 170, title, 52) + T(x + w / 2, y + 230, sub, 34, "#9aa4b8", weight=400)
    o += C(x + w / 2, y + h * 0.42, 70, "#6a7a90", 5) + T(x + w / 2, y + h * 0.42 + 24, title[0], 70)
    pulse = 1 + 0.08 * osc(t, 1.2)
    o += C(x + w / 2, y + h - 170, 52 * pulse, col, 5)
    return o
