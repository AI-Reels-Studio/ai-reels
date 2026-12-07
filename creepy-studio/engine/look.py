"""Film 'look' pass applied to every rendered frame (before captions). Pillow C ops only, fast at 1080p.

Per shot (or module default LOOK):  look="night" | "dusk" | "day" | "interior" | "cctv" | "dread" | "flat" or a dict overriding a mood
(e.g. dict(base="night", amb=0.5)).
Per shot lights: lights=[(x, y, radius, "#ffcc88", strength), ...] in WORLD coords (same as the SVG), or a function (t, T, ctx) -> list.
When lights are given the frame is darkened to the mood's `amb` level and each light adds tinted light back (real light pools).
On top: colour grade (shadow lift / highlight tint, contrast, saturation), bloom around small bright areas, vignette, film grain.
"""
import numpy as np, os
GRAIN = float(os.environ.get('LOOK_GRAIN', '0.45'))  # global grain multiplier (grain costs bitrate)
from PIL import Image, ImageFilter, ImageChops, ImageEnhance

MOODS = {
    #            shadow lift (rgb)      highlight gain (rgb)  contrast sat   ambient bloom vig   grain
    "day":      dict(sh=(0.02, 0.03, 0.05), hi=(1.00, 0.98, 0.93), con=1.06, sat=0.92, amb=0.60, bloom=0.10, vig=0.35, grain=0.018),
    "dusk":     dict(sh=(0.05, 0.02, 0.08), hi=(1.00, 0.92, 0.80), con=1.10, sat=0.90, amb=0.50, bloom=0.20, vig=0.50, grain=0.020),
    "night":    dict(sh=(0.02, 0.04, 0.08), hi=(0.85, 0.93, 1.00), con=1.10, sat=0.78, amb=0.45, bloom=0.35, vig=0.60, grain=0.024),
    "interior": dict(sh=(0.04, 0.02, 0.04), hi=(1.00, 0.92, 0.80), con=1.08, sat=0.88, amb=0.45, bloom=0.28, vig=0.55, grain=0.022),
    "cctv":     dict(sh=(0.03, 0.06, 0.04), hi=(0.85, 1.00, 0.88), con=1.18, sat=0.25, amb=0.55, bloom=0.20, vig=0.70, grain=0.050),
    "dread":    dict(sh=(0.07, 0.01, 0.03), hi=(1.00, 0.82, 0.80), con=1.15, sat=0.85, amb=0.38, bloom=0.38, vig=0.70, grain=0.026),
    "flat":     dict(sh=(0, 0, 0), hi=(1, 1, 1), con=1.0, sat=1.0, amb=1.0, bloom=0.0, vig=0.0, grain=0.0),
}
DEFAULT = "dusk"
_cache = {}
LS = 8  # light map computed at 1/LS resolution then upscaled (lights are smooth)


def _hex(c):
    c = c.lstrip("#"); return np.array([int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def mood(spec):
    if spec is None: spec = DEFAULT
    if isinstance(spec, str): return dict(MOODS.get(spec, MOODS[DEFAULT]))
    base = dict(MOODS.get(spec.get("base", DEFAULT), MOODS[DEFAULT])); base.update(spec); return base


def _vig(w, h, s):
    k = ("v", w, h, round(s, 2))
    if k not in _cache:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32) * 4
        d = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h * 0.46) / (h * 0.62)) ** 2)
        v = 1 - np.clip((d - 0.55) / 0.75, 0, 1) ** 1.6 * s
        _cache[k] = Image.fromarray((v * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR).convert("RGB")
    return _cache[k]


def _grain(w, h, strength, frame):
    k = ("gr", w, h, round(strength, 3))
    if k not in _cache:
        rng = np.random.default_rng(7); out = []
        for _ in range(6):
            n = rng.standard_normal((h // 2, w // 2)).astype(np.float32) * strength * 255 + 128
            out.append(Image.fromarray(np.clip(n, 0, 255).astype(np.uint8)).resize((w, h), Image.NEAREST).convert("RGB"))
        _cache[k] = out
    return _cache[k][(frame // 3) % 6]  # grain changes every 3 frames (film-like, and kinder to the encoder)


def _lut(m):
    k = ("lut", m["con"], tuple(m["sh"]), tuple(m["hi"]))
    if k not in _cache:
        lut = []
        for c in range(3):
            for v in range(256):
                x = v / 255
                x = (x - 0.45) * m["con"] + 0.45
                x = x * m["hi"][c] + m["sh"][c] * (1 - x)
                lut.append(int(max(0, min(1, x)) * 255 + 0.5))
        _cache[k] = lut
    return _cache[k]


def _lightmap(lights, amb, world, w, h):
    zz, cx, cy, ow, oh = world
    lw, lh = w // LS, h // LS
    yy, xx = np.mgrid[0:lh, 0:lw].astype(np.float32) * LS
    L = np.full((lh, lw, 3), amb, np.float32)
    for li in lights:
        x, y, r, col, s = (list(li) + [1.0])[:5]
        sx = (x - cx) * zz + ow / 2; sy = (y - cy) * zz + oh / 2; sr = max(r * zz, 4)
        f = np.exp(-(((xx - sx) ** 2 + (yy - sy) ** 2) / (sr * sr)) * 1.6) * s
        L += f[..., None] * _hex(col)[None, None, :]
    L = L / (1 + np.maximum(L - 1.6, 0) * 0.5)  # soft cap
    lo = Image.fromarray((np.clip(L, 0, 1) * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
    hi_ = np.clip(L - 1, 0, 1)
    hi = Image.fromarray((hi_ * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR) if hi_.max() > 0.004 else None
    return lo, hi


_BLT = [0 if v < 200 else int((v - 200) / 55 * 255) for v in range(256)] * 3


def apply(img, spec=None, lights=None, frame=0, world=None):
    """img: PIL RGB. world=(zz, cx, cy, ow, oh) camera, to map world-space lights to the screen."""
    if spec == "flat": return img
    m = mood(spec)
    w, h = img.size
    if lights:
        lo, hi = _lightmap(lights, m["amb"], world, w, h)
        base = img
        img = ImageChops.multiply(base, lo)
        if hi is not None: img = ImageChops.add(img, ImageChops.multiply(base, hi))
    if m["bloom"] > 0:
        small = img.resize((w // 8, h // 8), Image.BILINEAR).point(_BLT)
        bl = small.filter(ImageFilter.GaussianBlur(6)).resize((w, h), Image.BILINEAR)
        img = ImageChops.add(img, ImageEnhance.Brightness(bl).enhance(m["bloom"] * 1.6))
    if m["sat"] != 1: img = ImageEnhance.Color(img).enhance(m["sat"])
    img = img.point(_lut(m))
    if m["vig"] > 0: img = ImageChops.multiply(img, _vig(w, h, m["vig"]))
    if m["grain"] * GRAIN > 0.002: img = ImageChops.add(img, _grain(w, h, m["grain"] * GRAIN, frame), 1.0, -128)
    return img
