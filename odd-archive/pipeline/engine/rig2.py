"""Character rig v2: appealing cartoon proportions (big head, compact body), cel shading, rim light, volume hair.
Same call signature as anim.person (feet at origin, ~600 tall). anim.person now points here; the old rig is anim.person_v1.
"""
import math
from anim import P, C, E, R, g, limb, clamp, lerp, osc, blink, OL, SW, SKIN

_n = [0]
def _id(p):
    _n[0] += 1; return f"{p}{_n[0]}"


def shade(col, k):
    """darken (k<0) or lighten (k>0) a hex colour"""
    c = col.lstrip("#")
    if len(c) == 3: c = "".join(ch * 2 for ch in c)
    c = c[:6]; r, g_, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    if k < 0: r, g_, b = (int(v * (1 + k)) for v in (r, g_, b))
    else: r, g_, b = (int(v + (255 - v) * k) for v in (r, g_, b))
    return f"#{r:02x}{g_:02x}{b:02x}"


def _cel(shape_d, fill, sx=26, rim=True):
    """fill a path with a flat colour + a clipped shadow on the right and a thin rim light on the left."""
    cid = _id("cl")
    o = f'<clipPath id="{cid}"><path d="{shape_d}"/></clipPath>'
    o += f'<path d="{shape_d}" fill="{fill}"/>'
    o += f'<g clip-path="url(#{cid})"><path d="{shape_d}" fill="{shade(fill, -0.32)}" transform="translate({sx},0)" opacity="0"/>'
    o += f'<path d="{shape_d}" fill="none" stroke="{shade(fill, -0.30)}" stroke-width="{sx*2.2:.0f}" transform="translate({-sx*1.1:.0f},{sx*0.2:.0f})" opacity="0.85"/>'
    if rim: o += f'<path d="{shape_d}" fill="none" stroke="{shade(fill, 0.35)}" stroke-width="10" transform="translate(9,-3)" opacity="0.55"/>'
    o += '</g>'
    o += f'<path d="{shape_d}" fill="none" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
    return o


def _circle_d(cx, cy, r):
    return f"M{cx-r:.1f},{cy:.1f} A{r},{r} 0 1 0 {cx+r:.1f},{cy:.1f} A{r},{r} 0 1 0 {cx-r:.1f},{cy:.1f} Z"


def _arm(sx, sy, ang, bend, side, col, skin, L1=82, L2=78):
    a = math.radians(ang); ex = sx + side * L1 * math.sin(a); ey = sy + L1 * math.cos(a)
    b = math.radians(ang + bend); hx = ex + side * L2 * math.sin(b); hy = ey + L2 * math.cos(b)
    o = limb([(sx, sy), (ex, ey), (hx, hy)], col, 36)
    o += f'<path d="M{sx},{sy} L{ex:.1f},{ey:.1f} L{hx:.1f},{hy:.1f}" fill="none" stroke="{shade(col, -0.28)}" stroke-width="12" stroke-linecap="round" transform="translate(8,2)" opacity="0.8"/>'
    # cuff + mitten hand with thumb
    o += C(hx, hy, 6, shade(col, -0.2), 0)
    tx, ty = hx - side * 14, hy - 6
    o += E(tx, ty, 9, 13, skin, 5) + C(hx, hy + 6, 21, skin, 5) + E(hx + side * 6, hy + 10, 9, 7, shade(skin, -0.15), 0)
    return o, (hx, hy + 6)


HAIRS = ("short", "long", "pony", "bun", "bob", "bald", "curly", "spiky")


