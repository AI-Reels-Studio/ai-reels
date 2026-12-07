"""Frame-by-frame 2D cartoon animation engine: SVG per frame -> cairosvg -> ffmpeg.
Story module provides SHOTS: list of dicts {line: start_line_idx, draw: fn(t, T, ctx) -> svg body, cam: (z0,cx0,cy0,z1,cx1,cy1), flash: bool}
"""
import math, json, os, sys, subprocess, re
import numpy as np
W, H, FPS = 1920, 1080, 24
PORT = os.environ.get("ANIM_PORTRAIT") == "1"
OW, OH = (1080, 1920) if PORT else (1920, 1080)
OL = "#100b14"; SW = 7; SKIN = "#f1c7a0"
FONT = "Poppins"

# ------------------------------------------------------------------ math helpers
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def osc(t, f=1.0, a=1.0, ph=0.0): return a * math.sin(2 * math.pi * f * t + ph)
def noise(t, seed=0):
    return (math.sin(t * 1.7 + seed * 12.9) + math.sin(t * 2.9 + seed * 7.1) * 0.6 + math.sin(t * 5.3 + seed * 3.3) * 0.3) / 1.9
def blink(t, seed=0, period=3.7):
    ph = (t + seed * 1.37) % (period + (seed % 3) * 0.6)
    per = period + (seed % 3) * 0.6
    return 1.0 if ph > per - 0.11 else 0.0
def flick(t, seed=0, rate=0.15):
    """random light flicker 0/1 deterministic"""
    k = int(t * 18 + seed * 101)
    return 0.0 if (math.sin(k * 12.9898 + seed) * 43758.5453) % 1 < rate else 1.0

# ------------------------------------------------------------------ svg primitives
def P(d, fill, sw=SW, extra=""):
    st = "" if "stroke=" in extra else f'stroke="{OL}" '
    return f'<path d="{d}" fill="{fill}" {st}stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def _st(extra): return "" if "stroke=" in extra else f'stroke="{OL}" '
