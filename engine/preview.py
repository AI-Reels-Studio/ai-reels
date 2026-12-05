# preview.py module name  -> contact sheet of the middle frame of every shot (+ times list optional)
import sys, json, importlib, io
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
    ims.append(render_frame(mod, sh, t, Tt, c, caps, starts[i]+t, i, (OW // 4, OH // 4)))
n = 7 if OH > OW else 5; tw, th = OW // 4, OH // 4; sheet = Image.new("RGB", (tw*n, th*((len(ims)+n-1)//n)))
for k, im in enumerate(ims): sheet.paste(im, ((k % n)*tw, (k//n)*th))
sheet.save(f"prev_{name}.jpg", quality=85); print("shots", len(mod.SHOTS), "dur", round(total,1))