def _hair_front(style, hx, hy, r, hair):
    hi = shade(hair, 0.28)
    if style == "bald":
        return P(f"M{hx-r+4},{hy+5} Q{hx-r-4},{hy-40} {hx-r*0.6},{hy-r*0.6}", "none", 16, f'stroke="{hair}"') + P(f"M{hx+r-4},{hy+5} Q{hx+r+4},{hy-40} {hx+r*0.6},{hy-r*0.6}", "none", 16, f'stroke="{hair}"')
    if style == "curly":
        o = "".join(C(hx + r * 0.95 * math.cos(a), hy - 10 + r * 0.9 * math.sin(a), r * 0.32, hair, 5) for a in [math.pi * (1.0 + k / 9) for k in range(10)])
        return o + C(hx, hy - r * 0.55, r * 0.55, hair, 0)
    if style == "spiky":
        pts = [(hx - r - 6, hy + 10)] + [(hx - r + k * r / 3.5 + (r / 7 if k % 2 else 0), hy - r - (28 if k % 2 == 0 else -8) * (1 if k % 2 == 0 else 0) - r * 0.15) for k in range(8)] + [(hx + r + 6, hy + 10)]
        d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + f" Q{hx+r*0.4},{hy-r*0.35} {hx},{hy-r*0.45} Q{hx-r*0.5},{hy-r*0.35} {hx-r-6},{hy+10} Z"
        return P(d, hair)
    side = 34 if style == "bob" else 4
    d = (f"M{hx-r-6},{hy+side} Q{hx-r-10},{hy-r-14} {hx},{hy-r-16} Q{hx+r+12},{hy-r-14} {hx+r+6},{hy+side} "
         f"Q{hx+r*0.75},{hy-r*0.45} {hx+r*0.25},{hy-r*0.5} Q{hx+r*0.05},{hy-r*0.28} {hx-r*0.2},{hy-r*0.48} Q{hx-r*0.7},{hy-r*0.42} {hx-r-6},{hy+side} Z")
    o = P(d, hair)
    o += P(f"M{hx-r*0.55},{hy-r*0.82} Q{hx-r*0.1},{hy-r*1.02} {hx+r*0.3},{hy-r*0.9}", "none", 10, f'stroke="{hi}" stroke-opacity="0.7"')
    return o


