import os
# voice2.py name voice -> name_voice.wav + name_times.json [[start,end],...] (seconds, speech only)
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models")
k = Kokoro(os.environ.get("KMODEL",os.path.join(MD,"kokoro-v1.0.onnx")), os.environ.get("KVOICES",os.path.join(MD,"voices-v1.0.bin")))
name, voice = sys.argv[1], sys.argv[2]
# Channel voices (2026-12-06): pass cs_narrator or oa_narrator (blends in ../voices/*.npy) for an own-sound narrator;
# the matching .fx ffmpeg chain is applied after rendering. Stock Kokoro names still work.
VD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voices")
FX = None
if os.path.exists(os.path.join(VD, voice + ".npy")):
    FX = open(os.path.join(VD, voice + ".fx")).read().strip() if os.path.exists(os.path.join(VD, voice + ".fx")) else None
    voice_arg, lang = np.load(os.path.join(VD, voice + ".npy")), "en-us"
else:
    voice_arg, lang = voice, ("en-us" if voice[0]=="a" else "en-gb")
LEAD = float(os.environ.get("VLEAD", "0.25"))  # retention-test builds: VLEAD=0
import re
SAYMAP = json.load(open('say.json')) if os.path.exists('say.json') else {}
def SAY(x):
    for a, b in SAYMAP.items(): x = x.replace(a, b)
    return x
L = json.load(open(f"{name}_lines.json")); parts=[]; times=[]; pos=0; sr=24000
lead = np.zeros(int(sr*LEAD), dtype=np.float32); parts.append(lead); pos += len(lead)
for item in L:
    t, p = item[0], item[1]; sp = (item[2] if len(item) > 2 else 1.0) * 0.97 * float(os.environ.get("VSPD", "1"))
    s, sr = k.create(SAY(t), voice=voice_arg, speed=sp, lang=lang)
    s = s.astype(np.float32)
    # trim silence edges
    nz = np.where(np.abs(s) > 0.01)[0]
    if len(nz): s = s[max(0, nz[0]-480): nz[-1]+960]
    times.append([pos/sr, (pos+len(s))/sr]); parts.append(s); pos += len(s)
    z = np.zeros(int(sr*p*1.15), dtype=np.float32); parts.append(z); pos += len(z)
a = np.concatenate(parts); a = a/np.abs(a).max()*0.9
sf.write(f"{name}_voice.wav", a, sr)
if FX:  # rubberband keeps timing, so the caption times stay valid
    import subprocess, shutil
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"{name}_voice.wav","-af",FX,"-ar",str(sr),f"{name}_voice_fx.wav"],check=True)
    shutil.move(f"{name}_voice_fx.wav", f"{name}_voice.wav"); json.dump(times, open(f"{name}_times.json","w"))
print(name, round(pos/sr,1))