def C(cx, cy, r, fill, sw=SW, extra=""):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {_st(extra)}stroke-width="{sw}" {extra}/>'
def E(cx, cy, rx, ry, fill, sw=SW, extra=""):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{max(rx,0.1):.1f}" ry="{max(ry,0.1):.1f}" fill="{fill}" {_st(extra)}stroke-width="{sw}" {extra}/>'
def R(x, y, w, h, fill, sw=SW, rx=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" rx="{rx}" fill="{fill}" {_st(extra)}stroke-width="{sw}" {extra}/>'
def g(content, x=0, y=0, s=1.0, rot=0, flip=False, op=1.0):
    sx = -s if flip else s
    o = f' opacity="{op:.3f}"' if op < 1 else ""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({sx:.4f},{s:.4f})"{o}>{content}</g>'
def T(x, y, text, size, fill="#fff", anchor="middle", weight=700, family=FONT, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-weight="{weight}" font-size="{size}" fill="{fill}" {extra}>{text}</text>'
def limb(pts, col, w=22):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def glow(cx, cy, r, col="#ffb35c", op=0.5):
    return (f'<radialGradient id="gl{int(cx)}{int(cy)}{int(r)}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gl{int(cx)}{int(cy)}{int(r)})"/>')
def dark(op):
    return f'<rect x="-200" y="-200" width="{W+400}" height="{H+400}" fill="#000" opacity="{clamp(op):.3f}"/>' if op > 0.001 else ""
def tint(col, op):
    return f'<rect x="-200" y="-200" width="{W+400}" height="{H+400}" fill="{col}" opacity="{clamp(op):.3f}"/>' if op > 0.001 else ""

# ------------------------------------------------------------------ character rig
def arm_pts(sx, sy, ang, bend, side, L1=105, L2=100):
    """ang: degrees from hanging down, + means raised outward. side=-1 left,+1 right"""
    a = math.radians(ang)
    ex = sx + side * L1 * math.sin(a); ey = sy + L1 * math.cos(a)
    b = math.radians(ang + bend)
    hx = ex + side * L2 * math.sin(b); hy = ey + L2 * math.cos(b)
    return [(sx, sy), (ex, ey), (hx, hy)]


def person_v1(t=0, *, top="#3f7a4a", legs="#35466e", shoes="#ddd", skin=SKIN, hair="#1f1714", style="short",
           face="neutral", mouth=0.0, look=(0, 0), blinkseed=0, la=(8, 10), ra=(8, 10), tilt=0.0, walk=None,
           back=False, sit=False, breathe=True, cap=None, glasses=False, hood=False, extra_front="", hand_items=""):
    """front/back view character ~600 tall (feet at origin).
    la/ra = (shoulder angle deg, elbow bend deg). walk = phase in cycles (None=standing)."""
    o = ""
    bob = 0
    if walk is not None:
        bob = -abs(math.sin(walk * math.pi * 2)) * 10
    br = (1 + 0.012 * math.sin(t * 2 * math.pi / 3.6)) if breathe else 1
    hip = -280 if not sit else -150
    o += f'<ellipse cx="0" cy="6" rx="{110 if sit else 92}" ry="16" fill="#000" opacity="0.30"/>'
    # legs
    if sit:
        o += R(-62, -190, 54, 120, legs, SW, 12) + R(8, -190, 54, 120, legs, SW, 12)
        o += R(-60, -80, 50, 80, legs, SW) + R(10, -80, 50, 80, legs, SW)
        o += E(-35, 2, 30, 12, shoes, 5) + E(35, 2, 30, 12, shoes, 5)
    else:
        lf = rf = 0
        if walk is not None:
            lf = max(0, math.sin(walk * math.pi * 2)) * 22; rf = max(0, -math.sin(walk * math.pi * 2)) * 22
        o += P(f"M-50,{hip} L-46,{-lf} L-6,{-lf} L-4,{hip} Z", legs) + P(f"M4,{hip} L6,{-rf} L46,{-rf} L50,{hip} Z", legs)
        o += P(f"M30,{hip} L32,{-rf-4} L46,{-rf} L50,{hip} Z", "#000", 0, 'opacity="0.18" stroke="none"')
        o += E(-26, 2 - lf, 27, 11, shoes, 5) + E(26, 2 - rf, 27, 11, shoes, 5)
    ty = (-500 if not sit else -370)
    body = ""
    body += P(f"M-78,{ty} Q-92,{ty+130} -72,{hip+10} L72,{hip+10} Q92,{ty+130} 78,{ty} Q0,{ty-25} -78,{ty} Z", top)
    body += P(f"M50,{ty-4} Q86,{ty+130} 60,{hip+10} L72,{hip+10} Q92,{ty+130} 78,{ty} Z", "#000", 0, 'opacity="0.20" stroke="none"')
    body += P(f"M-30,{ty-14} L0,{ty+26} L30,{ty-14}", "none", 5)
    body += f'<path d="M-62,{hip+2} L62,{hip+2}" stroke="{OL}" stroke-width="5" opacity="0.5"/>'
    if hood:
        body += P(f"M-40,{ty+2} Q0,{ty+40} 40,{ty+2}", "none", 5)
    # arms (shoulders)
    sy = ty + 22
    lpts = arm_pts(-70, sy, la[0], la[1], -1); rpts = arm_pts(70, sy, ra[0], ra[1], 1)
    arms = limb(lpts, top, 28) + C(*lpts[2], 19, skin, 5) + limb(rpts, top, 28) + C(*rpts[2], 19, skin, 5)
    # head
    hy = ty - 75
    head = ""
    if back:
        head += C(0, hy, 66, skin) + C(0, hy - 2, 67, hair)
        if style == "pony": head += P(f"M-10,{hy+40} Q0,{hy+120} 12,{hy+150} Q24,{hy+110} 14,{hy+40} Z", hair)
        if style == "long": head += P(f"M-68,{hy} Q-74,{hy+120} -58,{hy+140} L58,{hy+140} Q74,{hy+120} 68,{hy} Z", hair)
        if cap: head += P(f"M-68,{hy-20} Q-62,{hy-86} 0,{hy-86} Q62,{hy-86} 68,{hy-20} Z", cap)
    else:
        if style == "pony": head += P(f"M40,{hy-40} Q100,{hy-30} 80,{hy+60} Q66,{hy+20} 46,{hy} Z", hair)
        if style == "bun": head += C(0, hy - 76, 30, hair)
        head += C(-64, hy + 10, 13, skin, 5) + C(64, hy + 10, 13, skin, 5)
        head += C(0, hy, 66, skin)
        head += P(f"M8,{hy-65} A66,66 0 0 1 8,{hy+65} A46,66 0 0 0 8,{hy-65} Z", "#000", 0, 'opacity="0.13" stroke="none"')
        head += E(-34, hy + 28, 11, 6, "#ff8a7a", 0, 'opacity="0.25" stroke="none"')
        if style in ("short", "pony", "long", "bun", "bob"):
            head += P(f"M-68,{hy+(50 if style=='bob' else 2)} Q-66,{hy-74} 0,{hy-74} Q66,{hy-74} 68,{hy+(50 if style=='bob' else 2)} "
                      f"Q50,{hy-34} 10,{hy-38} Q-40,{hy-36} -68,{hy+(50 if style=='bob' else 2)} Z", hair)
        if style == "bald":
            head += P(f"M-66,{hy+10} Q-70,{hy-40} -46,{hy-46} M66,{hy+10} Q70,{hy-40} 46,{hy-46}", "none", 14, f'stroke="{hair}"')
        # face
        lx, ly = look
        ey = hy + 8
        bro = {"scared": (-16, -5), "worried": (-6, -9), "angry": (8, 10), "sleep": (0, 0)}.get(face, (0, 0))  # (raise, inner tilt)
        if blink(t, blinkseed) > 0 or face == "sleep":
            head += P(f"M-38,{ey+2} q14,8 28,0 M10,{ey+2} q14,8 28,0", "none", 5)
        else:
            ew, eh, pr = (16, 19, 6.5) if face == "scared" else (14, 16, 8)
            for sx in (-1, 1):
                exx = sx * 24
                head += E(exx, ey, ew, eh, "#fbf7f0", 4)
                px, py = exx + lx * 6, ey + ly * 6 + 1
                head += C(px, py, pr, "#2a1c18", 0) + C(px, py, pr * 0.45, OL, 0) + C(px + 2.5, py - 3, 2.4, "#fff", 0)
                if face != "scared":  # upper lid gives a calmer, more natural look
                    head += P(f"M{exx-ew-2},{ey-9} Q{exx},{ey-eh-6} {exx+ew+2},{ey-9} Q{exx},{ey-eh+1} {exx-ew-2},{ey-9} Z", skin, 0, 'stroke="none"')
                    head += P(f"M{exx-ew},{ey-9} Q{exx},{ey-eh-1} {exx+ew},{ey-9}", "none", 4)
        by = hy - 23 + bro[0]
        head += P(f"M-40,{by+bro[1]*-0.2} Q-26,{by-7} -11,{by+bro[1]} M40,{by+bro[1]*-0.2} Q26,{by-7} 11,{by+bro[1]}", "none", 6, f'stroke="{hair}"')
        head += P(f"M3,{hy+16} q7,8 -3,12", "none", 4)
        if glasses:
            head += C(-22, ey, 17, "none", 4) + C(22, ey, 17, "none", 4) + f'<line x1="-5" y1="{ey}" x2="5" y2="{ey}" stroke="{OL}" stroke-width="4"/>'
        my = hy + 38
        m = clamp(mouth)
        if face == "scared" and m < 0.2: m = 0.35
        if m > 0.05:
            head += E(0, my + 2, 9 + 4 * m, 3 + 12 * m, "#5a1f26", 4)
        elif face == "smile":
            head += P(f"M-16,{my-4} Q0,{my+10} 16,{my-4}", "none", 5)
        elif face in ("worried",):
            head += P(f"M-12,{my+4} Q0,{my-4} 12,{my+4}", "none", 5)
        else:
            head += P(f"M-12,{my} L12,{my}", "none", 5)
        if cap:
            head += P(f"M-68,{hy-22} Q-62,{hy-86} 0,{hy-86} Q62,{hy-86} 68,{hy-22} Z", cap)
            head += P(f"M-68,{hy-24} L100,{hy-24} Q90,{hy-6} 40,{hy-10} L-68,{hy-14} Z", cap)
    neck_y = ty - 5
    HS = 1.2
    headg = f'<g transform="rotate({tilt:.2f} 0 {neck_y}) translate(0,{neck_y}) scale({HS}) translate(0,{-neck_y})">{head}</g>'
    torso = f'<g transform="translate(0,{ty+100}) scale(1,{br:.4f}) translate(0,{-(ty+100)})">{body}</g>'
    backhair = ""
    if style == "long" and not back:
        backhair = f'<g transform="rotate({tilt:.2f} 0 {neck_y}) translate(0,{neck_y}) scale(1.2) translate(0,{-neck_y})">' + P(f"M-70,{hy-10} Q-84,{hy+100} -66,{hy+140} L66,{hy+140} Q84,{hy+100} 70,{hy-10} Z", hair) + '</g>'
    o += backhair
    if back:
        o += torso + headg + arms
    else:
        o += torso + arms + headg
    return f'<g transform="translate(0,{bob:.1f})">{o}{extra_front}{hand_items}</g>'


def person(*a, **k):
    """character rig v2 (engine/rig2.py). The old rig is person_v1."""
    from rig2 import person as _p2
    return _p2(*a, **k)


# ------------------------------------------------------------------ captions
def chunk_line(text, maxw=None):
    maxw = maxw or (3 if PORT else 5)
    words = text.split(); out, cur = [], []
    for w in words:
        cur.append(w)
        if (re.search(r"[.,!?:;]\"?$", w) and len(cur) >= 2) or len(cur) >= maxw:
            out.append(" ".join(cur)); cur = []
    if cur:
        if out and len(cur) == 1 and not PORT: out[-1] += " " + cur[0]
        else: out.append(" ".join(cur))
    return out


def build_captions(lines, times):
    caps = []
    for (ln, (a, b)) in zip(lines, times):
        ch = chunk_line(ln[0]); tot = sum(len(c) + 4 for c in ch); t = a
        for c in ch:
            d = (b - a) * (len(c) + 4) / tot
            caps.append([t, t + d, c]); t += d
    for i in range(len(caps) - 1):
        if caps[i + 1][0] - caps[i][1] < 0.6: caps[i][1] = caps[i + 1][0]
        else: caps[i][1] += 0.3
    return caps


from PIL import ImageFont as _IF
_CF = _IF.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 64)


def caption_svg(caps, red, t):
    for a, b, txt in caps:
        if a <= t < b:
            k = clamp((t - a) / 0.09); s = 0.9 + 0.1 * k
            words = txt.upper().split()
            flat = [re.sub(r"[^A-Z0-9']", "", w) for w in words]
            redset = set()
            for ph in red:
                pt = [re.sub(r"[^A-Z0-9']", "", x) for x in ph.upper().split()]
                for i in range(len(flat) - len(pt) + 1):
                    if pt and flat[i:i + len(pt)] == pt: redset.update(range(i, i + len(pt)))
            sp = _CF.getlength(" ")
            ws = [_CF.getlength(w) for w in words]
            tot = sum(ws) + sp * (len(words) - 1)
            x = -tot / 2; under = over = ""
            base = f'font-family="{FONT}" font-weight="700" font-size="64"'
            for i, w in enumerate(words):
                we = w.replace("&", "&amp;").replace("<", "&lt;")
                under += f'<text x="{x:.1f}" y="0" {base} fill="#000" stroke="#000" stroke-width="13" stroke-linejoin="round">{we}</text>'
                over += f'<text x="{x:.1f}" y="0" {base} fill="{"#ff2a2a" if i in redset else "#ffffff"}">{we}</text>'
                x += ws[i] + sp
            fit = min(1.15 if PORT else 1.0, (960 if PORT else 1800) / max(tot, 1))
            cx, cy = (540, 1250) if PORT else (960, 995)
            return f'<g transform="translate({cx},{cy}) scale({s*fit:.3f})">{under}{over}</g>'
    return ""


VIG = ('<radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/>'
       '<stop offset="100%" stop-color="#000" stop-opacity="0.7"/></radialGradient>')


def cam_xform(cam, t, T):
    z0, cx0, cy0, z1, cx1, cy1 = cam
    k = ease(t / T) if T > 0 else 0
    z = lerp(z0, z1, k); cx = lerp(cx0, cx1, k); cy = lerp(cy0, cy1, k)
    if PORT:
        zz = z * OH / H
        cx = clamp(cx, (OW / 2) / zz, W - (OW / 2) / zz)
        lo, hi = (OH / 2) / zz, H - (OH / 2) / zz
        cy = clamp(cy, lo, hi) if lo <= hi else H / 2
    else:
        zz = z
        cx = clamp(cx, 960 / z, W - 960 / z); cy = clamp(cy, 540 / z, H - 540 / z)
    return zz, cx, cy


def frame_svg(body, cam, t, T, caps, red, flash=0.0, defs="", tg=None, hook=None, layer="all"):
    """layer: 'all' (old behaviour), 'scene' (no captions/hook/flash, no vignette; the look pass adds it), 'overlay' (captions+hook+flash only, transparent)."""
    zz, cx, cy = cam_xform(cam, t, T)
    if layer == "overlay":
        s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {OW} {OH}">'
        if flash > 0: s += f'<rect width="{OW}" height="{OH}" fill="#fff" opacity="{flash:.3f}"/>'
        return _overlay(s, t, tg, caps, red, hook)
    if layer in ("fg", "bg"):
        bgrect = f'<rect width="{OW}" height="{OH}" fill="#000"/>' if layer == "bg" else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {OW} {OH}"><defs>{defs}</defs>{bgrect}'
                f'<g transform="translate({OW/2},{OH/2}) scale({zz:.4f}) translate({-cx:.1f},{-cy:.1f})">{body}</g></svg>')
    if layer == "scene":
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {OW} {OH}"><defs>{defs}</defs>'
                f'<rect width="{OW}" height="{OH}" fill="#000"/>'
                f'<g transform="translate({OW/2},{OH/2}) scale({zz:.4f}) translate({-cx:.1f},{-cy:.1f})">{body}</g></svg>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {OW} {OH}"><defs>{VIG}{defs}</defs>'
         f'<rect width="{OW}" height="{OH}" fill="#000"/>'
         f'<g transform="translate({OW/2},{OH/2}) scale({zz:.4f}) translate({-cx:.1f},{-cy:.1f})">{body}</g>'
         f'<rect width="{OW}" height="{OH}" fill="url(#vig)"/>')
    if flash > 0: s += f'<rect width="{OW}" height="{OH}" fill="#fff" opacity="{flash:.3f}"/>'
    return _overlay(s, t, tg, caps, red, hook)


