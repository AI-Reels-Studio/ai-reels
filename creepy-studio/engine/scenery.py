"""Depth + texture helpers that make flat backgrounds read like painted animation backgrounds."""
from anim import *


def mix(a, b, k):
    a = a.lstrip("#"); b = b.lstrip("#")
    return "#" + "".join(f"{int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k):02x}" for i in (0, 2, 4))


def vgrad(id_, stops, x=-200, y=-200, w=W + 400, h=H + 400):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{id_})"/>'


def pine(x, base, hh, w_, steps=4):
    """one stepped pine silhouette as a subpath"""
    pts = [(x - w_ / 2, base)]
    for j in range(steps, 0, -1):
        f = j / steps; yy = base - hh * (1 - f) - hh * 0.06
        pts += [(x - w_ / 2 * f, yy + hh * 0.04), (x - w_ / 2 * f * 0.45, yy - hh / steps * 0.55)]
    pts += [(x, base - hh)]
    for j in range(1, steps + 1):
        f = j / steps; yy = base - hh * (1 - f) - hh * 0.06
        pts += [(x + w_ / 2 * f * 0.45, yy - hh / steps * 0.55), (x + w_ / 2 * f, yy + hh * 0.04)]
    pts += [(x + w_ / 2, base)]
    return "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + " Z "


def conifer_line(base, height, col, seed=0, n=22, jag=1.0):
    """band of pine silhouettes standing on y=base (no outline: distant layer)."""
    d = f"M-220,{base} L{W+220},{base} L{W+220},{base+500} L-220,{base+500} Z "
    step = (W + 440) / n
    for k in range(n + 1):
        r1 = (math.sin(k * 2.17 + seed * 1.7) + 1) / 2; r2 = (math.sin(k * 1.31 + seed * 3.1) + 1) / 2
        x = -220 + k * step + (r2 - 0.5) * step * 0.6
        d += pine(x, base + 6, height * (0.6 + 0.4 * r1), step * (1.1 + 0.4 * r2))
    return f'<path d="{d}" fill="{col}"/>'


def clouds(col, op=0.25, y=160, seed=0, t=0):
    o = ""
    for k in range(5):
        cx = ((k * 470 + seed * 90 + t * 6) % 2600) - 300; cy = y + (k * 53) % 140
        o += f'<ellipse cx="{cx:.0f}" cy="{cy}" rx="{260 + k*30}" ry="{26 + k%3*8}" fill="{col}" opacity="{op}"/>'
    return o


def ground(top, near, far, id_="gr", x=-200, w=W + 400, h=900):
    return vgrad(id_, [(0, far), (1, near)], x, top, w, h)


def tufts(y0, y1, col, seed=0, n=26, t=0):
    o = ""
    for k in range(n):
        x = (k * 397 + seed * 131) % (W + 200) - 100
        y = y0 + ((k * 211 + seed * 17) % 1000) / 1000 * (y1 - y0)
        s = 0.6 + (y - y0) / max(1, y1 - y0) * 0.9
        sw = osc(t, 0.5, 3, k)
        o += f'<path d="M{x-14*s:.0f},{y:.0f} L{x-8*s+sw:.0f},{y-26*s:.0f} L{x-2*s:.0f},{y-6*s:.0f} L{x+4*s+sw:.0f},{y-34*s:.0f} L{x+8*s:.0f},{y-6*s:.0f} L{x+16*s+sw:.0f},{y-22*s:.0f} L{x+18*s:.0f},{y:.0f} Z" fill="{col}"/>'
    return o


def rocks(y0, y1, col, seed=0, n=8):
    o = ""
    for k in range(n):
        x = (k * 613 + seed * 71) % (W + 200) - 100
        y = y0 + ((k * 389 + seed * 13) % 1000) / 1000 * (y1 - y0); s = 0.5 + (y - y0) / max(1, y1 - y0)
        o += E(x, y, 30 * s, 14 * s, col, 4) + E(x - 6 * s, y - 4 * s, 14 * s, 5 * s, "#ffffff", 0, 'opacity="0.12" stroke="none"')
    return o


def fg_frame(col="#07060a", t=0, side="both", leaves=True):
    """dark out-of-focus foreground framing at the frame edges = instant depth."""
    o = ""
    if side in ("both", "left"):
        o += f'<path d="M-200,-200 L60,-200 Q40,400 90,1300 L-200,1300 Z" fill="{col}"/>'
        if leaves: o += "".join(E(40 + osc(t, 0.3, 8, k), 120 + k * 150, 120, 60, col, 0) for k in range(3))
    if side in ("both", "right"):
        o += "".join(E(W - 20 + osc(t, 0.25, 10, k), 980 + k * 70 - 40, 260, 110, col, 0) for k in range(2))
    return f'<g opacity="0.95">{o}</g>'


def light_shafts(x, y, ang=20, n=4, col="#fff6d8", op=0.10, t=0, length=1400):
    o = ""
    for k in range(n):
        a = math.radians(ang + k * 7 - n * 3.5); w_ = 60 + k * 25
        x2 = x + math.sin(a) * length; y2 = y + math.cos(a) * length
        dx, dy = math.cos(a) * w_, -math.sin(a) * w_
        o += f'<path d="M{x:.0f},{y:.0f} L{x2-dx:.0f},{y2-dy:.0f} L{x2+dx:.0f},{y2+dy:.0f} Z" fill="{col}" opacity="{op*(0.7+0.3*osc(t,0.2,1,k)):.3f}"/>'
    return o


def wall_shading(top=0, bottom=880):
    """darken wall top and corners, soft floor contact line."""
    return (f'<linearGradient id="wsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.45"/>'
            f'<stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.25"/></linearGradient>'
            f'<rect x="-200" y="{top}" width="{W+400}" height="{bottom-top}" fill="url(#wsh)"/>'
            f'<linearGradient id="wsx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.35"/>'
            f'<stop offset="0.25" stop-color="#000" stop-opacity="0"/><stop offset="0.75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></linearGradient>'
            f'<rect x="-200" y="{top}" width="{W+400}" height="{bottom-top}" fill="url(#wsx)"/>')