def person(t=0, *, top="#3f7a4a", legs="#35466e", shoes="#ddd", skin=SKIN, hair="#1f1714", style="short",
           face="neutral", mouth=0.0, look=(0, 0), blinkseed=0, la=(8, 10), ra=(8, 10), tilt=0.0, walk=None,
           back=False, sit=False, breathe=True, cap=None, glasses=False, hood=False, extra_front="", hand_items="", hat=None, hat_col="#b8a070", whiskers=None, whisk_col=None):
    o = ""
    bob = -abs(math.sin(walk * math.pi * 2)) * 8 if walk is not None else 0
    br = (1 + 0.015 * math.sin(t * 2 * math.pi / 3.6)) if breathe else 1
    hip = -175 if not sit else -110
    o += f'<ellipse cx="0" cy="6" rx="{120 if sit else 95}" ry="17" fill="#000" opacity="0.32"/>'
    # ---- legs
    lc, ld = legs, shade(legs, -0.3)
    if sit:
        o += _cel(f"M-70,{hip} L-70,{hip+70} L-12,{hip+70} L-6,{hip} Z", lc, 14) + _cel(f"M6,{hip} L12,{hip+70} L70,{hip+70} L70,{hip} Z", lc, 14)
        o += _cel(f"M-66,{hip+60} L-62,-6 L-18,-6 L-16,{hip+60} Z", lc, 12) + _cel(f"M16,{hip+60} L18,-6 L62,-6 L66,{hip+60} Z", lc, 12)
        o += E(-42, 0, 36, 15, shoes, 5) + E(42, 0, 36, 15, shoes, 5)
    else:
        lf = rf = 0
        if walk is not None:
            lf = max(0, math.sin(walk * math.pi * 2)) * 20; rf = max(0, -math.sin(walk * math.pi * 2)) * 20
        o += _cel(f"M-58,{hip} L-52,{-lf-8} L-10,{-lf-8} L-4,{hip} Z", lc, 12) + _cel(f"M4,{hip} L10,{-rf-8} L52,{-rf-8} L58,{hip} Z", lc, 12)
        for sx_, f_ in ((-31, lf), (31, rf)):
            o += P(f"M{sx_-30},{-f_+4} Q{sx_-32},{-f_-22} {sx_},{-f_-22} Q{sx_+34},{-f_-20} {sx_+40},{-f_+4} Z", shoes, 5)
            o += P(f"M{sx_-30},{-f_+4} L{sx_+40},{-f_+4}", "none", 8, f'stroke="{shade(shoes, -0.35)}"')
    # ---- torso (hoodie / jacket)
    ty = hip - 190 if not sit else hip - 190
    td = (f"M-74,{ty+8} Q-96,{ty+20} -92,{ty+70} L-86,{hip+14} Q0,{hip+30} 86,{hip+14} L92,{ty+70} Q96,{ty+20} 74,{ty+8} "
          f"Q40,{ty-6} 0,{ty-4} Q-40,{ty-6} -74,{ty+8} Z")
    body = _cel(td, top, 24)
    body += P(f"M-34,{ty+2} Q0,{ty+38} 34,{ty+2}", shade(top, -0.18), 5)           # collar / hood rim
    body += P(f"M0,{ty+30} L0,{hip+18}", "none", 4, f'stroke="{shade(top, -0.35)}"')  # zip line
    body += P(f"M-56,{hip-44} Q0,{hip-56} 56,{hip-44} L52,{hip-8} L-52,{hip-8} Z", shade(top, -0.08), 4)  # pocket
    body += P(f"M-80,{hip+8} Q0,{hip+24} 80,{hip+8}", "none", 5, f'stroke="{shade(top, -0.3)}"')
    if hood: body += P(f"M-70,{ty+6} Q-60,{ty-40} 0,{ty-44} Q60,{ty-40} 70,{ty+6}", shade(top, -0.15), 5)
    sy = ty + 26
    larm, lh = _arm(-76, sy, la[0], la[1], -1, top, skin)
    rarm, rh = _arm(76, sy, ra[0], ra[1], 1, top, skin)
    # ---- head
    r = 104; hy = ty - 92; hx = 0
    neck = R(-24, ty - 30, 48, 40, shade(skin, -0.22), 5, 10)
    head = ""
    if back:
        head += C(hx, hy, r, skin) + P(_circle_d(hx, hy - 4, r + 6), hair)
        head += P(f"M{hx-r*0.6},{hy-r*0.5} Q{hx},{hy-r*0.9} {hx+r*0.55},{hy-r*0.55}", "none", 10, f'stroke="{shade(hair, 0.25)}" stroke-opacity="0.6"')
        head += E(-r + 4, hy + 22, 13, 19, shade(skin, -0.3), 5) + E(r - 4, hy + 22, 13, 19, shade(skin, -0.3), 5)
        if style == "pony": head += P(f"M-16,{hy+40} Q0,{hy+170} 18,{hy+190} Q36,{hy+130} 20,{hy+40} Z", hair)
        if style == "long": head += P(f"M{-r-6},{hy} Q{-r-12},{hy+150} {-r+14},{hy+180} L{r-14},{hy+180} Q{r+12},{hy+150} {r+6},{hy} Z", hair)
        if style == "bun": head += C(0, hy - r - 18, 36, hair)
        if cap: head += P(f"M{-r-6},{hy-24} Q{-r},{hy-r-26} 0,{hy-r-26} Q{r},{hy-r-26} {r+6},{hy-24} Z", cap)
    else:
        if style == "pony": head += P(f"M{r-30},{hy-50} Q{r+70},{hy-40} {r+40},{hy+90} Q{r+20},{hy+30} {r-10},{hy} Z", hair)
        if style == "bun": head += C(0, hy - r - 22, 38, hair)
        head += C(-r + 2, hy + 18, 19, skin, 5) + C(r - 2, hy + 18, 19, skin, 5)
        head += _cel(_circle_d(hx, hy, r), skin, 22)
        head += E(-50, hy + 42, 18, 10, "#ff8a7a", 0, 'opacity="0.30"') + E(50, hy + 42, 18, 10, "#ff8a7a", 0, 'opacity="0.22"')
        head += _hair_front(style, hx, hy, r, hair)
        # eyes
        lx, ly = look; ey = hy + 18
        bro = {"scared": (-18, -6), "worried": (-6, -10), "angry": (10, 12), "sleep": (0, 0)}.get(face, (0, 0))
        if blink(t, blinkseed) > 0 or face == "sleep":
            head += P(f"M-56,{ey+4} q18,10 36,0 M20,{ey+4} q18,10 36,0", "none", 6)
        else:
            ew, eh, pr = (25, 29, 9) if face == "scared" else (22, 26, 12)
            for sx_ in (-1, 1):
                ex_ = sx_ * 38
                head += E(ex_, ey, ew, eh, "#fdfaf4", 5)
                px, py = ex_ + lx * 9, ey + ly * 9 + 2
                head += C(px, py, pr, "#3a2a22", 0) + C(px, py, pr * 0.5, OL, 0) + C(px + 4, py - 5, pr * 0.32 + 1.5, "#fff", 0) + C(px - 3, py + 4, 1.8, "#fff", 0)
                if face not in ("scared",):
                    head += P(f"M{ex_-ew-3},{ey-11} Q{ex_},{ey-eh-8} {ex_+ew+3},{ey-11} Q{ex_},{ey-eh+2} {ex_-ew-3},{ey-11} Z", skin, 0, 'stroke="none"')
                    head += P(f"M{ex_-ew},{ey-11} Q{ex_},{ey-eh-1} {ex_+ew},{ey-11}", "none", 5)
                else:
                    head += P(f"M{ex_-ew*0.6},{ey+eh+5} Q{ex_},{ey+eh+10} {ex_+ew*0.6},{ey+eh+5}", "none", 3, 'stroke="#7a5a4a" stroke-opacity="0.6"')  # eye bags
        by = hy - 26 + bro[0]
        for sx_ in (-1, 1):
            head += P(f"M{sx_*64},{by-bro[1]*0.25} Q{sx_*42},{by-12} {sx_*18},{by+bro[1]}", "none", 9, f'stroke="{shade(hair, -0.1)}"')
        if glasses:
            head += C(-38, ey, 31, "none", 5) + C(38, ey, 31, "none", 5) + f'<line x1="-8" y1="{ey}" x2="8" y2="{ey}" stroke="{OL}" stroke-width="5"/>'
        head += P(f"M4,{hy+38} q9,10 -4,15", "none", 5, f'stroke="{shade(skin, -0.35)}"')
        my = hy + 68; m = clamp(mouth)
        if face == "scared" and m < 0.2: m = 0.35
        if m > 0.05:
            head += E(0, my + 3, 13 + 5 * m, 4 + 16 * m, "#5a1f26", 5) + E(0, my + 3 + 9 * m, 8 + 3 * m, 3 + 4 * m, "#c0505a", 0)
        elif face == "smile":
            head += P(f"M-22,{my-6} Q0,{my+14} 22,{my-6}", "none", 6)
        elif face in ("worried", "angry"):
            head += P(f"M-16,{my+5} Q0,{my-5} 16,{my+5}", "none", 6)
        else:
            head += P(f"M-14,{my} Q0,{my+4} 14,{my}", "none", 6)
        if cap:
            head += P(f"M{-r-6},{hy-28} Q{-r},{hy-r-28} 0,{hy-r-28} Q{r},{hy-r-28} {r+6},{hy-28} Z", cap)
            head += P(f"M{-r-6},{hy-30} L{r+50},{hy-30} Q{r+40},{hy-8} {r-10},{hy-14} L{-r-6},{hy-18} Z", shade(cap, -0.12))
    if whiskers and not back:   # facial hair: tache | beard | mutton (big sideburns + moustache) | goatee
        wc = whisk_col or hair; my_ = hy + 68
        if whiskers in ("beard",):
            head += P(f"M{-r*0.86},{hy+10} Q{-r*0.9},{hy+r*1.05} 0,{hy+r*1.25} Q{r*0.9},{hy+r*1.05} {r*0.86},{hy+10} Q{r*0.5},{hy+r*0.75} 0,{hy+r*0.78} Q{-r*0.5},{hy+r*0.75} {-r*0.86},{hy+10} Z", wc, 5)
        if whiskers == "goatee":
            head += P(f"M-22,{my_+18} Q0,{my_+70} 22,{my_+18} Q0,{my_+30} -22,{my_+18} Z", wc, 5)
        if whiskers == "mutton":
            for sx_ in (-1, 1):
                head += P(f"M{sx_*r*0.92},{hy-10} Q{sx_*(r+34)},{hy+r*0.75} {sx_*r*0.5},{hy+r*0.95} Q{sx_*r*0.3},{my_+6} {sx_*14},{my_-6} Q{sx_*r*0.55},{hy+r*0.45} {sx_*r*0.7},{hy+4} Z", wc, 5)
        if whiskers in ("tache", "beard", "mutton", "goatee"):
            w_ = 62 if whiskers == "mutton" else 44
            head += P(f"M0,{my_-16} Q{-w_*0.6},{my_-24} {-w_},{my_+(-2 if whiskers=='mutton' else 6)} Q{-w_*0.5},{my_-4} 0,{my_-6} Q{w_*0.5},{my_-4} {w_},{my_+(-2 if whiskers=='mutton' else 6)} Q{w_*0.6},{my_-24} 0,{my_-16} Z", wc, 5)
    if hat == "wide":     # settler's wide-brim felt hat
        hc = hat_col
        head += P(f"M{-r-70},{hy-r*0.40} Q0,{hy-r*0.40+30} {r+70},{hy-r*0.40} Q0,{hy-r*0.40-26} {-r-70},{hy-r*0.40} Z", shade(hc, -0.12), 6)
        head += P(f"M{-r*0.72},{hy-r*0.44} Q{-r*0.78},{hy-r*1.35} 0,{hy-r*1.38} Q{r*0.78},{hy-r*1.35} {r*0.72},{hy-r*0.44} Z", hc, 6)
        head += P(f"M{-r*0.74},{hy-r*0.5} L{r*0.74},{hy-r*0.5} L{r*0.74},{hy-r*0.66} L{-r*0.74},{hy-r*0.66} Z", shade(hc, -0.45), 4)
    elif hat == "kepi":   # US army forage cap (blue, tilted crown, black visor)
        hc = hat_col
        head += P(f"M{-r*0.86},{hy-r*0.42} L{-r*0.8},{hy-r*1.05} Q{-r*0.2},{hy-r*1.32} {r*0.62},{hy-r*1.22} L{r*0.86},{hy-r*0.42} Z", hc, 6)
        head += P(f"M{-r*0.86},{hy-r*0.42} L{r*0.86},{hy-r*0.42} L{r*0.86},{hy-r*0.6} L{-r*0.86},{hy-r*0.6} Z", shade(hc, -0.3), 5)
        head += P(f"M{-r*0.5},{hy-r*0.4} Q{r*0.2},{hy-r*0.18} {r*0.95},{hy-r*0.38} Z", "#141218", 5)
        head += C(0, hy - r * 0.78, 9, "#d8b048", 3)
    elif hat == "marine":  # Royal Marine pillbox/shako: dark, white band
        hc = hat_col
        head += P(f"M{-r*0.7},{hy-r*0.46} L{-r*0.62},{hy-r*1.3} L{r*0.62},{hy-r*1.3} L{r*0.7},{hy-r*0.46} Z", hc, 6)
        head += P(f"M{-r*0.68},{hy-r*0.56} L{r*0.68},{hy-r*0.56} L{r*0.66},{hy-r*0.72} L{-r*0.66},{hy-r*0.72} Z", "#e8e2d2", 4)
        head += P(f"M{-r*0.55},{hy-r*0.42} Q0,{hy-r*0.22} {r*0.55},{hy-r*0.42} Z", "#141218", 4)
        head += C(0, hy - r * 1.0, 12, "#d8b048", 3)
    elif hat == "bicorne":  # naval officer's bicorne, worn side to side
        hc = hat_col
        head += P(f"M{-r-60},{hy-r*0.48} Q{-r*0.5},{hy-r*1.5} 0,{hy-r*1.45} Q{r*0.5},{hy-r*1.5} {r+60},{hy-r*0.48} Q0,{hy-r*0.72} {-r-60},{hy-r*0.48} Z", hc, 6)
        head += P(f"M{-r-40},{hy-r*0.56} Q0,{hy-r*0.78} {r+40},{hy-r*0.56}", "none", 6, 'stroke="#d8b048"')
        head += C(-r * 0.2, hy - r * 1.05, 14, "#d8b048", 4)
    elif hat == "pickel":   # Prussian spiked helmet
        hc = hat_col
        head += P(f"M{-r*0.9},{hy-r*0.38} Q{-r*0.92},{hy-r*1.3} 0,{hy-r*1.32} Q{r*0.92},{hy-r*1.3} {r*0.9},{hy-r*0.38} Z", hc, 6)
        head += P(f"M{-r*0.9},{hy-r*0.4} Q0,{hy-r*0.2} {r*1.1},{hy-r*0.36}", "none", 7)
        head += P(f"M-14,{hy-r*1.3} L0,{hy-r*1.85} L14,{hy-r*1.3} Z", "#d8b048", 5) + C(0, hy - r * 0.9, 22, "#d8b048", 4)
    elif hat == "top":
        hc = hat_col
        head += P(f"M{-r-34},{hy-r*0.46} Q0,{hy-r*0.30} {r+34},{hy-r*0.46} Q0,{hy-r*0.62} {-r-34},{hy-r*0.46} Z", hc, 6)
        head += P(f"M{-r*0.68},{hy-r*0.5} L{-r*0.74},{hy-r*1.7} L{r*0.74},{hy-r*1.7} L{r*0.68},{hy-r*0.5} Z", hc, 6)
        head += P(f"M{-r*0.69},{hy-r*0.56} L{r*0.69},{hy-r*0.56} L{r*0.70},{hy-r*0.74} L{-r*0.70},{hy-r*0.74} Z", shade(hc, 0.25), 4)
    if hat == "slouch":   # Australian slouch hat: wide brim, left side pinned up, dark band
        hc = hat_col
        head += P(f"M{-r-60},{hy-r*0.42} Q0,{hy-r*0.42+34} {r+60},{hy-r*0.42} Q0,{hy-r*0.42-30} {-r-60},{hy-r*0.42} Z", shade(hc, -0.1), 6)
        head += P(f"M{-r*0.78},{hy-r*0.45} Q{-r*0.8},{hy-r*1.45} 0,{hy-r*1.5} Q{r*0.8},{hy-r*1.45} {r*0.78},{hy-r*0.45} Z", hc, 6)
        head += P(f"M{-r*0.2},{hy-r*1.45} Q0,{hy-r*1.1} {r*0.2},{hy-r*1.45}", "none", 5)
        head += P(f"M{-r*0.8},{hy-r*0.5} L{r*0.8},{hy-r*0.5} L{r*0.8},{hy-r*0.72} L{-r*0.8},{hy-r*0.72} Z", "#3a2a1e", 5)
        head += P(f"M{-r*0.8},{hy-r*0.45} Q{-r-40},{hy-r*0.9} {-r-30},{hy-r*1.35} Q{-r*0.8},{hy-r*1.0} {-r*0.72},{hy-r*0.72} Z", shade(hc, 0.08), 6)
        head += C(-r * 0.86, hy - r * 0.8, 11, "#c8a040", 4)
    elif hat == "flatcap":
        hc = hat_col
        head += P(f"M{-r-8},{hy-r*0.38} Q{-r},{hy-r*1.2} {r*0.2},{hy-r*1.15} Q{r+20},{hy-r*1.05} {r+10},{hy-r*0.5} Z", hc, 6)
        head += P(f"M{-r*0.6},{hy-r*0.42} L{r+44},{hy-r*0.42} Q{r+30},{hy-r*0.2} {r*0.2},{hy-r*0.26} Z", shade(hc, -0.15), 5)
    neck_y = ty - 6
    backhair = ""
    if style == "long" and not back:
        backhair = f'<g transform="rotate({tilt:.2f} 0 {neck_y})">' + P(f"M{-r-8},{hy-10} Q{-r-20},{hy+150} {-r+6},{hy+190} L{r-6},{hy+190} Q{r+20},{hy+150} {r+8},{hy-10} Z", shade(hair, -0.1)) + "</g>"
    headg = f'<g transform="rotate({tilt:.2f} 0 {neck_y})">{head}</g>'
    torso = f'<g transform="translate(0,{hip}) scale(1,{br:.4f}) translate(0,{-hip})">{body}</g>'
    if back:
        o += torso + neck + headg + larm + rarm
    else:
        o += backhair + neck + torso + larm + rarm + headg
    return f'<g transform="translate(0,{bob:.1f})">{o}{extra_front}{hand_items}</g>'