def _overlay(s, t, tg, caps, red, hook):
    tt = t if tg is None else tg
    if hook and tt < hook.get("seconds", 2.5):
        words = hook["text"].split(); size = 104
        while _CF.getlength(" ".join(words)) * size / 64 > 980 and size > 60: size -= 4
        x = -(_CF.getlength(" ".join(words)) * size / 64) / 2; sp = _CF.getlength(" ") * size / 64; u = o_ = ""
        for w_ in words:
            ww = _CF.getlength(w_) * size / 64
            col = "#ff2a2a" if w_.strip(".,!?") in hook.get("red", []) else "#ffffff"
            u += f'<text x="{x:.0f}" y="0" font-family="{FONT}" font-weight="700" font-size="{size}" fill="#000" stroke="#000" stroke-width="16" stroke-linejoin="round">{w_}</text>'
            o_ += f'<text x="{x:.0f}" y="0" font-family="{FONT}" font-weight="700" font-size="{size}" fill="{col}">{w_}</text>'
            x += ww + sp
        op = clamp((hook.get("seconds", 2.5) - tt) / 0.3)
        s += f'<g transform="translate({OW/2},{OH*0.17:.0f})" opacity="{op:.2f}">{u}{o_}</g>'
    s += caption_svg(caps, red, tt) if caps is not None else ""
    return s + "</svg>"


