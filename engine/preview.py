# preview.py module name  -> contact sheet of the middle frame of every shot (+ times list optional)
import sys, json, importlib, cairosvg, io
from PIL import Image
sys.path.insert(0, '.')
from anim import *
import soundfile as sf
modname, name = sys.argv[1], sys.argv[2]
mod = importlib.import_module(modname)
lines = json.load(open(f"{name}_lines.json")); times = json.load(open(f"{name}_times.json"))
total = sf.info(f"{name}_voice.wav").duration + 0.3
caps = build_captions(lines, times)
starts = [0.0 if i == 0 else times[s["line"]][0] - 0.12 + s.get("offset", 0) for i, s in enumerate(mod.SHOTS)] + [total]
bad = [i for i in range(len(starts)-1) if starts[i+1] <= starts[i]]
print("non-increasing shots:", bad)
sel = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(len(mod.SHOTS))
ims = []
for i in sel:
    sh = mod.SHOTS[i]; Tt = starts[i+1]-starts[i]; t = Tt*0.6
    class Ctx: pass
    c = Ctx(); c.tg = starts[i]+t; c.amp = 0.6; c.line = sh["line"]; c.speaking = True; c.talk = 0.6
    svg = frame_svg(sh["draw"](t, Tt, c), sh.get("cam", (1,960,540,1.05,960,540)), t, Tt, caps, mod.RED, 0, getattr(mod, "DEFS", ""), starts[i]+t)
    ims.append(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=480, output_height=270))))
n = 5; sheet = Image.new("RGB", (480*n, 270*((len(ims)+n-1)//n)))
for k, im in enumerate(ims): sheet.paste(im, ((k % n)*480, (k//n)*270))
sheet.save(f"prev_{name}.jpg", quality=85); print("shots", len(mod.SHOTS), "dur", round(total,1))