# ------------------------------------------------------------------ render driver
def render_story(mod, name, workers=2):
    import importlib, soundfile as sf
    lines = json.load(open(f"{name}_lines.json")); times = json.load(open(f"{name}_times.json"))
    total = sf.info(f"{name}_voice.wav").duration + 0.3
    caps = build_captions(lines, times)
    shots = mod.SHOTS
    starts = []
    for i, sh in enumerate(shots):
        st = 0.0 if i == 0 else (times[sh["line"]][0] - 0.12 + sh.get("offset", 0))
        starts.append(st)
    starts.append(total)
    # amplitude envelope for lip sync
    a, sr = sf.read(f"{name}_voice.wav")
    if a.ndim > 1: a = a.mean(1)
    hop = sr // FPS; n = int(total * FPS) + 1
    env = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(a) else 0 for i in range(n)])
    env = np.clip(env / (np.percentile(env[env > 0.01], 90) if (env > 0.01).any() else 1), 0, 1)
    meta = dict(name=name, total=total, starts=starts, caps=caps, times=times, env=env.tolist())
    json.dump(meta, open(f"_{name}_meta.json", "w"))
    nframes = int(total * FPS)
    bounds = [round(nframes * k / workers) for k in range(workers + 1)]
    procs = []
    for w in range(workers):
        procs.append(subprocess.Popen([sys.executable, __file__, "worker", mod.__name__, name, str(bounds[w]), str(bounds[w + 1]), str(w)]))
    for p in procs: p.wait()
    if any(p.returncode for p in procs): sys.exit("worker failed")
    with open(f"_{name}_parts.txt", "w") as f:
        for w in range(workers): f.write(f"file '_{name}_part{w}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"_{name}_parts.txt", "-c", "copy", f"_{name}_video.mp4"], check=True)
    return meta


class Ctx: pass


_ovc = {}
def svg_img(svg, mode="RGB", scale=1.0):
    """SVG string -> PIL image straight from the cairo surface (no PNG encode/decode)."""
    from cairosvg.surface import PNGSurface
    from cairosvg.parser import Tree
    from PIL import Image
    s = PNGSurface(Tree(bytestring=svg.encode()), None, 96, scale=scale); s.cairo.flush()
    im = Image.frombuffer("RGBA", (s.cairo.get_width(), s.cairo.get_height()), bytes(s.cairo.get_data()), "raw", "BGRa", 0, 1)
    return im.convert("RGB") if mode == "RGB" else im


def render_frame(mod, sh, t, Tt, ctx, caps, tg, frame=0, size=None):
    """One finished frame as a PIL RGB image: scene SVG -> look pass (lights, grade, bloom, vignette, grain) -> captions on top."""
    import cairosvg, io, look
    from PIL import Image
    body = sh["draw"](t, Tt, ctx)
    cam = list(sh.get("cam", (1.0, 960, 540, 1.05, 960, 540)))
    fl = clamp(1 - t / 0.25) * 0.9 if sh.get("flash") else 0.0
    shk = sh.get("shake", 14 if sh.get("flash") else 0) * clamp(1 - t / 0.6)
    if shk:  # camera shake on scares, decays over 0.6 s
        dx, dy = noise(t * 9, 3) * shk, noise(t * 9, 7) * shk
        cam[1] += dx; cam[4] += dx; cam[2] += dy; cam[5] += dy
    cam = tuple(cam)
    if isinstance(body, tuple):  # (background, foreground): background gets depth-of-field blur
        from PIL import ImageFilter
        bg, fg = body
        dof = sh.get("dof", getattr(mod, "DOF", 2.5))
        bimg = svg_img(frame_svg(bg, cam, t, Tt, None, mod.RED, 0, getattr(mod, "DEFS", ""), tg, None, layer="bg"), scale=0.5)
        if dof > 0: bimg = bimg.filter(ImageFilter.GaussianBlur(dof))
        img = bimg.resize((OW, OH), Image.BILINEAR).convert("RGBA")
        img.alpha_composite(svg_img(frame_svg(fg, cam, t, Tt, None, mod.RED, 0, getattr(mod, "DEFS", ""), tg, None, layer="fg"), "RGBA"))
        img = img.convert("RGB")
    else:
        img = svg_img(frame_svg(body, cam, t, Tt, None, mod.RED, 0, getattr(mod, "DEFS", ""), tg, None, layer="scene"))
    lights = sh.get("lights", None)
    if callable(lights): lights = lights(t, Tt, ctx)
    zz, cx, cy = cam_xform(cam, t, Tt)
    img = look.apply(img, sh.get("look", getattr(mod, "LOOK", None)), lights, frame, (zz, cx, cy, OW, OH))
    ov = frame_svg("", cam, t, Tt, caps, mod.RED, fl, "", tg, getattr(mod, "HOOK", None), layer="overlay")
    if ov.count("<") > 2:
        if ov not in _ovc:
            if len(_ovc) > 64: _ovc.clear()
            _ovc[ov] = svg_img(ov, "RGBA")
        img = img.convert("RGBA"); img.alpha_composite(_ovc[ov]); img = img.convert("RGB")
    if size: img = img.resize(size, Image.LANCZOS)
    return img


def worker(modname, name, f0, f1, wid):
    import importlib
    sys.path.insert(0, os.getcwd())
    mod = importlib.import_module(modname)
    meta = json.load(open(f"_{name}_meta.json"))
    starts = meta["starts"]; caps = meta["caps"]; times = meta["times"]; env = meta["env"]
    out = f"_{name}_part{wid}.mp4"; tmp = out.replace(".mp4", ".tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    shots = mod.SHOTS
    for f in range(f0, f1):
        tg = f / FPS
        i = max(k for k in range(len(shots)) if starts[k] <= tg)
        sh = shots[i]; t = tg - starts[i]; Tt = starts[i + 1] - starts[i]
        ctx = Ctx(); ctx.tg = tg; ctx.amp = env[min(f, len(env) - 1)]
        ctx.line = max([k for k, (a, b) in enumerate(times) if a - 0.05 <= tg] or [0])
        ctx.speaking = any(a <= tg <= b + 0.05 for a, b in times)
        ctx.talk = ctx.amp if ctx.speaking else 0
        ff.stdin.write(render_frame(mod, sh, t, Tt, ctx, caps, tg, f).tobytes())
    ff.stdin.close(); ff.wait()
    os.replace(tmp, out)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
